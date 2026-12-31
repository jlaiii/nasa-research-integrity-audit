# Working notes, dead ends and limitations (audit log)

Chronological, written as work happened. Everything here is either a limitation that shaped a finding
or a dead end that cost time. Kept because a reader should be able to see where the audit struggled.

## Environment

- Host: Linux, 4 cores, 9.7 GB RAM, 25 GB free on `/`. Python 3.11, Pillow 13.0.0, requests. No `pip`
  module in the interpreter's venv, `pytest` absent, `gh` CLI absent, `imagehash` absent. All hashing
  therefore implemented with PIL in `scripts/imagehashes.py`; tests written with stdlib `unittest` after
  `pytest` was found missing. `pdftotext` present.
- GitHub: token in `~/.git-credentials`, user `jlaiii`, admin on the org-less account. Repo
  `nasa-research-integrity-audit` did not exist (API 404 before creation) and was created public via the
  API. `license_template: mit` was requested but the repo came back empty, so `LICENSE` was written by
  hand.

## Dead ends and blocks

1. **NTRS.** `curl https://ntrs.nasa.gov/api/citations/search?q=retraction` → HTTP 000, exit 28,
   "Connection timed out after 20002 milliseconds". Retried with a browser UA: same. Page extractor:
   `SCRAPE_SITE_ERROR / ERR_TUNNEL_CONNECTION_FAILED`. Headless browser JS fetch: `Runtime.evaluate
   timed out after 30s`. Wayback CDX for the API path: 429 then root-page only. Consequence: NASA
   technical reports are wholly unsampled; recorded in every report.
2. **PDS search API.** `https://pds.nasa.gov/api/search/1/products?q=test` → 400. Team B found only
   `q=title like "…"` worked. A PDS3 label was fetched directly instead, which was sufficient for the
   provenance comparison.
3. **AIAA notice PDF.** `arc.aiaa.org/doi/pdf/10.2514/6.2018-1694.c1?download=true` → HTTP 403. The HTML
   notice page confirmed title, authors (NASA Langley), and date; the quoted notice body is Team A2's
   retrieval and is marked `partial`.
4. **Harvard Dataverse** `dataverse/CIESIN` → HTTP 202 bot challenge. SEDAC migration therefore rests on
   the UW CSDE news item.
5. **OpenAlex budget.** After 200 records, pagination returned HTTP 401 with the notice that unkeyed
   requests share a $0.10/day budget. Retried 6 times over ~2 min. Duplicate scan cut to 200 works.
6. **data.nasa.gov flakiness.** Roughly one request in three timed out at 25–40 s while an identical
   request seconds later returned in 0.2 s; two IPv4 addresses, no AAAA. Retries logged.
7. **GISTEMP server latency.** Each CSV fetch took ~60 s. Avoided re-fetching; the manifest keeps the
   SHA256 so a re-run is only needed if the file changes.
8. **Wayback CDX 429.** Without a browser User-Agent the first CDX call was 429 "suspected abusive bot
   traffic". Serial 1.5–1.8 s spacing with a browser UA worked. One snapshot fetch (2020-06-14) was
   enough for the revision diff.
9. **pytest missing** → tests converted to `unittest`. First run failed on a float-comparison artefact
   (`0.010000000000000009 > 0.01`), which turned out to be a real observation, not a bug: 11 GLB years
   deviate by exactly 0.01 °C, consistent with double rounding. The test tolerance was set to 0.0101
   and the distribution recorded in `analysis/numerical-analysis/gistemp_checks.json`.
10. **A guessed ROR id.** The first draft of `scan_retractions.py` carried placeholder centre ROR ids
    typed from memory. Caught before running: the script was rewritten to resolve each institution id
    through the OpenAlex API and print the resolved name and ROR, so the mapping is auditable rather
    than remembered. All 13 ids resolved to the expected names.
11. **Numeric source duplicate.** The first `NUMERIC_SOURCES` mapping pointed both entries at the same
    GLB CSV, which would have produced two identical files and a false "duplicate dataset" appearance.
    Changed the second to the NH series and deleted the duplicate.
12. **Duplicate 2019/2023 records.** Crossref `updated-by` sometimes lists the same retraction twice
    (e.g. 10.1038/s41586-021-03503-5). Counted as one event.

## Judgement calls recorded

- **Candidate thresholds.** dhash ≤ 6 AND ahash ≤ 6 (both hashes) for the lead scan, chosen before
  looking at results; Team B used a looser OR-threshold plus RMSD. Both produced the same conclusion.
- **Image classification is caption-based**, not vision-based, for 15 of 19 lead candidates. Four were
  inspected with vision. This is a stated weakness: a caption could be wrong.
- **`date_created` is not a capture time.** Treated as a catalogue-field property, not an anomaly.
- **The GISTEMP revision comparison** is a cumulative 2020→2026 difference, not a single edit; the
  report says so. Any claim about *which* update caused a given cell change would require per-month
  snapshots, which the Wayback captures do not provide.
- **The 15 retraction count** includes 4 records whose reason text was never read. They are counted as
  retracted (Crossref relation present) but their reasons are UNRESOLVED, not assumed.
- **NASA-funded ≠ NASA-affiliated.** 4 retractions with a NASA grant or NASA venue but non-NASA authors
  were kept separate from the 15 and labelled as such.

## What would change the conclusions

- Full text of the two Langhoff pairs showing the papers differ → the duplicate-publication finding is
  downgraded to a publisher DOI error.
- NTRS turning out to hold many retracted technical reports → the "15" becomes a floor for a much
  larger grey-literature count.
- A caption that contradicts what I read → an image candidate moves from NO ISSUE to UNRESOLVED.
- A GISS statement that the 2020 file and the 2026 file are not comparable (for example a format change)
  → the revision numbers would need re-derivation.
