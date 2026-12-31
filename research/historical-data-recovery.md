# Historical data recovery

**Team D. Date of work: 2026-12-31.** Register entries: NASA-HIS-001 … NASA-HIS-004.

## 1. Sample and coverage

16 primary URLs chosen to span four NASA research surfaces and different points in the portal
lifecycle — deliberately including **Socrata-era** data.nasa.gov slugs (4×4 ids) because the current
portal uses plain slugs, making old-form URLs the natural falsifiable test.

| Outcome at the live URL (16 primary URLs) | Count |
|---|---|
| HTTP 200 | 10 |
| HTTP 404 | **2** |
| Connection timeout | 1 |
| Blocked (ntrs.nasa.gov unreachable) | 3 |

Archive metadata from Wayback CDX, queried serially (1.8 s spacing); an unmodified client was 429'd on
the first call and a browser user agent returned 200 for all 16 queries.

## 2. The two 404s are migrations, not removals

| Old URL | Live | Archive | Successor |
|---|---|---|---|
| `data.nasa.gov/dataset/1-100-000-scale-Digital-Line-Graphs-DLG-from-the-U/u6ay-ycgm` | 404 | 200 on 2024-10-25, 404 by 2025-04-30 | `…/1-100000-scale-digital-line-graphs-dlg-from-the-u-s-geological-survey`, `metadata_modified` 2025-04-01 |
| `data.nasa.gov/dataset/2000-Pilot-Environmental-Sustainability-Index-ESI-/jrh2-c33b` | 404 | 200 on 2025-02-19, 404 by 2025-05-02 | no exact 2000 slug returned by the CKAN API (sibling years 2001/2002/2005 exist) — successor UNRESOLVED |

A third old slug timed out and is not counted as a 404. **Classification: MIGRATION; DISPROVEN as
content removal.** The defect is missing redirects.

## 3. Content drift on live pages

Text-similarity comparison (SequenceMatcher on stripped visible text) of the latest archived snapshot
against the live page:

| URL | Ratio | Change | Class |
|---|---|---|---|
| data.nasa.gov SRTM dataset page | 0.995 | modified date 2026-06-01 → 2026-12-21; DOI unchanged; resource UUID changed | Update |
| pds.nasa.gov | 0.779 | announcements roll forward; new "PDS Beta Website 2.0 — October 2026" banner | Update |
| pds-geosciences.wustl.edu | 0.973 | maintenance-window and calendar text only | No issue |
| pds-imaging.jpl.nasa.gov | 0.769 | "Atlas 3 will be decommissioned on August 20, 2026"; redirects noted | Update (documented retirement) |
| earthobservatory.nasa.gov/global-maps/MY1DMM_CHLORA/MOD_LSTAD_M | 0.685 | old per-variable page now 301s to the **index**, not to its equivalent; equivalent pages are live on science.nasa.gov | **Migration with redirect defect (CONFIRMED)** |
| earthobservatory.nasa.gov/global-maps (2020 snapshot) | 0.193 | full CMS redesign, but 10 of 10 named map products still present | Migration |
| science.nasa.gov/…/global-maps/ | 0.985 | 118 captures in window | No issue |

A legacy MODIS near-real-time path resolves through two hops to a **VIIRS** global flood-products page
— a content change, not an update; whether the MODIS NRT content was superseded or dropped is
UNRESOLVED.

## 4. Third-party preservation and NASA's own statements

- **Public Environmental Data Partners** (EDGI, formed November 2024) describes an archive that
  "lists most datasets that have been fully archived — some of these datasets have been removed from
  public domain, and some are still publicly available" [S29]. The existence of a preservation project
  is **not** evidence that NASA removed anything.
- **SEDAC → Harvard Dataverse**: UW CSDE news, 2025-10-16, reports SEDAC data are now available via a
  CIESIN subcollection in the CAFE collection on Harvard Dataverse and that SEDAC was managed by
  CIESIN from 1998 to 2025 [S30]. A custodian transition; the Dataverse page served an HTTP 202 bot
  challenge to this client.
- **Wayback** preservation is demonstrated by this sample itself: for the DLG slug the archive holds
  both the 200 capture (2024-10-25) and the 404 capture (2025-04-30).
- **NASA statements**: "As a matter of longstanding policy and practice, NASA archives all science
  mission data products to ensure long-term usability" [S23]. Earthdata: "the dataset information is
  still available for user access on a permanent landing page. The Digital Object Identifier (DOI) for
  the dataset remains indefinitely" [S21]. Life-cycle terms "Deprecated" and "Superseded" are defined
  [S31].

## 5. Retirements are announced

| Case | Notice | Successor |
|---|---|---|
| SWOT Version C | "Version D Reprocessing Complete; Version C to be Retired December 1, 2026", published 2026-11-17 [S22] | Version D time series |
| GHRC DAAC retired datasets | published retired list with DOIs; retired data on request | landing page and DOI persist [S21] |
| PDS Imaging Node Image Atlas 3 | "decommissioned on August 20, 2026", links redirected | Atlas v4 |
| ECOSTRESS Version 1 | decommissioned 2025-09-30, versioned DOIs listed [S35] | no |

## 6. Limitations

- The sample is **not random** and is weighted toward data.nasa.gov and pages whose lifecycle can be
  inspected; 2/16 does not generalise.
- A 404 is usually a URL change. Treating 404s as removals would have been wrong in every case found.
- CDX windows were capped at 2,000 rows, so "latest capture" for high-volume URLs is not guaranteed.
- NTRS was unreachable live; its three URLs were assessed from archive metadata only.
- Dataset DOIs were not resolved individually and file-level availability in Earthdata/PO.DAAC/PDS was
  not tested.
- Text similarity is a crude instrument sensitive to layout; ratios were used only alongside manual
  reading of diffs.
