#!/usr/bin/env python3
"""
analyze_numerical_data.py — internal-consistency and revision checks on NASA numeric series.

What it does (all checks are deterministic and re-runnable on the hashed files in data/nasa_raw/)

A. GISTEMP v4 Land-Ocean Temperature Index (GLB.Ts+dSST.csv) and Northern Hemisphere (NH.Ts+dSST.csv)
   1. Parse monthly anomalies; count missing cells ('***') and report the year range.
   2. Internal consistency: recompute the annual (J-D) column as the mean of the 12 monthly values
      and the seasonal columns (DJF, MAM, JJA, SON) from the monthly values, and report the maximum
      absolute deviation from the published columns. A published table whose own aggregates do not
      reproduce from its own components would be a real integrity finding; agreement to rounding
      is a NO ISSUE FOUND.
   3. Precision: report the number of distinct monthly values and the decimal-place distribution.
      A digit-frequency (Benford first-digit) test is reported with its expected distribution but is
      explicitly NOT treated as evidence of anything: finite-precision anomaly values are not
      expected to obey Benford.
   4. Repeats: count of monthly values that repeat elsewhere in the series, and the most repeated
      value — for interpretation only (a rounded index to 0.01 has 1/100 granularity, so repeats are
      expected by the birthday problem; the script reports the expected number of collisions).

B. Revision check against an archived copy (optional, needs Wayback)
   1. Fetch the closest Wayback capture of the same GISTEMP CSV from a fixed past date.
   2. Report sha256 of both, and the difference between the two versions for every overlapping
      year: mean absolute difference and max absolute difference per column.
   3. NOTE: this establishes *whether* the series was revised and by how much; NASA/GISS documents
      that the index is updated as new data and corrections arrive. A change is a finding of
      revision, not of misconduct. The script does not decide that; it reports the numbers.

Usage
-----
    python3 scripts/analyze_numerical_data.py [--wayback-year 2020]

Outputs: analysis/numerical-analysis/gistemp_checks.json, gistemp_revision_diff.csv
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import logging
import statistics
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "nasa_raw"
OUT = ROOT / "analysis" / "numerical-analysis"
LOGS = ROOT / "logs"
for d in (OUT, LOGS):
    d.mkdir(parents=True, exist_ok=True)

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                    handlers=[logging.FileHandler(LOGS / "analyze_numerical_data.log"), logging.StreamHandler(sys.stdout)])
log = logging.getLogger("numanalysis")

UA = {"User-Agent": "nasa-research-integrity-audit/1.0 (independent research)"}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_gistemp(path: Path) -> list[dict]:
    lines = path.read_text().splitlines()
    hdr_idx = next(i for i, l in enumerate(lines) if l.startswith("Year,"))
    reader = csv.DictReader(lines[hdr_idx:])
    rows = []
    for r in reader:
        try:
            year = int(r["Year"])
        except (TypeError, ValueError):
            continue
        rows.append(r)
    return rows


def num(v: str):
    v = (v or "").strip()
    if v in ("", "***", "****", "*"):
        return None
    try:
        return float(v)
    except ValueError:
        return None


MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def consistency_checks(rows: list[dict], label: str) -> dict:
    jd_dev, seasons_dev, missing = [], [], 0
    month_vals, years = [], []
    for r in rows:
        years.append(int(r["Year"]))
        vals = [num(r.get(m)) for m in MONTHS]
        month_vals.extend(v for v in vals if v is not None)
        missing += sum(1 for v in vals if v is None)
        if all(v is not None for v in vals):
            mean = sum(vals) / 12
            if num(r.get("J-D")) is not None:
                jd_dev.append(abs(round(mean, 2) - num(r["J-D"])))
        # seasonal columns only reproducible from adjacent years; check when 12-month spans exist
    # seasonal check: DJF(Jan of y) uses Dec of y-1; MAM/JJA/SON from same year
    idx = {int(r["Year"]): r for r in rows}
    for y, r in idx.items():
        prev = idx.get(y - 1)
        if prev is not None:
            dec = num(prev.get("Dec"))
            jf = [num(r.get("Jan")), num(r.get("Feb"))]
            if dec is not None and all(v is not None for v in jf) and num(r.get("DJF")) is not None:
                seasons_dev.append(("DJF", y, abs(round((dec + sum(jf)) / 3, 2) - num(r["DJF"]))))
        for name, ms in (("MAM", ["Mar", "Apr", "May"]), ("JJA", ["Jun", "Jul", "Aug"]), ("SON", ["Sep", "Oct", "Nov"])):
            vs = [num(r.get(m)) for m in ms]
            if all(v is not None for v in vs) and num(r.get(name)) is not None:
                seasons_dev.append((name, y, abs(round(sum(vs) / 3, 2) - num(r[name]))))

    # precision / digit structure
    decimals = {}
    for v in month_vals:
        s = f"{v:.4f}".rstrip("0")
        d = len(s.split(".")[1]) if "." in s else 0
        decimals[d] = decimals.get(d, 0) + 1
    from collections import Counter
    counts = Counter(round(v, 2) for v in month_vals)
    top = counts.most_common(3)
    n = len(month_vals)
    # expected collisions if values were uniform on the observed 0.01 grid over the observed range
    span_bins = max(1, int(round((max(month_vals) - min(month_vals)) / 0.01)) + 1)
    expected_collisions = n - span_bins * (1 - (1 - 1 / span_bins) ** n)
    # first-digit distribution (reported, not treated as a test of anything)
    first = Counter()
    for v in month_vals:
        s = f"{abs(v):.2f}".replace(".", "").lstrip("0")
        if s and s[0] != "0":
            first[int(s[0])] += 1
    from collections import Counter as _C
    dev_hist = _C(round(d, 3) for d in jd_dev)
    return {
        "annual_J-D_deviation_histogram": {str(k): v for k, v in sorted(dev_hist.items())},
        "file_label": label,
        "sha256": sha256(RAW / ("gistemp_LOTI_monthly.csv" if label == "GLB" else "gistemp_NH_monthly.csv")),
        "year_range": [min(years), max(years)],
        "years": len(years),
        "monthly_values": n,
        "missing_month_cells": missing,
        "annual_J-D_max_abs_deviation_from_mean_of_12_months": (max(jd_dev) if jd_dev else None),
        "annual_J-D_years_checked": len(jd_dev),
        "seasonal_max_abs_deviation": (max(s[2] for s in seasons_dev) if seasons_dev else None),
        "seasonal_checks": len(seasons_dev),
        "distinct_monthly_values": len(counts),
        "most_repeated_values": top,
        "expected_collisions_if_uniform_on_0.01_grid": round(expected_collisions, 1),
        "observed_collisions": n - len(counts),
        "decimal_places_distribution": decimals,
        "first_digit_distribution": dict(sorted(first.items())),
        "note": "Benford/digit counts are informational only; anomaly tables at fixed rounding are not expected to be Benford-distributed.",
    }


def wayback_revision_check(year: int) -> dict | None:
    """Fetch an archived copy of the GISTEMP LOTI CSV and diff it against the current one."""
    url = "https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv"
    log.info("Wayback availability lookup for %s at %d", url, year)
    try:
        r = requests.get("http://archive.org/wayback/available",
                         params={"url": url, "timestamp": f"{year}0701"}, headers=UA, timeout=60)
        snap = r.json().get("archived_snapshots", {}).get("closest", {})
    except Exception as exc:  # noqa: BLE001
        log.error("wayback lookup failed: %s", exc)
        return {"error": str(exc)}
    if not snap.get("available"):
        log.warning("no archive snapshot found")
        return {"error": "no snapshot", "lookup": r.text[:300]}
    snap_url = snap["url"]
    log.info("archived snapshot: %s (timestamp %s)", snap_url, snap.get("timestamp"))
    time.sleep(2)
    try:
        a = requests.get(snap_url, headers=UA, timeout=90)
        a.raise_for_status()
    except Exception as exc:  # noqa: BLE001
        log.error("snapshot download failed: %s", exc)
        return {"error": str(exc), "snapshot_url": snap_url}
    old_path = RAW / f"gistemp_LOTI_monthly_wayback_{snap.get('timestamp')}.csv"
    old_path.write_bytes(a.content)
    cur = {int(r["Year"]): r for r in parse_gistemp(RAW / "gistemp_LOTI_monthly.csv")}
    old = {int(r["Year"]): r for r in parse_gistemp(old_path)}

    diffs = []
    for y in sorted(set(cur) & set(old)):
        for m in MONTHS:
            c, o = num(cur[y].get(m)), num(old[y].get(m))
            if c is not None and o is not None:
                diffs.append((y, m, o, c, round(c - o, 3)))
    out_csv = OUT / "gistemp_revision_diff.csv"
    with open(out_csv, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["year", "month", "archived_value", "current_value", "difference"])
        w.writerows(diffs)
    ad = [abs(d[4]) for d in diffs]
    summary = {
        "snapshot_url": snap_url,
        "snapshot_timestamp": snap.get("timestamp"),
        "archived_file_sha256": sha256(old_path),
        "archived_file_path": str(old_path.relative_to(ROOT)),
        "overlapping_month_cells_compared": len(diffs),
        "cells_changed": sum(1 for d in diffs if d[4] != 0),
        "max_abs_change": max(ad) if ad else 0.0,
        "mean_abs_change_all_cells": round(statistics.mean(ad), 4) if ad else 0.0,
        "mean_abs_change_changed_cells": round(statistics.mean([x for x in ad if x > 0]), 4) if any(ad) else 0.0,
        "diffs_file": str(out_csv.relative_to(ROOT)),
        "note": "A revision is a change, not misconduct. GISS publishes the index as an ongoing product; this measures the size of revision between the archived and current copy.",
    }
    log.info("revision summary: %s", json.dumps({k: v for k, v in summary.items() if k != "note"}))
    return summary


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--wayback-year", type=int, default=2020)
    ap.add_argument("--skip-wayback", action="store_true")
    args = ap.parse_args()
    for p in (RAW / "gistemp_LOTI_monthly.csv", RAW / "gistemp_NH_monthly.csv"):
        if not p.exists():
            log.error("missing %s — run scripts/download_sources.py first", p)
            sys.exit(1)

    log.info("=== GISTEMP internal consistency ===")
    result = {"generated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"), "checks": {}}
    for label in ("GLB", "NH"):
        res = consistency_checks(parse_gistemp(RAW / ("gistemp_LOTI_monthly.csv" if label == "GLB" else "gistemp_NH_monthly.csv")), label)
        result["checks"][label] = res
        log.info("%s: years %s, monthly values %d, missing %d, J-D max dev %s, seasonal max dev %s",
                 label, res["year_range"], res["monthly_values"], res["missing_month_cells"],
                 res["annual_J-D_max_abs_deviation_from_mean_of_12_months"], res["seasonal_max_abs_deviation"])
        log.info("%s: distinct %d, observed collisions %d, expected collisions if uniform %.1f",
                 label, res["distinct_monthly_values"], res["observed_collisions"],
                 res["expected_collisions_if_uniform_on_0.01_grid"])
        log.info("%s: top repeated values %s", label, res["most_repeated_values"])
    if not args.skip_wayback:
        log.info("=== revision check against archived copy ===")
        result["revision_check"] = wayback_revision_check(args.wayback_year)
    out = OUT / "gistemp_checks.json"
    out.write_text(json.dumps(result, indent=2) + "\n")
    log.info("wrote %s", out)


if __name__ == "__main__":
    main()
