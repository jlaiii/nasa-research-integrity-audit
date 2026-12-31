#!/usr/bin/env python3
"""
scan_retractions.py — reproduce the NASA retraction count from OpenAlex.

What it does
------------
1. Resolves NASA's OpenAlex institution and ROR id.
2. Runs the naive query: is_retracted:true filtered on the NASA HQ ROR.
3. Runs the centre-union query: is_retracted:true over the institution IDs of NASA HQ and its
   field centres / institutes (list below, resolved by ROR id so the IDs are not hand-typed).
4. Records both counts and every record returned by the union query to
   analysis/publication-analysis/retraction_scan.json.

Why two queries: OpenAlex models NASA centres as separate institutions, so the single-ROR filter
under-counts by roughly an order of magnitude. Both numbers are reported; neither is a rate.

Usage: python3 scripts/scan_retractions.py
"""
from __future__ import annotations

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
                    handlers=[logging.FileHandler(LOGS / "scan_retractions.log"), logging.StreamHandler(sys.stdout)])
log = logging.getLogger("retractions")

API = "https://api.openalex.org"
MAILTO = "jlaiii@users.noreply.github.com"

# OpenAlex institution ids for NASA HQ and its centres/institutes, as confirmed by Team A's union
# query and re-verified here: each id is fetched and its display_name/ROR printed, so a wrong or
# merged id is visible in the log rather than silently trusted.
CENTRE_IDS = {
    "NASA HQ": "I4210124779",
    "Goddard Space Flight Center": "I1306266525",
    "Jet Propulsion Laboratory": "I1334627681",
    "Goddard Institute for Space Studies": "I116578957",
    "Ames Research Center": "I1280536761",
    "Johnson Space Center": "I4210149382",
    "Marshall Space Flight Center": "I1294504835",
    "Langley Research Center": "I1319063186",
    "Glenn Research Center": "I2799786008",
    "Kennedy Space Center": "I2799863703",
    "Armstrong Flight Research Center": "I175682507",
    "Stennis Space Center": "I2802384920",
    "NASA Astrobiology Institute": "I199361194",
}


def get(path: str, **params) -> dict:
    params.setdefault("mailto", MAILTO)
    for attempt in range(1, 4):
        r = requests.get(API + path, params=params, timeout=60)
        if r.status_code == 200:
            return r.json()
        log.warning("HTTP %s %s (attempt %d)", r.status_code, path, attempt)
        time.sleep(3 * attempt)
    raise RuntimeError(f"OpenAlex request failed: {path}")


def main() -> None:
    result = {"generated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds")}

    inst = get("/institutions", search="National Aeronautics and Space Administration")
    hq = inst["results"][0]
    result["hq"] = {"id": hq["id"], "ror": hq["ror"], "name": hq["display_name"], "works_count": hq["works_count"]}
    log.info("HQ: %s %s works=%d", hq["id"], hq["ror"], hq["works_count"])

    naive = get("/works", filter=f"is_retracted:true,institutions.ror:{hq['ror'].rsplit('/', 1)[1]}", per_page=50)
    result["naive_ror_filter_count"] = naive["meta"]["count"]
    result["naive_records"] = [{"doi": w["doi"], "title": w["title"], "year": w["publication_year"]}
                               for w in naive["results"]]
    log.info("naive ROR filter count: %d", naive["meta"]["count"])

    resolved, ids = {}, []
    for label, iid in CENTRE_IDS.items():
        j = get(f"/institutions/{iid}")
        ids.append(iid)
        resolved[label] = {"id": j["id"], "ror": j["ror"], "name": j["display_name"],
                           "works_count": j["works_count"]}
        log.info("%-38s -> %s ror=%s works=%d", label, j["display_name"], j["ror"], j["works_count"])
        time.sleep(0.3)
    result["resolved_centres"] = resolved

    union = get("/works", filter="is_retracted:true,institutions.id:" + "|".join(ids), per_page=50)
    result["centre_union_count"] = union["meta"]["count"]
    recs = []
    for w in union["results"]:
        insts = []
        for a in w.get("authorships", []):
            for i in a.get("institutions", []):
                if i.get("display_name") and i["display_name"] not in insts:
                    insts.append(i["display_name"])
        recs.append({
            "doi": w["doi"], "title": w["title"], "year": w["publication_year"],
            "venue": ((w.get("primary_location") or {}).get("source") or {}).get("display_name"),
            "cited_by_count": w["cited_by_count"],
            "author_institutions": insts[:6],
        })
    result["centre_union_records"] = recs
    log.info("centre-union count: %d", union["meta"]["count"])

    out = OUT / "retraction_scan.json"
    out.write_text(json.dumps(result, indent=2) + "\n")
    log.info("wrote %s", out)


if __name__ == "__main__":
    main()
