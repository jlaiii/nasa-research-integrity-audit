# Research queue

Prioritised by expected information gain per unit effort. Each item names the primary source and the
check that would falsify a finding.

## P1 — blocked on access

1. **NTRS sweep (technical reports).** `https://ntrs.nasa.gov/api/citations/search` from a host that
   can reach it. Checks: (a) does the search response carry a structured retracted/withdrawn status;
   (b) count of records whose title begins "RETRACTED"; (c) domain: report-number vs article type;
   (d) cross-map NTRS records to Crossref DOIs to catch corrections that NTRS does not reflect.
   *Falsifies:* NASA-PUB-001's claim that grey literature is unsampled.
2. **Langhoff pairs, full text.** Retrieve both 1990 JCP articles (92:3000 and 92:6599) and the
   1987/1989 OH papers. Compare abstract, tables, figures, page counts, acknowledgements. If the papers
   are textually different, NASA-PUB-008 becomes a publisher duplicate-DOI issue (DISPROVEN as
   duplicate publication); if textually identical, SUPPORTED escalates to CONFIRMED.
3. **NASA OIG research-misconduct record.** Search oig.nasa.gov reports 2015–2026 for adjudicated
   research-misconduct findings. Distinguish "no published adjudication located" from "none exists".

## P2 — cheap, high value

4. **Retraction Watch database cross-check** of the 15 records (and search for NASA-affiliated entries
   missing from the OpenAlex union query).
5. **Landsat collection comparison.** Pull one Landsat 8 Collection 1 scene and its Collection 2
   replacement for the same path/row and date; diff the pixel values and document the metadata that
   explains the difference (Collection 2 8-bit → 16-bit scaling). Tests the "NASA changed the numbers"
   class of claim against a documented reprocessing.
6. **MODIS dead-detector check.** Take a MODIS L1B granule containing a known inoperable detector and
   confirm the Collection 6 fill value is present; then confirm a pre-Collection-6 granule interpolates.
   Primary: `mcst.gsfc.nasa.gov` detector tables.
7. **NASA POWER point series.** Fetch daily T2M for a fixed grid point over 10 years; check gap count,
   duplicate timestamps, impossible values, and whether the API returns identical values for adjacent
   grid points (a real interpolation property, not an anomaly).
8. **GRACE/GRACE-FO mass anomaly series.** Recompute a basin mean from the published mascon file and
   compare with the agency's own time series, to test published-number reproducibility end to end.

## P3 — deeper

9. **Image re-use across publications**, not just across the library: take a sample of NASA-affiliated
   open-access papers with figures and check whether the same figure appears in two papers. Requires
   PMC OA subset access and is expensive; needs a defined sampling frame first.
10. **Caption drift.** Wayback CDX the images.nasa.gov pages for a set of records and check whether
    captions changed after publication (e.g. a composite disclosure added later). This is the one
    image-integrity question this pass could not answer.
11. **DOI regeneration of published numbers.** Take a NASA paper with a public dataset and reproduce
    one published table. The GISTEMP check (NASA-NUM-001) is the pattern; a paper-level test would be
    stronger.
12. **SEDAC/CIESIN Dataverse** — verify the migrated collection is complete against the archive. Blocked
    by an HTTP 202 bot challenge on the Dataverse page.

## Standing

- Re-run the whole pipeline quarterly; diff `reports/findings.json` against the previous run so that a
  changed finding is visible as a diff.
- Add a `CHANGELOG.md` entry for every finding status change.
