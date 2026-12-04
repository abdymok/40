# Stage 261 checkpoint — Komyshuvakha Nov. 3–4 update-source dates

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 260](STAGE-260-CHECKPOINT.md)

## Finding

The Nov. 3–4 sequence for the 72-death Komyshuvakha incident contained several media and regional-administration sources with null publication metadata. The revision history already preserved the 07:40, 11:40, 15:52 and 11:52 update times, but the corresponding source records were incomplete.

## Corrections made

- Suspilne Zaporizhzhia report covering the Nov. 3 29- and 31-death updates: set date-only `2026-11-03`; no reliable first-publication time was established.
- Ukrainska Pravda's Nov. 3 report of 33 deaths: `2026-11-03T15:52:00+02:00`.
- Ukrainska Pravda's Nov. 4 report of 37 deaths: `2026-11-04T11:52:00+02:00`.
- Zaporizhia Regional Military Administration's Nov. 4 update to 40: set date-only `2026-11-04`; no reliable exact time was established.
- Updated revision reasons to document the archive times and preserved the existing revision timestamps.
- Updated the README, reconciliation, historical-inclusion queue and change log.

## Result

The incident's final toll remains 72. No incident count, source count, revision count, public minimum, daily total or historical-inclusion decision changed. The CSV does not export `published_at`, so its exported fields are unchanged.

## Inventory after Stage 261

- 228 incident records.
- 722 source records.
- 549 final documented incident deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

## Resume point

Continue the individual-record source audit. Keep date-only precision where the exact publication time cannot be established. Do not infer timestamps from the order of Telegram posts or from later media updates.
