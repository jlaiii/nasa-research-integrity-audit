# Team F — Scientific Context: Legitimate-Explanation Library

**Purpose.** So the audit's false-positive section is authoritative: each entry pairs a phenomenon other teams
may flag with a documented, benign explanation and a primary source. Nothing here accuses anyone; an explanation
that applies removes the *anomaly*, not the need to check the underlying data.

**Method.** Sources located 2026-12-31 and read directly (web extraction; PDFs via `pdftotext`). Quotes are
verbatim from saved page/PDF text unless marked paraphrase. Pages without a publication date are marked
"undated; accessed 2026-12-31". Saved copies are in `team-work/team-f/sources/`.

**Counts.** 26 entries, 10 categories; **26/26 carry a direct primary URL** (NASA, JPL/Caltech, USGS, NIST,
NCI/NIH, PDS). Four entries rely on an undated page (HiRISE FAQ, USGS Collection 2 FAQ, NASA media guidelines,
PDS handbook).

---

## 1. Catalogue

| # | Cat. | Phenomenon | Benign explanation | Source (URL · date) | Quote / paraphrase | Auditor implication |
|---|------|-----------|--------------------|---------------------|---------------------|---------------------|
| E1 | 1 | Mars is grey or "false colour" | HiRISE filters fall outside human vision; RGB is a mapping | https://hirise.lpl.arizona.edu/faq/ · undated; accessed 2026-12-31 | "'False' color means that the color you see in HiRISE images is not the 'true' color human eyes would see on Mars… false color imagery is extremely valuable because it illuminates the distinction between different materials and textures." | Ask which filters map to R/G/B; no "true colour" Mars is expected. |
| E2 | 1 | Pluto looks vivid | Enhanced-colour product, declared | https://science.nasa.gov/image-article/apod-2015-august-31-pluto-in-enhanced-color/ · 2015-08-31 | "Color data and images … have been digitally combined to give an enhanced view of this ancient world" | "Enhanced colour" is a declared processing choice; check the caption. |
| E3 | 1 | Titan in garish false colour | Three wavelengths (938, 889, 420 nm) mapped to channels to separate surface from haze | https://science.nasa.gov/resource/cassinis-view-of-titan-false-color-composite/ · undated; accessed 2026-12-31 | "combining two infrared images (taken at 938 and 889 nanometers) with a visible light image (taken at 420 nanometers). Green represents areas where Cassini is able to see down to the surface…" | Colour is channel assignment, not perceived colour. |
| E4 | 1/2 | Pillars differ between releases | Different instruments/bands; 2022 image fuses two cameras | https://science.nasa.gov/asset/webb/pillars-of-creation-nircam-and-miri-composite-image/ · 2022-11-30 | "Webb's near-infrared image was fused with its mid-infrared image, setting this star-forming region ablaze with new details." | "Same object, different look" needs matching instrument, filter and compositing. |
| E5 | 2 | Global "true colour" view looks like one photo | Multi-date composite built to remove clouds | https://science.nasa.gov/earth/earth-observatory/the-blue-marble-true-color-global-imagery-at-1km-resolution/ · undated; accessed 2026-12-31 | "based on surface observations collected from June through September 2001 and combined, or composited, every eight days to compensate for clouds" | Ask if a "single frame" is a mosaic; Blue Marble is openly composited. |
| E6 | 2 | Spacecraft picture has impossible geometry | Artist's concept, labelled and credited | https://www.jpl.nasa.gov/images/pia26601-young-exoplanet-artists-concept/ · 2025-04-24; credit "NASA/JPL-Caltech/R. Hurt, K. Miller (Caltech/IPAC)" | Title: "Young Exoplanet (Artist's Concept)"; "Artist's concept of a young, newly discovered planet…" | If the label is present it is illustration; its absence is the anomaly. |
| E7 | 3 | Pillars 1995 vs 2014 differ | Different cameras, higher resolution, wider vista | https://science.nasa.gov/asset/hubble/eagle-nebula-pillars-of-creation/ · undated; accessed 2026-12-31 | "imaged them in 1995 using the Wide-Field Planetary Camera 2. The features were observed again in late 2014 with … the Wide Field Camera 3." | Version differences track instrument generations. |
| E8 | 3 | Pillars visible vs infrared look unrelated | Element-to-colour mapping in visible; near-IR filters isolate different material | https://science.nasa.gov/missions/hubble/hubble-goes-high-def-to-revisit-the-iconic-pillars-of-creation/ · 2015-01-05 | "In the visible-light image, oxygen is represented in blue, sulfur in orange, and hydrogen and nitrogen in green." | Visible and IR frames are not expected to match. |
| E9 | 4 | Amazon "greened" in dry season | Seasonal sun–sensor geometry; much of the signal was an artefact | https://science.nasa.gov/earth/earth-observatory/seasonal-amazon-greening-may-be-a-satellite-effect-83048/ · 2014-02-07 | "During the dry season, the Sun slowly moves into position behind the satellite… The seasonal change in greenness has nothing to do with how forests are changing." | Before/after pairs need matched acquisition dates and solar geometry. |
| E10 | 5 | Diagonal gaps in Landsat 7 scenes | Scan Line Corrector failed 2003-05-31; gaps documented | https://www.usgs.gov/faqs/what-landsat-7-etm-slc-data · page shows March 13, 2008 | "Landsat 7 ETM+ SLC-off refers to all Landsat 7 images collected after May 31, 2003, when the Scan Line Corrector (SLC) failed. These products have data gaps but are still useful…" | Gaps are a dated instrument failure; check the post-2003 pattern. |
| E11 | 5 | MODIS values at dead detectors look real | Early Collections interpolated across dead detectors; Collection 6 inserted fill values | https://mcst.gsfc.nasa.gov/time-dependent-list-non-functional-or-noisy-detector · undated; accessed 2026-12-31 | "interpolated values are often treated as actual retrieved values from the sensor… Collection 6 will not fill the pixels of inoperable detectors using interpolation. Instead an explicit fill value will be inserted" | Interpolation-era products are documented and superseded; check QA and Collection. |
| E12 | 5 | Algorithmic "gap-filling" yields plausible pixels | Published NASA methods area; MODIS interpolation is precedent that this is disclosed | https://ntrs.nasa.gov/citations/20260000310 · NTRS record (page blocked; title only — see Limitations) | Title: "Self-Supervised Deep Learning for Spatial Gap Filling and Intra-hourly Prediction of High Resolution TEMPO Remote Sensing Data" | Treat filled pixels as estimates; ask for the fill mask/QA flag. |
| E13 | 5 | Surface reflectance differs from "what is there" | Products are atmospherically corrected by design | https://www.earthdata.nasa.gov/topics/land-surface/reflectance/data-access-tools · undated; accessed 2026-12-31 | "an estimate of the surface spectral reflectance as it would be measured at ground level in the absence of atmospheric scattering or absorption." | Compare like products and versions. |
| E14 | 5 | SAR looks grainy | Speckle is a recognised SAR property; filtering is standard preprocessing | https://www.earthdata.nasa.gov/learn/earth-observation-data-basics/sar · undated; accessed 2026-12-31 | Page has a "Resolution and Speckle" section; preprocessing includes "multilooking, speckle filtering, and terrain correction" | Grain is expected; ask whether filtering was applied. |
| E15 | 5 | Black boxes in a planetary image | Transmission data gaps | https://hirise.lpl.arizona.edu/faq/ · undated; accessed 2026-12-31 | "These are known as data gaps. They are caused by interruptions in the data stream during transmission." | Rectangular gaps are transmission, not redaction. |
| E16 | 6 | A station's record changes value | Homogeneity corrections for non-climatic discontinuities | https://data.giss.nasa.gov/gistemp/faq/ · undated; accessed 2026-12-31 | "these differences are dominated by the inclusion of appropriate homogeneity corrections for non-climatic discontinuities… substantial for some stations and regions, but … small in the global means." | Large local, small global, is expected; ask which adjustment/version. |
| E17 | 6 | Landsat values change between releases | Archive-wide reprocessing | https://www.usgs.gov/faqs/what-updates-were-made-landsat-collection-2 · undated; accessed 2026-12-31 | "Landsat Collection 2 marks the second major reprocessing event of the USGS Landsat archive." | Planned reprocessing with change documentation; compare like Collections. |
| E18 | 6 | MODIS disagrees across years | Whole-mission reprocessing into Collections; bug fixes disclosed | https://atmosphere-imager.gsfc.nasa.gov/faqs · undated; accessed 2026-12-31 | "When new & improved science algorithms are developed, the entire MODIS dataset (from launch) is reprocessed and then tagged & distributed as a new 'Collection'… sometimes a bug is found… noted on the Data Issues page" | Collection number is in the filename; cross-Collection gaps are algorithm versions. |
| E19 | 7 | Same photo on several NASA pages | NASA content generally not copyrighted in the US; reuse permitted | https://www.nasa.gov/nasa-brand-center/images-and-media/ · undated; accessed 2026-12-31 | "NASA content … generally are not subject to copyright in the United States. You may use this material for educational or informational purposes, including photo collections, public exhibits, … and Internet Web pages." | Deduplicate by image id, not URL; repetition is not corroboration. |
| E20 | 7 | Credit lines vary | JPL permits use; default credit "Courtesy NASA/JPL-Caltech"; no per-image permissions | https://www.jpl.nasa.gov/jpl-image-use-policy/ · undated; accessed 2026-12-31 | "images and video on JPL public web sites … may be used for any purpose without prior permission"; "the credit line should be 'Courtesy NASA/JPL-Caltech.'" | Varying credit text is not an authorship dispute. |
| E21 | 8 | A small area shows a cluster | Some clustering occurs by chance | NCI Cancer Clusters fact sheet, https://www.govinfo.gov/content/pkg/GOVPUB-HE20_3000-PURL-LPS99977/pdf/GOVPUB-HE20_3000-PURL-LPS99977.pdf · 2006-10-05 | "Some amount of clustering may occur simply by chance." | Ask expected count; was the area chosen after seeing data? |
| E22 | 8 | "Significant" result from many comparisons | p-values are not a substitute for reasoning | ASA statement, https://www.amstat.org/asa/files/pdfs/p-valuestatement.pdf · 2016-03-07 | Principle 3: "Scientific conclusions … should not be based only on whether a p-value passes a specific threshold." Principle 5: "A p-value … does not measure the size of an effect or the importance of a result." | "Looks random" is not a test; ask for the model, comparisons and selection rule. |
| E23 | 8 | Tables don't reconstruct exactly | Unit conversion and rounding change last digits | https://www.nist.gov/pml/owm/metric-si/unit-conversion · updated 2026-02-06 | "Unit conversion is a multi-step process that involves multiplication or division by a numerical factor, selection of the correct number of significant digits, and rounding." | Recompute from unrounded values. |
| E24 | 9 | Standards for NASA staff and grantees | Policy directive defines integrity, misconduct categories | NPD 1920.1A, https://nodis3.gsfc.nasa.gov/displayDir.cfm?t=NPD&c=1920&s=1 · effective 2023-12-06 | "proposing, selecting, performing, reviewing research, or reporting research results free of fabrication, falsification, or plagiarism." | This is the standard; documented processing is not misconduct. |
| E25 | 9 | A product vanishes from a portal | Formal retirement with notice and successor DOIs | https://www.earthdata.nasa.gov/data/alerts-outages/decommissioning-ecostress-version-1-data-products · 2025-08-28 | "scheduled to be decommissioned on September 30, 2025" (ECOSTRESS Version 1 products, versioned DOIs listed) | Check DAAC alerts and DOIs before inferring concealment. |
| E26 | 10 | images.nasa.gov lacks checksums PDS has | Different systems: engagement library vs archive with mandatory MD5 per file | PDS4 Data Provider's Handbook v1.12.0, https://pds.nasa.gov/datastandards/documents/dph/v1/PDS4_DataProvidersHandbook_1.12.0.pdf · undated; accessed 2026-12-31 | "an MD5 checksum be provided for each file transferred (PDS Policy on Use of Checksums, PDS Policies page, https://pds.nasa.gov/policy/)." | Missing checksums are a platform property; request the PDS product. |

**Live check supporting E26.** On 2026-12-31, `GET https://images-api.nasa.gov/asset/GSFC_20171208_Archive_e000732`
returned only three asset links — `<id>~orig.jpg`, `<id>~thumb.jpg`, `metadata.json` — and the API documentation
(v1.22.0, 2023-01-06) lists no checksum field. This is an observation of API structure, not of file integrity.

---

## 2. How to apply this — questions to ask before calling it an anomaly

**Cat. 1 — colour mapping.** Is there a filter list or "false colour"/"enhanced" label? Which wavelengths map to
R/G/B? Only if a caption claims true colour while filters are non-visible does colour become a finding.

**Cat. 2 — composites, artist's concepts.** Is the "frame" a mosaic (look for "composited", "mosaic", "every eight
days")? Does the title or credit say "artist's concept"? Compositing is documented for Blue Marble.

**Cat. 3 — reprocessing/re-release.** Are the images from different instruments (WFPC2 vs WFC3; NIRCam vs MIRI) or
filters? Is the newer release described as "fused"/"combined"? Ask which release is being treated as ground truth.

**Cat. 4 — before/after.** What are the acquisition dates, seasons and solar/view angles? Same sensor and
Collection? The Amazon case is a published seasonal artefact; without matched geometry the pair is uncontrolled.

**Cat. 5 — artefacts.** Does the anomaly follow a hardware signature (Landsat 7 gaps post 2003-05-31, MODIS Band 6
stripes) or a processing signature (interpolated detectors pre-Collection 6, SAR speckle, atmospheric correction)?
Is it rectangular (transmission gap), striped (detector) or smooth (geometry)? Check QA bits and Collection first.

**Cat. 6 — calibration/reprocessing.** Is the discrepancy between product versions (Landsat Collection 1→2, MODIS
Collection 005→006/061)? Is it documented as homogeneity correction, algorithm update or bug fix? Ask whether the
effect is large in the mean or only per station/scene.

**Cat. 7 — reuse.** Same image on several pages or albums? NASA guidelines allow reuse and images.nasa.gov
aggregates assets that originated elsewhere. Deduplicate by nasa_id or source image; repeated appearance is not
independent corroboration.

**Cat. 8 — statistics.** Was the cluster or pattern chosen after inspecting the data? How many comparisons? Is
the test pre-specified with a stated null model and effect size? Were totals recomputed from unrounded values?

**Cat. 9 — errata/retirement.** Is there a data alert, decommissioning notice, versioned DOI, or NPD 1920.1A-style
policy statement? An unexplained change is a stronger concern than an announced retirement.

**Cat. 10 — provenance strength.** Which system holds it: images.nasa.gov (derivative JPEGs, metadata.json, no
checksum field in the API) or PDS (labels, mandatory MD5 per delivered file)? Request the PDS product and label.

---

## 3. Limitations

- **Blocked:** `https://ntrs.nasa.gov/citations/20260000310` failed with an upstream proxy error (HTTP 500); only
  the search-result title and identifier were available, so E12 is a lead, not a verified quote. The SAR Handbook
  chapter PDF (E14) also failed to download; E14 rests on the Earthdata SAR page only.
- **Undated pages:** HiRISE FAQ, USGS Collection 2 FAQ, NASA media guidelines, JPL image-use policy, GISS FAQ,
  MODIS MCST/FAQ pages, PDS handbook, Blue Marble and Cassini pages carry no date in the retrieved text; cited
  with access date 2026-12-31. Wayback snapshots would be needed to date the wording.
- **Not covered:** radar-speckle physics beyond the Earthdata preprocessing list; a dedicated NASA "how we colour
  images" explainer (HiRISE, Cassini, Webb and APOD pages served that role); newsroom errata for press releases;
  automated mosaic-seam detection.
- Quotes are from extracted page text; images and figure captions were not visually inspected here.

---

## 4. Files

- `report.md` (this file)
- `sources/` — saved page text for every cited URL, plus `pds_dph.txt` and `cassini_titan.txt`
