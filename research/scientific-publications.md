# Scientific publications

**Team A / A2. Date of work: 2026-12-31.** Register entries: NASA-PUB-001 … NASA-PUB-010.

## 1. Retractions: what the indices actually say

NASA's institution record in OpenAlex is `I4210124779` / ROR `027ka1x80`, 35,022 works [S1]. The
naive query `is_retracted:true,institutions.ror:027ka1x80` returns **one** record [S1]. NASA's field centres are separate OpenAlex institutions, and their works are not also stamped with the HQ ROR, so
the union of 13 institution ids (HQ plus GSFC, JPL, GISS, Ames, JSC, MSFC, LaRC, GRC, KSC, AFRC, SSC,
NASA Astrobiology Institute) returns **15** [S2]. Of those 15, **14 have a verifiable NASA affiliation**
in Crossref/OpenAlex; the 15th (10.1080/10106049.2013.826738 — also the sole ROR-filter hit) rests on
the raw string "NASA, California, CA, USA" with no Crossref affiliation, and is treated as a matching
artefact. Team E re-checked three of the 15 affiliations independently and reproduced both counts. Both counts were re-run by the lead agent from the
committed script `scripts/scan_retractions.py`, which prints the resolved name and ROR of every id.

**This is the audit's most consequential methodological finding:** an audit that queried only NASA's
ROR would report "1 NASA retraction" — wrong by an order of magnitude, and missing the three
most-cited cases.

The 15 records, with the reason class where the notice text was read:

| DOI | Year | Venue | Centre (OpenAlex) | Retraction notice | Reason class |
|---|---|---|---|---|---|
| 10.1126/science.1197258 | 2010 | Science | NASA Astrobiology Inst. | 10.1126/science.adu5488, 2025-07-24 [S3] | honest error; editors: no deliberate fraud |
| 10.1038/s41586-021-03503-5 | 2021 | Nature | GSFC + JPL | 10.1038/s41586-022-04525-3, 2022-02-24 [S5] | honest error (arithmetic vs area-weighted mean) |
| 10.1038/s41586-021-04376-4 | 2022 | Nature | GISS | 10.1038/s41586-023-06605-4, 2023-09-18 [S6] | statistical method error (Monte Carlo setup) |
| 10.1017/jfm.2025.10905 | 2026 | J. Fluid Mech. | LaRC | 10.1017/jfm.2026.12151, 2026-06-02 / page 2026-10-05 [S4] | cited sources not identifiable published works |
| 10.2514/6.2018-1694 | 2018 | AIAA SDM | LaRC | 10.2514/6.2018-1694.c1, 2019-02-06 [S7] | author-initiated; FEM modelling error |
| 10.1126/science.11542874 | 1993 | Science | Ames | 10.1126/science.287.5455.973h, 2000-02-11 [S8] | self-correction (feature was CO, not solid H₂) |
| 8 further records | 2010–2026 | MNRAS, JGR, Microelectron. Reliab., Energy Procedia, NIM-A, RNAAS, Tectonophysics, Genomics & Inf. | various | Crossref relation present | not read — UNRESOLVED |
| 10.1080/10106049.2013.826738 | 2013 | Geocarto Int. | ambiguous ("NASA, California, CA, USA") | Crossref relation present | not read; NASA affiliation not verifiable |

All 15 carry a Crossref `updated-by` retraction or withdrawal relation (re-checked 2026-12-31).

## 2. What the notices say, verbatim

- **J. Fluid Mech. 2026 (NASA Langley authors).** "a substantial number of the sources cited in the
  article and listed in its reference list do not correspond to identifiable published works: several
  cited journal articles could not be located in the journals, volumes, or pages given" [S4]. Issued
  under COPE guidelines; "The authors agree with the retraction."
- **Nature 2022 evapotranspiration.** "We made an error in calculating the global mean precipitation:
  we used arithmetic averaging … instead of calculating a spatially weighted mean" [S5].
- **Science 2025 arsenic-life.** The editors state the 2012 decision was "based on the editors' view
  that there was no deliberate fraud or misconduct on the part of the authors" [S3][S32].
- **Science 2000.** The 2.42 µm feature "corresponds to the 6-4 band of CO … we retract our claimed
  detection of solid H2 and solid CH3OH" [S8].

No notice read in this audit alleges fabrication or falsification by a NASA author. Notice bodies
were read in full for 4 of the 15 and partially for 1; the remainder are recorded UNRESOLVED.

## 3. Duplicate publication: two unresolved pairs

A title-similarity scan (normalised token-set Jaccard ≥ 0.85, different DOIs) over 200 NASA-ROR works
from OpenAlex (19,900 pairs) and 1,200 works from a Crossref affiliation sample (719,400 pairs)
produced 9 hits. Six were explained by markers title similarity cannot see: 1-page meeting abstracts,
a 1-page discussion/closure, an erratum pair, and ". II" sequels. Two pairs remain [S9] — and they are
**not equally strong**: the 1990 C₂ pair has identical reference counts (32 and 32), consistent with one
manuscript typeset twice; the 1987/1989 OH pair has 50 vs 28 references, which means the texts differ.
Team E's re-check (and the lead's own Crossref check) produced this distinction, and the register now
splits them: NASA-PUB-008 (SUPPORTED) and NASA-PUB-011, which Team E2's comparison of the
deposited abstracts later refuted as a duplicate (DISPROVEN, MEDIUM: different basis sets, different
correlation treatment, different empirical comparisons).

| Pair | Title | Authors (identical order) | Venue / dates |
|---|---|---|---|
| 10.1063/1.457895 & 10.1063/1.458297 | "Theoretical study of the radiative lifetime of the A ¹Πᵤ state of C₂" | Langhoff, Bauschlicher, Rendell, Komornicki; Polyatomics Research Inst. and NASA Ames | JCP 92(5) 3000–3004, 1990-03-01; JCP 92(11) 6599–6603, 1990-06-01 |
| 10.1063/1.452347 & 10.1063/1.457413 (weaker: 50 vs 28 refs) | "Theoretical study of the dipole moment function of OH(X ²Π)" | Langhoff, Bauschlicher, Taylor; ELORET Inst. and NASA Ames | JCP 86(12) 6992–6999, 1987-06-15; JCP 91(10) 5953–5959, 1989-11-15 |

Bibliographic fields were re-verified by the lead agent against Crossref: identical titles, identical
author lists, identical affiliations, different issues, and **no** `updated-by` / relation field on any
of the four DOIs. A legitimate sequel is ruled out (no "II"/"Part 2"); an erratum is ruled out (no
relation); a conference abstract is ruled out (full-length articles). Full texts were not compared, so
the cause — dual submission versus a publisher deposit error — is **UNRESOLVED**. No journal notice,
correction or external discussion was located.

## 4. Corrections

Of the 20 most-cited non-retracted works under NASA's ROR, 1 carries a Crossref correction relation
(10.1073/pnas.1222463110 → 10.1073/pnas.1600146113). Three of the 20 (a 1973 sleepiness scale, a serum
albumin review, a 2023 lung-ultrasound paper) have no plausible NASA authorship — the NASA-ROR corpus
contains attribution error as well as recall error [S1]. **1/20 is a sample, not a correction rate.**

A separate Crossref sweep `update-type:correction&query.affiliation:NASA` returned 232 records,
overwhelmingly AIAA ".c1" correction/clarification notices on NASA conference papers — routine
publisher corrections.

## 5. Limitations

- NTRS (ntrs.nasa.gov) was unreachable from this host by curl (HTTP 000, connection timeout), by the
  page extractor (ERR_TUNNEL_CONNECTION_FAILED) and by headless browser (evaluate timeout). NASA's
  grey literature is therefore unsampled. Individual NTRS citation pages were reached via the
  extractor for two records (`citations/20240013325` erratum, `citations/20070035958` erratum), which
  show NTRS does index errata; a structured `retracted` field could not be inspected.
- OpenAlex's shared unkeyed daily budget returned HTTP 401 part-way through pagination (200 of 30,600
  works, 0.65 %).
- The Crossref affiliation sample is a relevance match, biased to 1980s–2000s physics and chemistry
  journals.
- Title similarity cannot see text, figure or data reuse; reworded duplicates are missed.
- Retraction coverage is publisher-reported; older or proceedings retractions without an update
  relation are invisible, and Elsevier "WITHDRAWN:" and IEEE "Notice of Violation" items use different
  vocabulary.
