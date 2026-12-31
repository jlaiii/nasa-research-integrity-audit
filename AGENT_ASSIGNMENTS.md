# Agent assignments

Seven workstreams plus an independent verification lane, run as concurrent subagents on 2026-12-31.
Each lane owns one directory under `team-work/` and writes its full report to disk before returning.

| Lane | Scope | Directory | Status | Output |
|---|---|---|---|---|
| Lead (orchestrator) | pipeline, image hash scan, GISTEMP checks, DOI validation, repo, register | `scripts/`, `analysis/`, `reports/` | active | 13 findings, 8 scripts, 6 tests |
| A | retractions & corrections, NASA-affiliated | `team-work/team-a/` | complete | 21 records, notice quotes, correction sample |
| A2 | duplicate publication, NTRS record integrity | `team-work/team-a2/` | complete | 1,400-work scan, 2 unresolved pairs, NTRS blocked |
| B | documented image claims, library scan, PDS provenance | `team-work/team-b/` | complete | 3 claims tested, 120-image scan, PDS label |
| C | data.nasa.gov catalogue screen | `team-work/team-c/` | complete | 600 datasets, 320 link checks, duplicate records |
| D | historical recovery (Wayback) | `team-work/team-d/` | complete | 16-URL sample, drift comparisons, retirements |
| F | legitimate explanations | `team-work/team-f/` | complete | 26-entry catalogue, 26/26 primary URLs |
| E | adversarial re-verification | `team-work/team-e/` | running | per-finding verdicts |
| E2 | external record / red team | `team-work/team-e2/` | running | outside-record check, overstatement list |

## Conventions the lanes worked to

- One directory per lane; no lane edits another lane's files or the register.
- Disk-first: the report file is written early and updated as findings land, so a failed return does
  not lose the work.
- Every claim carries a URL and a date; blocked fetches are recorded as limitations with the exact
  error, never silently dropped.
- No lane describes a person or organisation as fraudulent; findings use the five-value status
  vocabulary and the issue-class vocabulary.
- Automated detection output is a lead, not a conclusion.

## What was NOT delegated

- Assembling the register, the source index, the narrative documents and the repo — the lead agent,
  so that the numbers in the register match the artifacts on disk.
- Verification of the lanes' headline claims: the lead re-ran the OpenAlex retraction queries, the
  Crossref metadata for the four Langhoff DOIs, the Science 2000 and 2026 notices, the NASA Blue
  Marble post, the Pluto caption and the AIAA notice page. Team E is re-running the rest adversarially.
