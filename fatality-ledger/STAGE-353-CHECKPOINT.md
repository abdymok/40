# Stage 353 checkpoint — revision-history and dashboard-transition reconciliation

Date: 8 December 2026
Repository: `abdymok/40`
Working branch: `fatality-chronology-crosswalk-2026-12-08`
Pull request: #196 (draft, not deployed)

## Purpose and status

This checkpoint preserves the reconciliation state reported in the interrupted 8 December working session and records the first independent repository verification performed after resumption. It is a continuity record, not a claim that the complete Stage 353 allocation batch has been committed or revalidated.

No changes were made to `main`, the public chronology, the live map, or the original October history in this checkpoint.

## Completed work reported by the interrupted session

The following results were supplied in the session handoff and must not be repeated without a specific reason:

- Revision-history audit of 165 records previously marked unaudited:
  - 159 linked to a dated public-minimum revision at the full final incident toll.
  - Two partial contributions: Dnipro, 3 Nov. (one of two deaths) and Chornomorsk, 11 Nov. (one of four).
  - Four supported exclusions, with reasons retained.
  - Exact effective dates and revision IDs recorded for newly classified records.
- The accounting method was corrected to sum increments from revisions with non-null `ledger_effective_at`, not cumulative `new_value` tolls. The reported full-ledger result is 472 dated incident contributions, matching the independent crosswalk figure.
- November–December dashboard history was extracted as a separate generated file: 139 transitions across 36 dates, from approximately 173 on 2 Nov. to at least 518 on 8 Dec. The reported net rise is 345, including six downward corrections/reversals totalling 10. The sequence was reported continuous, with no unexplained jump between successive recorded dashboard values. These rows remain transition candidates, not incident allocations.
- The original 41-row October history remains separate and preserved.
- The 2 Dec. Kharkiv bus-station dashboard change was consolidated to one +6 transition (464→470). The interim +3 report is retained as a superseded report, not a second dashboard addition.
- The first November block through the 9 Nov. dashboard update was reported reconciled: 24 transitions, 98 deaths added, and 43 incident allocations. Komyshuvakha revisions were treated as increments to one incident. The six-death 5 Nov. addition was traced to five earlier October incidents.
- One date discrepancy remains open: the Vyshhorod death is in a 9 Nov. dashboard-changing commit, while the canonical ledger revision has `ledger_effective_at: 2026-11-10`. Neither date was silently changed.

These session-reported outputs still need to be located in the working files or reconstructed from repository history before they are treated as committed deliverables. In particular, the separate 139-row generated transition file was not present in the tracked `fatality-ledger/` directory listing inspected during resumption.

## Independent repository verification on resumption

The canonical record is:

- Incident ID: `UA-KYI-VYSHHOROD-DISTRICT-2026-11-09-RESIDENTIAL`
- Incident date: `2026-11-09`
- Revision ID: `UA-KYI-VYSHHOROD-DISTRICT-2026-11-09-RESIDENTIAL-REV-001`
- `ledger_effective_at`: `2026-11-10`

The dashboard-changing commit is:

- Commit: `f4549c3de7dcbb044610be7b9a97b3c694628f36`
- Commit time: `2026-11-09T12:32:34Z`
- Message: `Add Vyshhorod fatality to dashboard tally`
- Exact page diff: public minimum changes from approximately 270 to approximately 271, while the displayed cutoff remains through 9 Nov.

Disposition: the incident match is established, but the public dashboard commit date and ledger effective date remain distinct evidence fields. Do not normalize either date merely to make them agree. Reopen only if the underlying dated dashboard sequence or source evidence establishes a correction.

## Accounting invariants

1. A revision's `new_value` is a cumulative incident toll unless the revision explicitly represents an increment. Do not sum cumulative tolls.
2. Public contribution is derived from increments associated with non-null `ledger_effective_at` values, with partial inclusion handled at revision level.
3. A partial contribution must not be promoted to the incident's full final toll.
4. A supported exclusion remains an exclusion, never a balancing adjustment.
5. Downward corrections/reversals remain explicit transitions and are not silently netted into incident allocations.
6. The 45-death aggregate residual in the Stage 352 bridge remains unassigned. It is not a pool from which to force allocations.
7. Preserve the distinct meanings of the 472 dated revision contributions, the 45 aggregate residual, and the 55 raw ledger/dashboard difference described in Stage 352.
8. Do not overwrite or regenerate the original 41-row October history in place. New extraction versions must be separate, dated artifacts.

## Resume point

Continue with the transition candidates after the 9 Nov. dashboard update, beginning 10 Nov. Review each dashboard transition against the dated revision increments in `incidents.json`, then link only where the incident identity and contribution are supported.

For each block, retain:
- source dashboard commit SHA and commit date;
- old and new dashboard values;
- signed transition amount;
- linked incident ID(s) and revision ID(s);
- per-incident increment, not cumulative final toll;
- source/evidence basis;
- classification (full, partial, exclusion, unresolved);
- any correction/reversal and its relationship to prior additions;
- explicit residual/unmatched status where no incident allocation is supported.

Do not infer a match from date or location alone. Do not allocate the 45 aggregate residual. Do not merge, rebase destructively, force-push, or deploy PR #196 while its integration conflict remains unresolved.

## Validation and preservation status

The interrupted session reported that GitHub Actions passed the structural validator with 41 October steps, 95 allocations, 241 pinned incidents and 41 linked commits, and that the GitLab backup passed. Those results are preserved as prior-session reports, not rerun during this resumption.

The Stage 352 branch checkpoint separately records 243 canonical incidents, 572 final documented deaths, 759 source records and 320 revisions. Do not mix these branch-level totals with the older validator counts without identifying the exact artifact/version validated.

`main` remains untouched. PR #196 remains a draft and is not deployed.


## Stage 354 addendum — Vyshhorod discrepancy resolved

The apparent 9/10 Nov. mismatch is resolved by the dashboard commit sequence. Commit `f4549c3de7dcbb044610be7b9a97b3c694628f36` temporarily changed 270→271 on 9 Nov. Commit `757ced8799221a747b0d1fece73ae7d384bbb6ca` reset 271→270 later on 9 Nov. The death was finally added on 10 Nov. by `1ad34cdf25906ea6cc1c99c2d6720e55fcf69adc`, changing 273→274. The ledger's `ledger_effective_at: 2026-11-10` is therefore supported. The earlier 9 Nov. increment is superseded and must not be counted again. Full block details are in `STAGE-354-NOV10-13-RECONCILIATION.md`.
