# Sources

Primary-source index for the audit. `status` distinguishes sources the lead agent fetched and read
directly (`verified`) from sources fetched by a specialist team whose artifact is saved in
`team-work/` (`partial`). Every row carries the date it was accessed (all 2026-12-31).

| ID | Publisher | Date | URL | What it evidences | Status |
|---|---|---|---|---|---|
| S1 | OpenAlex | 2026-12-31 | <https://api.openalex.org/works?filter=is_retracted:true,institutions.ror:027ka1x80> | NASA ROR retracted-work count = 1 (meta.count); the naive query | verified |
| S2 | OpenAlex | 2026-12-31 | <https://api.openalex.org/works> | Centre-union retracted count = 15 over 13 NASA institution ids; resolution of every id logged | verified |
| S3 | Crossref | 2025-07-24 | <https://api.crossref.org/works/10.1126/science.1197258> | Retracted-title record for the 2010 arsenic-life paper; retraction notice dated 2025-07-24, EoC 2011-06-03 | verified |
| S4 | Cambridge University Press / J. Fluid Mech. | 2026-10-05 | <https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/instabilities-in-separation-and-reattachment-induced-by-a-hypersonic-shockwaveboundarylayer-interaction-retraction/847C7F3299B9CFF868E37C920080E58D> | Retraction notice text: cited sources 'do not correspond to identifiable published works'; authors agree | verified |
| S5 | Crossref | 2022-02-24 | <https://api.crossref.org/works/10.1038/s41586-021-03503-5> | Evapotranspiration paper retracted by note 10.1038/s41586-022-04525-3 | verified |
| S6 | Crossref | 2023-09-18 | <https://api.crossref.org/works/10.1038/s41586-021-04376-4> | CO2 airborne-fraction paper: EoC 2022-12-19, retraction note 2023-09-18 | verified |
| S7 | AIAA | 2019-02-06 | <https://arc.aiaa.org/doi/10.2514/6.2018-1694.c1> | Retraction notice page for a NASA Langley conference paper; notice body quote supplied by Team A2 (PDF returned 403 to a re-fetch) | partial |
| S8 | Science | 2000-02-11 | <https://www.science.org/doi/10.1126/science.287.5455.973h> | Full retraction text of the 1993 solid-H2 detection by NASA Ames authors | verified |
| S9 | Crossref | 1990-03-01 | <https://api.crossref.org/works/10.1063/1.457895> | Identical title/authors/affiliations across two JCP issues (with 10.1063/1.458297, 10.1063/1.452347, 10.1063/1.457413); no update relation | verified |
| S10 | NASA GISS | 2026-12-31 | <https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv> | GISTEMP v4 LOTI monthly table, 1880-2026 | verified |
| S11 | NASA GISS | 2026-12-28 | <https://data.giss.nasa.gov/gistemp/> | 'updated about the 10th of every month ... incorporate ... late reports and corrections for earlier months' | verified |
| S12 | NASA GISS | 2026-06-10 | <https://data.giss.nasa.gov/gistemp/updates_v4/> | Dated log of analysis updates and station-report exclusions | verified |
| S13 | Internet Archive | 2020-06-14 | <http://web.archive.org/web/20200614161802/https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv> | Archived copy of the GISTEMP table used for the revision diff | verified |
| S14 | NASA Image and Video Library | 2026-12-31 | <https://images-api.nasa.gov/search> | 706 image metadata records from 15 fixed queries; API exposes no checksum or instrument field | verified |
| S15 | NASA | 2005-12-01 | <https://images-assets.nasa.gov/image/PIA03606/PIA03606~thumb.jpg> | Crab Nebula Hubble image; identical hash to GSFC_20171208_Archive_e002159 | verified |
| S16 | NASA Earth Observatory | 2011-10-06 | <https://science.nasa.gov/blogs/earth-matters/2011/10/06/crafting-the-blue-marble/> | Creator states repeating cloud features 'are' photoshopped and why | verified |
| S17 | NASA | 2015-07-24 | <https://www.nasa.gov/image-article/pluto-charon-natural-color/> | Caption discloses composite of LORRI + Ralph colour data | verified |
| S18 | NASA PDS (Imaging Node) | 2005-08-30 | <https://planetarydata.jpl.nasa.gov/img/data/mro/ctx/mrox_0001/data/CRU_000001_9999_XN_99N999W.IMG> | PDS3 label fields: instrument, millisecond start/stop, exposure, CHECKSUM | partial (fetch by Team B; not re-fetched by lead) |
| S19 | NASA / CKAN | 2026-12-31 | <https://data.nasa.gov/api/3/action/package_search?rows=200&sort=title%20asc> | 36,438 datasets total; 600-dataset sample, 567 with zero resources | partial (Team C; artifact saved) |
| S20 | NASA PO.DAAC |  | <https://archive.podaac.earthdata.nasa.gov/podaac-ops-cumulus-docs/rapidscat/open/L2A/docs/revtime.csv> | Headerless 5-column table, no units | partial (Team C) |
| S21 | NASA Earthdata |  | <https://www.earthdata.nasa.gov/centers/ghrc-daac/retired-datasets> | Retirement policy: DOI persists, landing page permanent | partial (Team D) |
| S22 | NASA Earthdata | 2026-11-17 | <https://www.earthdata.nasa.gov/data/alerts-outages/swot-version-d-reprocessing-complete-version-c-retired-december-1-2026> | Dated retirement notice with successor version | partial (Team D) |
| S23 | NASA |  | <https://www.nasa.gov/research-archives-tools-research-archives/> | 'NASA archives all science mission data products to ensure long-term usability' | partial (Team D) |
| S24 | NASA | 2023-12-06 | <https://nodis3.gsfc.nasa.gov/displayDir.cfm?t=NPD&c=1920&s=1> | NPD 1920.1A Scientific and Research Integrity directive | partial (Team F) |
| S25 | NASA | 2018-06 | <https://science.nasa.gov/wp-content/uploads/2023/04/2018_07_NASA_Guidelines_for_Promoting_Scientific_and_Research_Integrity.pdf> | Allegations handled by NASA OIG under 14 CFR 1275 | partial (Team A2) |
| S26 | NASA OIG | 2023-04-28 | <https://oig.nasa.gov/wp-content/uploads/2023/12/sar-2023-spring.pdf> | Semiannual report: NPD 1920.1A oversight, Centre Research Integrity Officers | partial (Team A2) |
| S27 | HiRISE / University of Arizona |  | <https://hirise.lpl.arizona.edu/faq/> | 'False' colour explained; data gaps are transmission interruptions | partial (Team F) |
| S28 | USGS |  | <https://www.usgs.gov/faqs/what-landsat-7-etm-slc-data> | Landsat 7 SLC-off gaps documented from 2003-05-31 | partial (Team F) |
| S29 | EDGI | 2024-11 | <https://envirodatagov.org/public-environmental-data-partners/> | Preservation coalition formed Nov 2024; not evidence of removal | partial (Team D) |
| S30 | Univ. of Washington CSDE | 2025-10-16 | <https://csde.washington.edu/news-events/new-finding-nasas-data-from-socioeconomic-data-and-applications-center-sedac-moved-to-harvard/> | SEDAC data moved to Harvard Dataverse; managed by CIESIN 1998-2025 | partial (Team D) |
| S31 | NASA Earthdata |  | <https://www.earthdata.nasa.gov/learn/earth-observation-data-basics/dataset-lifecycle> | 'Deprecated' and 'Superseded' definitions | partial (Team D) |
| S32 | Science | 2025-07-24 | <https://www.science.org/doi/10.1126/science.adu5488> | Retraction notice for 10.1126/science.1197258; states no deliberate fraud or misconduct | partial (notice text quoted by Team A; Crossref record verified) |
| S33 | Nature | 2022-02-24 | <https://www.nature.com/articles/s41586-022-04525-3> | Retraction Note: arithmetic vs area-weighted mean | partial (Team A) |
| S34 | Life (MDPI) | 2024-03-26 | <https://pmc.ncbi.nlm.nih.gov/articles/PMC11051091/> | Retraction of NASA-grant-funded (80NSSC18K1140) paper for calculation error | partial (Team A2) |
| S35 | NASA Earthdata | 2025-08-28 | <https://www.earthdata.nasa.gov/data/alerts-outages/decommissioning-ecostress-version-1-data-products> | ECOSTRESS v1 decommissioning notice with versioned DOIs | partial (Team F) |
| S36 | NASA | 2026-12-31 | <https://images-api.nasa.gov/asset/GSFC_20171208_Archive_e000732> | Asset endpoint returns orig/thumb/metadata.json only; no checksum field | partial (Team F) |
| S37 | Crossref / Retraction Watch | 2026-12-31 | <https://gitlab.com/crossref/retraction-watch-data> | Retraction Watch database CSV, 75,108 records; 12 NASA retraction DOIs + 3 EoCs at strict filtering; reason codes | partial (downloaded by Team E2; file in team-work/team-e2) |
| S38 | American Chemical Society | 2012-08-20 | <https://pubs.acs.org/doi/10.1021/jp306088h> | Retraction notice for 10.1021/jp0740346 (NASA Kennedy co-author per RWDB institution string); page read, reason text not exposed | partial |
| S39 | US GAO | 2019-04-04 | <https://gao.gov/products/gao-19-265> | GAO-19-265: NASA (with FE) lacked documented procedures for identifying and addressing alleged scientific-integrity violations as of 2019 | partial (Team E2) |
| S40 | NASA | 2023 (post NPD 1920.1A) | <https://nodis3.gsfc.nasa.gov/OPD_Docs/NAII_1920_1_.pdf> | NAII 1920.1 handbook: intramural allegations to OIG; annual public summary of complaint counts and adjudication outcomes promised | partial (Team E2) |

## Not sources: blocked or unavailable

- `https://ntrs.nasa.gov/api/citations/search` — HTTP 000 / connection timeout from this host; page extractor returned ERR_TUNNEL_CONNECTION_FAILED; headless browser evaluate timed out. NASA technical reports are therefore not covered by this pass.
- `https://arc.aiaa.org/doi/pdf/10.2514/6.2018-1694.c1` — HTTP 403 to a direct fetch; the HTML notice page was read.
- `https://www.cambridge.org/core/...` — the retraction notice page was read; an earlier guessed URL returned HTTP 404.
- `https://dataverse.harvard.edu/dataverse/CIESIN` — HTTP 202 bot challenge.
- PubPeer API — requires a devkey; Cloudflare block. No PubPeer thread could be checked for any of the five items.
- `https://retractiondatabase.org` live search — not scriptable (302 loop). The Crossref-hosted CSV was used instead (S37).
- OpenAlex pagination — HTTP 401 after 200 records (shared unkeyed daily budget).
- `https://pds.nasa.gov/api/search/1/products` — HTTP 400 for bare query parameters; a PDS3 label was fetched directly instead.

## Data files and hashes

Downloaded files, their SHA256 and sizes are in `data/manifests/downloads.json`. Re-verify with
`python3 scripts/verify_hashes.py`.
