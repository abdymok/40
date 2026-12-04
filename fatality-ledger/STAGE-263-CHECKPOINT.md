# Stage 263 checkpoint — Pryluky initial and final source dates

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 262](STAGE-262-CHECKPOINT.md)

## Finding

The Oct. 7 Pryluky incident record already contained the official initial 14-death post from Chernihiv Regional Military Administration head Viacheslav Chaus and Suspilne Chernihiv's final 22-death report, but both source records had null publication metadata.

## Corrections made

- Set `published_at: 2026-10-07` for `PRYLUKY-CHAUS-2026-10-07-32184`, the initial official 14-death post.
- Set `published_at: 2026-10-08` for `PRYLUKY-SUSPILNE-2026-10-08`, the morning report confirming 22 deaths and 54 injured.
- Kept both dates date-only because exact publication times were not independently established.
- Left the OHCHR October report's `published_at` null because the PDF does not expose a reliable publication date.
- Preserved the Oct. 11 first confirmed selected-subtotal inclusion date for the final 22-death toll.
- Preserved all interim revisions (14, 16, 18, 19, 20) as non-additive.
- Updated the README, reconciliation, historical-inclusion queue and change log.

## Result

The final toll remains 22. No incident count, source count, revision count, public minimum, daily total or historical-inclusion decision changed. The CSV does not export `published_at`, so its exported fields are unchanged.

## Inventory after Stage 263

- 228 incident records.
- 722 source records.
- 549 final documented incident deaths.
- 305 revision entries: 246 with non-null `ledger_effective_at` and 59 with `ledger_effective_at: null`; all 305 have `recorded_at` values.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

## Resume point

Continue the individual-record source audit. Keep publication dates date-only unless a reliable exact time is available. Do not convert interim Pryluky casualty updates into additive fatality batches.
