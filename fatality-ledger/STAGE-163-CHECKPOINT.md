# Stage 163 checkpoint — Dec. 4, 2026

## Scope

Post-Stage-162 consistency pass. This stage reconciles the supporting documentation and export metadata with the authoritative incident dataset. It does not reopen the underlying casualty decisions or alter either death total.

## Current figures

- Public provisional minimum: 500 through Dec. 4.
- Incident ledger: 226 records, 580 source records, 547 final documented deaths.
- Revision history: 292 entries, 245 with confirmed `ledger_effective_at` dates and 47 retained as null.
- Net public-to-ledger arithmetic difference: 47. This remains an aggregate membership discrepancy, not an identified list of cases. No balancing adjustment is made.
- Kyiv alerts: 437 completed intervals, totalling 346 hours, 32 minutes and 46 seconds through the Dec. 4, 03:52 all-clear.

## Completed consistency corrections

- Confirmed that `incidents.json` contains 226 records, 580 source records and 547 final documented deaths.
- Confirmed that `incident-ledger.csv` is an exact deterministic export of `incidents.json`; no change was needed.
- Corrected `daily-totals.csv`: Dec. 2 now has 11 incident records and 23 deaths. The Dec. 2 Zaporizhia residual was merged into the Dniprovsky residential-building incident in Stage 162. The Markdown daily table was already correct.
- Synchronized `README.md`, `RECONCILIATION-2026-12-04.md` and `HISTORICAL-INCLUSION-QUEUE.md` with the current 226-record, 580-source inventory and Stage 162 allocation.
- Restored the user's current `Z` house style in the Method page and SOP. The Nov. 27 full-name rule remains documented in the change history as an interim rule, explicitly superseded on Dec. 4.
- Updated the change log and preserved Stage 161 and Stage 162 as historical checkpoints.

## Validation still required

After this branch is merged:
1. Run the fatality-ledger validator and deterministic incident CSV export check.
2. Run the daily totals consistency check against `incidents.json`.
3. Run chronology validation and the Pages build/deployment.
4. Confirm GitLab backup and ancestry.
5. Verify the live chronology, Method page and change log.

## Resume point

Continue without repeating the completed Dec. 2 Zaporizhia allocation, Dec. 4 Malyn recovery, Dec. 4 Kyiv four-death residual, alert reconciliation, or Stage 163 metadata corrections.

Remaining substantive work:
1. Continue the 47-death incident-membership reconciliation from Stage 159. Do not balance the totals or treat the 47 as 47 identified cases.
2. Revisit the Oct. 8 Kyiv historical-inclusion question only if new primary or corroborating evidence becomes available.
3. Continue facility-overlap candidates from the Stage 161 queue. The DTEK Odesa Power Grids review is complete and unresolved; do not repeat it. The Nov. 25 Malyn enterprise may be the NBU Banknote Paper Factory identified on Nov. 27. Do not add a second Malyn group without independent evidence that it is a distinct site.
4. Continue source-link verification, distinguishing structural validity from live resolution.

Base before this pass: `b8b67687b3ea3683a83795cee0e78c0b0dff5d24`.
