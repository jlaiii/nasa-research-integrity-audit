# Changelog

Every finding status or confidence change, with the date and the reason. Findings are never deleted;
a refuted finding moves to DISPROVEN with the refutation recorded.

## 2026-12-31 — v0.1 initial sweep

**Added (33 findings in three commits → 31 net):**

- NASA-PUB-001 … NASA-PUB-010 from Team A / A2 (retractions, duplicate-title scan, corrections sample).
- NASA-IMG-001 … NASA-IMG-008 from the lead image pipeline and Team B.
- NASA-NUM-001 … NASA-NUM-004 from the lead numeric pipeline and Team C.
- NASA-NUM-005, NASA-HIS-001 … NASA-HIS-004 from Teams C and D.
- NASA-PUB-012, NASA-PUB-013, NASA-PUB-014 from Team E2.

**Changed after verification (Team E / E2):**

| Finding | Change | Reason |
|---|---|---|
| NASA-PUB-001 | title, description | 14 of 15 have a verifiable NASA affiliation; the 15th (also the sole ROR hit) rests on "NASA, California, CA, USA" |
| NASA-PUB-005 | date 2026-06-02 → notice published 2026-10-05; authorship 2 of 6 at NASA Langley, ONR-funded | notice landing page and article PDF |
| NASA-PUB-008 | narrowed to the 1990 C₂ pair; abstract identity added | reference counts 32/32 and character-identical deposited abstracts |
| NASA-PUB-011 | SUPPORTED → **DISPROVEN** | deposited abstracts differ (similarity 0.039): two distinct studies under one title |
| NASA-IMG-001 | confidence HIGH → MEDIUM | candidate count is threshold-dependent (19 vs 31 vs 296 at different selectivities); null result holds |
| NASA-NUM-002 | confidence HIGH → MEDIUM | the dated update log lists station exclusions, not a systematic 1880s downward shift; the arithmetic is unchanged (876 cells, max 0.05 °C) |
| NASA-NUM-003 | title | sample frame moved into the title (600-dataset title-ordered sample) |

**Process notes:**

- Team E's independent 256-bit aHash + histogram scan of the same 706 thumbnails recovered 18 of the
  audit's 19 pairs at matched selectivity and found no new unexplained pair.
- Team E2 found that the Retraction Watch database adds a NASA Kennedy retraction (NASA-PUB-012) and
  misses the JFM retraction (NASA-PUB-013), and that no adjudicated NASA research-misconduct case is
  locatable in the public record (NASA-PUB-014).
- CI: `.github/workflows/ci.yml` ran green on commit a64e25f (unittest, hash verification, register
  schema, source-index sanity).
