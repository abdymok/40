# Stage 270 checkpoint — Korotych Suspilne report date

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 269](STAGE-269-CHECKPOINT.md)

## Finding

The source record `KOROTYCH-SUSPILNE-2026-10-21` had null publication metadata. Suspilne Kharkiv's article page is dated Oct. 21 and reports two deaths in the overnight drone attack on Korotych.

## Correction made

- Set `published_at: 2026-10-21`, date-only.
- Documented that the article notes an 11:00 update about an additional injured child.
- Did not use 11:00 as the original publication time because the page does not expose that timestamp.
- Preserved the two-death incident toll and all public-subtotal treatment.
- Updated the README, reconciliation, historical-inclusion queue and change log.

## Result

One source record now has a defensible publication date. No incident count, death count, revision, public minimum, daily total or historical-inclusion decision changed. The CSV does not export `published_at`, so its exported fields are unchanged.

## Inventory after Stage 270

- 228 incident records.
- 722 source records.
- 549 final documented incident deaths.
- 305 revision entries: 246 with non-null `ledger_effective_at`, 59 with `ledger_effective_at: null`; all 305 have `recorded_at` values.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

## Resume point

Continue the source-date audit. When an article exposes an update time but not its original publication time, record only the confirmed date and explain the distinction in the source note.
