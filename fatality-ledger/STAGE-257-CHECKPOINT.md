# Stage 257 checkpoint — Dnipro railway-station initial source timestamp

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 256](STAGE-256-CHECKPOINT.md)

## Finding

The Oct. 29 Dnipro railway-station incident record already recorded the initial 13-death update at 11:29 Kyiv time, but the corresponding original Hanzha Telegram source had a null `published_at` value.

## Correction made

- Added `published_at: 2026-10-29T11:29:00+03:00` to source `DNIPRO-STATION-HANZHA-2026-10-29-32901`.
- Clarified the source note: the post reported 13 deaths and its timestamp matches the initial 13-death revision.
- Preserved the 13→14 revision at 13:55 on Oct. 29 and the 14→15 revision at 05:17 on Oct. 30.
- Updated the README, reconciliation, historical-inclusion queue and change log.

## Result

This is a source-metadata correction only. The final toll remains 15, with no incident count, source count, revision count, public minimum, daily total or historical-inclusion decision changed.

## Inventory after Stage 257

- 228 incident records.
- 722 source records.
- 549 final documented incident deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

## Resume point

Continue the individual-record source audit, prioritizing exact primary-source publication times and source-to-revision mapping. Do not reopen the Dnipro railway-station count sequence unless new contradictory evidence appears.
