# Stage 290 checkpoint — Suspilne Chernihiv publication timestamp

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 289](STAGE-289-CHECKPOINT.md)

## Finding

The source record `CHERNIHIV-SUSPILNE-2026-11-16` had null publication metadata. Suspilne Chernihiv's original article is listed in the publisher's own Nov. 16, 2026 archive at **13:04**. The archive entry links to the exact article URL already recorded in the ledger. The article was subsequently updated on Nov. 17, so the archive's original publication timestamp must not be confused with the later update.

Ukraine was on UTC+2 on Nov. 16, 2026.

## Correction made

- Set `published_at: 2026-11-16T13:04:00+02:00`.
- Updated the source note to identify the publisher's archive as the timestamp evidence and distinguish original publication from the Nov. 17 update.
- The incident's `last_verified_date` was already Dec. 4 and did not change.
- No exported CSV field changed. The CSV was therefore not regenerated.
- Updated the README, reconciliation, historical-inclusion queue and public change log.

## Result

The incident remains at three documented deaths. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 92 null `published_at` values before this correction and now has 91.

## Resume point

Continue the source-date audit from the 91 remaining null publication dates. Prefer the original publisher's own archive when it exposes an exact publication timestamp for the corresponding article. Distinguish original publication from later article updates.
