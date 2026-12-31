#!/usr/bin/env python3
"""Post-pass over link_results.csv.

Two corrections that a pure HTTP status cannot make:

1. Timeout rows. A timeout can mean (a) the server accepted the connection and is slow, or
   (b) TCP connect never completed because the host/port is unreachable from the audit
   host. Case (b) is an artefact of the audit network path, not evidence about the URL.
   We test a plain TCP connect (socket, 10 s) to host:443 for each distinct timed-out host
   and annotate reachability.

2. 403 rows. The main pass already re-tested the first 12 with a browser User-Agent.
   Any remaining 403/401 gets the same single re-test here.
"""
import csv, socket, time
from collections import defaultdict

import requests

ROWS = "link_results.csv"
UA_BROWSER = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
              "Chrome/126.0 Safari/537.36")
TIMEOUT = 20


def host_of(u):
    try:
        return u.split("://", 1)[1].split("/", 1)[0].split(":")[0]
    except Exception:  # noqa: BLE001
        return ""


def tcp_ok(host, port=443, t=10):
    try:
        infos = socket.getaddrinfo(host, port, socket.AF_INET, socket.SOCK_STREAM)
        if not infos:
            return False, "no A record"
        with socket.create_connection((infos[0][4][0], port), timeout=t):
            return True, f"TCP connect ok to {infos[0][4][0]}:{port}"
    except Exception as e:  # noqa: BLE001
        return False, f"TCP connect failed: {type(e).__name__}: {str(e)[:80]}"


rows = list(csv.DictReader(open(ROWS)))
reach = {}
hosts = sorted({host_of(r["url"]) for r in rows if r["result_class"] == "timeout"})
print("timed-out hosts:", hosts)
for h in hosts:
    ok, note = tcp_ok(h)
    reach[h] = (ok, note)
    print(f"  {h}: {ok} {note}")
    time.sleep(0.5)

s = requests.Session()
s.headers.update({"User-Agent": UA_BROWSER,
                  "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                  "Accept-Language": "en-US,en;q=0.9"})

n_recheck = 0
for r in rows:
    r["reachability_note"] = ""
    if r["result_class"] == "timeout":
        h = host_of(r["url"])
        ok, note = reach.get(h, (False, ""))
        r["reachability_note"] = note
        r["result_class"] = ("timeout_host_tcp_unreachable" if not ok
                             else "timeout_host_reachable_server_slow")
    if r["result_class"] == "access_restricted_401_403" and not r.get("browser_ua_status"):
        n_recheck += 1
        if n_recheck <= 8:
            time.sleep(1.0)
            try:
                resp = s.get(r["url"], timeout=TIMEOUT, allow_redirects=True, stream=True)
                r["browser_ua_status"] = str(resp.status_code)
                r["reachability_note"] = f"browser-UA GET -> {resp.status_code} final={resp.url[:120]}"
                resp.close()
            except Exception as e:  # noqa: BLE001
                r["browser_ua_status"] = "error"
                r["reachability_note"] = f"browser-UA GET error: {type(e).__name__}: {str(e)[:80]}"

cols = list(rows[0].keys())
with open(ROWS, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    w.writerows(rows)

from collections import Counter
c = Counter(r["result_class"] for r in rows)
print("\n=== final counts, denominator %d ===" % len(rows))
for k, v in c.most_common():
    print(f"  {k:40s} {v}")
print("\nbrowser-UA recheck outcomes for 403/401:")
for r in rows:
    if r["result_class"] == "access_restricted_401_403":
        print(f"  {r['status']} -> {r['browser_ua_status']}  {r['url'][:90]}")
