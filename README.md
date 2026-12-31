# NASA Research Integrity Audit

**We checked NASA's public papers, pictures and data — and wrote down what held up and what didn't.**
Independent. Every claim links to the original evidence. Last updated 31 December 2026.

## Start here

| Open this | If you want… |
|---|---|
| **[index.html](index.html)** — visual, filterable | to browse the findings as cards on your phone or desktop (works offline, no tracking) |
| **[PLAIN_SUMMARY.md](PLAIN_SUMMARY.md)** — one page, no jargon | the whole story in 3 minutes |
| **[report.md](report.md)** — the formal report | 15 sections: scope, counts, findings, limits, how to re-run |

## The answer in one box

> **No case in which this audit's own evidence proves fabrication or intent.** 16 retracted papers have
> a NASA-centre author (all but a few for ordinary mistakes, several reported by the authors themselves).
> One 1990 paper looks like it was published twice and was never corrected. One 2026 paper was retracted
> because many of its references could not be found. NASA's temperature table is revised openly and the
> revision moved its own trend by 0.0005 °C/decade. Most viral "NASA faked it" image claims turned out
> to be things NASA already documents.

| | |
|---|---|
| **31** findings: 11 confirmed · 5 supported · 2 unresolved · 6 disproven · 7 no issue found | **826** images fingerprinted, **0** unexplained duplicates |
| **1,440** publication records screened | **600** datasets in the catalogue sample, **320** links tested |
| **16** NASA-centre retractions, found via two independent indices | **0** confirmed fabrication or misconduct findings |

## How to read a finding

| Badge | Shape | Means |
|---|---|---|
| **CONFIRMED** | solid circle | checked and it holds up |
| **SUPPORTED** | solid triangle | several clues agree, some doubt remains |
| **UNRESOLVED** | hollow circle | something is odd, cause unknown |
| **DISPROVEN** | × | the suspicion was wrong or has an ordinary explanation |
| **NO ISSUE FOUND** | ✓ | we looked and found nothing wrong |

Every badge has a shape **and** a word, so colour is never the only cue. Disproven items are kept on
purpose — a check that only lists hits is not trustworthy. `index.html` draws the shapes; this file
uses text symbols because it is plain Markdown.

## What is in the repository

| Folder / file | What it holds |
|---|---|
| [`index.html`](index.html) | the visual dashboard, generated from the register plus [`dashboard.json`](dashboard.json) (all its wording) |
| [`PLAIN_SUMMARY.md`](PLAIN_SUMMARY.md) | the one-page plain-language summary |
| [`report.md`](report.md) | the full report, 15 sections |
| [`research/`](research/) | per-team chapters plus the verified, unresolved and no-issue lists |
| [`reports/findings.json`](reports/findings.json) | all 31 findings as data (schema-tested, plain-language fields included) |
| [`reports/source-index.csv`](reports/source-index.csv) · [`SOURCES.md`](SOURCES.md) | 40 sources: id, URL, publisher, date, what it proves, status; plus blocked sources |
| [`analysis/`](analysis/) | outputs: image hashes, duplicate candidates, GISTEMP checks, DOI validation, retraction scan |
| [`scripts/`](scripts/) | the pipeline that produced everything above |
| [`team-work/`](team-work/) | raw per-team evidence, including the two teams told to *attack* the findings |
| [`METHODOLOGY.md`](METHODOLOGY.md) · [`CHANGELOG.md`](CHANGELOG.md) | sampling and grading rules · every status change after re-checking |
| [`PROJECT_STATUS.md`](PROJECT_STATUS.md) · [`RESEARCH_QUEUE.md`](RESEARCH_QUEUE.md) · [`NEXT_STEPS.md`](NEXT_STEPS.md) · [`FINDINGS_INDEX.md`](FINDINGS_INDEX.md) · [`AGENT_ASSIGNMENTS.md`](AGENT_ASSIGNMENTS.md) | working files: what is done, what is queued, who did what |

## What this is not

- **Not an accusation.** No finding here describes any person or organisation as fraudulent. Findings
  describe records and numbers, never motives.
- **Not proof from an algorithm.** A duplicate-looking image, a revised dataset or a random-looking
  series is a *lead*. A lead becomes a finding only after inspecting the artifact. Every automated
  screen's false positives are published.
- **Not a rate.** Samples are convenience samples with stated denominators (for example 600 of 36,438
  catalogue records). Nothing here extrapolates to "all NASA output".
- **Not omniscient.** NASA's technical-report server (NTRS) was unreachable from our machine, so NASA's
  grey literature is unsampled. See `report.md` §14.

## Reproduce it yourself

Requirements: Python 3.10+, `pillow`, `requests` (`requirements.txt`).

```bash
python3 -m pip install -r requirements.txt

python3 scripts/download_sources.py          # NASA image metadata + GISTEMP tables, hashed into a manifest
python3 scripts/detect_duplicate_images.py   # 706 thumbnails, 248,865 pairs, 19 candidates
python3 scripts/analyze_numerical_data.py    # GISTEMP consistency + revision diff vs the 2020 archive
python3 scripts/gistemp_revision_direction.py
python3 scripts/scan_retractions.py          # the 1-vs-15 retraction count, every institution id printed
python3 scripts/validate_dois.py --infile reports/source-index.csv
python3 scripts/verify_hashes.py             # re-verify every recorded SHA256
python3 scripts/render_register.py           # regenerate the verified / unresolved / pass-check lists
python3 scripts/make_dashboard.py           # regenerate index.html from the register
python3 -m unittest discover -s tests -v     # 6 tests, stdlib only
```

Every script prints what it is doing, logs errors to `logs/`, writes outputs under `analysis/`, and
never modifies a downloaded source. CI runs the tests, the hash check, the register schema and a
dashboard-freshness check on every push (`.github/workflows/ci.yml`).

## Data storage policy

Bulk NASA data is **not** mirrored here. The repository stores source URLs, dataset identifiers, DOI
references, SHA256 hashes, retrieval dates, metadata, analysis outputs and small redistributable
samples. Re-download with the scripts above. NASA material is generally not subject to US copyright
(see NASA's media usage guidelines); third-party material keeps its own terms and is linked, not copied.

## Licence

Code and original text: MIT ([`LICENSE`](LICENSE)). NASA-sourced material referenced here remains
subject to NASA's own media and data usage guidelines.
