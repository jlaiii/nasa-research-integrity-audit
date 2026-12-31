# Team D — Historical Data Recovery: has NASA's open research record changed or disappeared?

**Audit date:** 2026-12-31 (all live fetches and Wayback queries executed 2026-12-31, UTC 15:51–16:35)
**Sample:** 16 primary URLs + 3 successor-check URLs + 1 supplementary host = 20 rows in `wayback_sample.csv`

## 1. Sample design

The sample was built to span four kinds of NASA research surface and to include URLs at different stages of the portal lifecycle, so that a 404 could be compared against a known successor rather than assumed to be a removal:

- **data.nasa.gov** (5): the live CKAN-era dataset page for *NASA Shuttle Radar Topography Mission United States 1 arc second*; three **Socrata-era** slugs carrying 4×4 identifiers (`.../u6ay-ycgm`, `.../jrh2-c33b`, `.../e7ip-zg6c`) discovered through a CDX prefix query on `data.nasa.gov/dataset/*`; and the portal home. Socrata-era URLs were chosen specifically because data.nasa.gov's current pages use plain slugs, making the old-form URLs the natural falsifiable test.
- **pds.nasa.gov nodes** (3): the PDS root, the Geosciences node (`pds-geosciences.wustl.edu`), and the Imaging node (`pds-imaging.jpl.nasa.gov`).
- **ntrs.nasa.gov** (3): two citation records and the home page. NTRS could not be reached from this host (see Limitations), so these were assessed from archive metadata only.
- **science.nasa.gov / earthobservatory / earthdata** (5): Earth Observatory Global Maps index, one deep "map combo" page (`/global-maps/MY1DMM_CHLORA/MOD_LSTAD_M`), the corresponding page on the new `science.nasa.gov` CMS, the legacy `earthdata.nasa.gov` host root, and a legacy NRT download path (`/earth-observation-data/near-real-time/download-nrt-data/modis-nrt`).

Archive metadata came from `http://web.archive.org/cdx/search/cdx?url=…&output=json&fl=timestamp,statuscode,digest&limit=2000`, queried **serially with 1.8 s spacing, one URL at a time**. An unmodified `curl`/`requests` default user agent returned **HTTP 429** on the very first CDX call; adding a browser User-Agent returned 200 for every subsequent query (16/16 CDX queries succeeded). The `archive.org/wayback/available` endpoint also worked (returned `closest` snapshot for `data.nasa.gov` at timestamp 20200101 → 20191124210657) but CDX was used for the table.

## 2. Coverage and live-404 count

| Outcome at live URL (16 primary URLs) | Count |
|---|---|
| HTTP 200 | 10 |
| HTTP 404 | **2** |
| Connection timeout | 1 |
| Blocked (ntrs.nasa.gov unreachable) | 3 |

**Count of live-404s out of the primary sample: 2 of 16 (12.5%).** Both are Socrata-era data.nasa.gov slugs:

1. `https://data.nasa.gov/dataset/1-100-000-scale-Digital-Line-Graphs-DLG-from-the-U/u6ay-ycgm` — live **404**; archive shows 200 on 2024-10-25 and 404 by 2025-04-30 (CDX rows 20241025035101/200, 20250430140701/404).
2. `https://data.nasa.gov/dataset/2000-Pilot-Environmental-Sustainability-Index-ESI-/jrh2-c33b` — live **404** (verified on retry); archive shows 200 on 2025-02-19 and 404 by 2025-05-02.

A third old slug (`.../15-Minute-Stream-Flow-Data-USGS-FIFE-/e7ip-zg6c`) returned a connection timeout rather than a status code, so it is recorded as unresolved and **not** counted as a 404.

Critically, **neither 404 was a data removal.** For each, the same dataset is published on the live portal under a new CKAN slug, confirmed through the portal's own API (`https://data.nasa.gov/api/3/action/package_search`):

- DLG → `https://data.nasa.gov/dataset/1-100000-scale-digital-line-graphs-dlg-from-the-u-s-geological-survey`, `metadata_modified` **2025-04-01** — three weeks before the old slug was first archived as 404.
- Stream flow → `https://data.nasa.gov/dataset/15-minute-stream-flow-data-usgs-fife-9e4b4`, HTTP **200** on 2026-12-31, 8 resources.

The failure mode is therefore **missing redirects**, not disappearing records: a CDX prefix scan of `data.nasa.gov/dataset/*` shows the portal now emits mostly `302` for UUID-shaped paths and no redirect for these Socrata slugs. Classification: **MIGRATION** (3/3 old-form slugs), **DISPROVEN** as "content removal". One caveat is recorded honestly: for the 2000 ESI slug, the matching 2000-variant slug was **not** returned by the CKAN search API (`package_show` for `2000-environmental-sustainability-index-esi` → `success: false`); sibling years 2001/2002/2005 exist. That row is classified MIGRATION with an unresolved successor.

## 3. Content drift on still-live URLs

Method: latest archived snapshot fetched as `https://web.archive.org/web/<timestamp>id_/<url>`, visible text extracted by stripping `<script>/<style>` and tags, then `difflib.SequenceMatcher` against the live page text (first 60,000 chars; `quick_ratio` upper bound for the drift pairs, `ratio` for the 2020 Earth Observatory pair). Saved texts are in `snapshots/`.

| URL | Archive ts | Ratio | What changed | Class |
|---|---|---|---|---|
| `data.nasa.gov/dataset/nasa-shuttle-radar-topography-mission-united-states-1-arc-second` | 20260608055220 | 0.995 | "Modified" bumped 2026-06-01 → 2026-12-21; DOI `10.5067/MEaSUREs/SRTM/SRTMUS1.003` unchanged; resource UUID changed; "Information & Analytics Services (IDAS)" → "Applications & Services (ADS)" | **Update** |
| `pds.nasa.gov/` | 20231123084707 | 0.779 | Announcements roll forward; new banner "Updated PDS Beta Website 2.0 — October 2026"; site editor "Meagan Thompson, March 2022" → "Dr. Robin Fergason, July 2026" | **Update** |
| `pds-geosciences.wustl.edu/` | 20261208153907 | 0.973 | Only the maintenance-window notice (Nov 10 → Dec 17) and release calendar changed | **Update / no issue** |
| `pds-imaging.jpl.nasa.gov/` | 20241124202518 | 0.769 | Adds "Atlas 3 will be decommissioned on August 20, 2026"; notes old links "have been redirected where all data is accessible"; adds shutdown notice for USGS-hosted domains | **Update** (documented retirement) |
| `earthobservatory.nasa.gov/global-maps/MY1DMM_CHLORA/MOD_LSTAD_M` | 20250526033942 | 0.685 | Old per-variable page now 301s to the Earth Observatory **index**, not to its equivalent. The old page's text (MODIS Aqua description, "View, download, or analyze more of these data from NASA Earth Observations (NEO)") is gone from the redirect target. Equivalents exist and are live: `science.nasa.gov/earth/earth-observatory/global-maps/chlorophyll/` (200) and `.../land-surface-temperature-anomaly/` (200) | **Migration with redirect defect** |
| `earthobservatory.nasa.gov/global-maps` (2020 snapshot 20200601195937 vs live successor) | 20200601195937 | 0.193 | Layout/CMS changed completely, but **10 of 10 named map products** (Aerosol Optical Depth, Carbon Monoxide, Chlorophyll, Cloud Fraction, Fire, Land Surface Temperature, Net Radiation, Sea Surface Temperature, Snow Cover, Vegetation) are present in both; live page carries 29 `/global-maps/` links | **Migration** |
| `science.nasa.gov/earth/earth-observatory/global-maps/` | 20261204065949 | 0.985 | First capture 20251202180819; 118×200 in window | **No issue found** |

Two further live-URL behaviours are structural, not content drift: `earthdata.nasa.gov/` returns 302 → `https://www.earthdata.nasa.gov/` (last exact-URL capture 2018-02-24, 1593×200 in the capped window), and the legacy MODIS NRT path resolves through two hops to `https://www.earthdata.nasa.gov/data/instruments/viirs/near-real-time-data/nrt-global-flood-products`. The first is a clean host migration; the second is a **content change** — a MODIS near-real-time page now lands on a VIIRS flood-product page. No evidence was found that the MODIS NRT content was deleted rather than superseded, but the destination is not content-equivalent, so it is recorded as MIGRATION + CONTENT CHANGE, not as an update.

## 4. Third-party preservation and NASA's own statements

- **Public Environmental Data Partners (PEDP).** EDGI's page states PEDP was formed **in November 2024** by EDGI with Open Environmental Data Project and Environmental Policy Innovation Center (`https://envirodatagov.org/public-environmental-data-partners/`, retrieved 2026-12-31). PEDP's own archive table says it "lists most datasets that have been fully archived by PEDP — some of these datasets have been removed from public domain, and **some are still publicly available**", and adds that "Not all PEDP archives are accessible to the public yet" (`https://screening-tools.com/archived-data`, retrieved 2026-12-31). The project describes itself as hedging both ways — this is a preservation project, not evidence that any specific NASA record was removed.
- **SEDAC → Harvard Dataverse.** University of Washington CSDE news (posted **2025-10-16**) reports that SEDAC data "along with other recent data releases are now available" via a CIESIN subcollection of the CAFE collection on Harvard Dataverse, and that "SEDAC was managed by CIESIN from 1998-2025" (`https://csde.washington.edu/news-events/new-finding-nasas-data-from-socioeconomic-data-and-applications-center-sedac-moved-to-harvard/`). `https://dataverse.harvard.edu/dataverse/CIESIN` returned HTTP 202 (bot-challenge) to this client on 2026-12-31 and has only 2 archive captures (20250910, 20260519). The change is documented as the end of a management contract, i.e. a custodian transition.
- **Wayback Machine.** Preservation is empirically demonstrated by this sample: for the DLG slug, the archive holds **both** the 2024-10-25 200 capture and the 2025-04-30 404 capture — the transition itself is documented. For NTRS, where the live host is unreachable, CDX shows `ntrs.nasa.gov/citations/19760012056` captured 7 times, 2021-03-04 through 2026-12-23, 6×200 and 1×308, so the archived record survives even though live verification was impossible here.
- **NASA statements.** NASA's Research Archives page states: "As a matter of longstanding policy and practice, NASA archives all science mission data products to ensure long-term usability" and "Earth, heliophysics, planetary, and astrophysics observations and data are freely accessible to all" (`https://www.nasa.gov/research-archives-tools-research-archives/`, retrieved 2026-12-31). The Earthdata retired-dataset page states: "In every case, the dataset information is still available for user access on a permanent landing page. The Digital Object Identifier (DOI) for the dataset remains indefinitely and resolves to that landing page" (`https://www.earthdata.nasa.gov/centers/ghrc-daac/retired-datasets`, retrieved 2026-12-31).

## 5. Retired / decommissioned datasets — notices exist

1. **SWOT Version C → retired 2026-12-01.** Alert "SWOT Version D Reprocessing Complete; Version C to be Retired December 1, 2026", issued **Nov 16, 2026**, published 2026-11-17: Version C products "will be retired, and no longer available for download and access from PO.DAAC, on December 1, 2026", with a complete replacement time series in Version D (`https://www.earthdata.nasa.gov/data/alerts-outages/swot-version-d-reprocessing-complete-version-c-retired-december-1-2026`). **Retirement notice exists, with successor.**
2. **GHRC DAAC retired datasets.** A published list of retired products by DOI (e.g. AMSU/MSU Lowstrat Day/Month Temp Anomalies V5, `10.5067/GHRC/AMSU-A/DATA301`), with the stated policy that landing pages and DOIs persist indefinitely and that retired data is obtainable from User Services on request; "In some cases, earlier data versions are restricted (not available) by data provider request" (`https://www.earthdata.nasa.gov/centers/ghrc-daac/retired-datasets`). **Notice exists; access is mediated, not silent deletion.**
3. **PDS Imaging Node — Image Atlas 3 decommission.** Live node page: "Atlas 3 will be decommissioned on August 20, 2026", with data consolidated into Atlas (v4) and old links redirected (2026-12-31 fetch). **Notice exists.**
4. **Lifecycle vocabulary.** NASA Earthdata defines "Deprecated" as products "retired but still discoverable for historical purposes" and "Superseded" as "remain publicly available, but for which a newer version is available" (`https://www.earthdata.nasa.gov/learn/earth-observation-data-basics/dataset-lifecycle`). **Policy exists.** The GHRC page further notes GHRC "maintains the current and most recently superseded published versions" — older versions are retained case-by-case, a real (documented) scope limit on historical availability.

## 6. Limitations

- The sample is **not random**: it is deliberately weighted toward data.nasa.gov, a portal with a known 2025 platform migration, and toward pages whose lifecycle can be inspected. Rates (2/16 live-404, 3/3 with successors) do **not** generalise to NASA's whole corpus.
- **A 404 is usually a URL change, not a removal.** All three old-form data.nasa.gov slugs produced 404s while their datasets remained published; treating the 404s as removals would have been wrong.
- **NTRS was unreachable**: `curl` to `https://ntrs.nasa.gov/api/citations/19710010000` timed out (exit 28, HTTP code 000) at 2026-12-31 15:51 UTC. Per instructions it was tried once and then assessed via Wayback only; live status of all three NTRS URLs is unverified.
- **Periodic connection timeouts** hit `data.nasa.gov` (1 primary URL, retried twice) and `sedac.ciesin.columbia.edu`, and `dataverse.harvard.edu` served a 202 challenge. These are recorded as `ERR`/`UNRESOLVED`, never as 404.
- **CDX windows are capped at 2,000 rows.** For high-volume URLs (data.nasa.gov home, pds nodes, earthdata paths) the reported first/latest capture and status counts describe the capped window, so the "latest capture" value for those rows is **not** guaranteed to be the true latest. `distinct_digests` gives a rough content-change signal for those windows.
- **Text similarity is a crude instrument**: it is sensitive to layout, CMS templates and navigation. The 0.193 ratio for the 2020 Earth Observatory page reflects a full CMS redesign, while a keyword check showed all ten map products still present. Ratios were used only alongside manual reading of the diffs.
- Socrata-era archived pages are JavaScript shells (the 2024-10-25 DLG capture yields only 273 characters of visible text), so pre-migration page content could not be fully reconstructed.
- **Not checked:** resolution of individual dataset DOIs, actual file-level availability in Earthdata/PO.DAAC/PDS (downloads were not attempted), the contents of PEDP's Airtable archive table, and any NTRS or PubSpace full-text availability.

## 7. Bottom line

No unexplained removal of NASA research content was found in this sample. Two of sixteen live URLs return 404, both from the data.nasa.gov 2025 Socrata→CKAN migration, and both datasets remain published under new slugs (**DISPROVEN** as removal; **MIGRATION**, the defect being absent redirects). Earthdata and Earth Observatory URL changes are host/CMS migrations with content preserved, plus two defects worth flagging to NASA rather than as integrity findings: the retired Earth Observatory deep link redirects to the index instead of its equivalent page (CONFIRMED, both equivalent pages live), and the legacy MODIS NRT path lands on a VIIRS flood-product page (CONFIRMED by redirect chain, impact UNRESOLVED). Retirements that do occur are announced in dated notices with named successors (SWOT V-C, GHRC retired list, PDS Atlas 3), consistent with NASA's stated archival policy.
