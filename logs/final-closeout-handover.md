# Final closeout handover log

Append one entry after each working session. Record Kyiv-time timestamp, branch, commit, factual cutoff, validator results and open issues. Do not include credentials or private source material.

| Kyiv timestamp | Branch | Commit | Factual cutoff | Validator results | Open issues |
|---|---|---|---|---|---|
| 2026-12-25 15:18 Kyiv | `sop-final-closeout-2026-12-25` | `9a312ca` | Fatality figures on `main` current through 2026-12-23 | Main: fatality-ledger validator passes (307 incidents, 697 documented deaths; per operator report) | `dec-26-fatality-reconciliation-prep` at `6b7a8db` fails fatality-ledger validation: Bylbasivka evidence classification; duplicate Sloviansk source ID. 2026-12-25 not yet reconciled. Remove premature Dec. 26 00:01 stamp until Dec. 25 is checked. |

| 2026-12-25 15:31 Kyiv | `dec-26-fatality-reconciliation-prep` | `c5f536a` (with ledger fix `2e6d589`) | Fatality ledger and public minimum through 2026-12-24; initial source scan through 2026-12-25 15:31 Kyiv | Corrected two known ledger validator defects; full validator and chronology checks still pending. Prep ledger: 311 incidents, 703 documented deaths, 910 sources, 400 revisions. | Dec. 25 evening evidence still to check before 00:01 cutoff. Public minimum remains ≥646 through Dec. 24 pending final review. Kyiv alert snapshot remains 506 intervals / 16d 14h 28m 10s through Dec. 23 17:49; check fresh city source and post-cutoff evidence. Stale Dec. 23 dashboard photo and cutline removed from prep page. |
