# Contributing

This repository accepts **evidence**, **corrections**, and **reproduction reports**. It does not
accept allegations.

## What is welcome

1. **A correction to a finding.** Open an issue quoting the finding ID, the claim you dispute, and
   the primary source that contradicts it. Findings that are corrected move to `DISPROVEN` with the
   correction noted — they are never quietly deleted.
2. **An independent reproduction.** Run a script in `scripts/` and report the output, your Python
   version, and any difference from the committed output. If the numbers differ, the finding gets
   downgraded until the difference is explained.
3. **A missed primary source.** A publisher notice, dataset version, errata page, or NASA statement
   relevant to a finding — with URL and date.
4. **A new check** with a defined method, denominator and falsifiable claim.

## What is not accepted

- Claims about individuals' intent. This project does not attribute motive, and it uses the word
  "fraud" only when quoting an official finding by a competent authority (none exists in the
  current register).
- Automated-detection output presented as a conclusion. `duplicate_candidates.csv` lists leads; a
  lead becomes a finding only after inspection of the images and their captions.
- "Looks manipulated" / "looks random" without a stated test, statistic and threshold.
- Bulk NASA data. Link to the official product, record the identifier and SHA256.
- Any credentials, tokens, or personal data. See `SOURCES.md` for what is public.

## Adding a finding

1. Add a numbered `research/` file section or append to the appropriate team file.
2. Add the entry to `reports/findings.json` (schema enforced by `tests/test_pipeline.py`):

```json
{
  "id": "NASA-IMG-004",
  "team": "B",
  "title": "short title",
  "status": "NO ISSUE FOUND",
  "issue_class": "legitimate processing",
  "confidence": "HIGH",
  "description": "what was observed, with numbers",
  "source_url": "https://...",
  "doi_or_identifier": "",
  "publication_date": "YYYY-MM-DD or empty",
  "date_investigated": "YYYY-MM-DD",
  "reproduction": "command to re-run the check",
  "evidence_files": ["analysis/..."],
  "alternative_explanations": ["benign explanation tested, and how"],
  "official_correction": "none located / notice URL"
}
```

3. Add the primary source row to `reports/source-index.csv` with a stable `S` id.
4. Run `python3 -m unittest discover -s tests` and `python3 scripts/verify_hashes.py`.

## Style

- Plain language. State the denominator, the method, and what the test does **not** show.
- Every number in prose must be reproducible from a committed file.
- Dates are ISO (`YYYY-MM-DD`). Quote verbatim when characterising a notice or caption.
