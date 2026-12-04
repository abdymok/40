# Stage 259 checkpoint — Komyshuvakha final 72-death update timestamps

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 258](STAGE-258-CHECKPOINT.md)

## Finding

The 72-death Komyshuvakha incident record had two independent reports confirming the final toll after the two-week search-and-rescue operation, but both source publication times and the final 55→72 revision timestamp were date-only or null.

## Corrections made

- Set the Ukrinform report's `published_at` to `2026-11-16T20:45:00+02:00`, as listed in the Ukrinform regional-news archive.
- Set the Ukrainska Pravda report's `published_at` to `2026-11-16T20:58:00+02:00`.
- Set the final 55→72 revision's `recorded_at` to `2026-11-16T20:45:00+02:00`, the earliest dated report in the source set.
- Preserved the Nov. 16 `ledger_effective_at` date.
- Preserved the exclusion of four people still missing.
- Updated the README, reconciliation, historical-inclusion queue and change log.

## Result

The final toll remains 72. No incident count, source count, revision count, public minimum, daily total or historical-inclusion decision changed. The CSV does not export `published_at`, so its exported fields are unchanged.

## Inventory after Stage 259

- 228 incident records.
- 722 source records.
- 549 final documented incident deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

## Resume point

Continue the individual-record source audit, prioritizing primary and independent source publication times for high-impact revisions. Do not reopen the final 72-death count or the four-person missing-person exclusion without new evidence.
