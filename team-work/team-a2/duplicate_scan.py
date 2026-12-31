#!/usr/bin/env python3
"""
Near-duplicate title detection for NASA-affiliated publications.

Method (reproducible):
  1. Read records (OpenAlex JSONL or the simplified Crossref JSONL).
  2. Normalise each title: Unicode NFKD -> ASCII, lowercase, replace every
     non-alphanumeric character with a space, split on whitespace, drop
     1-character tokens.  Tokens are compared as a SET (order-insensitive).
  3. For every unordered pair (i, j) compute Jaccard similarity
         J = |A n B| / |A u B|
     over title-token sets.  All-pairs, exhaustive -- no blocking heuristic.
  4. Emit every pair with J >= THRESHOLD and DIFFERENT DOIs (case-insensitive,
     scheme/prefix stripped).  Pairs with identical DOI are the same work.
  5. Sub-report: pairs where normalised first-author identity also matches
     (same last-name token + same first initial, or identical full name).

Usage: python3 duplicate_scan.py openalex_sample.jsonl [threshold]
"""
import json, re, sys, unicodedata
from itertools import combinations
from collections import Counter

THRESHOLD = 0.85

STOP = {"a", "an", "the", "of", "on", "in", "for", "and", "to", "with", "by", "from"}


def norm(text):
    if not text:
        return []
    t = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    t = t.lower()
    t = re.sub(r"[^a-z0-9]+", " ", t)
    return [w for w in t.split() if len(w) > 1]


def norm_doi(d):
    if not d:
        return None
    d = d.strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    d = re.sub(r"^doi:", "", d)
    return d or None


def author_keys(authors):
    """Set of (surname, initial) tuples for the first author of the record."""
    if not authors:
        return set()
    a = authors[0]
    if isinstance(a, dict):  # OpenAlex authoriship
        name = (a.get("author") or {}).get("display_name", "")
    else:
        name = str(a)
    toks = norm(name)
    if not toks:
        return set()
    return {(toks[-1], toks[0][0])}


def first_author(authors):
    if not authors:
        return ""
    a = authors[0]
    if isinstance(a, dict):
        return (a.get("author") or {}).get("display_name", "")
    return str(a)


def load(path):
    recs = []
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        w = json.loads(line)
        if "title" in w and "authors" in w and "doi" in w:  # crossref-sample shape
            recs.append(dict(doi=w.get("doi"), title=w.get("title") or "",
                             year=w.get("year"), authors=w.get("authors") or [],
                             venue=w.get("container"), type=w.get("type"),
                             url=("https://doi.org/" + w["doi"]) if w.get("doi") else None))
        else:  # OpenAlex work
            loc = (w.get("primary_location") or {}).get("source") or {}
            recs.append(dict(doi=w.get("doi"), title=w.get("display_name") or w.get("title") or "",
                             year=w.get("publication_year"),
                             authors=[x.get("author", {}).get("display_name", "")
                                      for x in (w.get("authorships") or [])],
                             venue=loc.get("display_name"), type=w.get("type"),
                             url=w.get("doi") or w.get("id")))
    return recs


def scan(recs, threshold=THRESHOLD):
    toks = [set(norm(r["title"])) for r in recs]
    hits = []
    for i, j in combinations(range(len(recs)), 2):
        A, B = toks[i], toks[j]
        if not A or not B:
            continue
        inter = len(A & B)
        if inter == 0:
            continue
        jac = inter / len(A | B)
        if jac < threshold:
            continue
        da, db = norm_doi(recs[i]["doi"]), norm_doi(recs[j]["doi"])
        if da and db and da == db:
            continue  # same DOI: same work, not a duplicate
        same_author = bool(author_keys(recs[i]["authors"]) & author_keys(recs[j]["authors"]))
        hits.append(dict(sim=round(jac, 4), doi_a=da, doi_b=db, year_a=recs[i]["year"],
                         year_b=recs[j]["year"], venue_a=recs[i]["venue"], venue_b=recs[j]["venue"],
                         type_a=recs[i]["type"], type_b=recs[j]["type"],
                         first_author_a=first_author(recs[i]["authors"]),
                         first_author_b=first_author(recs[j]["authors"]),
                         same_first_author=same_author,
                         title_a=recs[i]["title"], title_b=recs[j]["title"],
                         url_a=recs[i]["url"], url_b=recs[j]["url"]))
    hits.sort(key=lambda h: -h["sim"])
    return hits


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "openalex_sample.jsonl"
    thr = float(sys.argv[2]) if len(sys.argv) > 2 else THRESHOLD
    recs = load(path)
    hits = scan(recs, thr)
    with_doi = sum(1 for r in recs if r["doi"])
    print(f"file={path} records={len(recs)} with_doi={with_doi} "
          f"pairs_tested={len(recs)*(len(recs)-1)//2} threshold={thr}")
    print(f"hits={len(hits)}  first_author_match={sum(h['same_first_author'] for h in hits)}")
    for h in hits:
        print(json.dumps(h, ensure_ascii=False))
    out = path.rsplit(".", 1)[0] + "_duplicate_hits.json"
    json.dump({"file": path, "n_records": len(recs), "n_with_doi": with_doi,
               "pairs_tested": len(recs) * (len(recs) - 1) // 2, "threshold": thr,
               "n_hits": len(hits),
               "n_first_author_match": sum(h["same_first_author"] for h in hits),
               "hits": hits}, open(out, "w"), indent=1)
    print("wrote", out)
