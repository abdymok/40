# Stage 279 checkpoint — Suspilne Lypova Dolyna report date

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 278](STAGE-278-CHECKPOINT.md)

## Finding

The source record `LYPOVA-SUSPILNE-2026-11-07` for the Nov. 7 Lypova Dolyna community drone fatality had null publication metadata. Suspilne Sumy's original article appears in the publisher's Nov. 7, 2026 archive at **08:54**. The article covers the reporting period from the morning of Nov. 6 to the morning of Nov. 7 and identifies the fatality in Lypova Dolyna.

The archive does not establish a UTC offset. The ledger therefore records date-only publication metadata and does not infer an offset.

## Correction made

- Set `published_at: 2026-11-07`.
- Updated the source note to record the original publisher archive entry and displayed time.
- Advanced the incident's `last_verified_date` to Dec. 4, 2026.
- Regenerated `fatality-ledger/incident-ledger.csv` because `last_verified_date` is an exported field.
- Updated the README, reconciliation, historical-inclusion queue and public change log.

## Result

The incident remains at its existing one-death ledger count. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 108 null `published_at` values before this correction and now has 107. The displayed 08:54 is preserved in the source note, not converted into an offset-aware timestamp.

## Resume point

Continue the source-date audit from the 107 remaining null publication dates. Prioritize original publisher pages and archives with visible publication dates. Use date-only precision when the page does not establish an exact offset. Do not revisit the Suspilne Lypova Dolyna article unless contradictory evidence appears.
