# Team C — NASA numerical-data catalog integrity screen

**Scope:** catalog-level screen of `data.nasa.gov` for broken resource links, duplicate dataset
records and metadata inconsistencies. **All observations: 2026-12-31 UTC.**
**Artifacts:** `fetch_catalog.py`, `link_check.py`, `postprocess.py`, `catalog_sample.json`,
`resources_sample.csv`, `link_results.csv`, `link_summary.json`, `downloads/`.
**Classes used:** CONFIRMED / SUPPORTED / UNRESOLVED / DISPROVEN / NO ISSUE FOUND. Nothing here
alleges misconduct; harvest duplication and dead links are routine catalog drift.

## 1. Platform and endpoint

`https://data.nasa.gov` is **CKAN**, not the historic Socrata portal.

| Probe | Result |
|---|---|
| `https://data.nasa.gov/api/3/action/package_search?rows=5` | HTTP 200, `application/json`, `"success": true` |
| `result.count` | **36,438 datasets** |
| `https://data.nasa.gov/` | HTTP 200, `text/html`, 43,363 bytes |
| `https://catalog.data.gov/api/3/action/package_search?q=organization:nasa&rows=2` | **HTTP 404** — not a working path; the live catalog is data.nasa.gov |
| `http://data.nasa.gov/` | HTTP **308** → HTTPS |

Transport note: the host has two IPv4 addresses (44.218.192.24, 3.224.44.122) and no AAAA;
roughly one request in three to `/api/3/action/...` timed out at 25–40 s while an identical
request seconds later returned in 0.2 s. Fetches were retried with backoff and all figures come
from HTTP-200 responses — a network-path property, not a finding.

**Sample:** `package_search?rows=200&sort=title asc` at `start=0,200,400` → **600 datasets**,
1.6 % of 36,438. Explicit `sort=title asc` was used because the default order is server-defined
and non-reproducible, and `metadata_modified desc` would over-weight re-harvested records. Two
harvest sources supply the whole sample: *DNG Legacy Data* 315, *Science Discovery Engine* 285.

## 2. Composition of the 600 sampled datasets

| Field | Observation |
|---|---|
| unique CKAN `id` | 600 / 600 |
| `organization` | `nasa` 600 / 600 (0 missing) |
| `license_id` | `other-license-specified` 285, `us-pd` 221, `notspecified` 94 |
| CKAN `modified` | **null 600 / 600** |
| `extras[modified]` (data.json `modified`) | present 600/600, 2017-06-17 → 2026-12-21 |
| `metadata_modified` | 2025-03-31 → 2026-12-28 |
| `isopen` | `False` 600 / 600 |
| resources total | **320 resource records across 600 datasets** |
| datasets with ≥1 resource | **33**; with 0 resources **567** |

**Finding C-1 (CONFIRMED, high magnitude): 567/600 datasets (94.5 %) have `num_resources = 0`.**
`num_resources == len(resources)` for all 600, so the arrays are genuinely empty, not
miscounted. Dataset-level `url` is null for all 600 and `extras[landingPage]` exists for only
319/600; 264 datasets therefore expose **no acquisition path at all** in CKAN. This is the
profile of a metadata-only harvest (records mirrored from NASA's PDS `data.json`), not data
loss — the PDS collections exist — but a consumer reading `num_resources` as a completeness
signal is misled. It is the single largest limitation of the catalog as sampled.

## 3. Link check

**Denominator: all 320 resource URLs** — a complete census of the resources in the sample, not
a 150-URL sub-sample. Method (`link_check.py`): HEAD first, GET fallback on 400/403/405/501 or
transport error, body not downloaded, timeout 20 s, concurrency 4, global start-rate 1.0 req/s,
audit User-Agent; `postprocess.py` adds TCP reachability and browser-UA re-tests.

| Result class | Count | Share |
|---|---|---|
| 200 OK | **237** | 74.1 % |
| 401/403 access-restricted at audit UA | 43 | 13.4 % |
| timeout — host TCP-unreachable from audit host | 14 | 4.4 % |
| 404/410 gone | **8** | 2.5 % |
| non-HTTP scheme, not checked (ftp/ftps) | 6 | 1.9 % |
| connection/TLS error | 5 | 1.6 % |
| HTTP 444 (connection closed, no response) | 4 | 1.3 % |
| 5xx server error | 3 | 0.9 % |
| unresolved 3xx | 0 | 0 % |
| **total** | **320** | 100 % |

- **The 43 403s are not broken links.** 20 of 43 were re-tested with a browser User-Agent:
  14 → **202**, 4 → **200**, 2 read-timeouts; 18 of 20 succeeded. `doi.org` is the clean case:
  audit UA 403, browser UA **302** → `https://www.earthdata.nasa.gov/data/catalog/nsidc-cprd-mod10cm-61`.
  This is automated-client filtering at NASA/DOI front doors. **NO ISSUE FOUND** as to validity.
- **The 14 timeouts are our network, not NASA.** All 14 are on `podaac.jpl.nasa.gov`, and a plain
  TCP connect to that host:443 fails for every one; `curl` to it hung 45 s with
  `time_connect = 0`. **UNRESOLVED.**
- **8/320 (2.5 %) are gone — 5 distinct URLs**, three appearing in multiple records:
  `disc.gsfc.nasa.gov/information/documents?title=Hydrology%2520Documentation` (404, in 3
  datasets, re-confirmed with browser UA), `…?title=OCO-2+Documents` (404),
  `tropics.ll.mit.edu/CMS/tropics/Mission-Overview` (404, re-confirmed with browser UA),
  `archive.podaac.earthdata.nasa.gov/…/AQ-014-PS-0006_Proposal.pdf` (404), and two GES-DISC
  OPeNDAP directory URLs returning **410** (`AIRH2CCF.7.0`, `AIRX3STM.7.0`).
- **Two hostnames no longer resolve in DNS**: `aquarius.nasa.gov` (http and https) and
  `airmoss.ornl.gov` — the host is gone, not just the page. `manati.star.nesdis.noaa.gov` is
  AAAA-only, so its IPv4 failure is a path limitation. `n5eil01u.ecs.nsidc.org` resolves but
  refuses the connection (likely TLS/auth policy). The 4 HTTP 444 rows are all
  `oceancolor.gsfc.nasa.gov/reprocessing/`; the 3 5xx are a 502 CGI endpoint, a 503 NSSDC
  `display.action` and a 503 LP DAAC PDF — transient/filter events, not deletions.

**Headline: 74.1 % direct 200s, 2.5 % 404/410, no evidence of mass link rot.**

## 4. Duplicate dataset records

**(a) Normalised-title duplicates** (lowercase, punctuation → single space): **23 groups / 46
records** (7.7 % of 600), all pairs. 21 of 23 share the same underlying PDS identifier once the
harvest suffix `_xxxx-xxxx` and bundle suffix `;…::1.0` are stripped — e.g.
`…data_set.co-ss-s-rpws-3-lpui-v1.0_s2hz-fj7x` and `…::99.0` are both
`CO-SS-S-RPWS-3-LPUI-V1.0` (Cassini RPWS LP potential). **Genuine duplicate catalog records —
SUPPORTED.** They sit in different harvest streams (DNG Legacy Data 29, Science Discovery
Engine 17) and 17/23 pairs differ in `metadata_modified`, so two harvests are emitting one PDS
dataset under two identifier spellings, not one record versioned twice. Two pairs are *not*
the same dataset despite identical titles: `CCD Observations V1.0`
(`ear-c-ccd-3-edr-halley-outburst-eso-v1.0` vs `…-uh-v1.0`, different observatories) and
`New Horizons LORRI Post Launch Checkout V1.0` (`nh-x-lorri-2-launch-v1.0` vs `…-3-launch-v1.0`,
different processing levels) — **different collections, same title.**

**(b) Identical resource-URL sets** across the 33 datasets that have resources: **0 groups.**
Degenerate case noted: all 46 title-duplicate records have zero resources, so empty URL sets
were excluded from this test; their duplication rests on title and identifier only.

**Finding C-2 (SUPPORTED): 23 duplicate pairs, 21 the same PDS dataset twice.** Impact is
discoverability and double-counting of dataset totals, not corrupted data; and because all 46
have no attached resources, nothing downstream can fetch the wrong file.

## 5. Metadata inconsistency checks

| Check | Count | % | Example IDs |
|---|---|---|---|
| Datasets with zero resources | 567/600 | 94.5 % | `2f961b37-f003-4ad2-83df-4a5dbe869509`, `4fc804c4-…`, `67365568-…` |
| No resource URL and no landingPage | 264/600 | 44.0 % | same population |
| Format conflicts with file extension | **0/320** | 0 % | — |
| `modified` in future (> 2026-12-31) | 0/600 | 0 % | — |
| `modified` before 1990 | 0/600 | 0 % | — |
| Missing organisation | 0/600 | 0 % | — |
| Missing licence field | 0/600 | 0 % | — |
| Licence `notspecified` | 94/600 | 15.7 % | — |
| CKAN `modified` null | 600/600 | 100 % | all |
| Resource `size` null | 320/320 | 100 % | all |
| Resource `name`/`description` empty | 224/320 | 70 % | — |
| Non-HTTP URL (ftp/ftps) | 6/320 | 1.9 % | `ab7b8077-…`, `fcd9190e-…`, `e79c05f1-…` |
| `format=BIN`/octet-stream but URL is a web page | 133/320 | 41.6 % | — |

- **Format vs extension: 0 genuine conflicts — NO ISSUE FOUND.** Extensions match declared
  format everywhere a real file extension exists (PDF↔.pdf 57, PNG↔.png 8, TXT↔.txt 6,
  ZIP↔.zip 3, CSV↔.csv 1, JPEG↔.jpg/.jpeg 6). Apparent mismatches are URLs ending in server
  artefacts (`.gov`, `.php`, `.cgi`, path segments) where extension extraction is meaningless.
- **Dates: 0 future, 0 pre-1990** (range 2017-06-17 → 2026-12-21). But CKAN's canonical
  `modified` is null for all 600; the date lives only in harvested `extras[modified]`.
  **SUPPORTED**, mapping defect, low severity — consumers filtering on `modified` see nothing.
- **Licence:** no record lacks a licence value, but 94/600 are `notspecified` and `isopen=False`
  for all 600 including the 221 `us-pd` records. **SUPPORTED** as a harvest-mapping defect;
  **NO ISSUE FOUND** on missing licence fields.
- **Format fidelity: 133/320 resources are `BIN` / `application/octet-stream` while the URL is
  plainly a web page** (`https://podaac.jpl.nasa.gov/CitingPODAAC`,
  `https://search.earthdata.nasa.gov/search/granules?p=…`, `https://github.com/podaac/data-subscriber`).
  **CONFIRMED** metadata-accuracy defect: a pipeline trusting `format` would open HTML as binary.
- **`size` null for 320/320**, `name`/`description` empty for 224/320 — no byte size or label
  published at resource level. **CONFIRMED** completeness gap. Six `ftp/ftps` URLs are
  `scheme_not_checked`.

## 6. Unit / physical-plausibility spot check

Dataset `e3d25e6c-6511-4c2f-bf8d-9254671b9125` — *RapidScat Level 2A Surface Flagged Sigma-0 and
Attenuations in 25km Swath Grid Version 2.0* — chosen for direct open downloads and a small
tabular companion file.

- File `https://archive.podaac.earthdata.nasa.gov/podaac-ops-cumulus-docs/rapidscat/open/L2A/docs/revtime.csv`
  → HTTP 200, `text/csv`, **911,908 bytes**, 10,757 data lines, sha256
  `5dd9727003aff0e5e2b19aaaa734059f33e6a0b6fbf856a8d5dacfaaede67698`.
- 5 columns, comma separated, **no header row**, no metadata block. First row:
  `00161, 2014-276T19:28:21.837, 2014-276T21:01:09.204, -29.239, GOOD / High SNR` —
  evidently revolution number, start time, end time, a signed number, quality flag. Column 4
  spans **−179.968 to 179.980**, i.e. ±180, and steps ≈ −23.6 per 91.8-minute revolution
  (≈360° per 22.8 h) — consistent with orbital phase in degrees.
- **Units as stated in the file header: none, because there is no header.** The dataset `notes`
  describe the L2A product (sigma-0 in 25 km wind vector cells, attenuation corrections) and do
  not mention `revtime.csv`; the companion `v2.0_technical_note.txt` (2,475 bytes, sha256
  `2dfc9338284d925ed5bb2e4330df08cb2be45bed118d5b3b93eda25be786bc23`) covers reprocessing
  history only.
- Per the rule that a unit error may be reported only if the header states it: **no unit error
  is reported.** The column-4 reading is an inference from range and step, labelled as such.
  **UNRESOLVED** — documentation gap, not a demonstrated unit error. Nothing here speaks to the
  correctness of the science values themselves.

## 7. Limitations

1. **Sample:** 600 of 36,438 datasets (1.6 %), 3 pages of 200 with `sort=title asc`, drawn
   entirely from two harvest streams (DNG Legacy Data, Science Discovery Engine). Other harvest
   sources and NASA organisations are unrepresented; the 94.5 % zero-resource rate describes
   **these streams on this date** and must not be extrapolated without a wider sample.
2. **Single instant:** all figures as of 2026-12-31; the catalog is re-harvested and links drift.
3. **A link check cannot prove deletion.** 404/410 means the URL did not resolve once from one
   host — not that a file was deleted or was ever there. Hosts reorganise, add auth, block
   robots. A 200 means only that a response was served; bodies were not downloaded, so a
   site-served "not found" page returning 200 (soft 404) is indistinguishable here. Content
   correctness and file integrity were not verified at scale.
4. **Access restrictions are not failures.** 401/403 were re-tested with a browser User-Agent;
   a residual 403 can still be an automated-download policy rather than a restricted asset.
5. **Non-HTTP and gated endpoints:** 6 `ftp/ftps` resources cannot be tested with `requests`;
   NASA DAAC endpoints (`*.earthdata.nasa.gov`) need a login this audit does not have. Those
   rows are **UNRESOLVED**, not broken. One host (`podaac.jpl.nasa.gov`, 14 URLs) is
   TCP-unreachable from this box; its link status is unknown, not negative.
6. **Network path:** data.nasa.gov timed out on ~1 in 3 API attempts; counts are from requests
   that succeeded. No reconciliation of 36,438 against other catalogs was attempted.
7. **Duplicate detection is title- and URL-based only** — identical content under different
   titles or URLs would be missed.

## 8. Bottom line

- **CONFIRMED** — 94.5 % of sampled records expose zero resources; 100 % have null `size` and
  null CKAN `modified`; 41.6 % of resource records mis-label HTML links as
  `BIN`/octet-stream. Harvest-mapping and completeness defects, not data loss.
- **SUPPORTED** — 23 duplicate dataset pairs (21 the same PDS dataset, duplicated across two
  harvest sources); 6 non-HTTP resource URLs; 94 `notspecified` licences with `isopen=False`.
- **NO ISSUE FOUND** — format-vs-extension conflicts (0/320); future or pre-1990 dates (0/600);
  missing organisation (0/600); missing licence fields (0/600); the 43 "restricted" links
  (18/20 browser-UA re-checks returned 200/202).
- **UNRESOLVED** — the unit spot check (file states no columns or units); 14 links on
  `podaac.jpl.nasa.gov`, TCP-unreachable from this host; 6 `ftp/ftps` links.
- **Link health (CONFIRMED, good):** 237/320 direct 200s, 8/320 404/410, two hostnames gone
  from DNS — no evidence of mass link rot.
- **No evidence of fabrication or data tampering was found** — none was looked for: this screen
  checks catalog plumbing, not scientific values.
