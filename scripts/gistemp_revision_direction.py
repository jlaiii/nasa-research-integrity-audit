#!/usr/bin/env python3
"""
gistemp_revision_direction.py — describe the direction of the GISTEMP revision measured by
analyze_numerical_data.py.

Reads analysis/numerical-analysis/gistemp_revision_diff.csv and reports the signed change
(current minus archived) overall, by era, and by decade, plus how many cells moved up vs down.
Purpose: a revision that moved only in one direction would be a materially different finding from
one that is symmetric rounding/updating noise, and the reader should see which one it is.

Usage: python3 scripts/gistemp_revision_direction.py
"""
from __future__ import annotations

import csv
import json
import statistics
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIFF = ROOT / "analysis" / "numerical-analysis" / "gistemp_revision_diff.csv"
OUT = ROOT / "analysis" / "numerical-analysis" / "gistemp_revision_direction.json"


def main() -> None:
    rows = list(csv.DictReader(open(DIFF)))
    d = [(int(r["year"]), r["month"], float(r["difference"])) for r in rows]
    diffs = [x[2] for x in d]
    by_era = defaultdict(list)
    by_decade = defaultdict(list)
    for y, m, v in d:
        era = "1880-1949" if y < 1950 else ("1950-1999" if y < 2000 else "2000-2019")
        by_era[era].append(v)
        by_decade[f"{(y // 10) * 10}s"].append(v)

    def summarize(vals):
        nz = [v for v in vals if v != 0]
        return {
            "cells": len(vals),
            "changed": len(nz),
            "mean_signed_change": round(statistics.mean(vals), 5) if vals else None,
            "mean_signed_change_changed_cells": round(statistics.mean(nz), 5) if nz else None,
            "median_signed_change_changed_cells": round(statistics.median(nz), 5) if nz else None,
            "changed_up": sum(1 for v in vals if v > 0),
            "changed_down": sum(1 for v in vals if v < 0),
            "max_abs": max((abs(v) for v in vals), default=0),
        }

    out = {
        "source": str(DIFF.relative_to(ROOT)),
        "note": "change = current value minus archived value; positive = current is warmer than the archived copy",
        "overall": summarize(diffs),
        "by_era": {k: summarize(v) for k, v in sorted(by_era.items())},
        "by_decade": {k: summarize(v) for k, v in sorted(by_decade.items())},
    }

    # Linear trend (least squares, degC per decade) of the annual mean of the 12 monthly cells, for
    # the archived copy and the current file over the years present in both. Shows whether the
    # revision changed the headline trend and by how much.
    years = sorted({y for y, _, _ in d})
    per_year = defaultdict(dict)
    for r in rows:
        per_year[int(r["year"])][r["month"]] = (float(r["archived_value"]), float(r["current_value"]))

    def slope(which: int):
        pts = []
        for y in years:
            v = list(per_year[y].values())
            if len(v) == 12:
                pts.append((y, sum(p[which] for p in v) / 12))
        n = len(pts)
        mx = sum(p[0] for p in pts) / n
        my = sum(p[1] for p in pts) / n
        num = sum((p[0] - mx) * (p[1] - my) for p in pts)
        den = sum((p[0] - mx) ** 2 for p in pts)
        return round(num / den * 10, 5), n, pts[0][0], pts[-1][0]

    s_old, n_old, y0, y1 = slope(0)
    s_new, n_new, _, _ = slope(1)
    out["trend_degC_per_decade"] = {
        "years": [y0, y1], "years_used": n_old,
        "archived_2020_copy": s_old, "current_file": s_new,
        "difference_current_minus_archived": round(s_new - s_old, 5),
        "note": "annual mean of the 12 monthly cells, ordinary least squares",
    }

    OUT.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
