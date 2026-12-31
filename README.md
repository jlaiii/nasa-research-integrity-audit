# NASA Research Integrity Audit

Independent investigation into the integrity, reproducibility, provenance, and consistency of
publicly available NASA scientific research and datasets.

**Status:** in progress. Started 2026-12-31. Findings are graded, dated, and reversible.

**Findings at a glance (v0.1, 2026-12-31):** 31 registered findings — 11 CONFIRMED, 5 SUPPORTED,
2 UNRESOLVED, 6 DISPROVEN, 7 NO ISSUE FOUND. 826 images hashed, ~256,000 pairs compared, 0 unexplained;
1,440 publication records screened; 600 catalogue datasets and 320 links checked; 16 retracted works
with a NASA-centre affiliation across two independent indices. No confirmed fabrication.
Start with [`report.md`](report.md), then [`research/executive-summary.md`](research/executive-summary.md)
and [`CHANGELOG.md`](CHANGELOG.md). Status of the pipeline is in [`PROJECT_STATUS.md`](PROJECT_STATUS.md).

| Where | What |
|---|---|
| [`report.md`](report.md) | the full audit report, 15 sections |
| [`reports/findings.json`](reports/findings.json) | machine-readable register (schema-tested) |
| [`research/`](research/) | per-team chapters and the CONFIRMED/SUPPORTED/DISPROVEN/pass lists |
| [`analysis/`](analysis/) | image hashes, duplicate candidates, GISTEMP checks, DOI validation, retraction scan |
| [`team-work/`](team-work/) | raw per-team evidence and the adversarial verification lanes |
| [`SOURCES.md`](SOURCES.md) | 40 primary sources with verification status, plus blocked sources |

## What this is

An evidence-based audit of *publicly available* NASA research outputs: journal publications,
technical reports, image libraries, and open datasets. It is run by an independent research agent
(Dossier) with a coordinated team of specialist sub-agents, and every claim is traceable to a saved
artifact (URL + date + hash where a file was downloaded).

The question this project answers is **not** "is NASA wrong". It is:

> What does the available evidence actually support — what is reliable, what is questionable, what
> cannot be independently verified, and which suspected problems are in fact normal scientific or
> engineering practice?

## What this is not

- It is **not** an accusation of fraud against NASA or any individual. No finding in this repository
  describes a person or organisation as fraudulent.
- A duplicate image, a revised dataset, a retracted paper or a random-looking number series is **not**
  by itself evidence of misconduct. The audit's default hypothesis for any anomaly is a legitimate
  explanation, and every finding records the alternative explanation that was tested.
- Nothing here is a substitute for the primary sources. Every claim links to them.

## Repository layout

```
research/     narrative findings by team, plus verified / unresolved registers
analysis/     outputs: image-hash tables, numerical check results, publication scans
scripts/      the reproducible pipeline (see "Reproducible pipeline")
data/         manifests, metadata, small redistributable samples — never bulk NASA data
reports/      findings.json, source-index.csv, investigation-timeline.csv
tests/        automated checks on the pipeline and on the findings register
team-work/    raw per-team working notes and evidence dumps (unedited, timestamped)
```

## Reproducible pipeline

Requirements: Python 3.10+, `pillow`, `requests`. See `requirements.txt`.

```bash
python3 -m pip install -r requirements.txt
python3 scripts/download_sources.py       # fetch NASA image metadata + numeric series, record SHA256
python3 scripts/detect_duplicate_images.py # perceptual-hash near-duplicate scan of the image sample
python3 scripts/analyze_numerical_data.py  # internal-consistency + revision checks on numeric series
python3 scripts/validate_dois.py           # Crossref/DataCite validation of every cited DOI
python3 scripts/verify_hashes.py           # re-verify every recorded SHA256 against manifest
python3 -m pytest tests -q
```

Every script prints what it is doing, logs errors to `logs/`, writes outputs under `analysis/`, and
**never modifies a downloaded source file**.

## Data storage policy

Bulk NASA data is *not* mirrored here. The repository stores: source URLs, dataset identifiers, DOI
references, SHA256 hashes, retrieval timestamps, metadata, and analysis outputs. Only small,
redistributable samples are included. NASA material is generally not copyrighted (see NASA's media
usage guidelines); third-party material retains its own terms and is linked, not copied.

## Findings register

`reports/findings.json` is the machine-readable register; `research/verified-findings.md` and
`research/unresolved-findings.md` are the human-readable ones. Every finding carries a stable ID
(`NASA-<team>-NNN`), the source URL, the date investigated, a reproduction procedure, the alternative
explanations tested, and one of:

| Status | Meaning |
|---|---|
| CONFIRMED | independently reproduced and supported by strong evidence |
| SUPPORTED | multiple independent indicators, some uncertainty remains |
| UNRESOLVED | anomaly exists, cause cannot be established |
| DISPROVEN | the suspicion was explained or shown incorrect |
| NO ISSUE FOUND | the material passed the checks performed |

## Licence

Code and original text: MIT (`LICENSE`). NASA-sourced material referenced here remains subject to
NASA's own media usage guidelines; see `SOURCES.md`.
