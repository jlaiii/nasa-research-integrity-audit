#!/usr/bin/env python3
"""Fetch a deterministic sample of dataset records from the data.nasa.gov CKAN API.

Endpoint: https://data.nasa.gov/api/3/action/package_search
Sampling: rows=200, pages start=0,200,400 with explicit sort=title asc so the
sample is deterministic and reproducible (not recency-biased). The order is
server-defined for equal titles but stable in practice.

NOTE on transport: data.nasa.gov resolves to two IPv4 addresses and one of them
intermittently drops connections; requests are retried with backoff.
"""
import json, sys, time
import requests

BASE = "https://data.nasa.gov/api/3/action/package_search"
ROWS = 200
PAGES = [0, 200, 400]
OUT = "catalog_sample.json"

s = requests.Session()
s.headers.update({"User-Agent": "nasa-data-integrity-audit/1.0 (catalog screen; contact: audit-team)"})


def get(params, tries=6):
    last = None
    for i in range(tries):
        try:
            r = s.get(BASE, params=params, timeout=45)
            r.raise_for_status()
            return r.json()
        except Exception as e:  # noqa: BLE001
            last = e
            print(f"  retry {i+1}/{tries} {type(e).__name__}: {str(e)[:120]}", file=sys.stderr)
            time.sleep(4 + 3 * i)
    raise SystemExit(f"FAILED {params}: {last}")


payload_meta = get({"rows": 1})
total = payload_meta["result"]["count"]
print(f"CKAN total dataset count: {total}")

results, meta = [], []
for start in PAGES:
    j = get({"rows": ROWS, "start": start, "sort": "title asc"})
    res = j["result"]["results"]
    got = len(res)
    print(f"start={start} returned={got}")
    if got == 0:
        break
    results.extend(res)
    meta.append({"start": start, "rows": ROWS, "returned": got,
                 "count_reported": j["result"]["count"],
                 "fetched_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
    time.sleep(1.0)

doc = {
    "source_endpoint": BASE,
    "query": {"rows": ROWS, "sort": "title asc", "starts": PAGES},
    "total_datasets_reported": total,
    "retrieved_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    "pages": meta,
    "n_records": len(results),
    "results": results,
}
with open(OUT, "w") as f:
    json.dump(doc, f)
print(f"wrote {OUT}: {len(results)} records")
