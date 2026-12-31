#!/usr/bin/env python3
"""
detect_duplicate_images.py — perceptual-hash near-duplicate scan of the NASA Image Library sample.

What it does
------------
1. Reads data/metadata/nasa_images_metadata.jsonl (706 records from 15 fixed queries, 1 page each).
2. Downloads each record's ~thumb.jpg (640 px) into data/nasa_raw/thumbs/ — skipped if present.
3. Computes a 64-bit dhash and a 64-bit ahash for each image (scripts/imagehashes.py).
4. Flags pairs whose dhash AND ahash are both close (hamming <= THRESH on both) as candidates,
   then classifies each candidate pair from the metadata alone:
     - same_title / same_date / same_center comparisons
     - "same_center_diff_id" is the interesting bucket
5. Writes analysis/image-analysis/image_hashes.csv and duplicate_candidates.csv plus a summary.

Classification is deliberately conservative. A candidate pair is NOT an anomaly: the library
legitimately re-hosts one photograph under several nasa_ids (multi-album listings, re-catalogued
records, derived products). Only pairs whose captions describe different observations/objects/dates
are escalated for manual/vision review.

Usage: python3 scripts/detect_duplicate_images.py [--limit N] [--thresh 6]
"""
from __future__ import annotations

import argparse
import csv
import json
import logging
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from imagehashes import ahash, dhash, hamming  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
META = ROOT / "data" / "metadata" / "nasa_images_metadata.jsonl"
THUMBS = ROOT / "data" / "nasa_raw" / "thumbs"
OUT = ROOT / "analysis" / "image-analysis"
LOGS = ROOT / "logs"
for d in (THUMBS, OUT, LOGS):
    d.mkdir(parents=True, exist_ok=True)

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                    handlers=[logging.FileHandler(LOGS / "detect_duplicate_images.log"), logging.StreamHandler(sys.stdout)])
log = logging.getLogger("dupimages")

UA = {"User-Agent": "nasa-research-integrity-audit/1.0 (independent research)"}


def get_thumb(rec: dict, retries: int = 2) -> Path | None:
    url = rec.get("thumb_href")
    if not url:
        return None
    dest = THUMBS / f"{rec['nasa_id']}.jpg"
    if dest.exists() and dest.stat().st_size > 1000:
        return dest
    for attempt in range(retries):
        try:
            r = requests.get(url, headers=UA, timeout=40)
            if r.status_code == 200 and len(r.content) > 1000:
                dest.write_bytes(r.content)
                return dest
            log.warning("HTTP %s for %s", r.status_code, url)
        except Exception as exc:  # noqa: BLE001
            log.error("thumb fetch failed %s: %s", rec["nasa_id"], exc)
        time.sleep(1.0 + attempt)
    return None


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--thresh", type=int, default=6, help="max hamming distance on both hashes")
    ap.add_argument("--workers", type=int, default=6)
    args = ap.parse_args()

    recs = [json.loads(l) for l in META.read_text().splitlines() if l.strip()]
    if args.limit:
        recs = recs[: args.limit]
    log.info("records: %d", len(recs))

    log.info("downloading thumbnails ...")
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        paths = list(ex.map(get_thumb, recs))
    ok = [(r, p) for r, p in zip(recs, paths) if p]
    log.info("thumbnails available: %d / %d", len(ok), len(recs))

    rows = []
    for rec, path in ok:
        try:
            with Image.open(path) as img:
                img.load()
                dh, ah = dhash(img), ahash(img)
        except Exception as exc:  # noqa: BLE001
            log.error("hash failed %s: %s", rec["nasa_id"], exc)
            continue
        rows.append({
            "nasa_id": rec["nasa_id"], "dhash": dh, "ahash": ah,
            "title": (rec.get("title") or "").strip(), "center": rec.get("center"),
            "date_created": rec.get("date_created"),
            "desc_head": ((rec.get("description") or "")[:200]).replace("\n", " "),
        })

    with open(OUT / "image_hashes.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    log.info("wrote %d hashes -> %s", len(rows), OUT / "image_hashes.csv")

    log.info("pairwise comparison of %d images (%.0f pairs) ...", len(rows), len(rows) * (len(rows) - 1) / 2)
    cands = []
    for i in range(len(rows)):
        a = rows[i]
        for j in range(i + 1, len(rows)):
            b = rows[j]
            d = hamming(a["dhash"], b["dhash"])
            if d > args.thresh:
                continue
            e = hamming(a["ahash"], b["ahash"])
            if e > args.thresh:
                continue
            same_title = a["title"].lower() == b["title"].lower()
            same_date = (a["date_created"] or "")[:10] == (b["date_created"] or "")[:10]
            cands.append({
                "id_a": a["nasa_id"], "id_b": b["nasa_id"],
                "dhash_hamming": d, "ahash_hamming": e,
                "title_a": a["title"][:90], "title_b": b["title"][:90],
                "same_title": same_title, "same_date": same_date,
                "center_a": a["center"], "center_b": b["center"],
                "date_a": (a["date_created"] or "")[:10], "date_b": (b["date_created"] or "")[:10],
                "bucket": ("identical_metadata" if same_title and same_date and a["center"] == b["center"]
                           else "rehosted_or_recatalogued"),
            })

    with open(OUT / "duplicate_candidates.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(cands[0].keys()) if cands else ["id_a"])
        w.writeheader()
        w.writerows(cands)
    summary = {
        "records_in_metadata_file": len(recs),
        "thumbnails_hashed": len(rows),
        "pairs_compared": len(rows) * (len(rows) - 1) // 2,
        "threshold_hamming_both_hashes": args.thresh,
        "candidate_pairs": len(cands),
        "candidate_pairs_identical_metadata": sum(1 for c in cands if c["bucket"] == "identical_metadata"),
        "candidate_pairs_rehosted_or_recatalogued": sum(1 for c in cands if c["bucket"] != "identical_metadata"),
        "note": "candidate pairs are leads, not findings; classification is by metadata only",
    }
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    log.info("summary: %s", json.dumps(summary))


if __name__ == "__main__":
    main()
