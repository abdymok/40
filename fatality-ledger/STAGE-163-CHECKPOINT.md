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
- Aligned the Method page and SOP with the dashboard's exact `Civilian fatalities` label and described the figure as a provisional minimum. No count or scope changed.
- Removed bold emphasis from the Method page's evidence and procedural labels to match the unbolded chronology typography.
- Clarified that the 227-record, 578-source figure in the Dec. 4 Kyiv section of the reconciliation note was an interim pre-Stage-162 state. The current ledger is 226 records, 580 sources and 547 deaths.
- Updated the change log and preserved Stage 161 and Stage 162 as historical checkpoints.

## Validation completed after PR #139

PR #139 was merged as `74d0091ce3ddb479a3b73c3c9dea7c824c7eae8f`. All publication checks passed:
- Fatality-ledger and revision-history validator: run 47294466126, success.
- Incident CSV consistency check: passed in the same run and again in Pages build 47294466095.
- Chronology validator: run 47294466183, success.
- Jekyll build and GitHub Pages deployment: run 47294466095, success.
- GitLab backup and main-branch ancestry: run 47294466081, success.
- Daily totals CSV was independently regenerated from `incidents.json` in memory and matched byte-for-byte; Dec. 2 is 11 records and 23 deaths.

The live chronology page now serves the 09:32 update with 500 fatalities and 437 alerts. The web retrieval cache still shows an older Method/change-log copy, so use the merged repository files and successful Pages deployment as the source of truth until that cache refreshes.

## Oct. 8 primary-source follow-up

A Dec. 4 search located the Kyiv Dnipro District State Administration's time-stamped Oct. 8 live update. It records one person killed at 10:38 and one citywide death by 10:52; at 12:13, two bodies were found at the Solomiansky shop, and by 13:11 the citywide total was three. This independently confirms that the early death was distinct from the shop deaths. It does not establish whether the one-death citywide row entered the Oct. 11 ≈80 selected subtotal. The historical-inclusion question therefore remains open, with no change to either current total. Source: https://dnipr.kyivcity.gov.ua/news/vorozha-ataka-na-stolytsiu-8-zhovtnia-informatsiia-onovliuietsia.

## Resume point

Continue without repeating the completed Dec. 2 Zaporizhia allocation, Dec. 4 Malyn recovery, Dec. 4 Kyiv four-death residual, alert reconciliation, or Stage 163 metadata corrections.

Remaining substantive work:
1. Continue the 47-death incident-membership reconciliation from Stage 159. Do not balance the totals or treat the 47 as 47 identified cases.
2. Keep the Oct. 8 Kyiv historical-inclusion question open. The primary Dnipro District State Administration timeline confirms the early death was distinct from the Solomiansky shop deaths, but does not prove whether the row entered the Oct. 11 ≈80 subtotal. Do not change totals without direct inclusion evidence.
3. Continue facility-overlap candidates from the Stage 161 queue. The DTEK Odesa Power Grids review is complete and unresolved; do not repeat it. The Nov. 25 Malyn enterprise may be the NBU Banknote Paper Factory identified on Nov. 27. Do not add a second Malyn group without independent evidence that it is a distinct site.
4. Continue source-link verification, distinguishing structural validity from live resolution.

Base before this pass: `b8b67687b3ea3683a83795cee0e78c0b0dff5d24`.
