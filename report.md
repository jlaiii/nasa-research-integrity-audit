> **New to this?** Open the visual, plain-language front page: [`index.html`](index.html) ·
> the one-page version: [`PLAIN_SUMMARY.md`](PLAIN_SUMMARY.md). This file is the formal 15-section report.

# NASA Open Research & Data Integrity Audit — final report

**Independent investigation. Report date: 2026-12-31.**
Repository: <https://github.com/jlaiii/nasa-research-integrity-audit>
Case folder: `/root/research/nasa-research-integrity-audit/` (this report, `PROJECT_STATUS.md`,
`SOURCES.md`, `timeline.md`, `notes.md`, `reports/findings.json`, `analysis/`, `team-work/`).

Every significant claim carries a source id (S1–S36, `SOURCES.md`) or a finding id (NASA-XXX-NNN,
`reports/findings.json`). Numbers are reproducible from committed files; commands are in §15.

---

## 1. Executive summary

This audit examined **1,440 publication records, 826 images, 600 catalogue dataset records, 320
download links, two GISTEMP temperature series and an archived copy of one**, with a coordinated team
of specialist subagents plus separate adversarial-verification lanes. It found **no case in which this
audit's own evidence establishes fabrication or intent**: the one retracted paper with a NASA Kennedy
Space Center co-author (2012) carries Retraction Watch reason codes for duplication of data, duplication
of image and "Ethical Violations by Author", but the publisher's notice text was not read and those
codes are a third party's classification.

What the evidence does support:

- **15 retracted works are returned by the NASA-centre union query** (1993–2026), 14 of them with a
  verifiable NASA affiliation and all 15 with a Crossref retraction or withdrawal relation [S1][S2].
  The Retraction Watch database — which misses four of those 15, including the JFM case — records one
  further NASA-affiliated retraction (a NASA Kennedy Space Center co-author, 2012) that the OpenAlex
  query missed [S37]. **16 in total from two independent indices.** NASA's field centres are separate OpenAlex institutions,
  so the standard single-ROR query returns **1** — an order-of-magnitude under-count (NASA-PUB-001).
- **One serious case**: a 2026 *Journal of Fluid Mechanics* retraction of a NASA Langley paper whose
  "cited sources … do not correspond to identifiable published works" [S4] (NASA-PUB-005). The notice
  records that the authors agree and makes no finding of intent.
- **A 1990 J. Chem. Phys. pair with identical titles, authors, affiliations and reference count (32)**
  in two issues of the same volume, with no correction, erratum or explanation in the record [S9]
  (NASA-PUB-008, SUPPORTED). A second, 1987/1989 pair with the same title but different reference
  counts (50 vs 28) were later refuted as a duplicate from the deposited abstracts (NASA-PUB-011,
  DISPROVEN).
- **Image reuse is real and disclosed**: the 2002 Blue Marble's cloned clouds were admitted by NASA in
  2011 [S16]; the Pluto and Apollo claims fail against NASA's own captions [S17].
- **Dataset revision is real, documented, and does not flatter the trend**: 876 of 1,685 GISTEMP
  monthly cells changed since June 2020, max 0.05 °C, trend 0.07453 → 0.07507 °C/decade; the
  revision moved historical values *down* (NASA-NUM-002).
- **The weakest link is the catalogue, not the science**: 94.5 % of sampled data.nasa.gov records
  expose no resources; 41.6 % of resources are mislabelled `BIN`; 8 of 320 resource links are dead
  (NASA-NUM-003, NASA-NUM-005).

Of 61 automated anomaly candidates (52 image-hash pairs, 9 duplicate-title pairs), 59 were explained by
review; 2 publication pairs remain unresolved. All five "NASA faked it" image allegations
tested were **disproven by NASA's own documentation**.

---

## 2. NASA research sources examined

| Surface | Sources used | Access status |
|---|---|---|
| NASA Image and Video Library | `images-api.nasa.gov/search`, `images-assets.nasa.gov` | reached; 826 records |
| NASA PDS | PDS3 label at `planetarydata.jpl.nasa.gov` (MRO CTX), `pds.nasa.gov`, `pds-imaging`, `pds-geosciences` | reached (label, node pages); PDS search API returned HTTP 400 for bare parameters |
| NASA GISS | `data.giss.nasa.gov/gistemp` tables, updates page, front page | reached |
| data.nasa.gov | CKAN `package_search`, `package_show` | reached (36,438 datasets; intermittent timeouts) |
| Earthdata / Earth Observatory / science.nasa.gov | retired datasets, SWOT notice, global maps, Blue Marble blog | reached |
| NTRS | `ntrs.nasa.gov` API and record pages | **not reachable** from this host (HTTP 000; extractor tunnel failure; browser evaluate timeout) |
| OpenAlex | ROR `027ka1x80`, 13 NASA institution ids, `is_retracted` filters | reached (pagination stopped at 200 records, HTTP 401 budget) |
| Crossref | `works/{doi}`, `update-type:retraction`, `query.affiliation=NASA` | reached |
| Europe PMC | `RETRACTED:true AND AFF:NASA` | reached (0 hits) |
| Internet Archive | Wayback CDX + snapshots | reached (429 on first call without a browser UA) |
| Publisher pages | Science, Nature, CUP/JFM, AIAA, MDPI/PMC | reached (AIAA PDF 403) |

---

## 3. Number of papers examined

| Set | n | Source |
|---|---|---|
| Duplicate-title scan, OpenAlex NASA-ROR sample | 200 (19,900 pairs) | NASA-PUB-009 |
| Duplicate-title scan, Crossref affiliation sample | 1,200 (719,400 pairs) | NASA-PUB-009 |
| Retraction records compiled (15 NASA-affiliated + 6 NASA-funded/venue) | 21 | NASA-PUB-001 |
| Top-cited NASA-ROR works checked for corrections | 20 | NASA-PUB-010 |
| Retraction/correction notices read in full | 5 | NASA-PUB-002…007 |
| DOIs validated against Crossref | 10 | `analysis/publication-analysis/doi_validation.csv` |

**Total distinct publication records examined ≈ 1,440.** Samples are convenience samples; no rate is
extrapolated.

---

## 4. Number of datasets examined

| Set | n |
|---|---|
| data.nasa.gov CKAN dataset records sampled (of 36,438) | 600 |
| Resource URLs in the sample, all link-checked | 320 |
| GISTEMP v4 series (GLB, NH) — monthly values each | 2 series, 1,763 values each |
| Archived GISTEMP copy compared cell-by-cell | 1 (1,685 overlapping cells) |
| PO.DAAC RapidScat ancillary CSV opened for a unit check | 1 (911,908 bytes) |

---

## 5. Number of images analyzed

| Scan | Records | Pairs compared | Candidates | Unexplained |
|---|---|---|---|---|
| Lead scan (dhash + ahash, 15 queries) | 706 | 248,865 | 19 | 0 |
| Team B scan (hash + 32×32 RMSD, 6 queries) | 120 | 7,140 | 33 | 0 |
| **Total** | **826** | **256,005** | **52** | **0** |

Four candidate pairs were inspected directly with vision (`screenshots/image_pairs_montage_1.png`).

---

## 6. Number of anomalies detected

"Anomaly" here means a *candidate* that survived an automated screen or a manual check and required
classification. It does not mean misconduct.

| Class | Count | Disposition |
|---|---|---|
| Image-hash candidate pairs | 52 | 52 classified from captions; 0 unexplained |
| Duplicate-title publication pairs | 9 | 7 explained; **2 unresolved** |
| Retracted NASA-affiliated records | 16 | 15 from the OpenAlex union (all with Crossref relation) + 1 from Retraction Watch; 4 notices read |
| GISTEMP revised cells | 876 of 1,685 | documented revision; trend effect +0.0005 °C/decade |
| Dead resource links (data.nasa.gov sample) | 8 of 320 | harvest artefacts; no removal |
| Live 404s in the historical sample | 2 of 16 | migrations with live successor datasets |
| Non-equivalent legacy redirects | 2 | confirmed; content preserved elsewhere |
| Catalogue metadata defect classes | 5 | confirmed (zero-resource records, null size, BIN mislabel, null `modified`, duplicate PDS records) |

---

## 7. Number of anomalies independently verified

Independent verification here means: re-run by the lead agent from a committed script, or re-checked
against the publisher/registry record rather than a team's summary.

| Claim | Verified by | Result |
|---|---|---|
| OpenAlex ROR retraction count = 1 | lead, `scripts/scan_retractions.py` | reproduced |
| Centre-union count = 15, all 13 ids resolve to the named NASA institutions | lead | reproduced |
| 15/15 records carry a Crossref retraction/withdrawal relation | lead | reproduced |
| Retraction dates/notices for Science 2025, Nature 2022, Nature 2023, JFM 2026 | lead, Crossref + notice pages | reproduced |
| JFM retraction reason quote | lead, notice page text | reproduced verbatim |
| Science 2000 retraction by NASA Ames authors | lead, notice page text | reproduced verbatim |
| Blue Marble duplication admission | lead, NASA blog text | reproduced verbatim |
| Pluto composite disclosure | lead, NASA caption | reproduced verbatim |
| AIAA Langley retraction exists with those authors/date | lead | page confirmed; **notice body quote not re-read (PDF 403)** |
| Langhoff pairs: identical titles, authors, affiliations, no relation | lead, Crossref on 4 DOIs | reproduced |
| GISTEMP internal consistency and revision numbers | lead, `scripts/analyze_numerical_data.py` | reproduced |
| Image candidate classification | lead, vision inspection of 4 pairs + caption review of 19 | reproduced |
| Team B/C/D/F artifacts | lead, read their saved artifacts | present and internally consistent; marked `partial` in `SOURCES.md` where not re-fetched |

### Adversarial re-verification (Team E, 2026-12-31)

A separate lane was asked to break the headline findings rather than confirm them. Verdicts as
recorded in `team-work/team-e/report.md`:

| Claim | Verdict | What the re-check found |
|---|---|---|
| NASA-PUB-001 counts 1 vs 15 | PARTIAL → corrected | both counts reproduce; 14 of 15 have a verifiable NASA affiliation, the 15th ("NASA, California, CA, USA", also the sole ROR hit) is an affiliation-matching artefact. Register corrected to "14 verifiable + 1 ambiguous" |
| NASA-PUB-005 JFM retraction | CONFIRMED | notice re-read; NASA Langley confirmed in Crossref affiliations, OpenAlex and the © line (2 of 6 authors) |
| NASA-PUB-008 Langhoff pair | PARTIAL → split | reference counts are 32 and 32 for the 1990 C₂ pair (consistent with one manuscript) but 50 vs 28 for the 1987/1989 OH pair (different texts). The 1990 pair stays SUPPORTED; the OH pair was later refuted as a duplicate from the deposited abstracts (NASA-PUB-011, DISPROVEN/MEDIUM) |
| NASA-IMG-001 no unexplained duplication | CONFIRMED, confidence lowered | an independent 256-bit aHash + RGB-histogram recomputation of the same 706 thumbnails gives 31 pairs at ≤8/256 bits, 93 at ≤16, 296 at matched selectivity; 18 of 19 audit pairs recovered; every new pair inspected was a layout or dark-frame collision. The count "19" is threshold-dependent, so the finding's confidence was lowered to MEDIUM |
| NASA-NUM-001 GISTEMP consistency | CONFIRMED | 133 years exact, 11 at 0.005 °C, 2 at 0.006 °C, none above 0.01 across 146 complete years |
| NASA-NUM-002 revision | CONFIRMED numbers / PARTIAL framing | 876/1,685, 637↓ 239↑, max 0.050 °C all reproduce; the 2020 snapshot refetches byte-identical (sha256 f66217f0…08b14e); trend 0.07450 → 0.07510 °C/decade; but the dated update log lists station exclusions, not a systematic 1880s downward shift → confidence lowered to MEDIUM |
| NASA-NUM-003 CKAN 567/600 | CONFIRMED | re-ran three pages; 567 empty, 320 resources, count 36,438 |
| Confidence audit | 4 too high | IMG-001, NUM-002, PUB-001, NUM-003 — all four were adjusted (NUM-003's title now carries its sample frame) |


### External-record red team (Team E2, 2026-12-31)

| Item | Finding | What changed |
|---|---|---|
| JFM retraction date | notice published **2026-10-05**, not 2026-06-02 (that is the article date, which Crossref's `updated-by` repeats) | corrected throughout |
| JFM authorship | 2 of 6 authors at NASA Langley (Paredes; Davami jointly with Notre Dame); funder is the Office of Naval Research, not NASA | finding now says "NASA-co-authored, ONR-funded" |
| JFM coverage | no Retraction Watch record, no retrievable PubPeer thread, no news item, no NASA/OIG statement | recorded as a genuine null |
| JCP pair 1 (C₂ 1990) | publisher-deposited abstracts are character-identical; both items sit in separate AIP issue tables of contents | strengthens the record-level duplication (SUPPORTED, unchanged) |
| JCP pair 2 (OH 1987/1989) | deposited abstracts differ (similarity 0.039); different basis sets, different method, different comparisons | **withdrawn as a duplicate: NASA-PUB-011 is now DISPROVEN** |
| Retraction Watch reconciliation | 12 NASA retraction DOIs + 3 EoCs at strict filtering; covers 11 of the 15 OpenAlex records, misses the JFM retraction and three Elsevier items, adds one NASA Kennedy retraction | new findings NASA-PUB-012, NASA-PUB-013 |
| NASA machinery | 0 adjudicated cases located; NAII 1920.1 promises an annual public summary of complaint counts and outcomes that could not be found; NPD 1920.1A §2c says JPL applicability "is being assessed"; GAO-19-265 (2019) found NASA lacked documented procedures | new finding NASA-PUB-014 |

---

## 8. Confirmed corrections and retractions

| DOI | Year | Venue | Retraction | Date | Stated reason (verbatim where read) |
|---|---|---|---|---|---|
| 10.1021/jp0740346 | 2007 | J. Phys. Chem. C | 10.1021/jp306088h | 2012-08-20 | RWDB codes: "Duplication of Data; Duplication of/in Image; Ethical Violations by Author" (third-party; notice text not read) [S38] |
| 10.1126/science.1197258 | 2010 | Science | 10.1126/science.adu5488 | 2025-07-24 | Editors: "no deliberate fraud or misconduct"; retraction for non-supporting experiments [S3][S32] |
| 10.1038/s41586-021-03503-5 | 2021 | Nature | 10.1038/s41586-022-04525-3 | 2022-02-24 | "we used arithmetic averaging … instead of … a spatially weighted mean" [S5][S33] |
| 10.1038/s41586-021-04376-4 | 2022 | Nature | 10.1038/s41586-023-06605-4 | 2023-09-18 | "flaws in the Monte Carlo setup we used to assess the significance of the trend" [S6] |
| 10.1017/jfm.2025.10905 | 2026 | J. Fluid Mech. | 10.1017/jfm.2026.12151 | 2026-06-02 (page 2026-10-05) | "a substantial number of the sources cited … do not correspond to identifiable published works" [S4] |
| 10.2514/6.2018-1694 | 2018 | AIAA SDM | 10.2514/6.2018-1694.c1 | 2019-02-06 | Author-initiated; finite-element model error (notice body per Team A2) [S7] |
| 10.1126/science.11542874 | 1993 | Science | 10.1126/science.287.5455.973h | 2000-02-11 | "we retract our claimed detection of solid H2 and solid CH3OH" [S8] |
| 10.1021/jp0740346 | 2007 | J. Phys. Chem. C | 10.1021/jp306088h | 2012-08-20 | Retraction Watch reason codes: "Duplication of Data; Duplication of/in Image; Ethical Violations by Author" (third-party classification; publisher text not read); NASA Kennedy co-author in the RWDB institution string [S38] |
| 8 further records | 2010–2026 | MNRAS, JGR-A, Microelectron. Reliab., Energy Procedia, NIM-A, RNAAS, Tectonophysics, Genomics & Inf. | present in Crossref | various | notice text not read — UNRESOLVED |

Note: the 15th record from the centre union (10.1080/10106049.2013.826738) has no verifiable NASA affiliation and is not counted in the 14; its retraction is real, its NASA attribution is not established.

Plus 4 NASA-*funded* retractions with no NASA-affiliated author (e.g. NASA grant 80NSSC18K1140,
10.3390/life14040439 [S34]). Corrections are routine: 232 Crossref `update-type:correction` records
matched a NASA affiliation query, overwhelmingly AIAA ".c1" notices.

**No notice read in this audit alleges fabrication or falsification by a NASA author.**

---

## 9. Image-integrity findings

1. **No unexplained duplicate imagery** in 826 hashed records (NASA-IMG-001, NASA-IMG-008).
2. **A documented false-positive mechanism**: a single bright object on black collides in 8×8 hashes —
   Jupiter vs Rhea, Saturn's rings vs an ISS Earth photo, a logo vs an SDO eclipse, two different faces
   of Mars (NASA-IMG-002, with the montage as evidence).
3. **Legitimate reuse classes** account for every candidate: false-colour variants, annotated versions,
   a base image inside a declared composite, GRAIL map products from one dataset, Voyager illustrations,
   logo variants, and one byte-identical duplicate record.
4. **One identical re-host**: PIA03606 (JPL, 2005) and GSFC_20171208_Archive_e002159 (GSFC, 2017) are
   the same Hubble Crab Nebula image with different captions (NASA-IMG-003).
5. **Provenance is structurally weaker in the Image Library than in PDS**: no checksum, no instrument,
   no exposure, day-level (often catalogue) dates — 62/120 `date_created` at midnight, 9/120 with a year
   absent from the description (NASA-IMG-007). `date_created` is not a capture time.
6. **The viral claims fail on NASA's own captions**: Blue Marble clouds (admitted in 2011), Pluto
   composites (disclosed in the caption), Apollo "studio" ceiling (captioned as a Building 9 training
   simulation, 1969-04-18) (NASA-IMG-004/5/6).

Legitimate processing that must **not** be called fraud: colour mapping (HiRISE false colour [S27]),
mosaics and artist's concepts (26-entry catalogue, `team-work/team-f/report.md`), Landsat 7 SLC-off
gaps [S28], MODIS interpolated/deprecated detectors, SAR speckle, atmospheric correction, and
wholesale reprocessing (Landsat Collection 1→2, MODIS Collections).

---

## 10. Numerical-data findings

- **Internal consistency passes.** GISTEMP annual and seasonal columns reproduce from the published
  monthly values to ≤ 0.01 °C in every complete year of 1880–2026 (GLB and NH). The 0.01 °C cases
  (11 GLB, 17 NH) are double-rounding, not error (NASA-NUM-001).
- **Revision is large and documented.** 876 of 1,685 overlapping cells changed between the 2020-06-14
  archive and the current file; mean −0.0034 °C; 637 down / 239 up; max 0.05 °C; the 1880s were revised
  most (116/120 cells, all downward); trend 0.07453 → 0.07507 °C/decade. GISS publishes a dated update
  log and states that "late reports and corrections for earlier months" are incorporated [S11][S12]
  (NASA-NUM-002).
- **Catalogue metadata is the weak link.** 567/600 CKAN records carry zero resources; 320/320 resources
  have null size; 133/320 are `BIN` while pointing at HTML; CKAN `modified` is null for all 600;
  23 duplicate title pairs, 21 of them the same PDS data set harvested twice; 94 `notspecified`
  licences with `isopen=false` (NASA-NUM-003).
- **Link check**: 237/320 resolve, 43 access-restricted, 14 timeout, 8 gone, 6 ftp not checked,
  5 connection errors, 3 5xx, 4 other (NASA-NUM-005).
- **Unit check**: the one file opened (`revtime.csv`) has no header and no units — a documentation gap,
  UNRESOLVED, not a unit error (NASA-NUM-004).
- **No physically impossible values, no repeated-sequence anomaly** was found; the repeated-value count
  in GISTEMP (1,563 observed vs 1,507 expected on the 0.01 grid) is at chance.

---

## 11. Historical data changes

- **2 of 16** sampled URLs are 404 today; both are pre-2025 Socrata-era data.nasa.gov slugs whose
  datasets are still published under new CKAN slugs. **DISPROVEN as removal; MIGRATION** (NASA-HIS-001).
- **Content drift** on live pages is version bumps and CMS migrations; the archived copies exist for
  every case (NASA-HIS-002 covers the two real defects: an Earth Observatory deep link that redirects
  to the index instead of its equivalent, and a legacy MODIS NRT path landing on a VIIRS flood page).
- **Retirements are announced**: SWOT vC retired 2026-12-01 with a Version D successor notice dated
  2026-11-17 [S22]; GHRC retired list with persistent DOIs [S21]; PDS Atlas 3 decommissioned
  2026-08-20; ECOSTRESS v1 decommissioned 2025-09-30 [S35] (NASA-HIS-003).
- **Custodian transition**: SEDAC → Harvard Dataverse after the CIESIN contract ended in 2025 [S30]
  (NASA-HIS-004).
- **Preservation projects exist** (Public Environmental Data Partners, EDGI, formed Nov 2024 [S29]) —
  which is not evidence that NASA removed anything.
- NASA's stated policy: mission data products archived for long-term usability [S23]; dataset DOIs
  persist at a landing page [S21].

---

## 12. Unresolved questions

1. **The two Langhoff duplicate pairs** (NASA-PUB-008): dual submission or publisher deposit error?
   Needs the full texts of the four JCP articles. Highest-value open item.
2. **9 of 15 retraction notices** not read: cause unknown, recorded UNRESOLVED. Retraction Watch
   reason codes resolve four of them, sometimes in the benign direction (e.g. 10.1093/mnras/sty1889:
   "Duplication of Content through Error by Journal/Publisher"), but those codes are third-party
   classification, not publisher text. One is a plagiarism-class code (10.5808/gi.2012.10.4.249).
3. **The 2026 JFM case** — whether the reference failure reflects a citation-tool error, a
   paper-mill-style manuscript, or something else; the notice makes no finding of intent. Outside-record
   check: see `team-work/team-e2/report.md`.
4. **NTRS**: whether NASA technical reports carry a structured retraction field; no sweep possible
   from this host.
5. **Whether any images.nasa.gov caption was edited after publication** (no revision history).
5a. **Research-integrity adjudications.** No adjudicated NASA research-misconduct case was located:
    NPD 1920.1A confines misconduct to fabrication, falsification and plagiarism; 14 CFR 1275 routes
    allegations to the OIG with an adjudication step but no publication requirement; 12 OIG
    investigative summaries (2010–2020) contain none; and the annual public summary of complaint
    counts and outcomes that NASA's own handbook promises could not be found (NASA-PUB-014).
    "None located" is not "none exists" — the design makes a public zero likely either way.
6. **Whether the MODIS NRT page's content was superseded or dropped** (redirect lands elsewhere).
7. **Whether NASA OIG has published any adjudicated research-misconduct finding** — not established in
   this pass ("none located" ≠ "none exists").

---

## 13. False positives and alternative explanations

| Suspicion | What actually explains it | Status |
|---|---|---|
| Image hash neighbours = duplicated image | Low-information (bright object on black) frames collide in 8×8 hashes | DISPROVEN (4 inspected) |
| Same image in two records = reuse | Multiple albums, re-hosting under NASA's media guidelines, composites embedding a base image, false-colour variants | NO ISSUE (19 classified) |
| 9 duplicate-title hits = 9 duplicates | 1-page meeting abstracts, a 1-page discussion/closure, an erratum pair, ". II" sequels | 7 DISPROVEN |
| 404 at a NASA URL = data removed | data.nasa.gov 2025 Socrata→CKAN migration; successor datasets live | DISPROVEN |
| NASA "photoshopped" the Blue Marble | True, and disclosed by the creator in 2011, with the reason (orbital gaps) | Narrow claim SUPPORTED, accusation DISPROVEN |
| Pluto images presented as single photos | Captions disclose LORRI + Ralph compositing | DISPROVEN |
| Apollo studio photo | Captioned as a Building 9 training simulation | DISPROVEN |
| GISTEMP values changed = tampering | Monthly regeneration with documented station corrections; revision moved values down | SUPPORTED as revision, not misconduct |
| ROR filter shows only 1 NASA retraction | OpenAlex models NASA centres separately | Tooling artefact, not a NASA fact |
| Random-looking digits = fabricated | Rounded anomaly values collide by birthday-problem chance (1,563 vs 1,507 expected) | Not a test; no finding |

The full legitimate-explanation catalogue (26 entries with primary URLs: colour mapping, composites,
reprocessing, instrument artefacts, statistics, NASA policy) is in `team-work/team-f/report.md`.

---

## 14. Research limitations

1. **One host, one network.** NTRS unreachable (API, extractor, browser); data.nasa.gov timed out
   roughly 1 request in 3; AIAA PDF 403; Harvard Dataverse 202; PDS search API 400 on bare parameters.
2. **Samples are convenience samples**, documented with denominators and query strings. No rate here
   generalises to NASA's whole output; the corpus itself is enumerated only where an index gives a
   population count (35,022 NASA-ROR works; 491,327 summed across 13 institution records; 36,438 CKAN
   datasets).
3. **OpenAlex budget** cut the ROR duplicate scan to 200 of 30,600 works (0.65 %) — a weak null.
4. **Thumbnails, not full-resolution images**; no caption history; no full text of the Langhoff papers.
5. **Retraction coverage is publisher-reported**; Elsevier "WITHDRAWN:", IEEE "Notice of Violation" and
   RNAAS retractions without reason text use different vocabulary, and expressions of concern are not
   systematically indexed.
6. **Team artifacts marked `partial` in `SOURCES.md`** (Team B's PDS label, Team C's CKAN figures,
   Team D's Wayback table, Team F's catalogue) were read as saved files but not all re-fetched by the
   lead agent; Team E re-ran the headline ones.
7. **No intent is established anywhere in this audit, and none is alleged.**

---

## 15. Reproducibility instructions

```bash
git clone https://github.com/jlaiii/nasa-research-integrity-audit
cd nasa-research-integrity-audit
python3 -m pip install -r requirements.txt     # pillow, requests

python3 scripts/download_sources.py             # metadata + GISTEMP, writes data/manifests/downloads.json
python3 scripts/detect_duplicate_images.py      # 706 thumbnails, 248,865 pairs, 19 candidates
python3 scripts/analyze_numerical_data.py       # GISTEMP consistency + Wayback revision diff
python3 scripts/gistemp_revision_direction.py   # signed revision, trend before/after
python3 scripts/scan_retractions.py             # OpenAlex: 1 vs 15, all ids resolved and printed
python3 scripts/validate_dois.py --infile reports/source-index.csv
python3 scripts/verify_hashes.py                # re-verify every recorded SHA256
python3 scripts/render_register.py              # regenerate research/verified|unresolved|pass-check lists
python3 -m unittest discover -s tests -v        # 6 tests
```

- Team-level reproductions: `team-work/team-a2/duplicate_scan.py` (Jaccard scan),
  `team-work/team-b/image_hash_scan.py`, `team-work/team-c/fetch_catalog.py` + `link_check.py`,
  `team-work/team-d/live_check.py`.
- Register schema is enforced by `tests/test_pipeline.py`; a finding missing a required field fails the
  test suite.
- Environment used: Python 3.11, Pillow 13.0.0, requests; 4 CPU cores; no GPU.

---

## Evidence links for the major findings

| Finding | Link |
|---|---|
| Retraction counts (OpenAlex) | <https://api.openalex.org/works?filter=is_retracted:true,institutions.ror:027ka1x80> |
| JFM retraction notice | <https://doi.org/10.1017/jfm.2026.12151> |
| Science 2025 retraction | <https://doi.org/10.1126/science.adu5488> |
| Nature 2022 retraction note | <https://doi.org/10.1038/s41586-022-04525-3> |
| Nature 2023 retraction note | <https://doi.org/10.1038/s41586-023-06605-4> |
| AIAA 2019 retraction | <https://arc.aiaa.org/doi/10.2514/6.2018-1694.c1> |
| Science 2000 retraction | <https://www.science.org/doi/10.1126/science.287.5455.973h> |
| Langhoff pairs (Crossref) | <https://api.crossref.org/works/10.1063/1.457895> |
| NASA Image Library API | <https://images-api.nasa.gov/search> |
| Blue Marble blog (2011) | <https://science.nasa.gov/blogs/earth-matters/2011/10/06/crafting-the-blue-marble/> |
| Pluto caption | <https://www.nasa.gov/image-article/pluto-charon-natural-color/> |
| GISTEMP table | <https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv> |
| GISTEMP updates log | <https://data.giss.nasa.gov/gistemp/updates_v4/> |
| GISTEMP archived copy (2020) | <http://web.archive.org/web/20200614161802/https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv> |
| data.nasa.gov CKAN | <https://data.nasa.gov/api/3/action/package_search?rows=200&sort=title%20asc> |
| SWOT vC retirement notice | <https://www.earthdata.nasa.gov/data/alerts-outages/swot-version-d-reprocessing-complete-version-c-retired-december-1-2026> |
| NASA archival policy | <https://www.nasa.gov/research-archives-tools-research-archives/> |
| NPD 1920.1A integrity directive | <https://nodis3.gsfc.nasa.gov/displayDir.cfm?t=NPD&c=1920&s=1> |
