# Methodology

Version 1.0 — 2026-12-31.

## 1. Claim decomposition before search

Each team's scope is broken into atomic, falsifiable checks (“does the NASA image library contain
near-identical thumbnails under two different `nasa_id`s?”) rather than open-ended suspicion
(“is NASA imagery fake?”). A check that cannot be falsified is not run.

## 2. Source hierarchy

1. **Primary**: publisher article pages and correction/retraction notices, NASA mission and data
   pages, PDS labels, NTRS records, the data files themselves, official API metadata.
2. **Metadata APIs**: Crossref (DOI, relations, `update-to`), DataCite, OpenAlex (`is_retracted`,
   authorship, affiliations), Wayback CDX (capture history).
3. **Secondary reporting**: used only to *locate* a primary source, never as the evidence itself.
4. **Social media / video claims**: treated strictly as the claim under test.

Where a source is blocked (403, timeout, paywall, geo-block) it is recorded as a **limitation** with
the exact error, not silently dropped and never replaced by a plausible guess.

## 3. Sampling

None of the samples here are random samples of NASA's total output, which is far too large to
enumerate. Every count in the reports is reported with its denominator and how the sample was drawn
(API query string, page size, date). **No rate is extrapolated from a convenience sample to "NASA
papers" or "NASA data" as a whole.** Where a population-level count does exist (e.g. OpenAlex
`meta.count` for retracted works affiliated with NASA's ROR record), that count is quoted as the
population figure but its coverage limits are stated (affiliation coverage, NTRS reports not in
Crossref).

## 4. Grading

| Field | Values |
|---|---|
| verification status | verified / partially verified / unverified / contradicted / blocked |
| confidence | HIGH / MEDIUM / LOW |
| finding status | CONFIRMED / SUPPORTED / UNRESOLVED / DISPROVEN / NO ISSUE FOUND |
| issue class | fabrication · suspected manipulation · duplication · ordinary error · data revision · legitimate processing · no issue |

Confidence definitions:

- **HIGH** — the artifact was fetched and read directly, the check is deterministic and re-runnable,
  and the conclusion does not depend on interpretation.
- **MEDIUM** — artifact fetched, conclusion depends on classification judgement, or one supporting
  source is missing.
- **LOW** — reliance on secondary description, incomplete metadata, or a single unverified source.

## 5. Separate verification from inference

Coincidence in timing, an undocumented change, or an unexplained number is not proof of cause. No
causal link is asserted without at least one of: an official statement, a documented mechanism, a
shared actor tied by evidence, or a communication record. Otherwise the finding is recorded as
*coincident; no evidence of connection*.

## 6. Image analysis rules

- Near-duplicate detection uses perceptual hashes (64-bit difference hash and 8×8 average hash) plus
  Hamming distance; a candidate pair is a *candidate* until a human/vision review of both images.
- Legitimate causes of identical or near-identical imagery are enumerated **before** scanning:
  the same photograph re-used across albums and pages; the same image re-uploaded with a different
  caption; composite/mosaic products sharing a frame; colour-mapped or reprocessed versions of one
  observation; artist's concepts re-issued; thumbnail/full-resolution pairs.
- A duplicate is only called *unexplained* if those causes were excluded by inspecting the captions.
- Colour correction, contrast stretching, false-colour mapping, mosaicking and compositing are
  normal practice and are documented by NASA. They are not findings.

## 7. Numerical analysis rules

- The data file is downloaded, hashed, and stored; analysis is done by saved scripts, not by hand.
- Tests used are named with their statistic and threshold (internal-consistency identity, gap
  counts, duplicate detection, revision diffs against archived copies).
- "The numbers look random" is not a test. Random-looking digits are consistent with any decimal
  measurement at finite precision; a Benford or digit-frequency test is reported with its expected
  distribution and is never converted into an accusation.
- A revision between dataset versions is a *finding of change*, not of misconduct; the test is
  whether the revision is documented.

## 8. Retraction and correction rules

- Population query via OpenAlex `is_retracted:true` filtered on NASA's ROR record; each hit
  cross-checked against Crossref relations and, for the substantive ones, against the publisher's
  notice text.
- Published correction/retraction notices are the only evidence admitted for a retraction reason.
  The reason class is taken from the notice's own wording.

## 9. Independent verification

A separate verification lane re-runs the key analyses and tries to *break* the conclusions —
checking official corrections, alternative explanations, and false-positive mechanisms. A finding
that the verification lane can explain is moved to DISPROVEN, and the disproved version is kept in
the register (removing it would hide the false positive rate).

## 10. Limits stated up front

- Only *publicly available* material is examined. Classified, export-controlled, or internally held
  NASA records are out of scope and are not speculated about.
- Automated screens find *candidates*. Nothing in this repository is an accusation of misconduct
  based on an automated detection.
- The audit is time-bounded and continues; see `PROJECT_STATUS.md` and `NEXT_STEPS.md` for what is
  done and what is queued.
