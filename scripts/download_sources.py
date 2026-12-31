#!/usr/bin/env python3
"""
download_sources.py — fetch NASA image metadata + a numeric series, hash them, write a manifest.

What it does
------------
1. Queries the official NASA Image and Video Library API (images-api.nasa.gov) for a fixed list of
   search terms and stores every record's metadata (not the images) in data/metadata/.
2. Downloads the NASA GISS GISTEMP v4 Land-Ocean Temperature Index table (a small public CSV) into
   data/nasa_raw/.
3. Records SHA256, byte size and UTC retrieval time for every file in data/manifests/downloads.json.

It never modifies a downloaded file. Re-running is idempotent: existing files are re-hashed, not
overwritten, unless --force is given.

Usage
-----
    python3 scripts/download_sources.py [--pages 1] [--force]

Dependencies: requests (see requirements.txt).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import logging
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
META = ROOT / "data" / "metadata"
RAW = ROOT / "data" / "nasa_raw"
MANIFESTS = ROOT / "data" / "manifests"
LOGS = ROOT / "logs"
for d in (META, RAW, MANIFESTS, LOGS):
    d.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[logging.FileHandler(LOGS / "download_sources.log"), logging.StreamHandler(sys.stdout)],
)
log = logging.getLogger("download_sources")

IMAGE_API = "https://images-api.nasa.gov/search"
# Fixed, documented query list. Change it only by appending, and record the change in notes.md.
QUERIES = [
    "apollo 11", "apollo lunar surface", "mars rover", "hubble", "jupiter",
    "saturn", "earth from space", "international space station", "moon", "artemis",
    "curiosity", "perseverance", "voyager", "crab nebula", "sun",
]

NUMERIC_SOURCES = {
    "gistemp_LOTI_monthly.csv": "https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv",
    "gistemp_NH_monthly.csv": "https://data.giss.nasa.gov/gistemp/tabledata_v4/NH.Ts+dSST.csv",
}

UA = {"User-Agent": "nasa-research-integrity-audit/1.0 (independent research; contact: jlaiii@users.noreply.github.com)"}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch_json(url: str, params: dict, retries: int = 3, pause: float = 2.0) -> dict:
    for attempt in range(1, retries + 1):
        try:
            r = requests.get(url, params=params, headers=UA, timeout=45)
            if r.status_code == 200:
                return r.json()
            log.warning("HTTP %s for %s (attempt %d)", r.status_code, r.url, attempt)
        except Exception as exc:  # noqa: BLE001
            log.error("fetch failed %s: %s (attempt %d)", url, exc, attempt)
        time.sleep(pause * attempt)
    raise RuntimeError(f"could not fetch {url}")


def download_records(pages: int, force: bool) -> int:
    """Fetch image metadata records; returns number of records written."""
    out = META / "nasa_images_metadata.jsonl"
    seen: dict[str, dict] = {}
    if out.exists() and not force:
        for line in out.read_text().splitlines():
            if line.strip():
                rec = json.loads(line)
                seen[rec["nasa_id"]] = rec
    log.info("existing metadata records: %d", len(seen))

    for q in QUERIES:
        for page in range(1, pages + 1):
            log.info("query %-24s page %d", q, page)
            data = fetch_json(IMAGE_API, {"q": q, "media_type": "image", "page_size": 50, "page": page})
            items = data.get("collection", {}).get("items", [])
            for item in items:
                d = (item.get("data") or [{}])[0]
                nid = d.get("nasa_id")
                if not nid:
                    continue
                links = item.get("links") or []
                canon = next((l["href"] for l in links if l.get("rel") == "canonical"), None)
                thumb = next((l["href"] for l in links if l.get("rel") == "preview"), None)
                rec = {
                    "nasa_id": nid,
                    "title": d.get("title"),
                    "center": d.get("center"),
                    "date_created": d.get("date_created"),
                    "description": d.get("description"),
                    "secondary_creator": d.get("secondary_creator"),
                    "keywords": d.get("keywords"),
                    "canonical_href": canon,
                    "thumb_href": thumb,
                    "query": q,
                    "retrieved_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                }
                seen.setdefault(nid, rec)
            total = data.get("collection", {}).get("metadata", {}).get("total_hits")
            log.info("  hits=%s page_items=%d unique_so_far=%d", total, len(items), len(seen))
            time.sleep(0.4)
            if len(items) < 50:
                break

    with open(out, "w", encoding="utf-8") as fh:
        for rec in seen.values():
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
    log.info("wrote %d metadata records to %s", len(seen), out)
    return len(seen)


def download_numeric(force: bool) -> None:
    for name, url in NUMERIC_SOURCES.items():
        dest = RAW / name
        if dest.exists() and not force:
            log.info("keeping existing %s (%d bytes)", name, dest.stat().st_size)
            continue
        log.info("downloading %s", url)
        r = requests.get(url, headers=UA, timeout=60)
        r.raise_for_status()
        dest.write_bytes(r.content)
        time.sleep(0.5)


def write_manifest() -> None:
    rows = []
    for path in sorted(list(META.glob("*")) + list(RAW.glob("*"))):
        if path.is_file():
            rows.append({
                "path": str(path.relative_to(ROOT)),
                "bytes": path.stat().st_size,
                "sha256": sha256(path),
                "retrieved_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            })
    mf = MANIFESTS / "downloads.json"
    mf.write_text(json.dumps({"generated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                              "files": rows}, indent=2) + "\n")
    log.info("manifest: %d files -> %s", len(rows), mf)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pages", type=int, default=1, help="pages of 50 records per query")
    ap.add_argument("--force", action="store_true", help="re-download even if files exist")
    args = ap.parse_args()
    log.info("=== download_sources start ===")
    download_records(args.pages, args.force)
    download_numeric(args.force)
    write_manifest()
    log.info("=== download_sources done ===")


if __name__ == "__main__":
    main()
