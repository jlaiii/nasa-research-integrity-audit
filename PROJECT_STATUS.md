# Project status

**Last updated:** 2026-12-31T16:20Z. **Phase:** initial sweep complete; verification wave running; continuous.

## Done

| Area | What was done | Artifact |
|---|---|---|
| Publications | Retraction count reproduced from OpenAlex (ROR filter vs centre union); 15 records located; 15/15 Crossref relation; notice text read for 4; duplicate-title scan over 1,400 works; correction sample of 20 | `research/scientific-publications.md`, `analysis/publication-analysis/` |
| Images | 706 + 120 thumbnails hashed, ~256,000 pairs compared, 52 candidates classified, 4 pairs vision-inspected; 3 viral claims tested against NASA captions; PDS vs Image Library provenance compared | `research/image-integrity.md`, `analysis/image-analysis/` |
| Numbers | GISTEMP internal consistency (GLB, NH); revision diff vs 2020 archived copy + trend; data.nasa.gov CKAN sample of 600, 320 resource link checks; one unit spot check | `research/numerical-data-integrity.md`, `analysis/numerical-analysis/` |
| History | 16-URL Wayback CDX + live sample; 7 content-drift comparisons; retirement notices; preservation projects | `research/historical-data-recovery.md`, `team-work/team-d/` |
| Context | 26-entry legitimate-explanation catalogue with primary URLs (colour mapping, composites, reprocessing, artefacts, statistics) | `team-work/team-f/report.md` |
| Pipeline | download, hash, duplicate-detect, numeric-analysis, DOI-validate, retraction-scan, hash-verify, register-render; unittest suite; manifest | `scripts/`, `tests/`, `data/manifests/` |
| Publication | Public repo created and pushed; 31 findings in the register; source index with 40 entries | repo root |

## Running

- Team E (adversarial re-verification) and Team E2 (external-record red team) — results land in
  `team-work/team-e/` and `team-work/team-e2/` and are folded into the register on arrival.

## Not done (blocked or out of scope for this pass)

- NTRS/NASA technical-report coverage — host cannot reach ntrs.nasa.gov (API 000, extractor tunnel
  failure, browser evaluate timeout). Re-run from a host with access.
- Full-text comparison of the two Langhoff duplicate pairs — requires reading the 1987/1989/1990
  J. Chem. Phys. articles (AIP subscription or institutional access).
- NASA OIG research-misconduct adjudications — not swept in this pass.
- Retraction Watch database cross-check — Team E2 assigned; may be unreachable.
- Landsat/MODS/GRACE/POWER numeric audits — out of this pass; queued in `RESEARCH_QUEUE.md`.

## Counters (this pass)

- Publication records examined: 1,400 (duplicate-title scan) + 21 retraction records + 20 correction sample ≈ 1,440
- Datasets/catalogue records: 600 (data.nasa.gov sample); resource URLs link-checked: 320
- Numeric series: 2 GISTEMP tables + 1 archived copy (1,763 monthly values each) + 1 RapidScat CSV
- Images hashed: 826 (706 lead + 120 Team B); pairs compared: 256,005
- Automated anomaly candidates raised: 61 (52 image pairs + 9 duplicate-title pairs)
- Candidates explained after review: 59; escalated as unresolved anomalies: 2
- Findings in register: 31 — CONFIRMED 11, SUPPORTED 5, NO ISSUE FOUND 7, DISPROVEN 6, UNRESOLVED 2
- Confirmed fabrication or misconduct findings: 0
