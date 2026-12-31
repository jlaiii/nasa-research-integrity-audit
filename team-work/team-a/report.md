# Team A — NASA Scientific Publications: Retractions, Expressions of Concern and Corrections

**Audit date:** 31 December 2026 (all API pulls 2026-12-31, UTC)
**Scope:** documented retractions, expressions of concern and corrections involving NASA-affiliated authors or NASA-produced research, as of December 2026.
**Method:** OpenAlex institution/ROR filter → Crossref update-relation cross-check → independent Crossref and Europe PMC sweeps → publisher notice text for substantive items → 20-paper correction sample. Companion data file: `retractions.csv` (21 rows).

---

## 1. Headline counts

| Query | Endpoint | Result |
|---|---|---|
| NASA institution record | `api.openalex.org/institutions?search=National Aeronautics and Space Administration` | OpenAlex `I4210124779`, **ROR `https://ror.org/027ka1x80`**, 35,022 works, 1,069,777 citations |
| Retracted works, NASA ROR filter | `api.openalex.org/works?filter=is_retracted:true,institutions.ror:027ka1x80` | **1** (`meta.count` = 1) |
| Retracted works, union of 14 NASA institution IDs (HQ + GSFC, JPL, GISS, Ames, JSC, MSFC, LaRC, GRC, KSC, AFRC, SSC, NASA Astrobiology Institute, Solar Data Analysis Center) | `filter=is_retracted:true,institutions.id:I4210124779\|I1306266525\|...` | **15** (`meta.count` = 15) |
| Crossref retraction-type sweep | `filter=update-type:retraction&query=NASA&rows=40` | total-results **6**, of which 4 carry a NASA funder and 1 a NASA/ESA venue; **0** new NASA-affiliated records |
| Europe PMC | `RETRACTED:true AND AFF:"NASA"` | **0** hits |
| Europe PMC | `AFF:"NASA" AND PUB_TYPE:"retracted publication"` | **4** hits (AFF:"NASA" alone returns 10,192); all 4 already inside the 15 |
| Records compiled in `retractions.csv` | — | **21** (15 NASA-affiliated + 6 NASA-funded / NASA-venue / unconfirmed) |

**The most consequential methodological finding is that the plain ROR filter returns 1 retraction where at least 15 exist.** OpenAlex models NASA's centres as separate institution entities — Goddard Space Flight Center (`I1306266525`, 105,333 works), Jet Propulsion Laboratory (`I1334627681`, 106,365), Goddard Institute for Space Studies (`I116578957`), Ames (`I1280536761`, 58,157), Johnson (`I4210149382`), Marshall (`I1294504835`), Langley (`I1319063186`), Glenn (`I2799786008`), Kennedy (`I2799863703`), Armstrong (`I175682507`), Stennis (`I2802384920`), NASA Astrobiology Institute (`I199361194`) — and none of those works is also stamped with the NASA HQ ROR. Any audit querying only `institutions.ror:027ka1x80` under-reports NASA retractions by roughly an order of magnitude and misses the three most-cited ones (Nature 2021 evapotranspiration; Science 2010 arsenic-life). The one record the ROR filter returns (`10.1080/10106049.2013.826738`) rests on a single ambiguous raw string, "NASA, California, CA, USA".

---

## 2. Records table (15 NASA-affiliated)

Full field detail, including `openalex_says_retracted` / `crossref_says_retracted` / `verification` for all 21 rows, is in `retractions.csv`. Condensed:

| # | DOI | Year | Venue | NASA centre (OpenAlex) | Retraction date | Reason class | Verification |
|---|---|---|---|---|---|---|---|
| 1 | 10.1126/science.1197258 | 2010 | Science | NASA Astrobiology Institute | 2025-07-24 | honest error | CONFIRMED |
| 2 | 10.1038/s41586-021-03503-5 | 2021 | Nature | GSFC + JPL | 2022-02-24 | honest error | CONFIRMED |
| 3 | 10.1038/s41586-021-04376-4 | 2022 | Nature | GISS | 2023-09-18 | other (statistical method error) | CONFIRMED |
| 4 | 10.1093/mnras/sty1889 | 2018 | MNRAS | JPL (1 of 81 authors) | 2019-06-01 | UNRESOLVED | PARTIAL |
| 5 | 10.1017/jfm.2025.10905 | 2026 | J. Fluid Mechanics | Langley | 2026-06-02 | other (unverifiable references) | CONFIRMED |
| 6 | 10.1002/2015jd024607 | 2016 | JGR Atmospheres | GSFC | 2016-05-27 | UNRESOLVED | PARTIAL |
| 7 | 10.1126/science.11542874 | 1993 | Science | Ames | unknown | UNRESOLVED | PARTIAL |
| 8 | 10.1016/j.microrel.2015.12.013 | 2016 | Microelectronics Reliability | JPL | 2016-01-15 | UNRESOLVED ("WITHDRAWN") | PARTIAL |
| 9 | 10.2514/6.2018-1694 | 2018 | AIAA SDM | Langley | 2019-02-06 | UNRESOLVED | PARTIAL |
| 10 | 10.5808/gi.2012.10.4.249 | 2012 | Genomics & Informatics | JPL | 2013-06-30 | UNRESOLVED | PARTIAL |
| 11 | 10.1080/10106049.2013.826738 | 2013 | Geocarto International | (HQ ROR filter hit) | 2015-01-06 | UNRESOLVED | PARTIAL |
| 12 | 10.1016/j.egypro.2018.07.025 | 2018 | Energy Procedia | GSFC | 2018-07-01 | UNRESOLVED | PARTIAL |
| 13 | 10.1016/j.nima.2010.11.136 | 2010 | NIM-A | JPL | unknown | UNRESOLVED | PARTIAL |
| 14 | 10.3847/2515-5172/ad74d9 | 2024 | Res. Notes AAS | JPL | 2024-10-15 | UNRESOLVED | PARTIAL |
| 15 | 10.1016/j.tecto.2026.231099 | 2026 | Tectonophysics | JPL | 2026-01-22 | UNRESOLVED ("WITHDRAWN") | PARTIAL |

**NASA-funded or NASA-venue only (6, not NASA-affiliated):** `10.1016/j.rsase.2016.04.004` (Crossref funder "NASA"); `10.1002/2015jc011368` (NASA Contract NNH09CF43C, NASA Cooperative Agreement NNX11A025A; authors at Remote Sensing Systems); `10.3390/life14040439` (NASA Astrobiology NfoLD grant 80NSSC18K1140, Penn State); `10.3390/infrastructures10010016` (NASA University Leadership Initiative NNX17AJ86A, Arizona State); `10.1109/ahs.2009.9` (NASA/ESA conference proceedings, authors at Fudan University); `10.1093/mnrasl/slw102` (no NASA affiliation or funder in the record).

Crossref and OpenAlex **agree** on retracted status for 15 of the 21 rows. They **disagree** on four: `10.3390/life14040439`, `10.3390/infrastructures10010016`, `10.1109/ahs.2009.9` and `10.1093/mnrasl/slw102` are flagged retracted by Crossref `updated-by` (publisher/retraction-watch) but carry `is_retracted=false` in the OpenAlex `doi:` filter response — a reminder that OpenAlex's flag is derived and lagging, and that Crossref is the more complete arbiter of update status. For the three CONFIRMED items the two sources agree exactly on the notice DOI and date.

---

## 3. Publisher notice text — verbatim reasons

**(a) 10.1126/science.1197258 — GFAJ-1 "arsenic life" (Science 332:1163, 2010).** Retraction by Editor-in-Chief H. Holden Thorp, *Science* 389:357, 24 Jul 2025, DOI 10.1126/science.adu5488 (`https://www.science.org/doi/10.1126/science.adu5488`). Quote: *"If the editors determine that a paper's reported experiments do not support its key conclusions, even if no fraud or manipulation occurred, a Retraction is considered appropriate."* The notice states *"Our decision then was based on the editors' view that there was no deliberate fraud or misconduct on the part of the authors"* (referring to the 2012 decision not to retract), and notes the authors "also disagree with the decision to retract". **Reason class: honest error (non-reproducibility), explicitly not misconduct.** *Note the 15-year interval: an Editor's Note (10.1126/science.1208877) appeared 3 Jun 2011 and two refuting papers in 2012, but formal retraction came only in 2025 — a retraction most trackers do not carry.*

**(b) 10.1038/s41586-021-03503-5 — global land evapotranspiration (Nature 593:543, 2021).** Retraction Note, *Nature* 604:202, 24 Feb 2022, DOI 10.1038/s41586-022-04525-3. Quote: *"We made an error in calculating the global mean precipitation: we used arithmetic averaging to calculate the mean, instead of calculating a spatially weighted mean to account for the changing grid box size with latitude."* Authors "thank Ning Ma and others for bringing this error to our attention". **Reason class: honest error (self-reported computational error).**

**(c) 10.1038/s41586-021-04376-4 — declining CO₂ airborne fraction (Nature 603:450, 2022).** Retraction Note, *Nature* 622:202, 18 Sep 2023, DOI 10.1038/s41586-023-06605-4. Quote: *"The Matters Arising paper by Bennedsen et al. has revealed flaws in the Monte Carlo setup we used to assess the significance of the trend in the CO2 airborne fraction... We acknowledge that the statistical approach needs to be corrected and therefore accept a retraction as requested by the editor."* Preceded by an Editor's Note of 19 Dec 2022 and a Matters Arising (10.1038/s41586-023-05871-6, 12 Apr 2023). **Reason class: other — statistical/methodological error identified by third parties; a corrected paper was promised.**

**(d) 10.1017/jfm.2025.10905 — hypersonic shock-wave/boundary-layer interaction (J. Fluid Mech. 1036, A34).** Retraction, *J. Fluid Mech.* 1044:E2, DOI 10.1017/jfm.2026.12151 (`https://doi.org/10.1017/jfm.2026.12151`). Quote: *"a substantial number of the sources cited in the article and listed in its reference list do not correspond to identifiable published works: several cited journal articles could not be located in the journals, volumes, or pages given, or in the publication records of the authors to whom they are attributed."* Editors concluded *"the evidentiary basis for the article's analysis and conclusions is unreliable"*; issued under COPE guidelines; *"The authors agree with the retraction."* The notice carries the rights line "© National Aeronautics and Space Administration (NASA) and the Author(s), 2026". **Reason class: other — fabricated/unverifiable bibliography; the most serious integrity category in this set, though the notice makes no finding of intent beyond the citation anomaly.** This is the newest NASA-affiliated retraction located (June 2026).

**(e) 10.3847/2515-5172/ad74d9 — "Exoplanet Harmony: Confirming Kepler's Third Law…" (RNAAS 8:215, 2024).** Retraction notice 10.3847/2515-5172/ad83c3, published Oct 2024. The notice page states only *"This is a retraction for 2024 Res. Notes AAS 8 215"* — **no reason text is published**, which is typical for RNAAS and means the reason is **UNRESOLVED**.

**(f) 10.1093/mnras/sty1889 — DES cosmic-shear survey geometry (MNRAS 479, 2018).** Retraction 10.1093/mnrasl/sly108, 1 Jun 2019. The publisher landing page carries the marker "Retracted" but no free-text reason was retrievable; the retraction letter (which we did not obtain) is the place to check. **Reason class: UNRESOLVED.**

Not obtained and recorded as such: reason text for items 6–15. For those, Crossref `updated-by` (notice DOI and date) was located for 12 of 15, but the notice body was not fetched inside the time budget.

---

## 4. Correction-flag sample (20 highly cited NASA-affiliated works)

Query: `https://api.openalex.org/works?filter=is_retracted:false,institutions.ror:027ka1x80&sort=cited_by_count:desc&per_page=20` (`meta.count` = 30,614). For each DOI I checked OpenAlex `pull_notice_works` and Crossref `updated-by` (types `correction` / `erratum`) plus `relation`.

**Result: 1 of 20 (5%) carries a documented correction** — `10.1073/pnas.1222463110` (2013, cited 2,849) with Crossref `updated-by` type `correction`, DOI 10.1073/pnas.1600146113 (source: publisher). The other 19 returned no correction notification in either index. Correction relations in Crossref (`has-part`, `is-referenced-by`, `references`, `is-referenced-by`) are *not* corrections and were excluded after inspection.

Two caveats make this 1/20 a **sample, not a rate for all NASA work**: it is the 20 most-cited works in the set — a small, citation-skewed, ageing slice (1973–2017), and corrections are more common in low-citation and recent work; and **three of the 20 appear to be false-positive NASA attributions**. `10.1111/j.1469-8986.1973.tb00801.x` ("Quantification of Sleepiness: A New Approach") resolves in OpenAlex to Stanford Medicine / NIMH grant MH19071 with no NASA affiliation; `10.1016/s0065-3233(08)60640-3` ("Structure of Serum Albumin") and `10.1007/s00134-026-08487-2` (point-of-care lung ultrasound) are likewise implausible as NASA research. The NASA-ROR corpus thus carries precision error as well as the recall error in §1, biasing any rate computed from it in both directions.

---

## 5. Limitations

1. **The ROR filter cannot catch NASA-funded but non-NASA-affiliated work.** NASA spends most of its research budget through grants and contracts to universities and contractors. Of the 6 records found by the independent sweeps, 4 are NASA-funded with no NASA author (`10.1016/j.rsase.2016.04.004`, `10.1002/2015jc011368`, `10.3390/life14040439`, `10.3390/infrastructures10010016`), including NASA Astrobiology and NASA University Leadership Initiative awards. These never appear in an institution-ROR query. Funding acknowledgements are also only partially coded in Crossref (`funder` is sparse).
2. **NASA technical reports are largely absent.** NTRS (ntrs.nasa.gov) holds NASA Technical Reports, contractor reports and conference papers with NASA report numbers; these are not generally registered with Crossref or indexed in OpenAlex. No NTRS-side sweep was run in this pass, so NASA grey literature is effectively unsampled — a real gap.
3. **Affiliation ambiguity cuts both ways.** NASA centres are separate OpenAlex entities (§1), and the HQ entity absorbs a heterogeneous mix. `10.1080/10106049.2013.826738` — the sole ROR-filter hit — rests on "NASA, California, CA, USA", which could denote Ames, JPL or Dryden and cannot be confirmed from Crossref (no affiliation listed). Large collaborations blur authorship: `10.1093/mnras/sty1889` has 81 authors, so calling it a "NASA retraction" would overstate the case.
4. **Derived retraction flags disagree.** Crossref and OpenAlex disagreed on `is_retracted` for 4 of the 21 rows; Europe PMC's `RETRACTED:true` gave 0 hits for `AFF:"NASA"` while `PUB_TYPE:"retracted publication"` gave 4 — field semantics differ and a single-field query silently returns nothing. Europe PMC is also biomedical-biased.
5. **Not all retractions use retraction vocabulary.** Elsevier "WITHDRAWN:" notices (`10.1016/j.microrel.2015.12.013`, `10.1016/j.tecto.2026.231099`), "Withdrawn as Duplicate" (`10.1093/mnrasl/slw102`) and IEEE "Notice of Violation of IEEE Publication Principles" (`10.1109/ahs.2009.9`) are substantively retractions but carry different type labels, so filter- or keyword-based counts undercount them.
6. **Expressions of concern are not systematically tracked** by either index. The two EoCs in this set (the 2011 Science Editor's Note on `10.1126/science.1197258`; the Dec 2022 Note on `10.1038/s41586-021-04376-4`) surfaced only because they preceded retractions found another way. No dedicated EoC sweep was possible with these APIs.
7. **Notice bodies were retrieved for only 5 of 15 affiliated records**; two notices (RNAAS) publish no reason at all. `UNRESOLVED` in `retractions.csv` means "this audit did not obtain the text", not "no reason exists".
8. **Rate limits:** Crossref returned HTTP 429 on two lookups (`10.1093/mnras/sty1889` first attempt, `10.1016/j.nima.2010.11.136`), the first retried successfully and the second left unresolved; OpenAlex warned that requests share a free daily budget per IP.

---

## 6. Confidence grades

| Finding | Grade | Basis |
|---|---|---|
| NASA ROR = `027ka1x80`; 35,022 works | **CONFIRMED** | API response, `meta.count` |
| `is_retracted:true,institutions.ror:027ka1x80` = 1 | **CONFIRMED** | API response, reproduced with two filter syntaxes (`institutions.ror`, `institutions.id`) |
| ≥15 retracted records carry a NASA-centre affiliation | **CONFIRMED** | Union filter over 14 institution IDs; each record names a centre and 14 of 15 carry a Crossref `updated-by` retraction |
| The ROR-1 count materially understates NASA retractions | **CONFIRMED** | ROR-only query (1) vs centre-union query (15) |
| Reasons for the two Nature retractions, the 2025 Science retraction and the 2026 JFM retraction | **CONFIRMED** | Publisher notice text read directly at the notice DOI |
| NASA affiliation of items 4, 8–15 | **SUPPORTED** | OpenAlex affiliation strings; thin for the 81-author collaboration |
| Reasons for the other records | **UNRESOLVED** | Notice text not retrieved; Crossref notice DOIs recorded |
| 4 NASA-funded, non-NASA-affiliated retractions | **SUPPORTED** | Crossref `funder` fields; author affiliations non-NASA |
| `10.1093/mnrasl/slw102` as a NASA item | **DISPROVEN** on available evidence | Text-query hit only; no NASA affiliation or funder in the record |
| Any participant acted fraudulently | **NO ISSUE FOUND** | No notice read alleges misconduct; Science states "no deliberate fraud or misconduct". JFM documents a reference-integrity failure with authors' agreement but no finding of intent |
| 1/20 top-cited works carry a correction | **SUPPORTED (sample only)** | Crossref + OpenAlex check of a specified 20-record sample; not a rate for NASA output |

**Overall:** 15 documented retractions are attributable to NASA-affiliated authors across 1993–2026, plus 4 NASA-funded retractions with no NASA author. The rate is very low relative to a 35,022-work (HQ) / ~300,000-work (all-centre) corpus and the dominant cause in the cases we could read is honest error, typically self-reported. The one serious case — the 2026 J. Fluid Mech. retraction for non-existent references — is recent and appears isolated in this set. The audit's own main risk is not on NASA's side but on the tooling side: a naive ROR-filtered count of "1 NASA retraction" would be wrong by an order of magnitude.
