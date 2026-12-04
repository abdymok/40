# Stage 271 checkpoint — Kramatorsk Suspilne report date

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 270](STAGE-270-CHECKPOINT.md)

## Finding

The source record `KRAMATORSK-05-SUSPILNE-2026-11-05` had null publication metadata. Suspilne Donbas's article states that the attack and its communication with the Donetsk Regional Prosecutor's Office spokeswoman occurred on Nov. 5.

## Correction made

- Set `published_at: 2026-11-05`, date-only.
- Left the exact publication time unspecified because the article page does not expose one.
- Preserved the one-death incident toll and all public-subtotal treatment.
- Updated the README, reconciliation, historical-inclusion queue and change log.

## Result

One source record now has a defensible publication date. No incident count, death count, revision, public minimum, daily total or historical-inclusion decision changed. The CSV does not export `published_at`, so its exported fields are unchanged.

## Inventory after Stage 271

- 228 incident records.
- 722 source records.
- 549 final documented incident deaths.
- 305 revision entries: 246 with non-null `ledger_effective_at`, 59 with `ledger_effective_at: null`; all 305 have `recorded_at` values.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

## Resume point

Continue the source-date audit. Where an article body explicitly establishes its publication day but no time, record the date only. Do not infer times from crawl metadata.
