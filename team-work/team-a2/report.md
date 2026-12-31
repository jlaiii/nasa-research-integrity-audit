# Team A2 — Duplicate-Publication Scan and NTRS Record Integrity

Independent, evidence-based integrity audit of NASA's public research. Working directory:
`/root/research/nasa-research-integrity-audit/team-work/team-a2/`. All dates UTC; all work done 2026-12-31.

## 1. Method (reproducible)

Script `duplicate_scan.py`: title → NFKD → ASCII, lowercase, non-alphanumerics → spaces, whitespace
split, 1-character tokens dropped; tokens compared as a **set** (so HTML markup in Crossref titles
disappears). **All unordered pairs** are compared (exhaustive, no blocking): Jaccard
`|Ti∩Tj|/|Ti∪Tj|`. A **hit** = `J ≥ 0.85` **and** different DOIs (DOIs lower-cased, `https://doi.org/`
stripped; identical DOIs are the same work and excluded). Sub-report: hits whose first author also
matches (same surname token + same first initial). Each hit was then classified by hand from Crossref
DOI metadata (`hit_crossref_metadata.json`: volume, issue, pages, dates, author list,
`update-to`/`updated-by` relations). Re-run: `python3 duplicate_scan.py openalex_sample.jsonl 0.85`.

## 2. Primary sample (OpenAlex): n = 200, **0 hits**

ROR resolved from `https://api.openalex.org/institutions?search=National Aeronautics and Space
Administration`: **`https://ror.org/027ka1x80`** (OpenAlex `I4210124779`, 35,022 works). Query
`https://api.openalex.org/works?filter=institutions.ror:027ka1x80&per_page=200&mailto=dossier-audit@example.org`
returned `meta.count = 30,600`; **the first 200 records were saved** (`openalex_sample.jsonl`: 198 with
DOI; 185 article, 5 review, 3 book-chapter, 3 preprint, 2 editorial, 1 book, 1 data-paper; years
1959–2023; `is_retracted=true` for 0). Page 2 returned **HTTP 401** — OpenAlex notice: *"No API key, so
this request shares one free daily budget ($0.10) with everyone on your network's IP address."* Six
retries over ~2 min (20 s backoff) all 401; pagination stopped at **200 of 30,600 works (0.65 %)**.

**Result: 19,900 pairs, 0 at J ≥ 0.85 → NO ISSUE FOUND.** Low-power null: at 200 records, a duplicate
rate of 1 pair per 1,000 works gives ~0.02 expected pairs. This does **not** show NASA output is
duplicate-free.

## 3. Supplementary sample (Crossref): n = 1,200, 9 hits, 7 first-author-matched

Because the OpenAlex budget cut the sample, a second sample was drawn from Crossref (fully reachable):
`https://api.crossref.org/works?query.affiliation=NASA&rows=100&cursor=*`, serial, 1.5 s spacing → 12
pages, **1,200 of 75,266 reported matches** (`crossref_sample.jsonl`, all with DOI). Caveat:
`query.affiliation` is a relevance match, not a clean affiliation filter; biased to 1980s–2000s
physics/chemistry journals. **719,400 pairs → 9 hits at J ≥ 0.85 → 7 with matching first author.**

| # | Pair (DOI, year, pages) | J | 1st-author match | Classification |
|---|---|---|---|---|
| 1 | [10.1063/1.458297](https://doi.org/10.1063/1.458297) (1990, JCP 92(11) 6599–6603) vs [10.1063/1.457895](https://doi.org/10.1063/1.457895) (1990, JCP 92(5) 3000–3004) | 1.00 | yes (S. R. Langhoff) | **UNEXPLAINED duplicate — SUPPORTED** §3.1 |
| 2 | [10.1063/1.452347](https://doi.org/10.1063/1.452347) (1987, JCP 86(12) 6992–6999) vs [10.1063/1.457413](https://doi.org/10.1063/1.457413) (1989, JCP 91(10) 5953–5959) | 1.00 | yes (S. R. Langhoff) | **UNEXPLAINED duplicate — SUPPORTED** §3.1 |
| 3 | [10.1063/1.468188](https://doi.org/10.1063/1.468188) (1994, JCP 101(1) 15–19) vs [10.1063/1.459128](https://doi.org/10.1063/1.459128) (1990, JCP 93(3) 1496–1501) | 0.91 | yes (S. Green) | **UNRESOLVED** — same title, authors 1 → 3, no "II", no erratum relation |
| 4 | [10.1063/1.458600](https://doi.org/10.1063/1.458600) (1990, 92(1) 518–521) vs [10.1063/1.455004](https://doi.org/10.1063/1.455004) (1988, 89(5) 2985–2992) | 0.90 | yes (Bauschlicher) | **Legitimate sequel** — title ends ". II" |
| 5 | [10.1063/1.458068](https://doi.org/10.1063/1.458068) (1990, 92(3) 1876–1878) vs [10.1063/1.456204](https://doi.org/10.1063/1.456204) (1989, 90(12) 7264–7272) | 0.94 | yes (Rosi) | **Legitimate sequel** — ". II" |
| 6 | [10.1121/1.424462](https://doi.org/10.1121/1.424462) (1998, JASA 104(3 Suppl.) 1850) vs [10.1121/1.1288410](https://doi.org/10.1121/1.1288410) (2000, JASA 108(3) 1345–1348) | 1.00 | no (Cox→Clark) | **Conference abstract vs journal article** |
| 7 | [10.1121/1.421758](https://doi.org/10.1121/1.421758) (1998, JASA 103(5 Suppl.) 2879) vs [10.1121/1.426825](https://doi.org/10.1121/1.426825) (1999, JASA 105(4) 2210–2215) | 1.00 | yes (Zuckerwar) | **Conference abstract vs journal article** |
| 8 | [10.1061/(ASCE)0733-9429(1998)124:5(501)](https://doi.org/10.1061/(asce)0733-9429(1998)124:5(501)) vs [10.1061/(ASCE)…125:8(891)](https://doi.org/10.1061/(asce)0733-9429(1999)125:8(891)) | 1.00 | no (Molls→Zoppou) | **Discussion/closure** — second record is 1 page (891–891) |
| 9 | [10.1063/1.477916](https://doi.org/10.1063/1.477916) (1999, 110(1) 687–688) vs [10.1063/1.1286967](https://doi.org/10.1063/1.1286967) (2000, 113(9) 3928) | 0.87 | yes (Topaler) | **Erratum pair** — both errata on 10.1063/1.477684; legitimate |

### 3.1 The two unexplained pairs

Both pairs: identical normalised titles, **identical author lists in identical order**, same journal
(*J. Chem. Phys.*), different volumes/pages, and **no `update-to`/`updated-by` correction or retraction
relation** on either DOI.

- **Pair 1** — "Theoretical study of the radiative lifetime of the A ¹Π_u state of C₂", Langhoff,
  Bauschlicher, Rendell & Komornicki: JCP **92**(5) 3000–3004 (Mar 1990) and JCP **92**(11) 6599–6603
  (Jun 1990) — same volume, two issues, three months apart.
- **Pair 2** — "Theoretical study of the dipole moment function of OH(X ²Π)", Langhoff, Bauschlicher &
  Taylor: JCP **86**(12) 6992–6999 (Jun 1987) and JCP **91**(10) 5953–5959 (Nov 1989) — 2.4 years apart,
  8 pp. vs 7 pp.

**SUPPORTED** duplicate publication on the bibliographic record; **UNRESOLVED** as to cause. Records
alone cannot separate deliberate dual publication from a publisher duplication deposit or numbering
error. What *is* excluded is every benign explanation used for pairs 4–9 (explicit "II", meeting
abstract, discussion, erratum): none of those markers is present. No journal notice, retraction or
NASA statement about either pair was found. **Not an allegation of misconduct**; flagged for human
inspection of the two 1990 JCP issues.

### 3.2 Method lesson

6 of 9 hits are explained by markers title similarity cannot see (1-page supplement abstract, 1-page
discussion, erratum, ". II"). A raw title-scan count is an **upper bound**: here 9 → 2 cases (3 counting
pair 3).

## 4. NTRS record integrity — **API BLOCKED, mitigated**

| Attempt | Result |
|---|---|
| `curl https://ntrs.nasa.gov/api/citations/search?q=retraction` (15:51 UTC, repeated ~16:00) | `HTTP 000`, exit 28, "Connection timed out after 20002 milliseconds" |
| `web_extract` on `/api/citations/search?q=retraction` and `=withdrawn` | HTTP 500 `SCRAPE_SITE_ERROR`, "ERR_TUNNEL_CONNECTION_FAILED" |
| `web_extract` on `https://ntrs.nasa.gov/` | **Succeeded** — site is up; block is on this host's path |
| `browser_exec` JS fetch of the API | `Runtime.evaluate timed out after 30s` |
| Wayback CDX (`url=ntrs.nasa.gov&output=json`) | first call **429 "suspected abusive bot traffic"**; retry returned rows for the **root page only** — the JSON search API is not archived |
| Wayback availability API | root snapshot 20261224015238 available |

**No NTRS dataset-level search or scan was possible**, so the JSON shape of the search response could
not be recorded. NTRS findings rest on individual record pages reached via search/extract and on
Crossref for retraction linkage. This is a **limitation, not a null result**: whether NTRS carries a
structured `retracted`/`withdrawn` status field could not be inspected.

### 4.1 NTRS records for retracted / erratum items

- `https://ntrs.nasa.gov/citations/67194487136229` — title prefixed **"RETRACTED:"**, *Metal Catalysis
  Acting on Nitriles in Early Earth Hydrothermal Systems*, Sturtz & House, *Life* 13(7):1524, 7 Jul 2023,
  DOI 10.3390/life13071524, "External Source … chorus", "Version of Record", **Date Acquired 7 November
  2026**, "There are no available downloads for this record", "There are no records associated with
  this record", last modified 21 Sep 2026. The record carries a retraction **label** but no link to the
  retraction notice and no retracted-item relation. (Record text from search-engine renderings of the
  NTRS page — the `citations/…` path also failed in the extractor; retraction confirmed at publisher,
  §5.) "In Press" style of the record is a 2026 acquisition of a 2023 article.
- `https://ntrs.nasa.gov/citations/20240013325` — *Erratum: A NICER Viewing Angle on the Accretion Stream
  of Vela X-1 (2023 ApJ 950 170)*, Rahin & Behar, *ApJ* 973(1), 19 Sep 2024, GSFC, "Accepted Manuscript
  (Version with final changes)", NASA contract 456365372. **Retrieved in full** via `web_extract`:
  corrected Figure 7; states the correction "does not invalidate the paper's conclusions". NTRS **does**
  index errata.
- `https://ntrs.nasa.gov/citations/20070035958` — *Erratum: "Discovery of a Second Millisecond Accreting
  Pulsar: XTE J1751-305"*: original Table 1 had a numerical conversion error in one epoch; corrected
  table supplied; "the scientific conclusions of the paper are unchanged" (snippet only).
- Search `site:ntrs.nasa.gov "RETRACTED:"` returned **one** genuine retraction record
  (67194487136229); other results were false positives ("retracted pin-tool", "retractable"). An index
  count is not a census of retracted NTRS items.

## 5. Documented corrections / retractions (primary sources)

| Source | Date | What it says |
|---|---|---|
| `https://arc.aiaa.org/doi/10.2514/6.2018-1694.c1` — *Retraction: Design of Buckling-Critical Large-Scale Sandwich Composite Cylinder Test Articles* | online 6 Feb 2019 | Authors **Przekop, Schultz & Hilburger, all NASA Langley Research Center**. Notice (full text, retrieved): "The authors wish to retract this paper because they became aware of a problem after publication that invalidates a portion of the results. Specifically, the finite element model used to produce the presented results contained an error in the definition of a local coordinate system…". Author-initiated retraction for a modelling error — **not** a misconduct finding. Crossref: retracted item 10.2514/6.2018-1694 now titled **"Retracted: …"**, `updated-by` → the `.c1` notice, which carries `source: publisher` **and** `source: retraction-watch` (record-id 43792). |
| `https://doi.org/10.1126/science.287.5455.973h` — Retraction, *Science* 287(5455):973 | 11 Feb 2000 | Geballe, **Sandford (NASA/Ames)** & **Allamandola (NASA/Ames)** retract their 1993 Report *Spectroscopic Detection of Molecular Hydrogen Frozen in Interstellar Ices* (10.1126/science.11542874, *Science* 262:400–402). Full text retrieved: a newer lower-resolution spectrum of WL5 showed the 2.42 µm feature is the CO 6–4 band — "most or all of the absorption we reported is due to CO and thus we retract our claimed detection of solid H2 and solid CH3OH". Self-correction; Crossref records the retraction on the 1993 paper. |
| `https://pmc.ncbi.nlm.nih.gov/articles/PMC11051091/` (DOI 10.3390/life14040439) — *Life* 14(4):439 | 26 Mar 2024 | Retracts *Metal Catalysis…* (*Life* 2023, 13:1524; **NASA grant 80NSSC18K1140**; PubMed funding field lists NASA; NTRS record lists 80NSSC18K1140). Authors contacted the journal after publication; a calculation error meant reported concentrations (mM range) were incorrect. |
| NASA Guidelines for Promoting Scientific and Research Integrity, `https://science.nasa.gov/wp-content/uploads/2023/04/2018_07_NASA_Guidelines_for_Promoting_Scientific_and_Research_Integrity.pdf` | June 2018 | Allegations of fabrication/falsification/plagiarism are handled by the **NASA OIG** under 14 CFR 1275; employees must report suspicion of misconduct to OIG. |
| NASA OIG Semiannual Report, Oct 2022–Mar 2023, `https://oig.nasa.gov/wp-content/uploads/2023/12/sar-2023-spring.pdf` p. 44 | 28 Apr 2023 | Describes NPD 1920.1A *Scientific and Research Integrity*: Agency/Center Research Integrity Officers, annual review, biennial updates; OIG recommended Center RIOs report alleged research misconduct to OIG. Policy oversight, not a case finding. |
| Own Crossref queries (2026-12-31) | — | `update-type:retraction` + `query.affiliation:NASA` → **2 records** (the two above). `update-type:correction` + same query → **232 records**, overwhelmingly AIAA ".c1" Correction/Clarification notices (e.g. 10.2514/6.2020-3567.c1 X-57 battery profiles; 10.2514/6.2010-246.c1 Orbiter boundary-layer transition tool). Publisher corrections on NASA-affiliated conference papers are routine; 2 and 232 are matched-record counts, not prevalence estimates. |

## 6. What I did NOT find

1. **No duplicate pair (J ≥ 0.85, different DOIs)** among 200 NASA-affiliated works, 19,900 pairs — 0.65 %
   convenience sample of 30,600, not random; weak null.
2. **No retraction/erratum of a NASA Technical Memorandum or Technical Report itself.** NTRS
   search unreachable; corrections found were journal errata re-hosted as NTRS records and the AIAA
   conference-paper retraction, whose NTRS-adjacent descendants are separate publications.
3. **No NASA OIG document containing an adjudicated research-misconduct finding on a NASA report** in
   the pages reviewed (OIG investigative summaries, semiannual report, integrity guidelines). Bounded,
   not exhaustive.
4. **No correction or retraction notice** ever issued for either Langhoff pair (Crossref relations and
   searches) — the anomalies remain formally unresolved in the record.
5. **No evidence** that the 1990 JCP items are the same PDF or a numbering error; abstracts/full text
   were not retrieved, so cause stays UNRESOLVED.

## 7. Limitations

1. **OpenAlex shared budget** exhausted mid-pagination (HTTP 401 ×6), so n = 200, not ≥1,000; `meta.count`
   30,600 still read.
2. **Crossref sample is not a NASA roster** — relevance-matched affiliations, journal-era bias; its 9 hits
   must not be extrapolated.
3. **Title similarity only** — cannot see text/figure/data reuse; identical titles with different content
   (pair 3) and reworded duplicates are mishandled. Threshold 0.85 fixed a priori, untuned.
4. **NTRS blocked three ways** (curl, extractor proxy, browser daemon); per-record NTRS evidence partly
   from search-engine renderings and may lag page edits.
5. **Crossref retraction coverage is publisher-reported**; older or proceedings retractions without an
   update relation are invisible.
6. No misconduct is alleged; the two unresolved pairs are record-level anomalies for human verification.

## 8. Files

`duplicate_scan.py` (evidence script) · `openalex_sample.jsonl` (200 works) · `openalex_fetch_log.json`
(filter, meta_count 30,600, stop reason) · `fetch_openalex.py` · `crossref_sample.jsonl` (1,200) ·
`fetch_crossref.py` · `fetch_hit_meta.py` · `hit_crossref_metadata.json` ·
`openalex_sample_duplicate_hits.json` (0 hits/19,900 pairs) ·
`crossref_sample_duplicate_hits.json` (9 hits/719,400 pairs, 7 first-author) · `report.md`.
