# Stage 267 checkpoint — Desniansky DSNS initial rescue-update date

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 266](STAGE-266-CHECKPOINT.md)

## Finding

The source record `DESNIANSKY-DSNS-2026-10-07-76916` had null publication metadata. A contemporaneous Oct. 7 mirror reproduces the official DSNS post, and Interfax's 00:18 Oct. 8 report cites the same Telegram item.

## Correction made

- Set `published_at: 2026-10-07`, date-only.
- Did not infer an exact time from the later Interfax report.
- Clarified that post 76916 is the initial four-injured rescue update, not the later fatality confirmation.
- Left follow-up post 76920 undated because its own publication date is not independently established.
- Preserved the two-death incident toll and Oct. 11 first confirmed subtotal inclusion.
- Updated the README, reconciliation, historical-inclusion queue and change log.

## Result

One additional source record now has a defensible date. No incident count, death count, revision, public minimum, daily total or historical-inclusion decision changed. The CSV does not export `published_at`, so its exported fields are unchanged.

## Inventory after Stage 267

- 228 incident records.
- 722 source records.
- 549 final documented incident deaths.
- 305 revision entries: 246 with non-null `ledger_effective_at`, 59 with `ledger_effective_at: null`; all 305 have `recorded_at` values.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

## Resume point

Continue the source-date audit. Use date-only precision when independent evidence establishes the date but not the time. Do not transfer a secondary article's publication timestamp to the underlying official post.
