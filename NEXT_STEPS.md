# Next steps

## Immediate (this week)

1. Fold Team E and Team E2 verdicts into `reports/findings.json`, downgrading any finding they
   REFUTE and adding the refutation to `research/unresolved-findings.md`.
2. Open a `CHANGELOG.md` entry for every status change, with the date and reason.
3. Commit the register diff; tag `v0.1`.

## Short term

4. NTRS sweep from a host with access (see `RESEARCH_QUEUE.md` P1.1). Until then every report says
   "NTRS unreachable" in its limitations.
5. Full-text comparison of the Langhoff pairs (P1.2). This is the single open item that could change a
   finding's status.
6. Retraction Watch cross-check (P2.4).
7. Landsat Collection 1→2 and MODIS dead-detector checks (P2.5, P2.6) — cheap, primary, and directly
   relevant to "NASA changed the numbers" claims.

## Medium term

8. A paper-level reproducibility test: pick a NASA paper with a public dataset and reproduce one
   published table (P3.11).
9. Caption-drift check on images.nasa.gov via Wayback (P3.10) — the one image question this pass could
   not answer.
10. Add GitHub Actions: run the unittest suite, `scripts/verify_hashes.py` and a link check of the
    source index on every push. No secrets required, so no secret exposure risk in Actions.

## Reporting discipline to keep

- Never state a rate from a convenience sample without its denominator.
- Never convert an automated detection into a finding without a human/vision check of the artifact.
- Keep DISPROVEN findings in the register.
- Quote notices verbatim; a paraphrase of a retraction reason is a claim, not evidence.
- When a lane's claim cannot be independently re-checked, record it as `partial` in `SOURCES.md` and
  say so in the finding.
