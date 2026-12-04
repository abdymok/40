# Stage 280 checkpoint — Ukrinform Lozova market report date

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 279](STAGE-279-CHECKPOINT.md)

## Finding

The source record `LOZOVA-UKRINFORM-2026-10-22` for the Oct. 22 Lozova central-market attack had null publication metadata. Ukrinform's original article page is dated **22 October 2026** and displays **14:04**.

The page does not specify a timezone. The ledger therefore records date-only publication metadata and does not infer an offset.

## Correction made

- Set `published_at: 2026-10-22`.
- Updated the source note to record the original publisher's displayed date and time.
- Advanced the incident's `last_verified_date` to Dec. 4, 2026.
- Regenerated `fatality-ledger/incident-ledger.csv` because `last_verified_date` is an exported field.
- Updated the README, reconciliation, historical-inclusion queue and public change log.

## Result

The incident remains at its existing five-death ledger count. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 107 null `published_at` values before this correction and now has 106. The displayed 14:04 is preserved in the source note, not converted into an offset-aware timestamp.

## Resume point

Continue the source-date audit from the 106 remaining null publication dates. Prioritize original publisher pages with visible publication dates. Use date-only precision when the page does not establish an exact offset. Do not revisit the Ukrinform Lozova article unless contradictory evidence appears.
