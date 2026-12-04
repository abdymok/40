# Stage 266 checkpoint — Darnytsky Ukrainska Pravda publication time

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 265](STAGE-265-CHECKPOINT.md)

## Finding

The source record `DARNYTSKY-07-UP-2026-10-07` had null publication metadata. The linked Ukrainska Pravda article page gives an explicit byline timestamp of Oct. 7 at 18:06 Kyiv time.

## Correction made

- Set `published_at: 2026-10-07T18:06:00+03:00`.
- Recorded that the report's background identifies two people killed in the Darnytsky district during the overnight ballistic-missile attack.
- Distinguished this explicit article publication timestamp from the archive-visible update time recorded in Stage 265.
- Preserved the two-death incident toll and all historical-subtotal decisions.
- Updated the README, reconciliation, historical-inclusion queue and change log.

## Result

One additional source record now has a verified publication timestamp. No incident count, death count, revision, public minimum, daily total or historical-inclusion decision changed. The CSV does not export `published_at`, so its exported fields are unchanged.

## Inventory after Stage 266

- 228 incident records.
- 722 source records.
- 549 final documented incident deaths.
- 305 revision entries: 246 with non-null `ledger_effective_at`, 59 with `ledger_effective_at: null`; all 305 have `recorded_at` values.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

## Resume point

Continue the individual-record source-date audit. Prefer explicit article bylines and original post timestamps. Distinguish first-publication times from later archive update times, and leave dates unresolved where the available source does not establish them.
