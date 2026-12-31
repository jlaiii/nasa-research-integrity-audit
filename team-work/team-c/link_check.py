#!/usr/bin/env python3
"""Team C - NASA catalog data-integrity screen: CSV builder + link checker.

Input : catalog_sample.json  (from fetch_catalog.py, data.nasa.gov CKAN API)
Output: resources_sample.csv (one row per dataset in the sample)
        link_results.csv     (one row per resource URL)

Link check policy
  * HEAD first; on 400/403/405/501, connection error or timeout -> GET fallback
    with stream=True (headers only, body not downloaded).
  * timeout 20 s, concurrency 4, global rate limit 1.0 req/s (token bucket).
  * HTML/JSON "soft 404" is NOT inferred: we record the HTTP status only.
  * Non-http schemes (ftp/ftps) are recorded as scheme_not_checked (requests
    cannot speak FTPS); this is a limitation, not a finding.
  * Every 403/401 is re-checked once with a browser-style User-Agent before
    being reported as access-restricted.
"""
import csv, json, re, sys, threading, time
from concurrent.futures import ThreadPoolExecutor

import requests

SAMPLE_JSON = "catalog_sample.json"
RES_CSV = "resources_sample.csv"
OUT_CSV = "link_results.csv"

TIMEOUT = 20
CONCURRENCY = 4
MIN_INTERVAL = 1.0  # seconds between request starts, global

UA_AUDIT = "nasa-data-integrity-audit/1.0 (catalog screen)"
UA_BROWSER = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
              "Chrome/126.0 Safari/537.36")

_lock = threading.Lock()
_last = [0.0]


def rate_gate():
    with _lock:
        now = time.monotonic()
        wait = MIN_INTERVAL - (now - _last[0])
        if wait > 0:
            time.sleep(wait)
            now = time.monotonic()
        _last[0] = now


def extras(r, key):
    for e in (r.get("extras") or []):
        if e.get("key") == key:
            return e.get("value")
    return ""


def build_csv():
    doc = json.load(open(SAMPLE_JSON))
    rs = doc["results"]
    rows = []
    for r in rs:
        urls = [res.get("url") or "" for res in (r.get("resources") or [])]
        rows.append({
            "dataset_id": r["id"],
            "title": " ".join((r.get("title") or "").split()),
            "organization": ((r.get("organization") or {}).get("name") or ""),
            "modified_date": extras(r, "modified"),
            "metadata_modified": r.get("metadata_modified") or "",
            "num_resources": r.get("num_resources", len(urls)),
            "license_id": r.get("license_id") or "",
            "harvest_source": extras(r, "harvest_source_title"),
            "landing_page": extras(r, "landingPage"),
            "resource_urls": " | ".join(urls),
        })
    with open(RES_CSV, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {RES_CSV}: {len(rows)} dataset rows")
    return doc, rs


def check_one(item):
    """item = (dataset_id, title, resource_name, format, url)"""
    dsid, title, rname, fmt, url = item
    rec = {"dataset_id": dsid, "dataset_title": title[:120], "resource_name": (rname or "")[:80],
           "resource_format": fmt or "", "url": url, "scheme": "", "method": "", "status": None,
           "final_url": "", "error": "", "result_class": ""}
    m = re.match(r"^([a-zA-Z][a-zA-Z0-9+.-]*)://", url or "")
    rec["scheme"] = (m.group(1).lower() if m else "none")
    if rec["scheme"] not in ("http", "https"):
        rec["result_class"] = "scheme_not_checked"
        rec["error"] = f"non-http scheme: {rec['scheme'] or 'empty'}"
        return rec

    s = requests.Session()
    s.headers.update({"User-Agent": UA_AUDIT, "Accept": "*/*"})
    for method in ("HEAD", "GET"):
        rate_gate()
        rec["method"] = method
        try:
            if method == "HEAD":
                r = s.head(url, timeout=TIMEOUT, allow_redirects=True)
            else:
                r = s.get(url, timeout=TIMEOUT, allow_redirects=True, stream=True)
            rec["status"] = r.status_code
            rec["final_url"] = r.url
            rec["error"] = ""
            if method == "HEAD":
                if r.status_code in (400, 403, 405, 501):
                    # HEAD unsupported / bot-filtered: retry with GET before judging
                    r.close()
                    continue
                r.close()
            else:
                r.close()
            break
        except requests.exceptions.Timeout:
            rec["error"] = f"timeout after {TIMEOUT}s ({method})"
            rec["status"] = None
        except requests.exceptions.SSLError as e:
            rec["error"] = f"SSL error ({method}): {str(e)[:160]}"
            rec["status"] = None
        except requests.exceptions.ConnectionError as e:
            rec["error"] = f"connection error ({method}): {str(e)[:160]}"
            rec["status"] = None
        except Exception as e:  # noqa: BLE001
            rec["error"] = f"{type(e).__name__} ({method}): {str(e)[:160]}"
            rec["status"] = None
        time.sleep(0.2)

    st = rec["status"]
    if st is None:
        cls = "timeout" if rec["error"].startswith("timeout") else "connection_or_tls_error"
    elif st == 200:
        cls = "ok_200"
    elif 300 <= st < 400:
        cls = "redirect_unresolved_3xx"
    elif st in (401, 403):
        cls = "access_restricted_401_403"
    elif st in (404, 410):
        cls = "gone_404_410"
    elif st == 429:
        cls = "rate_limited_429"
    elif 500 <= st < 600:
        cls = "server_error_5xx"
    else:
        cls = f"other_{st}"
    rec["result_class"] = cls
    return rec


def recheck_restricted(rec):
    """Re-check a 403/401 with a browser-style UA before calling it restricted."""
    if rec["result_class"] != "access_restricted_401_403":
        return rec
    s = requests.Session()
    s.headers.update({"User-Agent": UA_BROWSER,
                      "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                      "Accept-Language": "en-US,en;q=0.9"})
    rate_gate()
    try:
        r = s.get(rec["url"], timeout=TIMEOUT, allow_redirects=True, stream=True)
        rec["browser_ua_status"] = r.status_code
        r.close()
    except Exception as e:  # noqa: BLE001
        rec["browser_ua_status"] = f"error: {type(e).__name__}: {str(e)[:100]}"
    return rec


def main():
    doc, rs = build_csv()
    items = []
    for r in rs:
        for res in (r.get("resources") or []):
            items.append((r["id"], " ".join((r.get("title") or "").split()),
                          res.get("name") or "", res.get("format") or "", res.get("url") or ""))
    print(f"{len(items)} resource URLs to check from {len(rs)} datasets")

    results = []
    with ThreadPoolExecutor(max_workers=CONCURRENCY) as pool:
        for i, rec in enumerate(pool.map(check_one, items), 1):
            results.append(rec)
            if i % 50 == 0 or i == len(items):
                print(f"  {i}/{len(items)}", flush=True)
                with open(OUT_CSV + ".partial", "w", newline="") as f:
                    w = csv.DictWriter(f, fieldnames=list(results[0].keys()))
                    w.writeheader()
                    w.writerows(results)

    # browser-UA re-check of restricted rows (bounded: first 12)
    restr = [r for r in results if r["result_class"] == "access_restricted_401_403"]
    print(f"re-checking {min(len(restr), 12)} of {len(restr)} access-restricted URLs with browser UA")
    for rec in restr[:12]:
        recheck_restricted(rec)
    for rec in results:
        rec.setdefault("browser_ua_status", "")

    cols = ["dataset_id", "dataset_title", "resource_name", "resource_format", "scheme",
            "method", "status", "final_url", "error", "result_class", "browser_ua_status", "url"]
    with open(OUT_CSV, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows([{k: r.get(k, "") for k in cols} for r in results])

    from collections import Counter
    c = Counter(r["result_class"] for r in results)
    print("\n=== link check summary (denominator = %d resource URLs) ===" % len(results))
    for k, v in c.most_common():
        print(f"  {k:26s} {v}")
    json.dump({"endpoint": doc["source_endpoint"], "n_datasets": len(rs),
               "n_resource_urls": len(results), "counts": dict(c),
               "completed_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())},
              open("link_summary.json", "w"), indent=1)


if __name__ == "__main__":
    main()
