# Team E2 — External-Record Check on the Two Most Consequential Publication Findings

**Scope:** outside-the-audit record for (1) the 2026 *J. Fluid Mech.* retraction, (2) the two *J. Chem. Phys.* duplicate pairs, (3) NASA's research-integrity machinery from primary sources, (4) the Crossref-hosted Retraction Watch database, (5) overstatements in Team A / Team A2.
**All dates UTC. Fieldwork 2026-12-31, ~16:06–16:40 UTC.** No file outside `team-work/team-e2/` was modified.
**Files produced:** `report.md` (this), `rw_nasa_records.csv` (the 15 Retraction Watch database records whose affiliation field names NASA), `rw_probe_log.txt` (what was reachable and what was blocked).

---

## 1. J. Fluid Mech. 1036, A34 — retraction 10.1017/jfm.2026.12151

### 1.1 The original article and its affiliations — NASA Langley: YES, 2 of 6 authors

Primary source read: the retracted article PDF itself (Cambridge Core, `S0022112025109051a.pdf`, retrieved 2026-12-31) and Crossref `api.crossref.org/works/10.1017/jfm.2025.10905`.

| Author | Affiliation as printed in the article | NASA Langley? |
|---|---|---|
| Jonathan Davami | 1 Dept. Aerospace & Mech. Eng., University of Notre Dame; **2 NASA Langley Research Center, Hampton VA 23681** | **Yes (joint)** |
| Anton Scholten | 3 National Institute of Aerospace, Hampton VA 23666 | No (NIA, Hampton VA — NASA-adjacent contractor institute) |
| Pedro Paredes | **2 NASA Langley Research Center** | **Yes** |
| Nolan Little | 4 Dept. Mech. & Aero. Eng., The Ohio State University | No |
| Lian Duan | 4 Ohio State | No |
| Thomas Juliano | 1 Notre Dame (corresponding author, tjuliano@nd.edu) | No |

Crossref's deposited affiliation strings agree exactly ("University of Notre Dame", "NASA Langley Research Center" for Davami; "NASA Langley Research Center" for Paredes; "National Institute of Aerospace"; "The Ohio State University"). Bibliographic facts: *J. Fluid Mech.* **1036**, A34; published online **2 June 2026**; received 8 Apr 2025, revised 17 Oct 2025, accepted 24 Oct 2025. Crossref `funder` field = **Office of Naval Research** (N0001423-1-2456, N00014-23-1-2304) — *not* a NASA award. Experiments were run in the AFOSR–Notre Dame Large Mach-6 Quiet Tunnel.

**So: NASA-affiliated, yes — two authors at NASA Langley Research Center. NASA-funded, no (per the deposited funder metadata).** It is a NASA-authored paper, not a NASA-programme paper.

### 1.2 The retraction notice — dated 5 October 2026, not 2 June 2026

- DOI **10.1017/jfm.2026.12151**, *J. Fluid Mech.* **1044**, E2.
- Cambridge Core landing page: "Published online by Cambridge University Press: **05 October 2026**" (`.../article/instabilities-in-separation-and-reattachment-induced-by-a-hypersonic-shockwaveboundarylayer-interaction-retraction/847C7F3299B9CFF868E37C920080E58D`). Crossref `created` timestamp **2026-10-05T10:31:52Z**; the notice's Crossref `update-to` points back at 10.1017/jfm.2025.10905.
- Verbatim (notice PDF, `S002211202612151Xa.pdf`): *"This article has been retracted by the Editor of the Journal of Fluid Mechanics and Cambridge University Press. Following publication, the Editor carried out an assessment of the article's references. That assessment established that a substantial number of the sources cited in the article and listed in its reference list do not correspond to identifiable published works: several cited journal articles could not be located in the journals, volumes, or pages given, or in the publication records of the authors to whom they are attributed, and further entries assign genuine works to incorrect journals, volumes, or pages. Because these references cannot be verified as existing publications, the Editors have concluded that the evidentiary basis for the article's analysis and conclusions is unreliable, and that the integrity of the scholarly record requires retraction rather than correction."* … *"issued in accordance with the guidelines of the Committee on Publication Ethics (COPE). The authors agree with the retraction. The online version of the article has been retained and watermarked 'Retracted.'"*
- Rights line on the notice: "© National Aeronautics and Space Administration (NASA) and the Author(s), 2026."
- **What the notice does not say:** it names no complainant, reports no investigation, makes **no finding of fabrication or intent**, and states no reason why the reference list is defective (AI-generated references, paper-mill overlay, or plain error are all left open). The retraction is editorial (CUP + JFM Editor), *not* the outcome of any NASA or OIG process that I could locate.

### 1.3 External coverage / statements — none located, and this is a genuine null

Searched: Retraction Watch site search, the full Retraction Watch database, PubPeer, general web/news searches.

| Source | Query / endpoint | Result |
|---|---|---|
| Retraction Watch database (Crossref-hosted CSV, 75,108 records, downloaded 2026-12-31) | DOI `10.1017/jfm.2025.10905`, DOI `10.1017/jfm.2026.12151`, and affiliation keyword filter | **Not present.** Neither the article nor the notice has an RWDB record — RW has not logged this retraction as of this dataset copy. |
| retractionwatch.com site search | `?s=NASA+Langley` | "Nothing Found" (page retrieved 2026-12-31). `?s=Davami`, `?s=Langhoff` returned HTTP 403 to the extractor (blocked, not "empty"). |
| Web/news search | `"Instabilities in separation and reattachment" retraction`, `NASA Langley hypersonic retraction 2026 fabricated references`, `Retraction Watch NASA Langley hypersonic retraction 2026` | Only Cambridge Core pages (article, retraction, PDFs), the ORCID record of P. Paredes (which now lists the item as "RETRACTED - …"), and aggregator pages. **No news article, no Retraction Watch post, no blog.** |
| PubPeer | `pubpeer.com/api/v3/publications` POST, `/api/v1/publications?dois=…` | API requires a registered `devkey` (`"The devkey field is required."`); HTML/API GET returns a Cloudflare block page; the extractor's proxy was rate-limited (HTTP 429). **Not verifiable; no PubPeer page surfaced in web search.** |
| NASA statements | web search for NASA/OIG comment on the retraction | **None located.** No nasa.gov or oig.nasa.gov mention of the retraction, the paper, or the authors. |

Also noted: the *Nature*/*Science* retractions in Team A's set *are* in RWDB; this JFM one is not — a paper-level reminder that "not in Retraction Watch" is not evidence of absence of a retraction, and here the direction is the reverse (a real retraction missing from the tracker).

**Bounded conclusion for item 1:** affiliations are corroborated from two independent sources (article PDF, Crossref deposit) — 2/6 authors at NASA Langley, ONR-funded; the retraction notice is real, published 5 Oct 2026, issued by the Editor/CUP under COPE with authors' agreement, grounded in unverifiable references with no stated finding of intent; **there is no outside coverage of any kind** — no Retraction Watch entry, no PubPeer thread located, no news story, no NASA or OIG statement.

---

## 2. The two *J. Chem. Phys.* "duplicate" pairs — what the outside record does and does not say

### 2.1 No notice, erratum, retraction or discussion exists in any external index

- **Crossref** (`works/{DOI}` for all four): `update-to` = null, `updated-by` = null, `relation` = {} — **no correction, erratum, expression of concern or retraction relation on any of the four DOIs.**
- **Retraction Watch database** (75,108 records): **none of the four DOIs present** (also not present: 10.1017/jfm.2026.12151). No RW record, no note.
- **PubPeer:** not reachable (devkey + Cloudflare, see §1.3); web searches for the DOIs/titles returned no pubpeer.com hits. *No discussion located, not proven absent.*
- **AIP site** (pubs.aip.org): both C2 records exist as ordinary "Research Article" pages (`/aip/jcp/article/92/5/3000/…` and `/aip/jcp/article/92/11/6599/…`), each listed in its own issue's table of contents (Vol. 92 Issue 5; Vol. 92 Issue 11). No erratum page, no "Retracted"/"Withdrawn" banner found.

### 2.2 Pair 1 (C₂, 1990) — the external evidence tightens toward "the same article appeared twice", but does not identify the cause

| | 10.1063/1.457895 | 10.1063/1.458297 |
|---|---|---|
| Title (Crossref, markup stripped) | Theoretical study of the radiative lifetime of the A ¹Πu state of C2 | identical |
| Authors | Langhoff, Bauschlicher, Rendell (NASA Ames); Komornicki (Polyatomics Research Inst.) | identical (same order, same affiliations) |
| Vol/issue/pages | 92(5) 3000–3004 | 92(11) 6599–6603 |
| Date | 1 Mar 1990 | 1 Jun 1990 |
| Abstract (publisher-deposited) | 1269 chars | **character-for-character identical** (string-equal; similarity 1.000) |
| NTRS record | `citations/19900038996` (Publication Date 1 Mar 1990, Volume 92, contract NCC2-499, authors incl. Komornicki listed at NASA Ames) | no second NTRS record found |

New external facts beyond Team A2's title match: the *publisher-deposited abstracts are identical*, and both items genuinely occupy pages in two separate AIP issue tables of contents — so this is not merely a Crossref deposit artefact of one record. Caveat: both Crossref records were created in the same 2002-07-26 bulk deposit (09:12Z and 13:21Z), so the identical abstract could itself be a legacy-deposit copy — the abstract text cannot independently prove the two PDFs are the same. **No external source states a cause.**

**On the "two-part paper" question:** not supported. A two-part paper would carry "I"/"II" or "Part 1/2" markers (absent from both Crossref titles) and would have two *different* abstracts (they are identical). The 5-page/5-page lengths (3000–3004, 6599–6603) fit a single article, not a split paper. A two-part interpretation is not impossible if the second part were a re-typeset companion, but nothing in the record supports it and the identical abstract argues against it.

### 2.3 Pair 2 (OH, 1987/1989) — the deposited abstracts are *different*: this is contradicted, not supported

| | 10.1063/1.452347 | 10.1063/1.457413 |
|---|---|---|
| Title | Theoretical study of the dipole moment function of OH(X ²Π) | **identical** |
| Authors | Langhoff, Bauschlicher (NASA Ames), Taylor (ELORET Inst.) | identical |
| Vol/issue/pages | 86(12) 6992–6999 | 91(10) 5953–5959 |
| Date | 15 Jun 1987 | 15 Nov 1989 |
| Abstract | 1090 chars: convergence of the dipole moment function (DMF) with basis-set extension; FCI calibration in [4s3p1d/2s1p] and [4s3p2d/2s1p]; CASSCF/MRSDCI in [6s5p4d2f1g/4s3p2d]; expectation value vs energy derivative; "our best dipole moment function gives a permanent dipole moment within 0.01 D of experiment" | 987 chars: sensitivity of the DMF "to basis set saturation and to refinements in the correlation treatment"; O polarisation functions **through h**, active space expanded to the O 3dδ orbital, averaged coupled-pair functional, energy-derivative vs expectation value; "Our theoretical DMFs, which should be the most accurate to date, differ markedly from an empirical DMF of Turnbull and Lowe … agree better with … Nelson et al." |

Abstract similarity ratio **0.039** (difflib on the two deposited abstract strings) — i.e. the two papers report different computations, different basis sets (g vs h functions), different method development and different comparisons. **These are two distinct papers published under the same title, not a duplicated publication.** An "identical title, no 'II'" pair is therefore *not* sufficient evidence of duplication in this journal in this era; the title-reuse pattern (same authors, same title, later extended study) was apparently acceptable to AIP/JCP at the time.

The 1987 paper is additionally the one with the tighter result (permanent dipole moment within 0.01 D of experiment); nothing in the 1989 abstract suggests it supersedes or duplicates the 1987 one. No external notice links them.

**Bounded conclusion for item 2:** the outside record is *silent* on both pairs (no notice, erratum, RW entry, discussion located; PubPeer not queryable). Pair 1 (C₂, 1990) survives as a genuine record-level anomaly — same title, same authors, identical deposited abstract, two AIP issues, no notice — with cause unresolved and the "two-part paper" hypothesis unsupported. **Pair 2 (OH, 1987/1989) should be withdrawn from the duplicate-publication category: the publisher-deposited abstracts show different studies under one title.**

---

## 3. NASA research-integrity machinery, primary sources only

### 3.1 NPD 1920.1A, *Scientific and Research Integrity* (effective 6 Dec 2023, expires 6 Dec 2028; signed Bill Nelson; cancels NPD 1920.1 of 12 Dec 2017; responsible office: Science Mission Directorate; authority 51 U.S.C. § 20113)

Source: https://nodis3.gsfc.nasa.gov/displayDir.cfm?t=NPD&c=1920&s=1 (retrieved 2026-12-31).

**Misconduct categories (Attachment A, verbatim):** *"Research Misconduct. Research misconduct means fabrication, falsification, or plagiarism in proposing, performing, or reviewing research, or in reporting research results, but does not include honest error or differences of opinion, per the Office of Science and Technology Policy's Federal research misconduct policy, 2000, 65 FR 76260."* That is the full category list — there is no separate "unverifiable references", "duplicate publication" or "citation manipulation" category at NPD level.

**Process in the NPD itself (there is no adjudicative procedure in it):** every employee "shall … report all instances of alleged research misconduct to the Center RIO" (§5e(4)); Mission Directorates/Center Directors must "Report all instances of alleged research misconduct to the Center RIO" (§5b(5)); the **Center RIO "shall … investigate any suspected instances of research and/or scientific misconduct at the Center" (§5c(3)) and "Evaluate and adjudicate, in coordination with management, as appropriate/required, research integrity allegations at the Center" (§5c(4))**, working with "the OGC, the IG, OCHMO ORA and Agency and Center Ombudsperson" (§5c(2)), gathering and preserving evidence (§5c(5)), reporting "any possible violations of law or potential conflicts of interest to the OGC and the IG" (§5c(7)), and reporting **annually to the Agency RIO** (§5c(8)). The Deputy Chief Scientist is the Agency RIO (§5a(1)). Compliance is measured by "the Office of the Chief Scientist's annual review of NASA's scientific integrity policy" (§7). **JPL: "The applicability of this NPD to the Jet Propulsion Laboratory (JPL), a Federally Funded Research and Development Center, is being assessed by NASA" (§2c)** — so as written the directive's coverage of JPL is unsettled, which matters for the JPL items in Team A's list.

**Cross-reference to the binding regulation:** Attachment B cites *"Research Misconduct, 14 CFR pt. 1275"* and *"Federal Policy on Research Misconduct, 65 FR 76260"*. 14 CFR Part 1275 (source 69 FR 42103, 14 Jul 2004; §§1275.100–1275.108) is the operative procedure, and its §1275.100 states: purpose is "fin­dings as to whether research misconduct by a person or institution has occurred in proposing, performing, reviewing, or reporting results from research activities funded or supported by NASA"; it "applies to all research wholly or partially funded or supported by NASA… including any research conducted by a NASA installation"; and **"NASA shall make a determination of research misconduct only after careful inquiry and investigation by an awardee institution, another Federal agency, or NASA, and an adjudication conducted by NASA,"** with a right to comment and to appeal. §1275.102 assigns the handling of allegations to the **OIG**; §1275.107 is titled "Adjudication". So the published framework has a named adjudication step — but no provision for publishing outcomes.

### 3.2 The implementing handbook (NAII 1920.1, *NASA Guidelines for Promoting Scientific and Research Integrity*, nodis3.gsfc.nasa.gov/OPD_Docs/NAII_1920_1_.pdf; cites the Jan 2023 NSTC framework, so it post-dates NPD 1920.1A)

- **Intramural misconduct goes to the OIG, not to the SIO:** *"It is incumbent on all NASA employees to report observed, apparent, or suspected scientific or research misconduct to the NASA Office of Investigations within the Office of the Inspector General for any intramural research."* Allegations on NASA-funded research are handled "as outlined in the Federal Research Misconduct Policy (65 FR 76260)…; 14 CFR 1275, Research Misconduct; and NPR 1080.1." "The Agency SIO and Chief Scientist will refer to OIG any scientific integrity allegations received that meet the definition of research misconduct."
- **Four-phase complaint life cycle:** Phase I gather initial information → Phase II assess merits → Phase III conduct investigation (SIO/SIO panel, evidence types: documents/records/testimony) → Phase IV Agency review (appeals, hearings, policy changes).
- **Confidentiality and publication:** *"All documents, evidence, reports, communications, and findings generated during the lifecycle of the complaint are confidential… Unless otherwise required by law or Federal- or Agency-policy, the SIO will not unduly disclose the name(s), organization(s), title(s), or other identifying details of any party."* Records referred to OIG: "Destroy 7 years after final disposition of the referral".
- **Two public-reporting commitments:** an annual report to NASA leadership that "will also include the number of scientific integrity complaints, investigations and their outcomes, and pending appeals"; and **"the Office of the Chief Scientist will post an annual summary of the number of potential scientific integrity violations and the outcomes of their adjudication (omitting any confidential … personally identifiable information). This summary will appear on the OCS website."** Also: "Administrative sanctions against an individual or institution will be made publicly available."
- **Gap observed, not a conclusion:** searches of nasa.gov / science.nasa.gov for such an annual summary with complaint counts and adjudication outcomes surfaced only the 2011 OSTP response, the 2018 Guidelines and the current handbook — **I could not locate the promised annual summary of complaint numbers and adjudication outcomes.** Either it is not posted under an indexable title or it is not posted; I cannot distinguish. This is the single most testable transparency claim in NASA's own paperwork.

### 3.3 OIG publications 2015–2026 and adjudicated cases

- **oig.nasa.gov/investigation-reports/** — 12 "Investigative Summaries" published, dated Jul 2010 → Jun 2020 (classified 2008–2020): matters are procurement misconduct (OI-2014-3, Space Communications Network Services), an ethics violation by the Administrator (OI-2010-2, Marathon Oil), an executive assistant's unauthorised activity (OI-2020-1), access by a Chinese national at Langley (OI-2014-1), Mission Management Aircraft (OI-2008-2), lost/stolen laptops, Constellation programme-manager reassignment, and the Hansen climate-science-suppression review (OI-2008-3). **None is a research-misconduct adjudication about a NASA author or a NASA paper.**
- **OIG's own description of its remit on research misconduct is award-fraud-shaped, not paper-shaped:** the Office of Investigations trifolds state *"We also handle all allegations of research misconduct involving Small Business Innovation Research and Small Business Technology Transfer (SBIR/STTR) proposals and awards"* (e.g. `oig.nasa.gov/wp-content/uploads/2024/02/product-substitution.pdf`, `…/export-control.pdf`, `…/bribery-public-corruption.pdf`).
- **Semiannual Reports (2015–2026):** the reports are serial and indexed (e.g. `sar-2023-spring.pdf`, `nasa-office-of-inspector-general-fall-2024-semiannual-report.pdf`, `final-report–nasa-oig-semiannual-report–october-2025-to-march-2026.pdf`, `nasa-oig-semiannual-report-april-2026-to-september-2026.pdf`); those surfaced in searches describe Office of Investigations output in terms of fraud/waste/abuse/cyber/contract matters, and I found **no semiannual report text reporting an adjudicated research-misconduct case against a NASA author**. I read search snippets and the 2022–23 report sections previously read by Team A2 (p. 44, policy oversight of NPD 1920.1A), **not a full-text sweep of all ~24 reports** — so this is a bounded negative.
- **GAO-19-265, 4 Apr 2019, "Scientific Integrity Policies: Additional Actions Could Strengthen Integrity of Federal Research"** (gao.gov/products/gao-19-265): GAO found that **NASA (with FE) "do not have documented procedures for identifying and addressing alleged violations"** as of 2019, and recommended agency-level procedures. NASA's later GAO/OIG Act reports (2021, 2023, 2024) track that recommendation; NPD 1920.1A (2023) and NAII 1920.1 post-date it.
- **Count of adjudicated research-misconduct cases involving NASA authors that I could locate in the public record: 0.** Explicitly: **"none located" is not "none exists."** The process is confidential by policy, intramural allegations are routed to OIG and its referred-case records are destroyed 7 years after disposition, and OIG's published summaries carry no research-misconduct adjudications. A zero in the public record is what this design would produce whether or not cases have occurred.

---

## 4. Retraction Watch database check on Team A's 15

### 4.1 Access

- `retractiondatabase.org/RetractionSearch.aspx` — search UI is JS/form-driven; `curl` followed a 302 loop ("Maximum (50) redirects followed"); the extractor returned only the form shell. **The live search interface is not scriptable from here.**
- `retractionwatch.com/?s=…` — HTTP 403 to curl; partially readable through the extractor ("NASA Langley" → Nothing Found).
- The user guide (https://retractionwatch.com/retraction-watch-database-user-guide/, updated 23 Oct 2024) states the best use of the database is to download it, "thanks to the acquisition of the database by Crossref". The dataset is public at Crossref's GitLab: `gitlab.com/crossref/retraction-watch-data` → `retraction_watch.csv`. **Downloaded 2026-12-31, 69,347,399 bytes, 75,108 records**, columns: Record ID, Title, Subject, Institution, Journal, Publisher, Country, Author, URLS, ArticleType, RetractionDate, RetractionDOI, RetractionPubMedID, OriginalPaperDate, OriginalPaperDOI, OriginalPaperPubMedID, RetractionNature, Reason, Paywalled, Notes. **Not blocked.** (So the "database not reachable" contingency does not apply — the read-only CSV is reachable even though the query UI is not.)

### 4.2 What the database returns for NASA

Strict filter on the `Institution` field — word-boundary `NASA`, "National Aeronautics and Space Administration", or a named centre (JPL, Goddard Space Flight Center / GISS, Langley, Ames, Marshall, Johnson, Glenn): **15 records, 13 unique DOIs — 12 `RetractionNature = Retraction` (12 unique DOIs) and 3 `Expression of concern`** (two of which are the EoC stage of items later retracted: the 2011 *Science* note on 10.1126/science.1197258 and the Dec 2022 *Nature* note on 10.1038/s41586-021-04376-4; the third is 10.1158/1078-0432.CCR-10-2441, EoC 2 Aug 2021, NASA Johnson Space Center Radiation Biophysics Laboratory co-author, reason "Duplication of/in Image"). A loose substring match returns 22 records / 18 DOIs, but most of the remainder are false positives from "Manasagangotri", "Nasahara", "Nasaud" and "School of Jet Propulsion (BUAA)" — i.e. **naive string matching on the affiliation field over-counts by ~50 %.** Records listed in `rw_nasa_records.csv`.

### 4.3 Reconciliation with Team A's 15

| | Count |
|---|---|
| Team A's list (OpenAlex centre-union, `is_retracted`) | 15 |
| Present in RWDB (same DOI) | **11** — science.1197258, s41586-021-03503-5, s41586-021-04376-4, mnras/sty1889, 10.1002/2015jd024607, 10.1126/science.11542874, 10.2514/6.2018-1694, 5808/gi.2012.10.4.249, 1080/10106049.2013.826738, 10.3847/2515-5172/ad74d9, 10.1016/j.tecto.2026.231099 |
| In Team A's list, **absent** from RWDB | **4** — **10.1017/jfm.2025.10905 (the JFM retraction)**, 10.1016/j.microrel.2015.12.013, 10.1016/j.egypro.2018.07.025, 10.1016/j.nima.2010.11.136 |
| In RWDB, **absent** from Team A's 15 | **2** — 10.1021/jp0740346 (retraction 20 Aug 2012, *J. Phys. Chem. C*; NASA Kennedy Space Center co-author; reason "Duplication of Data; Duplication of/in Image; Ethical Violations by Author") and 10.1158/1078-0432.CCR-10-2441 (EoC only, not a retraction) |

**So Team A's 15 both under- and over-counts relative to RWDB:** it misses at least one NASA-centre-affiliated retraction that RWDB records (jp0740346, Kennedy) and one NASA-JSC EoC (CCR-10-2441), while RWDB misses four of Team A's fifteen — most consequentially the JFM retraction, which is the audit's headline serious case. Neither list is a superset of the other; **a cross-check that used only RWDB would have missed the JFM case entirely.** (Team A never claimed RWDB coverage, so this is a limitation on any downstream "confirmed by Retraction Watch" phrasing, not an error in Team A's method.)

### 4.4 RWDB reason codes for items Team A left UNRESOLVED (new external information)

Provenance caveat: RWDB reason codes are RW editors' classification, sometimes inferred when the notice is silent (they are not the publisher's words). Treat as a lead, not a quotation.

| DOI | Team A | RWDB `Reason` | Reading |
|---|---|---|---|
| 10.1093/mnras/sty1889 | UNRESOLVED | **"Duplication of Content through Error by Journal/Publisher"** | A **publisher-side duplication error**, not author misconduct — this resolves the reason in the benign direction and reinforces Team A's own caution against calling the 81-author DES paper "a NASA retraction". |
| 10.5808/gi.2012.10.4.249 | UNRESOLVED | **"Concerns/Issues about Referencing/Attributions; Plagiarism of Text"** | A plagiarism-class code — the only FFP-category item in the set. |
| 10.1002/2015jd024607 | UNRESOLVED | "Concerns/Issues about Authorship/Affiliation; Copyright Claims" | Authorship/copyright dispute, not data fabrication. |
| 10.3847/2515-5172/ad74d9 | UNRESOLVED (notice text is bare) | "Error in Methods" | RW has a reason although the published notice has none — inference of unknown basis. |
| 10.1080/10106049.2013.826738 | UNRESOLVED | "Duplication of/in Article" | Duplication; consistent with the "NASA, California, USA" single-string affiliation. |
| 10.1016/j.tecto.2026.231099 | UNRESOLVED ("WITHDRAWN") | "Date of Article and/or Notice Unknown; Error by Journal/Publisher; Removed" | Publisher-removal, not an author retraction. |
| 10.2514/6.2018-1694 | UNRESOLVED | "Error in Methods; Error in Results and/or Conclusions" | Matches the notice text Team A2 read. |
| 10.1126/science.1197258 | (read: honest error) | "Investigation by Journal/Publisher; Investigation by Third Party; Objections by Author(s); Results Not Reproducible; Upgrade/Update of Prior Notice(s)" | Consistent with Team A's account; note RW's 2011 EoC record too. |

---

## 5. Statements in Team A / Team A2 that the outside record contradicts or that look overstated

1. **JFM retraction date is wrong.** Team A §2 row 5 and §3(d) give the retraction date as **2026-06-02** and call it "the newest NASA-affiliated retraction located (June 2026)". The notice 10.1017/jfm.2026.12151 was published online **5 October 2026** (*JFM* 1044, E2). 2 June 2026 is the *article's* publication date — which Crossref's `updated-by.updated` field repeats, so the error is likely inherited from that field. Consequence: the JFM case is **not** a June 2026 event; it post-dates any audit cut-off before October 2026 and is 4+ months newer than reported. **Corrected value: retraction published 2026-10-05.**
2. **"Fabricated" is Team A's word, not the notice's.** Team A §3(d) labels the reason "fabricated/unverifiable bibliography". The notice says only that cited works "do not correspond to identifiable published works" / "cannot be verified as existing publications", and concludes the evidentiary basis is "unreliable". It alleges no fabrication and no intent. Recommend "unverifiable references; no finding of intent".
3. **"The most serious integrity category in this set" is contestable.** Team A places JFM at the top of severity. RWDB records a **Plagiarism of Text** reason for 10.5808/gi.2012.10.4.249 (JPL-affiliated), which is an FFP category under NASA's own definition; reference-integrity failure is not one of the three defined categories at all. On NASA's taxonomy the JFM case is not categorically the most serious item in the set.
4. **"The authors agree with the retraction"** — verified verbatim. **"© NASA" rights line** — verified on the notice PDF. **NASA Langley affiliation** — verified, but note it is **2 of 6 authors** (Davami jointly with Notre Dame, Paredes), the corresponding author is at Notre Dame, and the funder is ONR, not NASA. Team A's "Langley" cell is right; the framing "NASA-affiliated" should carry "NASA-co-authored, ONR-funded".
5. **JPL scope caveat (new).** NPD 1920.1A §2c states JPL's applicability "is being assessed by NASA". Team A's counts lean heavily on JPL (5 of 15 rows). This is an external fact that cuts against any reading of the NPD as squarely covering JPL authors.
6. **Team A's "UNRESOLVED" reasons for four items are resolvable from RWDB** (§4.4), and one of them (mnras/sty1889) resolves toward a **publisher error**, which strengthens rather than weakens Team A's caution. Conversely RWDB's "Plagiarism of Text" for gi.2012 is a substantive finding Team A missed by not reaching the notice.
7. **Team A2's pair 2 (OH 1987/1989) is contradicted.** A2 classifies it "UNEXPLAINED duplicate — SUPPORTED" (§2 table row 2, §3.1). The publisher-deposited abstracts differ materially (similarity 0.039): the 1987 paper presents the DMF convergence study and reports a permanent dipole moment within 0.01 D of experiment; the 1989 paper reports an extended basis (h functions, O 3dδ), the averaged coupled-pair functional, and a different empirical comparison. **Two different studies, one title.** The pair should move to "same-title follow-up — not a duplicate", and A2's headline "2 unexplained duplicate pairs" becomes **1**.
8. **Team A2's "no evidence the 1990 JCP items are the same PDF" / "cause UNRESOLVED" is now partly resolvable the other way.** The deposited abstracts are **character-identical** and both items sit in separate AIP issue tables of contents (92(5) and 92(11)). That is stronger evidence for literal republication than a title match alone, though it still cannot exclude a 2002 bulk-deposit copy artefact or identify who caused it. Keep "UNRESOLVED as to cause", but the record-level duplication is better supported than A2 could show.
9. **The "two-part paper" hypothesis the task raised for the C₂ pair is not supported** (no I/II markers; abstracts identical; 5 pp each).
10. **"No journal notice, retraction or NASA statement about either pair was found"** (A2 §3.1) — **confirmed** against Crossref relations (none), the full RWDB (neither DOI present), and web search. PubPeer could not be queried (devkey/Cloudflare), so "no PubPeer discussion" remains unverified rather than established.
11. **Team A's "NASA OIG … no adjudicated research-misconduct finding"** (A2 §6.3) — consistent with what I found: 0 adjudicated cases located, 12 OIG investigative summaries (none research-misconduct), OIG's own research-misconduct remit described in SBIR/STTR terms. Both teams should state "none located", and note that **NASA's own handbook promises an annual public summary of complaint counts and adjudication outcomes that I could not locate** — a transparency gap that makes the null uninformative rather than exculpatory.
12. **Minor, not an error:** Team A cites the JFM notice as "*J. Fluid Mech.* 1044:E2" — correct; the article volume/page "1036, A34" — correct.

---

## 6. Limitations (Team E2)

1. **PubPeer could not be queried.** The v3 API requires a registered `devkey` (returned `{"errors":{"devkey":["The devkey field is required."]}}`), HTML/API GET returns a Cloudflare block, and the extractor's proxy hit HTTP 429. "No PubPeer thread" is therefore unverified for all five items; only absence from search engines is established.
2. **Retraction Watch's live search UI is not scriptable** (302 loop; form POST). Conclusions rest on the Crossref-hosted CSV (75,108 records, downloaded 2026-12-31) plus point lookups of the RW website. The CSV's affiliation field is a single publisher-supplied string per record, so NASA affiliation can be missed when the string is truncated or the NASA author is a later co-author; RWDB counts are a floor, not a ceiling.
3. **RWDB reason codes are third-party classification**, not publisher text, and can be inferred when a notice is silent (notably 10.3847/2515-5172/ad74d9, whose notice carries no reason). They are leads for someone to check against the notices.
4. **The NASA OIG sweep is bounded.** 12 investigative summaries enumerated and read at the index level; 4 semiannual reports identified and consulted via extracted text/snippets, not a full-text grep of all ~24 semiannual reports from 2015–2026. A research-misconduct adjudication could sit inside an unread report or in a non-public referral.
5. **"None located" ≠ "none exists"** throughout, and most acutely for item 3: NASA's policy makes SIO case records confidential and OIG referral records destructible after 7 years, so a public zero is the expected output of the design.
6. **No NASA statement was sought by direct inquiry** (no FOIA, no press-office query) — only public-web search. NASA would not necessarily comment on a journal retraction anyway.
7. **Web-search coverage is not exhaustive**: the "no coverage" finding for the JFM retraction is based on ~6 query formulations across Retraction Watch, general web and the Crossref/RW dataset; a paywalled trade-news item or a post indexed only in Google Scholar could exist unseen. Google Scholar itself was not queryable from here.
8. Team E2 did not revisit Team A's or A2's corpus counts (OpenAlex/Crossref sampling); only their externally checkable statements.

---

## 7. Bottom line for the parent agent

- **JFM:** NASA Langley co-authorship confirmed (2/6 authors), ONR-funded; retraction notice real, **5 Oct 2026**, COPE process, authors agree, reason = unverifiable references with no finding of intent; **zero external coverage located** — no Retraction Watch record, no PubPeer thread retrievable, no news, no NASA/OIG statement.
- **JCP pairs:** the outside record is silent on both. **Pair 2 (OH 1987/1989) should be dropped as a duplicate** — different abstracts, different studies, same title. **Pair 1 (C₂ 1990) stands** as an unresolved record-level anomaly with identical deposited abstracts in two issues; "two-part paper" not supported.
- **NASA machinery:** FFP-only definition; 14 CFR 1275 provides inquiry–investigation–adjudication with appeal rights but no publication requirement; intramural allegations go to OIG; record retention 7 years; JPL coverage unsettled; promised OCS annual summary of complaint counts/outcomes not located; **0 adjudicated cases located** (12 OIG investigative summaries, none research-misconduct; OIG's research-misconduct remit framed around SBIR/STTR).
- **RWDB:** 12 NASA retraction DOIs / 3 EoCs at strict filtering; covers 11 of Team A's 15, misses the JFM retraction and three Elsevier items, and adds one Kennedy-affiliated retraction Team A missed — Team A under- and over-counts.
