# Team B — Documented Reuse/Manipulation Claims and Provenance Checks

**Audit:** Independent evidence-based integrity audit of NASA public imagery
**Team:** B (documented cases + NASA image-library provenance)
**Working date:** 2026-12-31 (all fetches performed 2026-12-31 UTC)
**Files:** `report.md`, `image_metadata.jsonl`, `image_hash_scan.py`, `hash_pairs.json`, `pair_check.png`, `ctx_head.txt`

## Scope and method

Three allegations were tested against primary NASA pages. For each, the NASA caption was read verbatim and checked for whether it discloses compositing, rendering or non-natural colour. I then ran a duplicate-reuse scan of the NASA Image Library API (`https://images-api.nasa.gov/search`) over six queries (apollo 11, mars rover, hubble, earth from space, saturn, artemis), 20 records each (120 total), hashing every thumbnail with a self-implemented PIL 64-bit average hash and difference hash plus a 32×32 grayscale RMS distance (`pix_rmsd`). Finally, one PDS3 label was pulled from the PDS Imaging Node and compared field-by-field with images.nasa.gov metadata.

A claim can be true ("the picture is a composite") while the implied accusation ("NASA passed it off as a single photograph") is false; those are separated below. Nothing here characterises any person or organisation as fraudulent.

---

## 1. "NASA reused the same clouds in different places" — Blue Marble 2002

**Claim tested:** the 2002 "Blue Marble" global image contains duplicated cloud patterns, proof that NASA fabricated the picture.

**Primary artifact:** NASA Earth Observatory blog, *Crafting the Blue Marble*, 6 October 2011, written by Robert Simmon, the image's creator — `https://science.nasa.gov/blogs/earth-matters/2011/10/06/crafting-the-blue-marble/`. Accessed 2026-12-31.

Verbatim from the post:

> "In the existing cloud map some people have noticed a few repeating features that appear photoshopped. They are. There are gaps between orbits near the equator, and there's no way to fill them with real data."

The post adds that the source was "about 10,000 satellite scenes … collected over 100 days" and that the cloud layer was "a map of clouds stitched together from 200 satellite scenes".

**Verdict on the narrow factual claim (duplication): SUPPORTED (confidence: high).** The creator states on NASA's website that repeated cloud features exist and are deliberate.
**Verdict on the implied accusation (hidden manipulation / hoax): DISPROVEN (confidence: high).** The duplication was published by NASA in 2011, with the technical reason given.

**Benign alternative and whether ruled out:** The benign explanation — manual cloning to fill polar-orbiting gaps near the equator — is the admitted and documented method, not a hypothesis; the post also admits sea-ice replacement, chlorophyll-derived ocean colour, and Antarctica "pasted into the original from a different dataset". Full Fact's fact check of the same claims (`https://live.fullfact.org/online/NASA-photoshopped-apollo-false/`) reaches the same conclusion.

---

## 2. "2015 Pluto images are composites presented as single photographs"

**Claim tested:** New Horizons Pluto images are stitched/colloured composites passed off as single camera frames.

**Primary artifacts:**

(a) NASA, *Pluto and Charon in Natural Color*, published 24 July 2015 — `https://www.nasa.gov/image-article/pluto-charon-natural-color/`. Accessed 2026-12-31. Verbatim:

> "Pluto and Charon are shown in a composite of natural-color images from New Horizons. Images from the Long Range Reconnaissance Imager (LORRI) were combined with color data from the Ralph instrument to produce these views, which portray Pluto and Charon as an observer riding on the spacecraft would see them."

and, further in the same caption:

> "The image was made with the blue, red, and near-infrared color filters of Ralph's Multicolor Visible Imaging Camera, and shows colors that are similar, but not identical, to what would be seen with the human eye."

(b) NASA, *A Blue Farewell*, 22 February 2023, image from the 14 July 2015 encounter — `https://www.nasa.gov/image-article/blue-farewell/`. Verbatim:

> "Shown in approximate true color, the picture was constructed from a mosaic of six black-and-white images from the Long Range Reconnaissance Imager, with color added from a lower resolution Ralph/Multispectral Visible Imaging Camera color image."

(c) NASA Science, *New Details on Pluto* (PIA19705) — `https://science.nasa.gov/image-detail/amf-pia19705/`. Verbatim:

> "Three consecutive images were combined and sharpened, using a process called deconvolution, to create this view. Deconvolution enhances real detail but can also generate spurious features, including the bright edge seen on the upper and left margins of the disk (though the bright margin on the bottom of the disk is real)."

**Verdict: DISPROVEN, in the form "NASA presents these as single unprocessed frames" (confidence: high).** All three pages disclose combination, sharpening or added colour in the caption text itself, so the concealment claim fails on the primary record. NASA's `Pluto in Enhanced Color` APOD repost (31 August 2015, `https://science.nasa.gov/image-article/apod-2015-august-31-pluto-in-enhanced-color/`) likewise says data "have been digitally combined to give an enhanced view".

**Benign alternative:** Standard planetary-imaging practice — panchromatic high-resolution camera (LORRI) provides detail, lower-resolution colour camera (Ralph/MVIC) supplies chroma. Loss of caption text when images are re-shared by third parties is a plausible origin of the claim; I did not trace any specific viral post to a stripped NASA page, so that causal link remains UNRESOLVED.

---

## 3. Apollo "studio" photo with a visible ceiling / ceiling in a Moon photo

**Claim tested:** a photograph of Armstrong and Aldrin in suits with a ceiling or backdrop visible proves the Apollo 11 landing was staged.

**Primary artifacts:** The photograph in question is from the Apollo 11 *training* series, not the lunar surface. The NASA Image Library record PIA24297, *Armstrong and Rock Box* (date_created 2020-12-22, `https://images-api.nasa.gov/search?q=Armstrong%20and%20Rock%20Box`), carries the caption:

> "Apollo 11 commander Neil Armstrong works with an Apollo Lunar Sample Return Container during a two-and-a-half-hour lunar surface simulation training exercise. The image was taken on Apr. 18, 1969, in Building 9 at the Manned Spacecraft Center in Houston, Texas."

Sibling records in the same series are equally explicit. S69-32245 (NASA Image Library, date_created 1969-04-22, title *Apollo 11 crewmembers participates in simulation of moon's surface*) reads:

> "Two members of the Apollo 11 lunar landing mission participate in a simulation of deploying and using lunar tools on the surface of the moon during a training exercise in bldg 9 on April 22, 1969."

S69-32233, S69-32240, S69-32243 and S69-32247 in the same pull repeat "training exercise in Building 9" and a Lunar Module mock-up is named in S69-32240.

**Verdict: DISPROVEN (confidence: high).** NASA captions the frame as a pre-mission simulation on Earth, in Building 9, months before the July 1969 landing; it was never captioned as a lunar-surface photograph. The claim depends on detaching an archival training image from its caption. This matches the Snopes fact check of 26 July 2022 (`https://www.snopes.com/fact-check/photo-moon-landing-staged/`), which quotes the NASA caption for image s69-32249 and rates the claim False.

**Benign alternative:** The image is genuinely what NASA says it is — an Earth-based training exercise. Ruled out: staging-as-lunar-surface.

**Sub-claim — non-parallel shadows.** Royal Museums Greenwich (`https://www.rmg.co.uk/stories/space-astronomy/moon-landing-conspiracy-theories-debunked`) attributes divergent shadows to perspective projection, quoting Prof. Ojha: "because of perspective, parallel lines appear to be non-parallel". Verdict: DISPROVEN as evidence of studio lighting (confidence: medium-high; no NASA-published shadow analysis was located).

**Note on a 2026 variant:** Lead Stories (April 2026) and AFP Fact Check (8 April 2026) report that an "Artemis II" Earth image with Apollo 8 cloud patterns is AI-generated, not a NASA product. I read only search-result summaries of these pages, so this is a lead, not a verified finding.

---

## 4. Duplicate-reuse scan of images.nasa.gov (120 records)

**Sample:** 120 unique `nasa_id` records (20 each for queries apollo 11, mars rover, hubble, earth from space, saturn, artemis). 120/120 thumbnails downloaded and hashed; 0 fetch or hash errors. Metadata saved to `image_metadata.jsonl`. Centres: JPL 58, HQ 24, JSC 22, KSC 11, GSFC 2, MSFC 2, STScI 1.

**Findings:**

- **Byte-identical thumbnails across different `nasa_id`: 0.** No pair shared a byte length and image dimensions consistent with a byte copy.
- **Candidate near-duplicate pairs:** 33 pairs met a loose threshold (dhash ≤ 10, ahash ≤ 6, or 32×32 RMSD < 0.10), then classified by RMSD; the strongest were inspected visually (`pair_check.png`).
  - **near_identical (RMSD < 0.06): 4 pairs.** None is a duplicate. PIA01590 / PIA01591 (both 1999-08-23, JPL, 15 s apart) are Hubble Mars images labelled "Tharsis" and "Elysium"; inspection shows different surface markings (different hemispheres, same session). Three Artemis II pairs are burst frames of one launch or one rollout, with visibly different plume/smoke and different titles.
  - **similar (0.06 ≤ RMSD < 0.12): 12 pairs.** Logo colour variants (Artemis Logo Color vs Black), same-event frames, cross-mission collisions.
  - **hash_collision_low_info (RMSD ≥ 0.12): 17 pairs.** Mostly round bright objects on black (Saturn, Mars, Earth limb) and dark rocket plumes — the false positives expected from 8×8 hashes, which discard spatial detail.
- **Duplicate classification counts (n = 120):** same image in multiple albums = 0; same-event different frame = 4 (benign); re-upload with different caption = 0; unexplained = 0.
- **Metadata conflicts among near-identical images:** none of the 4 pairs had conflicting `date_created` (same event) or `center`; PIA01590/PIA01591 share date and caption style.

**Because "disk on black" geometry dominates planetary and launch thumbnails, a hash-only pipeline would have produced four false "duplicate" allegations in 120 records.** **Verdict: NO ISSUE FOUND for duplicate reuse in this sample (confidence: high for the 120 records; the sample does not speak to the whole library).**

---

## 5. Provenance strength: PDS label vs. images.nasa.gov metadata

**PDS primary artifact:** PDS3 label embedded in the first record of the MRO Context Camera EDR volume (`https://planetarydata.jpl.nasa.gov/img/data/mro/ctx/mrox_0001/data/CRU_000001_9999_XN_99N999W.IMG`, header saved as `ctx_head.txt`, fetched 2026-12-31):

```
PDS_VERSION_ID = PDS3
INSTRUMENT_NAME = "CONTEXT CAMERA"      INSTRUMENT_ID = CTX
SPACECRAFT_NAME = MARS_RECONNAISSANCE_ORBITER
TARGET_NAME = SPACE   ORBIT_NUMBER = -4242
DATA_SET_ID = "MRO-M-CTX-2-EDR-L0-V1.0"
PRODUCT_ID = "CRU_000001_9999_XN_99N999W"
START_TIME = 2005-08-30T15:40:21.549
STOP_TIME  = 2005-08-30T15:40:31.789
LINE_EXPOSURE_DURATION = 10.000 <MSEC>
PRODUCT_CREATION_TIME = 2007-05-17T18:23:41
CHECKSUM = 16#0E3437B7#
RATIONALE_DESC = "Instrument checkout image of space"
```

The JunoCam EDR/RDR SIS (`https://planetarydata.jpl.nasa.gov/img/data/juno/JNOJNC_0001/DOCUMENT/JUNO_JNC_EDR_RDR_DPSIS.HTM`) documents the standard imaging keywords `START_TIME`, `STOP_TIME`, `EXPOSURE_DURATION`, `FILTER_NAME`, `MD5_CHECKSUM`, and PDS API records carry `ops:Data_File_Info.ops:md5_checksum`, `ops:Label_File_Info.ops:md5_checksum` and a `label_url`. PDS products therefore carry instrument, target, millisecond start/stop, exposure, filter/wavelength, spacecraft clock, orbit, dataset/version IDs and file checksums.

**What images.nasa.gov exposes per record:** `nasa_id`, `title`, `center`, `date_created`, `description`, `album`, `photographer`/`secondary_creator`, plus thumbnail and asset links. It has no instrument, exposure, filter, observation start/stop, spacecraft clock, orbit, dataset version, or file checksum in the search response.

**Citable finding — provenance strength differs structurally, not cosmetically:**
1. **Time resolution.** 62 of 120 NASA Image Library records carry `date_created` ending in `T00:00:00Z` (midnight), i.e. day-level at best. PDS CTX gives start and stop to 0.001 s.
2. **Acquisition vs. publication date.** `date_created` is not reliably the capture time. PIA24297 has `date_created` 2020-12-22 for a photograph taken 18 April 1969. S69-32240 has `date_created` 1969-04-09 while its own description says "(22 April 1969)"; S69-32233 has 1969-04-29 with the same 22 April description date. In the sample, 9 of 120 records have a `date_created` year that does not appear anywhere in their description — a metadata-quality weakness, not manipulation, consistent with catalogue dates stored in a capture-date field.
3. **No per-file checksum.** NASA Image Library records cannot be used to verify that a downloaded file is the distributed original; PDS labels carry a checksum and (in PDS4) separate MD5 values for label and data object.
4. **No instrument or processing chain.** A user cannot tell whether an image is raw, calibrated, a mosaic, or artist-rendered — disclosure depends entirely on free-text `description`, which is where the Pluto and Blue Marble disclosures live. When captions are truncated or images are re-shared, provenance is lost. (My pull truncated descriptions at 2,000 characters.)

**Verdict: SUPPORTED, at high confidence, that PDS labels are materially stronger provenance than images.nasa.gov records.** Both depend on curatorial practice.

---

## 6. What could not be verified

- **The specific Apollo frame `s69-32249`** cited by Snopes returned 0 results from images.nasa.gov on 2026-12-31 (queries `s69-32249`, `32249`). Its caption was therefore taken from Snopes' quotation, corroborated by sibling NASA records S69-32245/PIA24297. No NASA-hosted page for that exact frame was located.
- **PDS search API syntax.** `q=pluto` and `keywords=pluto` returned HTTP 400 (`UnparsableQParamException`); only `q=title like "..."` worked. The PDS API records inspected were an occultation spectrum and a photometry cube, so the PDS4 imaging field set rests on the SIS and API properties rather than a Mars 2020 raw label I pulled. The PDS3 CTX label above is a genuine primary artifact.
- **No full-text extraction** of the 2026 Artemis II fact checks or the RMG article; search-result summaries only.
- **No visual inspection of all 33 candidate pairs**; the 4 near-identical pairs were inspected (`pair_check.png`), the rest classified by RMSD. Hash distances alone cannot exclude a heavily re-cropped duplicate.
- **No byte-level comparison of full-resolution assets**, only thumbnails; two records could share a full-resolution original with different thumbnails.
- **No verification that PDS checksums match the files** (I fetched a header range, not the full image), and no revision history to detect caption edits after publication.

## 7. Bottom line

Documented reuse exists and is documented: the 2002 Blue Marble contains cloned cloud banks, and the creator said so on NASA's site in 2011. Documented compositing exists and is disclosed: 2015 Pluto images are described as LORRI detail combined with Ralph colour, or as six-frame mosaics. The "ceiling in the Moon photo" claim fails against NASA captions placing the frame in Building 9 in April 1969. In 120 Image Library records I found no duplicate reuse and no unexplained near-identical pair. Provenance is materially stronger in PDS labels (instrument, millisecond start/stop, exposure, checksum) than in images.nasa.gov metadata (day-level, sometimes publication-date, no checksum, no instrument).
