# Numerical data integrity

**Lead pipeline + Team C. Date of work: 2026-12-31.** Register entries: NASA-NUM-001 … NASA-NUM-005.

## 1. GISTEMP v4: internal consistency

Files: `data/nasa_raw/gistemp_LOTI_monthly.csv` (Land-Ocean, 1880–2026) and `gistemp_NH_monthly.csv`
(Northern Hemisphere), both from `data.giss.nasa.gov` [S10], SHA256 in
`data/manifests/downloads.json`.

Check: recompute the published annual (J-D) column from the 12 published monthly values, and the
seasonal columns from their months; compare with the published column.

| Series | Complete years | J-D deviation = 0 | J-D deviation = 0.01 | max | within rounding |
|---|---|---|---|---|---|
| Global (GLB) | 146 | 135 | 11 | 0.01 °C | yes |
| Northern Hemisphere (NH) | 146 | 129 | 17 | 0.01 °C | yes |

Seasonal columns likewise reproduce to ≤ 0.01 °C. The 0.01 °C cases are the expected double-rounding
artefact: the published monthlies are already rounded to 0.01, so averaging them and rounding again can
differ from a mean computed on unrounded data by one last-place unit. **No year deviates by more than
0.01** — a larger deviation would have been a genuine finding.

Repeated values: 1,763 monthly values, 200 distinct (GLB), 1,563 collisions observed against 1,507
expected if values were uniform on the 0.01 grid over the observed range. At chance level. A
digit-frequency table is stored in `analysis/numerical-analysis/gistemp_checks.json` but is **not**
treated as a test: a rounded anomaly index is not expected to obey Benford, and "looks random" is not
evidence of fabrication.

## 2. GISTEMP v4: revision between 2020 and 2026

Wayback snapshot `20200614161802` of the same CSV [S13] vs the current file:

| Metric | Value |
|---|---|
| Overlapping month cells compared | 1,685 |
| Cells changed | 876 (52 %) |
| Mean signed change (current − archived) | −0.0034 °C |
| Mean signed change, changed cells | −0.0065 °C |
| Changed down / changed up | 637 / 239 |
| Max absolute change | 0.05 °C |
| Most revised decade | 1880s: 116/120 cells, all downward |
| 1880–2019 linear trend, archived → current | 0.07453 → 0.07507 °C/decade (+0.0005) |

**Interpretation.** GISS states the tables are "updated about the 10th of every month" and that
"these updated files incorporate reports for the previous month and also late reports and corrections
for earlier months" [S11], and maintains a dated log of changes [S12] (e.g. 2026-04-09: one station
report off by ~6 °C dropped; 2025-09-11: three faulty reports off by 3–12 °C dropped). A revision is
therefore documented practice, not misconduct, and the measured revision did **not** favour the
warming trend: most changed cells moved *down*, and the trend moved up by 0.0005 °C/decade.

An honest caveat: comparing a 2020 file to a 2026 file bundles six years of monthly updates, including
the documented June 2019 switch to GHCN v4 and later station exclusions, so the 876 changed cells are
the *cumulative* effect, not a single edit.

## 3. data.nasa.gov catalogue screen (CKAN)

`data.nasa.gov` is a CKAN instance exposing 36,438 datasets (2026-12-31) [S19]. Sample: 600 datasets
(3 pages of 200, `sort=title asc`), 2 harvest streams dominate (DNG Legacy Data, Science Discovery
Engine).

| Check | Result |
|---|---|
| Datasets with zero resources | **567 / 600 (94.5 %)** |
| Resources in the sample | 320 across 33 datasets |
| Resource `size` present | 0 / 320 |
| Resource `name` or `description` empty | 224 / 320 |
| Format `BIN` + `application/octet-stream` on an HTML URL | 133 / 320 (41.6 %) |
| CKAN `modified` null (date only in harvested extras) | 600 / 600 |
| `isopen` false | 600 / 600 |
| Format vs file extension conflict | 0 / 320 |
| `modified` in the future or before 1990 | 0 / 600 |
| Missing organisation / missing licence field | 0 / 600 |
| Licence `notspecified` | 94 / 600 |
| Non-HTTP (ftp/ftps) resource URL | 6 / 320 |

Duplicate records: 23 normalised-title pairs (46 records, 7.7 % of the sample); 21 are the same PDS
data set harvested twice under two identifier spellings (e.g. the Cassini RPWS LP potential data set
appearing with a `_s2hz-fj7x` suffix and a `;...::99.0` suffix); 2 pairs share a title but are
different collections. Identical resource-URL sets: 0 duplicate groups (only 33 datasets have any
resource).

Link check of all 320 resource URLs (HEAD, GET fallback, 20 s timeout, 1 req/s):

| Outcome | Count |
|---|---|
| 200 | 237 |
| 401/403 access-restricted (re-tested with browser UA) | 43 |
| Timeout | 14 |
| **404/410 gone** | **8** |
| ftp/ftps not checked | 6 |
| connection / TLS error | 5 |
| 5xx | 3 |
| 444 | 4 |

**A dead link is not a deletion.** These are harvest artefacts: 94.5 % of sampled records never
exposed a file to begin with. The finding is a reproducibility limitation for downstream users, not
evidence of tampering.

## 4. Unit spot check

One downloadable ancillary file, PO.DAAC `revtime.csv` (911,908 bytes, sha256
`5dd9727003aff0e5e2b19aaaa734059f33e6a0b6fbf856a8d5dacfaaede67698`, 10,757 lines) has five
comma-separated columns and **no header, no column names and no units** [S20]. The dataset notes and
companion technical note do not define it. Column 4 spans −179.968 to 179.980 and steps about −23.6° per
91.8-minute orbit, consistent with orbital phase in degrees — an inference, not a documented unit.
Status: **UNRESOLVED** (documentation gap; no unit error is asserted).

## 5. Limitations

- The CKAN sample is title-ordered and dominated by two harvest streams; the 94.5 % zero-resource rate
  must not be extrapolated to the whole 36,438-record catalogue.
- A link check cannot prove deletion, and a 200 cannot exclude a soft-404; bodies were not downloaded.
- Credential-gated DAAC endpoints and 6 ftp/ftps URLs could not be checked.
- Only one small ancillary file was opened for a unit check; no science product values were audited.
- `data.nasa.gov` timed out intermittently from this host (roughly 1 request in 3); all figures come
  from requests that returned 200 with retries logged.
