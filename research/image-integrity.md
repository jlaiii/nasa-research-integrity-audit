# Image integrity

**Lead pipeline + Team B. Date of work: 2026-12-31.** Register entries: NASA-IMG-001 … NASA-IMG-008.

## 1. What was run

Two independent scans of the NASA Image and Video Library (`images-api.nasa.gov`), using different
query sets and different similarity measures:

| Scan | Records | Pairs compared | Candidates | Unexplained |
|---|---|---|---|---|
| Lead (scripts/detect_duplicate_images.py) | 706 (15 fixed queries) | 248,865 | 19 at hamming ≤ 6 on both a 64-bit dhash and a 64-bit ahash | **0** |
| Team B (team-work/team-b/image_hash_scan.py) | 120 (6 queries) | 7,140 | 33 (loose threshold), 4 near-identical (32×32 RMSD < 0.06) | **0** |

Total: 826 thumbnails hashed, ~256,000 pairs compared. Both scans used cached thumbnails so the
experiment is re-runnable offline.

## 2. The 19 candidates, classified

Every candidate pair was classified from its own captions. They fall into four groups, none of them
an anomaly:

| # | Class | Pairs | Example | Verdict |
|---|---|---|---|---|
| 1 | Documented false-colour variant of one observation | 2 | PIA16440 / PIA16441 "Spirit Mars Rover in McMurdo Panorama" and "… False Color" | NO ISSUE |
| 2 | Annotated variant | 1 | PIA22312 "Curiosity is Ready for Clay (Highlighted)" / PIA22313 | NO ISSUE |
| 3 | Base image reused inside a declared composite | 3 | Hubble Crab Nebula PIA03606 embedded in PIA17563 (Herschel + Hubble) and PIA21474 (five observatories) | NO ISSUE |
| 4 | Same dataset or illustration series, different derived product | 6 | three GRAIL gravity map products; two Voyager heliosphere illustrations; two Jupiter frames from one session | NO ISSUE |
| 5 | Two records, byte-identical thumbnail | 1 | SSC-20120804-S01459SE / …V | NO ISSUE (duplicate record) |
| 6 | Logo colour variants | 1 | Artemis logo RGB vs Black | NO ISSUE |
| 7 | Identical re-host under a different record | 1 | PIA03606 (JPL 2005) vs GSFC_20171208_Archive_e002159 (GSFC 2017) | NO ISSUE, noted in §3 |
| 8 | Hash collision from low-information frames | 4 | Jupiter vs Rhea; Saturn ring arc vs ISS Earth photo; Artemis logo vs an SDO eclipse; Mars "Tharsis" vs "Elysium" | DISPROVEN (false positive) |
| | **Total** | **19** | | **0 unexplained** |

## 3. The re-host that is real, and harmless

`PIA03606` ("Most Detailed Image of the Crab Nebula", JPL, 2005-12-01, assembled from 24 Hubble
exposures) and `GSFC_20171208_Archive_e002159` ("Crab Nebula", GSFC, 2017-12-08) return **dhash
distance 0 and ahash distance 0** — the same picture — while their thumbnail bytes differ (different
JPEG encoding) and their captions differ. This is legitimate re-hosting under NASA's media guidelines
[S1][S15]; it matters only because a person deduplicating by caption or date would count it twice.

## 4. False-positive mechanism (published so it can be checked)

An 8×8 perceptual hash discards spatial detail. When both frames are a single bright object on a black
field — Saturn, Mars, Jupiter, a launch plume, a logo, an eclipse — the hashes collide. Four such pairs
were put into one montage and inspected directly (`screenshots/image_pairs_montage_1.png`):

- PIA01590 "Tharsis" and PIA01591 "Elysium": two different faces of Mars from one 1999 Hubble session.
- PIA09231 "Jupiter Ahoy!" and PIA11512 "Sun-bleached Rhea": Jupiter and a cratered moon — unrelated.
- PIA06610 "Saturn at a Tilt" and iss036e033491 "Earth Observation": unrelated.
- Artemis logo and GSFC_20171208_Archive_e000128 "Earth Eclipses the Sun": unrelated.

Team B independently found the same mechanism: 17 of its 33 candidates were "hash_collision_low_info".
**Any hash-only pipeline on planetary imagery will produce false "duplicate" allegations; this is the
reason the audit treats hash output as leads only.**

## 5. The widely circulated image claims, tested against NASA's own captions

| Claim | Primary artifact | What NASA says | Verdict |
|---|---|---|---|
| "NASA reused the same clouds in the Blue Marble" | NASA Earth Observatory, "Crafting the Blue Marble", 2011-10-06, by the image's creator [S16] | "In the existing cloud map some people have noticed a few repeating features that appear photoshopped. **They are.** There are gaps between orbits near the equator, and there's no way to fill them with real data." | Narrow claim SUPPORTED; implied hoax **DISPROVEN** |
| "Pluto images are composites passed off as single photos" | NASA "Pluto and Charon in Natural Color", 2015-07-24 [S17] | "a composite of natural-color images … Images from the Long Range Reconnaissance Imager (LORRI) were combined with color data from the Ralph instrument" | **DISPROVEN** |
| "Apollo photo shows a studio ceiling" | NASA Image Library PIA24297 and siblings S69-32245 | "a two-and-a-half-hour lunar surface simulation training exercise … Apr. 18, 1969, in Building 9 at the Manned Spacecraft Center in Houston" | **DISPROVEN** |

The Blue Marble post also discloses sea-ice substitution, chlorophyll-derived ocean colour, Antarctica
pasted in from another dataset, and "a weird streak in the clouds near Greenland that's entirely due to
an error on my part" [S16]. This is what disclosure looks like.

## 6. Provenance: PDS labels vs the Image Library

A PDS3 label for an MRO Context Camera product carries `INSTRUMENT_NAME`, `START_TIME`/`STOP_TIME` to
0.001 s, `LINE_EXPOSURE_DURATION`, `DATA_SET_ID` and `CHECKSUM` [S18]. The images-api search response
carries `nasa_id`, `title`, `center`, `date_created`, `description`, `album` and asset links — and the
asset endpoint returns only orig/thumb/metadata.json, with no checksum field [S14][S36].

In the 120-record sample: 62 records had `date_created` at `T00:00:00Z` (day-level), and 9 had a
`date_created` year that does not appear anywhere in their own description — PIA24297 is dated
2020-12-22 for a 1969 photograph. **`date_created` is a catalogue date, not a capture time.** Provenance
strength differs structurally between the two systems; it is not an integrity failure, but an
images.nasa.gov file cannot be verified against a distributed original.

## 7. Limitations

- Thumbnails, not full-resolution assets, were compared; two records could share an original with
  different thumbnails.
- Only 4 of 33 Team-B candidates were visually inspected; the rest were classified on RMSD.
- The samples are 826 records from 21 queries, not a random sample of a library with millions of assets.
- No captions were compared across time (no revision history for caption edits).
- Hash similarity cannot detect a heavily re-cropped or re-composited reuse.
