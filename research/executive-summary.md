# Executive summary

**Audit date:** 2026-12-31. **Scope:** publicly available NASA research outputs — journal literature,
technical reports, the NASA Image and Video Library, PDS-derived imagery, data.nasa.gov, and the
GISTEMP series. **Machine-readable register:** `reports/findings.json` (31 findings).

## The one-paragraph answer

This audit examined ≈1,440 publication records, 826 images, 600 catalogue dataset records, 320
resource URLs, and two GISTEMP series plus an archived copy of one of them. It found **no case in
which this audit's own evidence establishes fabrication or intent**. One retracted paper with a NASA
Kennedy Space Center co-author (2012) carries Retraction Watch reason codes for "duplication of data",
"duplication of/in image" and "ethical violations by author" — the publisher's notice text itself was
not read, and those codes are a third party's classification. What it did find is: a small number of real, documented retractions of
NASA-affiliated papers whose stated reasons are overwhelmingly honest error, one 2026 retraction for
non-existent references at NASA Langley, **two pairs of NASA-Ames papers with identical titles, authors
and affiliations published twice without any correction or explanation**, a documented but
aggressively revised temperature series whose revision left the 140-year trend unchanged to three
decimal places, and a public data catalogue with substantial metadata and link defects that are
plumbing problems rather than data-integrity problems. Every widely circulated "NASA faked it" image
allegation tested here was **disproven by NASA's own captions**.

## Headline findings

| ID | Status | Finding | Confidence |
|---|---|---|---|
| NASA-PUB-001 | CONFIRMED | 15 records from the NASA-centre union (14 with a verifiable NASA affiliation); the naive single-ROR query returns 1 | HIGH |
| NASA-PUB-012/013 | SUPPORTED / CONFIRMED | Retraction Watch adds one NASA Kennedy retraction the OpenAlex query missed (16 total) and misses 4 of the 15 including the JFM case | MEDIUM / HIGH |
| NASA-PUB-014 | UNRESOLVED | 0 adjudicated NASA research-misconduct cases located; the annual public summary of complaint counts NASA's handbook promises could not be found | LOW |
| NASA-PUB-005 | CONFIRMED | J. Fluid Mech. 2026 retraction (NASA Langley authors): cited sources "do not correspond to identifiable published works" | HIGH |
| NASA-PUB-002/3/4/6/7 | CONFIRMED | Retractions of NASA-affiliated papers for honest error / statistical error / modelling error; none alleges misconduct | HIGH |
| NASA-PUB-008 | SUPPORTED | A 1990 J. Chem. Phys. pair (Langhoff et al., NASA Ames): identical titles, authors, affiliations, abstract and reference count, two issues, no notice | MEDIUM |
| NASA-IMG-001/008 | NO ISSUE FOUND | 826 NASA image thumbnails hashed, ~256,000 pairs compared, 52 candidate pairs → 0 unexplained | MEDIUM |
| NASA-IMG-004/5/6 | DISPROVEN | Blue Marble "same clouds", Pluto "composites", Apollo "studio" photo — all disclosed or captioned by NASA | HIGH |
| NASA-IMG-007 | SUPPORTED | PDS labels carry instrument, millisecond timing, exposure, checksum; images.nasa.gov metadata does not | HIGH |
| NASA-NUM-001 | NO ISSUE FOUND | GISTEMP annual and seasonal columns reproduce from published monthly values (to 0.01 °C rounding) | HIGH |
| NASA-NUM-002 | SUPPORTED | GISTEMP revised 876 of 1,685 overlapping monthly cells since 2020 (max 0.05 °C); trend unchanged (+0.0005 °C/decade) | MEDIUM |
| NASA-NUM-003/005 | CONFIRMED | data.nasa.gov CKAN: 567/600 records expose no resources; 133/320 resources mislabelled; 8/320 links dead | MEDIUM |
| NASA-HIS-001/002 | DISPROVEN / CONFIRMED | 2/16 sampled URLs are 404 (portal migration, datasets still live); 2 legacy redirects land on non-equivalent pages | HIGH / MEDIUM |

## What this means

1. **The literature is clean at the level anyone has documented.** 16 retracted items (15 from the
   OpenAlex centre union + 1 from Retraction Watch) against a
   corpus of 491,327 works summed across the 13 NASA institution records in OpenAlex (with overlap:
   HQ 35,022; GSFC 105,333; JPL 106,365; GISS 6,597; Ames 58,157; LaRC 56,033; GRC 49,450; MSFC
   31,533; JSC 29,975; KSC 6,208; AFRC 3,511; SSC 2,014; NAI 1,129). All 15 carry a Crossref
   retraction or withdrawal relation (re-checked 2026-12-31). No notice read during the audit alleges
   fabrication or falsification. The authors of the 2025 *Science* retraction were expressly cleared
   of deliberate fraud by the editors.
2. **The one serious case is a bibliographic-integrity failure, not a data problem.** The 2026 JFM
   retraction says a substantial number of cited sources could not be located in the journals,
   volumes or pages given. The notice records that the authors agree and makes no finding of intent.
3. **The unresolved duplicate-publication pair is the strongest open lead.** Two J. Chem. Phys.
   papers by Langhoff, Bauschlicher, Rendell and Komornicki (NASA Ames) carry identical titles,
   identical author lists in identical order, identical affiliations and the same reference count
   (32), in two issues of the same volume three months apart in 1990. Neither DOI carries any
   correction, erratum or retraction relation, and no external notice was located. Records alone
   cannot separate dual submission from a publisher deposit error; that is why the finding is
   SUPPORTED and the cause UNRESOLVED. A second Langhoff pair (1987/1989, same title) has different
   reference counts (50 vs 28), which implies different texts and weakens it to UNRESOLVED.
4. **Image reuse exists and is disclosed.** The 2002 Blue Marble contains cloned cloud banks — NASA's
   own 2011 blog post by the image's creator says so ("They are."). That single sentence dissolves
   the most-repeated "NASA photoshops" claim while confirming the narrow factual one.
5. **Dataset revisions are real, documented, and do not flatter the trend.** Comparing the archived
   June 2020 GISTEMP table with the current one, 637 of 876 changed cells moved *down* and 239 moved
   *up*; the 1880–2019 trend moved from 0.07453 to 0.07507 °C/decade. GISS documents that the tables
   are regenerated monthly with late reports and corrections.
6. **The weakest link is the catalogue, not the science.** data.nasa.gov (CKAN) exposes 567/600 sampled
   records with zero resources, null file sizes, null `modified` in the CKAN field, and 133/320
   resources labelled `BIN` while pointing at HTML pages. That is a discoverability and reproducibility
   problem for anyone trying to reuse NASA data.

## False positives, honestly accounted

Every automated screen produced false positives and they are published here in full: 17 of 33
candidate pairs in the 120-image sample were low-information hash collisions (a bright disc on
black); 4 pairs were checked by eye and three were unrelated bodies; 7 of 9 duplicate-title hits were
explained by markers title similarity cannot see (meeting abstracts, a 1-page discussion, an erratum
pair, ". II" sequels); and 3 of the 20 most-cited works attributed to NASA in OpenAlex have no
plausible NASA authorship. **Automated detection is not evidence.**

## Limitations that matter most

- Single-host network access: NTRS (`ntrs.nasa.gov`) was unreachable by both API and browser, so NASA
  grey literature — technical reports, contractor reports — is effectively unsampled.
- Samples are defined convenience samples (documented denominators), never random samples of NASA
  output. No rate here generalises to "NASA papers" or "NASA data".
- OpenAlex's shared daily budget cut the NASA-ROR duplicate scan to 200 of 30,600 works.
- Retraction depth is uneven: all 15 records were located and all 15 carry a Crossref
  retraction/withdrawal relation, but notice text was read for only a subset (4 read in full, 1
  partially).
- Nothing here is a finding against any individual. The register records system-level and
  record-level observations, and the two duplicate pairs are flagged for human inspection of the
  physical issues.

## Next

See `NEXT_STEPS.md` for the queued checks (NTRS sweep from a host that can reach it, full-text
comparison of the Langhoff pairs, NASA OIG research-misconduct adjudications, Retraction Watch
cross-check, an independent re-run of the image scan with a second hash).
