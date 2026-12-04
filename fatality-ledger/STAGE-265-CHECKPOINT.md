# Stage 265 checkpoint — Solomiansky shop-strike Ukrainska Pravda archive time

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 264](STAGE-264-CHECKPOINT.md)

## Finding

The source record `SOLOMIANSKY-SHOP-UP-2026-10-08` had null publication metadata. Ukrainska Pravda's English and Ukrainian Oct. 8 archives list the report at 11:44 Kyiv time and mark it as updated.

## Correction made

- Set `published_at: 2026-10-08T11:44:00+03:00`.
- Explicitly documented that 11:44 is the archive-visible update time, not a verified original first-publication time.
- Preserved the report's casualty sequence: initially two deaths, then updated after police identified three victims.
- Preserved the final three-death incident toll and all historical-subtotal decisions.
- Updated the README, reconciliation, historical-inclusion queue and change log.

## Result

One source record now has a qualified archive-visible timestamp. No incident count, death count, revision, public minimum, daily total or historical-inclusion decision changed. The CSV does not export `published_at`, so its exported fields are unchanged.

## Inventory after Stage 265

- 228 incident records.
- 722 source records.
- 549 final documented incident deaths.
- 305 revision entries: 246 with non-null `ledger_effective_at`, 59 with `ledger_effective_at: null`; all 305 have `recorded_at` values.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

## Resume point

Continue the individual-record source-date audit. Treat archive labels marked “updated” as update timestamps, not original publication times, unless the source separately exposes the original timestamp. Prefer date-only precision when no reliable time is available.
