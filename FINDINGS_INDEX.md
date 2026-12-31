# Findings index

Machine-readable register: `reports/findings.json`. Generated view; do not edit by hand.

| ID | Status | Confidence | Team | Title | Primary source |
|---|---|---|---|---|---|
| NASA-PUB-001 | CONFIRMED | HIGH | A | 14 verifiable NASA-affiliated retracted works plus 1 ambiguous; the standard NASA ROR filter returns 1 | <https://api.openalex.org/works?filter=is_retracted:true,institutions.ror:027ka1x80> |
| NASA-PUB-002 | CONFIRMED | HIGH | A | Science 2025 retraction of the 2010 'arsenic life' paper (NASA Astrobiology Institute co-author) | <https://api.crossref.org/works/10.1126/science.1197258> |
| NASA-PUB-003 | CONFIRMED | HIGH | A | Nature 2022 retraction of global evapotranspiration paper (NASA GSFC/JPL authors) for an averaging error | <https://api.crossref.org/works/10.1038/s41586-021-03503-5> |
| NASA-PUB-004 | CONFIRMED | HIGH | A | Nature 2023 retraction of CO2 airborne-fraction paper (NASA GISS author) after a Matters Arising | <https://api.crossref.org/works/10.1038/s41586-021-04376-4> |
| NASA-PUB-005 | CONFIRMED | HIGH | A | Journal of Fluid Mechanics 2026 retraction of a NASA Langley paper for non-existent references | <https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/instabilities-in-separation-and-reattachment-induced-by-a-hypersonic-shockwaveboundarylayer-interaction-retraction/847C7F3299B9CFF868E37C920080E58D> |
| NASA-PUB-006 | CONFIRMED | MEDIUM | A2 | AIAA 2019 author-initiated retraction of a NASA Langley conference paper for a finite-element modelling error | <https://arc.aiaa.org/doi/10.2514/6.2018-1694.c1> |
| NASA-PUB-007 | CONFIRMED | HIGH | A2 | Science 2000 retraction by NASA Ames authors of a 1993 solid-hydrogen detection | <https://www.science.org/doi/10.1126/science.287.5455.973h> |
| NASA-PUB-008 | SUPPORTED | MEDIUM | A2 | J. Chem. Phys. 1990: two papers with the same title, authors, affiliations and reference count (32) in two issues of the same volume | <https://api.crossref.org/works/10.1063/1.457895> |
| NASA-PUB-009 | NO ISSUE FOUND | LOW | A2 | Duplicate-title scan of 1,400 works: 9 high-similarity pairs, 7 explained, 2 escalated | <https://api.crossref.org/works?query.affiliation=NASA&rows=100&cursor=*> |
| NASA-PUB-010 | SUPPORTED | MEDIUM | A | Correction-flag sample: 1 of 20 highly cited NASA-ROR works carries a correction; 3 of the 20 appear misattributed to NASA | <https://api.openalex.org/works?filter=is_retracted:false,institutions.ror:027ka1x80&sort=cited_by_count:desc&per_page=20> |
| NASA-IMG-001 | NO ISSUE FOUND | MEDIUM | lead+B | Perceptual-hash scan of 706 NASA Image Library records: 19 candidate pairs, 0 unexplained | <https://images-api.nasa.gov/search> |
| NASA-IMG-002 | DISPROVEN | HIGH | lead | Four hash-neighbour pairs visually inspected: three are dark-frame false positives, one is a same-image re-host | <https://images-assets.nasa.gov/image/PIA03606/PIA03606~thumb.jpg> |
| NASA-IMG-003 | NO ISSUE FOUND | HIGH | lead | Same Hubble Crab Nebula image hosted under a JPL record (2005) and a GSFC archive record (2017) with different captions | <https://images-api.nasa.gov/search?q=crab%20nebula> |
| NASA-IMG-004 | DISPROVEN | HIGH | B | 'NASA reused the same clouds' in the 2002 Blue Marble: duplication is real and was disclosed by NASA in 2011 | <https://science.nasa.gov/blogs/earth-matters/2011/10/06/crafting-the-blue-marble/> |
| NASA-IMG-005 | DISPROVEN | HIGH | B | 'Pluto images are composites presented as single photographs': captions disclose the compositing | <https://www.nasa.gov/image-article/pluto-charon-natural-color/> |
| NASA-IMG-006 | DISPROVEN | HIGH | B | Apollo 'studio' photograph: NASA captions place the frame in a training simulation on Earth | <https://images-api.nasa.gov/search?q=Armstrong%20and%20Rock%20Box> |
| NASA-IMG-007 | SUPPORTED | HIGH | B | Provenance strength: PDS labels carry instrument, millisecond start/stop, exposure and checksum; images.nasa.gov records do not | <https://planetarydata.jpl.nasa.gov/img/data/mro/ctx/mrox_0001/data/CRU_000001_9999_XN_99N999W.IMG> |
| NASA-IMG-008 | NO ISSUE FOUND | HIGH | B | Second image scan (120 records, RMSD used as a second filter): 33 candidates, 0 duplicates | <https://images-api.nasa.gov/search> |
| NASA-NUM-001 | NO ISSUE FOUND | HIGH | lead | GISTEMP v4 published annual and seasonal columns reproduce from the published monthly values | <https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv> |
| NASA-NUM-002 | SUPPORTED | MEDIUM | lead | GISTEMP values were revised between June 2020 and December 2026: 876 of 1,685 overlapping cells changed, max 0.05 degC, trend unchanged to 3 decimal places | <http://web.archive.org/web/20200614161802/https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv> |
| NASA-NUM-003 | CONFIRMED | MEDIUM | C | data.nasa.gov CKAN, 600-dataset title-ordered sample: 567/600 records expose zero resources; 133/320 resources mislabelled BIN; 23 duplicate dataset pairs | <https://data.nasa.gov/api/3/action/package_search?rows=200&sort=title%20asc> |
| NASA-NUM-004 | UNRESOLVED | MEDIUM | C | RapidScat companion table (revtime.csv) has no header, no column names and no units | <https://archive.podaac.earthdata.nasa.gov/podaac-ops-cumulus-docs/rapidscat/open/L2A/docs/revtime.csv> |
| NASA-NUM-005 | CONFIRMED | MEDIUM | C | Link check of all 320 resource URLs in the 600-dataset sample: 237 resolve, 8 are gone (2.5 %), 43 access-restricted | <https://data.nasa.gov/api/3/action/package_search?rows=200&sort=title%20asc> |
| NASA-HIS-001 | DISPROVEN | HIGH | D | 2 of 16 sampled NASA research URLs return 404 today; both are pre-2025 data.nasa.gov slugs whose datasets are still published | <https://data.nasa.gov/dataset/1-100-000-scale-Digital-Line-Graphs-DLG-from-the-U/u6ay-ycgm> |
| NASA-HIS-002 | CONFIRMED | MEDIUM | D | Two legacy NASA URLs redirect to non-equivalent pages (Earth Observatory deep link to index; MODIS NRT to a VIIRS flood page) | <https://earthobservatory.nasa.gov/global-maps/MY1DMM_CHLORA/MOD_LSTAD_M> |
| NASA-HIS-003 | NO ISSUE FOUND | MEDIUM | D | Dataset retirements observed are announced in dated notices with named successors | <https://www.earthdata.nasa.gov/centers/ghrc-daac/retired-datasets> |
| NASA-HIS-004 | NO ISSUE FOUND | MEDIUM | D | SEDAC data moved to Harvard Dataverse after the CIESIN management contract ended (2025) | <https://csde.washington.edu/news-events/new-finding-nasas-data-from-socioeconomic-data-and-applications-center-sedac-moved-to-harvard/> |
| NASA-PUB-011 | DISPROVEN | MEDIUM | A2 | J. Chem. Phys. 1987/1989: same title and authors, but different studies — not a duplicate publication | <https://api.crossref.org/works/10.1063/1.452347> |
| NASA-PUB-012 | SUPPORTED | MEDIUM | E2 | Retraction Watch database adds one NASA-affiliated retraction the OpenAlex union missed: 10.1021/jp0740346 (NASA Kennedy Space Center co-author), retracted 2012-08-20 | <https://pubs.acs.org/doi/10.1021/jp306088h> |
| NASA-PUB-013 | CONFIRMED | HIGH | E2 | Two independent retraction indices disagree: Retraction Watch covers 11 of the 15 OpenAlex records and misses the JFM retraction; naive NASA string matching over-counts by ~50 % | <https://gitlab.com/crossref/retraction-watch-data> |
| NASA-PUB-014 | UNRESOLVED | LOW | E2 | No adjudicated NASA research-misconduct case located; NASA's own handbook promises an annual public summary of complaint counts and outcomes that could not be found | <https://nodis3.gsfc.nasa.gov/displayDir.cfm?t=NPD&c=1920&s=1> |

**Totals:** CONFIRMED 11, DISPROVEN 6, NO ISSUE FOUND 7, SUPPORTED 5, UNRESOLVED 2 — 31 findings.
