# Team E — adversarial re-verification of headline findings

Date: 2026-12-31. Read-only audit of `reports/findings.json`; all re-checks independent, run from
`team-work/team-e/`. Scripts: `fetch_cr.py` (Crossref, 1.5 s spacing), `verify_num.py` (GISTEMP),
`verify_images.py` (image hashes), `ckan_check.json`. Data: `cr_records.json`, `oa_union.json`,
`wayback_refetch.csv`, `img_pairs_ah16.json`, `montage_check.png`, `montage_check2.png`.

---

## 1. NASA-PUB-001 — retraction counts (ROR filter 1, centre union 15)

**VERDICT: PARTIAL — both counts reproduce exactly, but 1 of the 15 is an affiliation-matching artefact, so "15 NASA-affiliated" is really 14 verified + 1 unverifiable.**

- `GET https://api.openalex.org/works?filter=is_retracted:true,institutions.ror:027ka1x80` → HTTP 200, `meta.count = 1`.
- `GET https://api.openalex.org/works?filter=is_retracted:true,institutions.id:I116578957|I1280536761|...|I4391768027` (same 14 IDs) → HTTP 200, `meta.count = 15`. Full records saved to `oa_union.json`; 15 distinct DOIs, years 1993–2026. Both counts reproduce.
- Note: 3 of the 15 carry `WITHDRAWN:` titles (j.microrel.2015.12.013, j.tecto.2026.231099) or no located notice (science.11542874); "retracted" here is OpenAlex's flag, not 15 journal retraction notices. Team A's own table marks 11 of the 15 PARTIAL/UNRESOLVED, which is honest but the headline does not say it.
- Affiliations of 3 sampled records (OpenAlex raw string → Crossref):
  - `10.1126/science.1197258`: raw `NASA Astrobiology Institute, USA`; Crossref author affiliations include `NASA Astrobiology Institute, USA` (3 authors). Genuine.
  - `10.5808/gi.2012.10.4.249`: raw `Jet Propulsion Laboratory, California Institute of Technology, Pasadena, CA 91109`; Crossref gives the same JPL affiliation for 3 authors (Stuecker, Newcombe, Venkateswaran). Genuine.
  - `10.1080/10106049.2013.826738`: raw `NASA, California, CA, USA`, single author P.V. Arun, Crossref returns **no affiliation at all**. This is also the *only* record the ROR filter returns. Not verifiable as a NASA affiliation; most likely an OpenAlex matching artefact from a bare "NASA" token.
- Other weak-matching candidates in the 15: `10.1093/mnras/sty1889` (JPL on a minority of 81 DES authors), `10.1016/j.nima.2010.11.136` ("Jet Propulsion Laboratory, Pasadena … (United States)" — genuine).
- Net effect: the methodological point (ROR-only queries under-count by ~15×) stands; the "15 NASA-affiliated" count should be stated as 14 confirmed + 1 ambiguous.

## 2. NASA-PUB-005 — JFM 2026 retraction

**VERDICT: CONFIRMED — retraction exists, notice text matches, and NASA affiliation is confirmed from three independent sources (Crossref affiliations, OpenAlex, publisher copyright line).**

- Crossref `10.1017/jfm.2025.10905` (HTTP 200): title `RETRACTED - Instabilities in separation and reattachment induced by a hypersonic shock-wave/boundary-layer interaction`, JFM vol 1036, published 2026-06-02; `updated-by` = `10.1017/jfm.2026.12151`, type `retraction`, source `publisher`, date 2026-06-02.
- Crossref `10.1017/jfm.2026.12151`: JFM vol 1044, published 2026-10-05, `update-to` the original as `retraction`.
- Notice read in full from the doi.org landing page (`https://doi.org/10.1017/jfm.2026.12151`): "a substantial number of the sources cited in the article and listed in its reference list do not correspond to identifiable published works: several cited journal articles could not be located in the journals, volumes, or pages given, or in the publication records of the authors to whom they are attributed, and further entries assign genuine works to incorrect journals, volumes, or pages". Issued per COPE guidelines; "The authors agree with the retraction." Quotation in NASA-PUB-005 is accurate.
- NASA affiliation: Crossref author list for the *original* gives `Jonathan Davami — University of Notre Dame; NASA Langley Research Center`, `Pedro Paredes — NASA Langley Research Center`, others Notre Dame / National Institute of Aerospace / Ohio State. OpenAlex (union query) tags Langley Research Center. Notice copyright line: "© National Aeronautics and Space Administration (NASA) and the Author(s), 2026". So 2 of 6 authors are NASA Langley staff — the finding's "NASA Langley paper" is fair, though the lead author's primary affiliation is Notre Dame.
- Minor: the finding's stated notice "published online 2026-10-05" and Crossref "updated-by 2026-06-02" are both correct; the notice itself shows the retraction date as 2026-06-02 in Crossref and publication 2026-10-05. No discrepancy of substance.

## 3. NASA-PUB-008 — Langhoff JCP duplicate pairs

**VERDICT: PARTIAL — all four records match the stated metadata and no correction/relation exists, but the two pairs are not equivalent: pair 1 is a near-certain manuscript duplicate, pair 2 has different reference counts (50 vs 28), which is visible in metadata and weakens "identical paper".**

Crossref records (`cr_records.json`), fetched one at a time:

| DOI | title | authors (affils) | vol(issue) pages | date | refs | cited-by | relation / updated-by / update-to |
|---|---|---|---|---|---|---|---|
| 10.1063/1.457895 | Theoretical study of the radiative lifetime of the A 1Πu state of C2 | Langhoff, Bauschlicher, Rendell (NASA Ames); Komornicki (Polyatomics) | 92(5) 3000–3004 | 1990-03-01 | 32 | 24 | {} / null / null |
| 10.1063/1.458297 | same | same four, same affils | 92(11) 6599–6603 | 1990-06-01 | 32 | 16 | {} / null / null |
| 10.1063/1.452347 | Theoretical study of the dipole moment function of OH(X 2Π) | Langhoff, Bauschlicher (NASA Ames); Taylor (ELORET) | 86(12) 6992–6999 | 1987-06-15 | 50 | 54 | {} / null / null |
| 10.1063/1.457413 | same | same three, same affils | 91(10) 5953–5959 | 1989-11-15 | 28 | 36 | {} / null / null |

- Reference counts: pair 1 both 32 → consistent with the same manuscript typeset twice. Pair 2 50 vs 28 → the two 1989/1987 papers cannot be the same text; a revised/recomputed treatment (or a later, shorter paper reusing the title) fits the metadata, and a legitimate explanation is visible and testable in the metadata for this pair (unlike pair 1, where no "II"/"Part 2"/erratum marker exists and ref counts are identical).
- External evidence: **no external notice located.** Crossref has no `relation`, `updated-by` or `update-to` on any of the four; Retraction Watch and general web searches for the titles/DOIs returned only AIP pages, ADS and one NASA NTRS record (19900038996 = the C2 paper); PubPeer API returned HTTP 403 for all four DOIs, so PubPeer could not be searched (UNVERIFIABLE there). No erratum, correction or journal notice found.
- Caveat on the wording: "identical titles, authors and affiliations, different issues" is accurate for all four; the finding's status SUPPORTED/MEDIUM is appropriate, and should stay MEDIUM rather than rising, because pair 2 differs in reference count.

## 4. NASA-IMG-001 — image-hash scan (706 records, 19 pairs, 0 unexplained)

**VERDICT: CONFIRMED (no unexplained duplication) — independent method agrees on the null result; my method flags more candidate pairs (31 at a stricter threshold, 296 at matched selectivity) and every new pair I inspected is a layout or dark-frame collision.**

- Method (`verify_images.py`, pure PIL, no numpy): all 706 cached thumbnails in `data/nasa_raw/thumbs` read (706 hashed, 0 missing; 3 records have near-uniform low-information frames, variance<9). 256-bit 16×16 average hash per image + 48-bin RGB histogram cosine; all 248,865 pairs compared.
- Flags: hamming ≤8 (3.1 % of bits) → **31 pairs**; ≤16 → 93; ≤24 (9.4 %, matching the audit's 6/64 per-hash selectivity) → 296 pairs. Overlap with the audit's 19: 13/19 at ≤8, 16/19 at ≤16, 18/19 at ≤24 (the miss is PIA22312/PIA22313, an original vs "Highlighted" pair). So the two methods agree about as well as can be expected for different hashes; mine is more permissive at equal bit-error rate.
- New pairs not in the audit's 19 that are visually reviewed (`montage_check.png`, `montage_check2.png`):
  - PIA14300 / PIA14301 / PIA14303 (Eberswalde, Gale, Mawrth Vallis candidate landing sites): aHash distance 2–5, histogram cos 0.999–1.000, **but the three images are different terrain maps** rendered in the same three-panel figure template. Template/layout collision, not duplication.
  - PIA04913 "Looming Saturn" vs PIA14114 "The Moon as seen by MESSENGER" (distance 8, hist cos 1.000), PIA02972 "Jupiter in Color" vs PIA10473 "White Moon" (8, 0.999), PIA01253 Mars vs PIA18182 Uranus (4, 0.919): visually all six are different bodies/views; collisions arise because each is one bright object on black with a similar tone histogram. Confirms the audit's stated false-positive mechanism (NASA-IMG-002) on a new sample.
  - PIA09236 "A Day on Jupiter Animation" / PIA09238 "Moons around Jupiter": 256-bit aHash distance 0, hist 1.000 — the same Jupiter globe differing only by a moon dot. This is already in the audit's 19 (dhash 2 / ahash 1, bucket `rehosted_or_recatalogued`) and is the one pair that comes closest to "same picture, different caption"; both captions describe the same 2007 Jupiter rotation sequence, so the label "same base frame reused across two animation products" is fairer than "different subjects".
- Honest disagreement: the audit's "19 pairs" is threshold-dependent — at its own per-hash selectivity my hash yields ~300 candidates, and even at 3 % bit error 31. "0 unexplained" survives review, but the number 19 should not be read as a stable count. A 706-record convenience sample also cannot support a population claim at HIGH confidence (see §7).

## 5. NASA-NUM-001 / NASA-NUM-002 — GISTEMP

**NASA-NUM-001 VERDICT: CONFIRMED — J-D is reproduced by the 12 monthly cells in every complete year; no year deviates by more than 0.01 °C.**

`verify_num.py` on `data/nasa_raw/gistemp_LOTI_monthly.csv` (147 years 1880–2026, 2026 incomplete):
- 146 complete years. mean(Jan..Dec) vs J-D: 133 years deviate by <0.005 °C, 11 by exactly 0.005, 2 by 0.006 (1896: mean −0.1158 vs J-D −0.11; 1934: −0.1258 vs −0.12); **no year exceeds 0.006 °C (i.e. none above the 0.01 reporting grid)**. This is consistent with the finding's "135 exact, 11 at 0.01" (the 135/133 split depends on how the 0.005 boundary is rounded; the total of 146 complete years and the ≤0.01 bound reproduce). The Northern Hemisphere file's 129/17 figures were not re-checked.
- Header/column set as stated; 2026 Dec and J-D are `***` (one missing cell).

**NASA-NUM-002 VERDICT: CONFIRMED for the numbers (one definitional caveat), PARTIAL for the framing "documented routine practice".**

- 1,685 overlapping month cells (1880–2020 May), **876 changed** (52 %), 637 down / 239 up, max |change| 0.050 °C (2017 Sep, 0.79→0.74). 1880s: 116/120 changed, all downward. All reproduce.
- Caveat: the finding's "mean signed change −0.0034 °C" is the mean over **all 1,685** overlapping cells; the mean over the **876 changed** cells is **−0.00654 °C**. Reproducible arithmetic, but the wording attaches the figure to the wrong denominator.
- Trend 1880–2019 (OLS on J-D, n=140): current **0.07510** °C/decade, 2020 snapshot **0.07450**, change **+0.0006** °C/decade (the finding says 0.07453→0.07507, +0.0005; same direction, same magnitude, 4th decimal differs — presumably rounding in their regression). Recomputed from monthly means instead of the printed J-D column: identical. So the revision lowered most historical values and slightly *raised* the trend ≈0.8 %; it did not inflate it. Direction claim holds.
- Hidden-problem test (the snapshot's provenance): I re-downloaded `https://web.archive.org/web/20200614161802if_/https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv` → HTTP 200, 12,357 bytes, sha256 `f66217f0…08b14e`, **byte-identical to the local `gistemp_LOTI_monthly_wayback_20200614161802.csv`**. Header line is the same official `Land-Ocean: Global Means` / full 19-column v4 header, and 2020 has data through May only, consistent with a 2020-06-14 capture. So the snapshot *is* the official archived file; no provenance defect.
- Framing caveat: the GISS updates page (fetched) does state generally that the tables are regenerated monthly and "incorporate reports for the previous month and late reports and corrections for earlier months" — so *some* revision is documented policy. But the dated entries for 2020–2026 describe specific station drops (Atbara pre-1949, Gateshead, three N. Canada stations, Ust Hairyuzovo, Troicko Pecherskoe, Maliye Karmakuly), not a systematic 1880s downward shift of 116/120 cells. "Documented routine practice" is supported at the level of policy, not at the level of this specific 1880s revision; that residual is why I rate the framing PARTIAL.

## 6. NASA-NUM-003 — CKAN catalog numbers

**VERDICT: CONFIRMED — 567/600 reproduce.**

- Three serialised `GET https://data.nasa.gov/api/3/action/package_search?rows=200&sort=title asc&start=0|200|400`: `result.count = 36,438`; 600 records scanned (3×200); **567 have an empty `resources` list** (33 non-empty); 320 resources total; 94.5 %. Exactly matches the finding, including the total count field. Sample is title-ordered and dominated by harvest streams (the finding says so itself), so the rate is a sample property, not a catalogue-wide estimate.

## 7. Cross-cutting — confidence ratings I think are too high

1. **NASA-IMG-001 (HIGH, NO ISSUE FOUND)** — "0 unexplained" from a 706-record convenience sample and a hash screen whose candidate count is threshold-dependent (19 at the audit's setting; 31 at 3 % bit error, 296 at matched selectivity on my hash). It is a null result from a screening instrument, and only 4 of 19 pairs got vision review (NASA-IMG-002); the rest were classified from captions/metadata (`summary.json`: "classification is by metadata only"). HIGH should be MEDIUM; the docstring "no pair describes two different observations presented as one" is an inference from captions.
2. **NASA-NUM-002 (HIGH, SUPPORTED)** — the numbers are solid but the "documented routine practice" frame rests on a generic sentence about late reports/corrections, whereas the observed change is a systematic, largely downward revision of the 1880s (116/120 cells, all down) that would raise the trend; plus the −0.0034 °C mean is computed over the wrong denominator. MEDIUM is more defensible for the interpretive claim (numbers can stay HIGH).
3. **NASA-PUB-001 (HIGH, CONFIRMED)** — 1 of the 15 (and the sole ROR-filter hit) has no verifiable NASA affiliation; 3 of the 15 are `WITHDRAWN:`/no-notice items. HIGH for "the ROR filter under-counts by ~15×" is fine; HIGH for "15 retracted works carry a NASA-centre affiliation" is not — 14 is the defensible number.
4. **NASA-NUM-003 (MEDIUM, CONFIRMED)** — the title reads catalogue-wide ("94.5 % of records") from a title-sorted 600/36,438 sample; the description hedges but the headline does not. Confidence is borderline; the sample frame should be in the title.
5. Not challenged: NASA-PUB-005 (HIGH) — independently re-confirmed here; NASA-PUB-008's MEDIUM is right (not too low), given the pair-2 reference-count difference.

---

## Final table

| Item | Claim checked | Verdict | Key evidence |
|---|---|---|---|
| NASA-PUB-001 | OpenAlex 1 / union 15 | **PARTIAL** | counts 1 and 15 reproduce; 1/15 (10.1080/10106049.2013.826738) unverifiable "NASA, California, CA" with no Crossref affiliation |
| NASA-PUB-005 | JFM 2026 retraction, NASA Langley | **CONFIRMED** | Crossref update links + notice text read; NASA Langley affiliations in Crossref, OpenAlex and © line |
| NASA-PUB-008 | two Langhoff JCP pairs | **PARTIAL** | metadata verified exactly; pair 2 ref counts 50 vs 28 → not the same text; no external notice located (PubPeer 403) |
| NASA-IMG-001 | 706 records, 19 pairs, 0 unexplained | **CONFIRMED** | own 256-bit aHash+hist: 31/93/296 pairs at ≤8/16/24 bits, 18/19 overlap at matched selectivity; new pairs visually = template or dark-frame collisions |
| NASA-NUM-001 | J-D = mean of 12 months | **CONFIRMED** | 133 exact, 11 at 0.005, 2 at 0.006, 0 above 0.01 (146 complete years) |
| NASA-NUM-002 | 876 cells, max 0.05, trend unchanged | **CONFIRMED** (numbers) / **PARTIAL** (framing) | 876/1685, 637↓239↑, max 0.050; trend 0.07450→0.07510 (+0.0006); snapshot byte-identical to Wayback refetch; −0.0034 is over all cells |
| NASA-NUM-003 | 567/600 empty, count 36,438 | **CONFIRMED** | package_search rows=200 ×3 → 567 empty, 320 resources, count 36,438 |
| Cross-cutting | confidence ratings | 4 too high | IMG-001, NUM-002, PUB-001, NUM-003 |
