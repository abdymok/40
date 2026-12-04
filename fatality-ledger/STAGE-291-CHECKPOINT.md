# Stage 291 checkpoint — Suspilne Kharkiv Balakliia publication timestamp

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 290](STAGE-290-CHECKPOINT.md)

## Finding

The source record `BALAKLIIA-SUSPILNE-2026-11-16` had null publication metadata. Suspilne Kharkiv's original article is listed in the publisher's own Nov. 16, 2026 archive at **12:52**. The archive entry links to the exact article URL already recorded in the ledger.

The article itself shows subsequent updates at 13:15 and 13:25. Those update times are distinct from the original publication time. Ukraine was on UTC+2 on Nov. 16, 2026.

## Correction made

- Set `published_at: 2026-11-16T12:52:00+02:00`.
- Updated the source note to identify the publisher's archive as the timestamp evidence and distinguish the original publication from later updates.
- The incident's `last_verified_date` was already Dec. 4 and did not change.
- No exported CSV field changed. The CSV was therefore not regenerated.
- Updated the README, reconciliation, historical-inclusion queue and public change log.

## Result

The incident remains at one documented death. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 91 null `published_at` values before this correction and now has 90.

## Resume point

Continue the source-date audit from the 90 remaining null publication dates. Use the original publisher's own archive to establish original publication time, and keep later article updates separate.
