#!/usr/bin/env python3
"""
Team B - NASA images.nasa.gov provenance / duplicate scan.

Pulls metadata from https://images-api.nasa.gov/search, saves one JSONL record per
image, downloads the published thumbnail, and computes 64-bit average + difference
hashes with PIL only (no external hashing libraries).

Outputs:
  image_metadata.jsonl  - one record per image (metadata + hashes)
  hash_pairs.json       - candidate near-duplicate pairs (hamming <= 10)
"""
import io
import json
import os
import time

import requests
from PIL import Image

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
API = "https://images-api.nasa.gov/search"
QUERIES = [
    ("apollo 11", 20),
    ("mars rover", 20),
    ("hubble", 20),
    ("earth from space", 20),
    ("saturn", 20),
    ("artemis", 20),
]
HEADERS = {"User-Agent": "research-integrity-audit/1.0 (academic provenance audit)"}
TIMEOUT = 25


def ahash(img):
    g = img.convert("L").resize((8, 8), Image.LANCZOS)
    px = list(g.getdata())
    avg = sum(px) / len(px)
    bits = "".join("1" if p >= avg else "0" for p in px)
    return int(bits, 2) if bits else None


def dhash(img):
    g = img.convert("L").resize((9, 8), Image.LANCZOS)
    px = list(g.getdata())
    bits = []
    for y in range(8):
        row = px[y * 9:(y + 1) * 9]
        for x in range(8):
            bits.append("1" if row[x] > row[x + 1] else "0")
    return int("".join(bits), 2)


def vec32(img):
    """32x32 grayscale mean vector, normalised per-image to 0..1."""
    g = img.convert("L").resize((32, 32), Image.LANCZOS)
    px = list(g.getdata())
    return [round(p / 255.0, 3) for p in px]


def pdist(v1, v2):
    """Root-mean-square difference on the 32x32 grid, in 0..1 units."""
    if not v1 or not v2:
        return 1.0
    s = sum((a - b) ** 2 for a, b in zip(v1, v2)) / len(v1)
    return round(s ** 0.5, 4)


def hamming(a, b):
    return bin(a ^ b).count("1")


def fetch_query(q, n):
    params = {"q": q, "media_type": "image", "page_size": n}
    for attempt in range(3):
        try:
            r = requests.get(API, params=params, headers=HEADERS, timeout=TIMEOUT)
            r.raise_for_status()
            return r.json()["collection"]["items"]
        except Exception as e:  # noqa
            print(f"search fail {q!r} attempt {attempt}: {e}")
            time.sleep(2)
    return []


def main():
    records = []
    seen = {}
    for q, n in QUERIES:
        items = fetch_query(q, n)
        print(f"query={q!r} items={len(items)}")
        for it in items:
            data = (it.get("data") or [{}])[0]
            nid = data.get("nasa_id")
            if not nid or nid in seen:
                continue
            seen[nid] = True
            thumb = None
            for l in it.get("links") or []:
                if l.get("rel") == "preview" and l.get("render") == "image":
                    thumb = l.get("href")
                    break
            if not thumb:
                for l in it.get("links") or []:
                    if l.get("href"):
                        thumb = l.get("href")
                        break
            rec = {
                "query": q,
                "nasa_id": nid,
                "title": data.get("title"),
                "center": data.get("center"),
                "date_created": data.get("date_created"),
                "album": data.get("album"),
                "photographer": data.get("photographer"),
                "secondary_creator": data.get("secondary_creator"),
                "description": (data.get("description") or "")[:2000],
                "thumbnail": thumb,
                "ahash": None,
                "dhash": None,
                "vec32": None,
                "thumb_bytes": None,
                "hash_error": None,
            }
            if thumb:
                try:
                    resp = requests.get(thumb, headers=HEADERS, timeout=TIMEOUT)
                    resp.raise_for_status()
                    rec["thumb_bytes"] = len(resp.content)
                    img = Image.open(io.BytesIO(resp.content))
                    rec["thumb_size"] = img.size
                    rec["ahash"] = ahash(img)
                    rec["dhash"] = dhash(img)
                    rec["vec32"] = vec32(img)
                except Exception as e:  # noqa
                    rec["hash_error"] = f"{type(e).__name__}: {e}"
                time.sleep(0.05)
            records.append(rec)
        time.sleep(0.5)

    with open(os.path.join(OUT_DIR, "image_metadata.jsonl"), "w") as f:
        for r in records:
            f.write(json.dumps(r) + "\n")

    hashed = [r for r in records if r["ahash"] is not None]
    pairs = []
    for i in range(len(hashed)):
        for j in range(i + 1, len(hashed)):
            a, b = hashed[i], hashed[j]
            d = hamming(a["dhash"], b["dhash"])
            a_dist = hamming(a["ahash"], b["ahash"])
            p = pdist(a["vec32"], b["vec32"])
            if d <= 10 or a_dist <= 6 or p < 0.10:
                if p < 0.06:
                    cls = "near_identical"
                elif p < 0.12:
                    cls = "similar"
                else:
                    cls = "hash_collision_low_info"
                pairs.append({
                    "a": a["nasa_id"], "b": b["nasa_id"],
                    "dhash_dist": d, "ahash_dist": a_dist, "pix_rmsd": p,
                    "class": cls,
                    "a_title": a["title"], "b_title": b["title"],
                    "a_date": a["date_created"], "b_date": b["date_created"],
                    "a_center": a["center"], "b_center": b["center"],
                    "a_album": a["album"], "b_album": b["album"],
                    "a_bytes": a["thumb_bytes"], "b_bytes": b["thumb_bytes"],
                })
    pairs.sort(key=lambda p: (p["dhash_dist"], p["ahash_dist"]))
    with open(os.path.join(OUT_DIR, "hash_pairs.json"), "w") as f:
        json.dump(pairs, f, indent=2)

    print(f"records={len(records)} hashed={len(hashed)} pairs={len(pairs)}")
    for p in pairs[:25]:
        print(p["dhash_dist"], p["ahash_dist"], p["a"], "|", p["b"], "|",
              p["a_title"], "/", p["b_title"])


if __name__ == "__main__":
    main()
