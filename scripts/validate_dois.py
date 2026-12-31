#!/usr/bin/env python3
"""
validate_dois.py — validate every DOI cited in this repository against Crossref and DataCite.

What it does
------------
Reads DOIs from a CSV (default: reports/source-index.csv, column `doi`; or a plain text file, one
DOI per line) and for each:
  * queries https://api.crossref.org/works/<DOI> (polite pool, serial, 1.5 s spacing)
  * on 404, falls back to https://api.datacite.org/dois/<DOI> (datasets)
  * records: HTTP status, registered title, publisher, issued date, type, any `update-to` relation,
    and whether the record is marked as retracted/withdrawn
Outputs analysis/publication-analysis/doi_validation.csv and a summary json.

A DOI that does not resolve is not proof of anything except that the identifier is wrong in the
citing document — the script reports it so a citation cannot quietly rot.

Usage
-----
    python3 scripts/validate_dois.py --infile reports/source-index.csv
    python3 scripts/validate_dois.py --doi 10.1029/2020GL091234
"""
from __future__ import annotations

import argparse
import csv
import json
import logging
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "analysis" / "publication-analysis"
LOGS = ROOT / "logs"
for d in (OUT, LOGS):
    d.mkdir(parents=True, exist_ok=True)

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                    handlers=[logging.FileHandler(LOGS / "validate_dois.log"), logging.StreamHandler(sys.stdout)])
log = logging.getLogger("dois")

UA = {"User-Agent": "nasa-research-integrity-audit/1.0 (mailto:jlaiii@users.noreply.github.com)"}


def load_dois(infile: str | None, single: str | None) -> list[str]:
    dois: list[str] = []
    if single:
        dois = [single]
    elif infile:
        p = Path(infile)
        if p.suffix == ".csv":
            with open(p, newline="") as fh:
                for row in csv.DictReader(fh):
                    d = (row.get("doi") or "").strip()
                    if d:
                        dois.append(d)
        else:
            dois = [l.strip() for l in p.read_text().splitlines() if l.strip() and not l.startswith("#")]
    return sorted(set(d for d in dois if d.lower().startswith("10.")))


def check(doi: str) -> dict:
    row = {"doi": doi, "registry": "", "status": "", "title": "", "publisher": "", "issued": "",
           "type": "", "update_to": "", "retracted": ""}
    for registry, url, parse in (
        ("crossref", f"https://api.crossref.org/works/{doi}", lambda j: j["message"]),
        ("datacite", f"https://api.datacite.org/dois/{doi}", lambda j: j["data"]["attributes"]),
    ):
        try:
            r = requests.get(url, headers=UA, timeout=45)
            row["status"] = str(r.status_code)
            if r.status_code == 404:
                continue
            if r.status_code != 200:
                time.sleep(2)
                continue
            m = parse(r.json())
            row["registry"] = registry
            if registry == "crossref":
                row["title"] = " ".join(m.get("title") or [])[:180]
                row["publisher"] = m.get("publisher", "")
                issued = (m.get("issued") or {}).get("date-parts") or [[None]]
                row["issued"] = "-".join(str(x) for x in issued[0] if x)
                row["type"] = m.get("type", "")
                rel = m.get("relation") or {}
                updates = rel.get("update-to") or []
                row["update_to"] = "; ".join(f"{u.get('type')}:{u.get('DOI')}" for u in updates)[:200]
                row["retracted"] = "yes" if m.get("type") in {"retraction", "withdrawal"} else ""
            else:
                titles = m.get("titles") or []
                row["title"] = (titles[0].get("title") if titles else "")[:180]
                row["publisher"] = m.get("publisher") or ""
                row["issued"] = m.get("publicationYear") or ""
                row["type"] = (m.get("types") or {}).get("resourceTypeGeneral", "")
            return row
        except Exception as exc:  # noqa: BLE001
            log.error("check failed %s on %s: %s", doi, registry, exc)
            row["status"] = f"error:{type(exc).__name__}"
        time.sleep(1.5)
    return row


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--infile")
    ap.add_argument("--doi")
    args = ap.parse_args()
    dois = load_dois(args.infile, args.doi)
    if not dois:
        log.error("no DOIs found")
        sys.exit(1)
    log.info("validating %d DOIs (serial, 1.5 s spacing)", len(dois))
    rows = []
    for i, d in enumerate(dois, 1):
        row = check(d)
        rows.append(row)
        log.info("[%d/%d] %s -> %s %s %s", i, len(dois), d, row["status"], row["registry"], row["title"][:60])
        time.sleep(1.5)
    out = OUT / "doi_validation.csv"
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    summary = {
        "generated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "dois_checked": len(rows),
        "resolved_200": sum(1 for r in rows if r["status"] == "200"),
        "not_found_404": sum(1 for r in rows if r["status"] == "404"),
        "errors": sum(1 for r in rows if r["status"].startswith("error")),
        "retraction_records": sum(1 for r in rows if r["retracted"]),
        "with_update_to_relation": sum(1 for r in rows if r["update_to"]),
        "file": str(out.relative_to(ROOT)),
    }
    (OUT / "doi_validation_summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    log.info("summary: %s", json.dumps(summary))


if __name__ == "__main__":
    main()
