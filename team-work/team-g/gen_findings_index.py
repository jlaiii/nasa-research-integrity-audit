#!/usr/bin/env python3
"""Regenerate FINDINGS_INDEX.md from reports/findings.json (Team G QA repair of a stale render).

Same layout as the committed file: one table row per finding, register order,
followed by a status tally.
"""
import collections
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
REG = ROOT / "reports" / "findings.json"
OUT = ROOT / "FINDINGS_INDEX.md"

d = json.loads(REG.read_text())
fs = d["findings"]

lines = [
    "# Findings index",
    "",
    "Machine-readable register: `reports/findings.json`. Generated view; do not edit by hand.",
    "",
    "| ID | Status | Confidence | Team | Title | Primary source |",
    "|---|---|---|---|---|---|",
]
for f in fs:
    lines.append(
        "| {id} | {status} | {conf} | {team} | {title} | <{url}> |".format(
            id=f["id"], status=f["status"], conf=f["confidence"], team=f["team"],
            title=f["title"], url=f["source_url"])
    )

c = collections.Counter(f["status"] for f in fs)
order = ["CONFIRMED", "DISPROVEN", "NO ISSUE FOUND", "SUPPORTED", "UNRESOLVED"]
lines += ["", "**Totals:** " + ", ".join(f"{k} {c[k]}" for k in order if c[k]) + f" — {len(fs)} findings.", ""]
OUT.write_text("\n".join(lines))
print("wrote", OUT, len(fs), "findings")
