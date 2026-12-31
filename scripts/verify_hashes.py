#!/usr/bin/env python3
"""
verify_hashes.py — re-verify every recorded SHA256 in data/manifests/ against the files on disk.

Exit code 0 only if every manifest entry matches. Prints a table of mismatches. This is the check a
skeptical reader runs first: it proves the analysis inputs are the same bytes the analysis used.

Usage: python3 scripts/verify_hashes.py [--manifest data/manifests/downloads.json]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", default=str(ROOT / "data" / "manifests" / "downloads.json"))
    args = ap.parse_args()
    mf = json.loads(Path(args.manifest).read_text())
    ok = bad = missing = 0
    for entry in mf["files"]:
        p = ROOT / entry["path"]
        if not p.exists():
            print(f"MISSING  {entry['path']}")
            missing += 1
            continue
        got = sha256(p)
        if got == entry["sha256"]:
            ok += 1
        else:
            print(f"MISMATCH {entry['path']}\n  manifest {entry['sha256']}\n  on disk  {got}")
            bad += 1
    print(f"\nverified {ok} ok, {bad} mismatched, {missing} missing, of {len(mf['files'])} entries")
    sys.exit(0 if bad == 0 and missing == 0 else 1)


if __name__ == "__main__":
    main()
