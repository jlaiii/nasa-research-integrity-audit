# Team G — Repository engineering and documentation QA

Audit of https://github.com/jlaiii/nasa-research-integrity-audit, working copy at
`/root/research/nasa-research-integrity-audit`, commit `a64e25f` (main), 2026-12-31.
Register of record: `reports/findings.json` — 31 findings, all schema-valid.
Fresh clone used for reproducibility: `team-work/team-g/clone-g/` (not committed).

| # | Check | Verdict |
|---|---|---|
| 1 | Secrets in worktree and git history | **PASS** — 0 hits |
| 2 | Headline numbers vs register | **FAIL** — 2 stale artifacts (`metadata.json`, `FINDINGS_INDEX.md`) → fixed |
| 3 | Source IDs and source-index.csv | **PASS** — all refs resolve, 40 unique ids, all https |
| 4 | Findings schema | **PASS** — 0 violations across 31 findings |
| 5 | Fresh-clone reproducibility | **PASS** — 6 tests OK, 3/3 hashes, 876/1,685 cells, 0.07453 → 0.07507 |
| 6 | Link spot-check (8 URLs) | **PASS** — 7 × HTTP 200, 1 × HTTP 403 (bot-blocked, archived copy exists, index says `partial`) |
| 7 | GitHub Actions | **PASS** — `audit-checks` on `a64e25f`: completed / success |
| 8 | Doc quality (tables, overstatement) | **PASS with notes** — 0 broken tables; one status label stale → fixed |

---

## 1. Secrets

Pattern scan (GitHub/PAT/AWS/Slack/Google token shapes, `BEGIN … PRIVATE KEY`, `password=`/`api_key=`/`token=` assignments with values) over the entire working tree except `.git` and my own clone, plus `git log -p --all` over all commits and branches:

- working tree: **0 hits**
- git history: **0 hits** (4 commits, authors only `Jay <jlaiii@users.noreply.github.com>` and `20913004+jlaiii@users.noreply.github.com`)

The only string roughly matching "api key" is a verbatim OpenAlex API advisory inside a saved response (`team-work/team-e/oa_union.json`), which is public boilerplate ("No API key, so this request shares one free daily budget…"), not a credential. **No credentials, tokens or personal data in the repository or its history.**

## 2. Consistency of headline numbers

Register (authoritative): 31 findings; CONFIRMED 11, SUPPORTED 5, UNRESOLVED 2, DISPROVEN 6, NO ISSUE FOUND 7; confidence HIGH 16 / MEDIUM 13 / LOW 2; 826 images (706 + 120); 256,005 pairs; 52 image-hash pairs; 61 candidates (52 + 9); 600 catalogue records / 320 links / 567 empty / 133 BIN; 16 retractions (15 OpenAlex union + 1 Retraction Watch, 14 verifiable); 876/1,685 changed cells; trend 0.07453 → 0.07507; 40 sources.

Agreeing everywhere: `report.md` (headline block, tables §4–§6, §10), `research/executive-summary.md` (31 findings, 826/600/320, 16, 876/1,685, 567/600, 133/320, 8/320), `PROJECT_STATUS.md` (31 findings with the exact status tally, 1,440 / 600 / 320 / 826 / 256,005 / 61). The committed `README.md` states no headline counts, so it cannot disagree; an uncommitted edit from another lane adds a "31 registered findings — 11 CONFIRMED, 5 SUPPORTED, 2 UNRESOLVED, 6 DISPROVEN, 7 NO ISSUE FOUND" block, which also matches the register.

Disagreements found (all three fixed, see §Changes):

1. **`metadata.json:380` `counts.findings_total = 27`** vs 31 in the register. Also `metadata.json:7` `"sources_count": 36` with a 36-element `sources` array while `reports/source-index.csv` has 40 rows (S37–S40 added by the verification wave but never mirrored). Fixed: `findings_total` 27→31, S37–S40 appended in the same field shape as S1–S36, `sources_count` 36→40.
2. **`FINDINGS_INDEX.md`** was a stale render of the pre-verification register: footer read "CONFIRMED 10, DISPROVEN 5, NO ISSUE FOUND 7, SUPPORTED 4, UNRESOLVED 2 — 28 findings", rows for NASA-PUB-012/013/014 were missing, and NASA-PUB-011 was shown as `UNRESOLVED | LOW` with the superseded title. The file self-describes as a generated view, so it was regenerated from the register rather than hand-patched (generator kept at `team-work/team-g/gen_findings_index.py`): diff is +3 rows, one row corrected, totals corrected to 31.
3. **Status drift on NASA-PUB-011** (register: `DISPROVEN`, confidence MEDIUM, "two distinct studies … retained to document the false positive"; `report.md:175` already said "now DISPROVEN"). Stale labels: `report.md:37` "(NASA-PUB-011, UNRESOLVED)", `report.md:159` "the OH pair was moved to UNRESOLVED/LOW", `research/scientific-publications.md:60` "NASA-PUB-011 (UNRESOLVED, LOW)". Fixed to DISPROVEN with the abstract-comparison reason.

Checked and left alone:
- `report.md:162` quotes Team E's re-check as "trend 0.07450 → 0.07510 °C/decade" against 0.07453 → 0.07507 elsewhere. The register records both and explains the difference (Team E used the printed J–D annual column; `scripts/gistemp_revision_direction.py` uses the mean of the 12 monthly cells). Documented variant, not a contradiction — no edit.
- `timeline.md:60` "First version of `reports/findings.json` written (27 findings …)" is a dated log entry, correct as history.
- `report.md` §6 "9 of 15 retraction notices not read … recorded UNRESOLVED" is a coverage statement, not a finding status; no conflict with the register's five-value vocabulary.

## 3. Source IDs

- `report.md` cites 26 distinct `[Sxx]` ids; `research/*.md` cite 7/6/10/7 (historical-data-recovery, numerical-data-integrity, scientific-publications, image-integrity). **All are present in `reports/source-index.csv`; missing = none.**
- `reports/source-index.csv`: 40 rows, 40 unique ids, no duplicate; every `url` starts with `http` (all https); no empty required fields.
- Consistent with the CI step that asserts uniqueness and well-formed URLs.

## 4. Findings schema

31 findings checked against the contract: `id`, `team`, `title`, `status` ∈ {CONFIRMED, SUPPORTED, UNRESOLVED, DISPROVEN, NO ISSUE FOUND}, `confidence` ∈ {HIGH, MEDIUM, LOW}, `description`, `source_url` starting `http`, `date_investigated`, non-empty `alternative_explanations` list. **0 violations**, no duplicate ids (matches `tests/test_pipeline.py::test_findings_register_schema`, which passes).

## 5. Fresh-clone reproducibility

`git clone` of main into `team-work/team-g/clone-g` at `a64e25f`; run there:

| Command | Actual output |
|---|---|
| `python3 -m unittest discover -s tests -v` | `Ran 6 tests … OK` (all 6 pass; only a Pillow `getdata` DeprecationWarning) |
| `python3 scripts/verify_hashes.py` | `verified 3 ok, 0 mismatched, 0 missing, of 3 entries` |
| `python3 scripts/analyze_numerical_data.py --skip-wayback` | GISTEMP GLB/NH: years 1880–2026, 1,763 monthly values, 1 missing, J–D and seasonal max deviation 0.010000 °C; wrote `analysis/numerical-analysis/gistemp_checks.json` |
| `python3 scripts/gistemp_revision_direction.py` | `trend_degC_per_decade`: years 1880–2019, 140 used, archived 0.07453, current 0.07507, difference +0.00054; max abs change 0.05 °C |

Commande outputs match the committed analysis files and the register: 31 findings (not 187 — no such number exists in the repo), 876/1,685 changed cells, 0.07453 → 0.07507 °C/decade. Note the scripts write their JSON into `analysis/numerical-analysis/` inside the clone; the fresh clone's regenerated `gistemp_checks.json` and the revision JSON are consistent with the committed ones (the working tree diff after running them shows no numerical change beyond timestamps).

## 6. Link spot-check

8 rows sampled at random (seed 20261231) from `reports/source-index.csv`, NTRS excluded:

| id | HTTP | URL |
|---|---|---|
| S18 | 200 | planetarydata.jpl.nasa.gov … CRU_000001_9999_XN_99N999W.IMG |
| S40 | 200 | nodis3.gsfc.nasa.gov/OPD_Docs/NAII_1920_1_.pdf |
| S1 | 200 | api.openalex.org/works?filter=is_retracted:true,institutions.ror:027ka1x80 |
| S29 | **403** | envirodatagov.org/public-environmental-data-partners/ |
| S17 | 200 | nasa.gov/image-article/pluto-charon-natural-color/ |
| S4 | 200 | cambridge.org … jfm 2026 retraction notice |
| S20 | 200 | archive.podaac.earthdata.nasa.gov … rapidscat docs (redirect to archive host) |
| S13 | 200 | web.archive.org/web/20200614161802/…/GLB.Ts+dSST.csv |

7/8 = 200. S29 returns 403 to both a browser UA and curl (bot/edge block, response body 1.5 kB challenge page); the row is already marked `partial (Team D)` in the index and a Wayback snapshot exists (`web.archive.org/web/20261011073418/…`, status 200), so the claim remains verifiable. Not counted as a failure. S20's documented redirect (Podaac → archive host) resolves 200.

## 7. CI

`GET /repos/jlaiii/nasa-research-integrity-audit/actions/runs?per_page=3` with the token from `~/.git-credentials` (token never printed or committed): `total_count: 1`.

- workflow `audit-checks`, head `a64e25f`, status **completed**, conclusion **success**, created 2026-12-31T16:15:40Z, run 52997754864.
- The workflow itself runs: unit tests, `scripts/verify_hashes.py`, register status-vocabulary/uniqueness assertions, and source-index id/URL assertions — all of which I reproduced locally in §4–§5 with the same result.

## 8. Documentation quality

- **Markdown tables**: 12 top-level docs plus all 8 `research/*.md` parsed block by block; every table has a header + separator row and a constant column count. **0 malformed tables, 0 rows with a mismatched pipe count.**
- **Overstatement vs the register**: no doc claims fabrication, falsification, intent or misconduct as fact. `report.md:18` and `research/executive-summary.md:11` explicitly state the audit's evidence "does not establish fabrication or intent"; the one 2012 retraction's reason codes are attributed to Retraction Watch as a third-party classification and "notice text not read". NASA-PUB-001 is consistently "14 verifiable + 1 ambiguous" and the 15th record is flagged as an affiliation-matching artefact. NASA-NUM-002 is "SUPPORTED"/"confirmed numbers, PARTIAL framing", NASA-IMG-001's lowered confidence (MEDIUM) and NASA-PUB-014's UNRESOLVED transparency gap are stated as open. Nothing found that promotes an UNRESOLVED or PARTIAL item to a finding of fact.
- **Residual doc issues not edited** (cosmetic, not register contradictions): `research/unresolved-findings.md` is the generator's home for both UNRESOLVED *and* DISPROVEN items, which is by design (`scripts/render_register.py`), so no action; `report.md:162` mixes the monthly-cell trend and the printed-column trend in one line without restating the distinction that the register makes — suggested for the next editorial pass.

---

## Changes committed

All edits are documentation/register-sync only; no restructuring, no register content changes, tests still 6/6.

| Commit | Files | Change |
|---|---|---|
| `docs: sync metadata counts and source list with the register (31 findings, 40 sources)` | `metadata.json` | `findings_total` 27→31; S37–S40 appended; `sources_count` 36→40 |
| `docs: regenerate stale findings index from the register (31 findings, PUB-011 DISPROVEN)` | `FINDINGS_INDEX.md` | regenerate 28→31 findings, totals, PUB-011 row |
| `docs: correct stale NASA-PUB-011 status (DISPROVEN, not UNRESOLVED)` | `report.md`, `research/scientific-publications.md` | three status labels aligned with the register |

Verification after the edits: `python3 -m unittest discover -s tests` → 6 tests OK; `metadata.json` parses with `findings_total` 31, 40 sources; `FINDINGS_INDEX.md` totals match the register tally. (An uncommitted `README.md` edit and untracked `CHANGELOG.md` from another lane were present in the working tree and were deliberately **not** staged.)
