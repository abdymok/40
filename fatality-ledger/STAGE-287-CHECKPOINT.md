# Stage 287 checkpoint — Donetsk ODA Kramatorsk report date

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 286](STAGE-286-CHECKPOINT.md)

## Finding

The source record `KRAMATORSK-23-DONETSK-ODA-2026-10-23` for the Oct. 23 Kramatorsk FAB-250 strike had null publication metadata. The original Donetsk Regional Military Administration page is dated **23 October 2026** and displays **10:39**.

The page does not specify a timezone. The ledger therefore records date-only publication metadata and does not infer an offset.

## Correction made

- Set `published_at: 2026-10-23`.
- Updated the source note to record the original publisher's date and displayed time.
- Advanced the incident's `last_verified_date` to Dec. 4, 2026.
- Regenerated `fatality-ledger/incident-ledger.csv` because `last_verified_date` is an exported field.
- Updated the README, reconciliation, historical-inclusion queue and public change log.

## Result

The incident remains at its existing one-death ledger count. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 95 null `published_at` values before this correction and now has 94. The displayed 10:39 is preserved in the source note, not converted into an offset-aware timestamp.

## Resume point

Continue the source-date audit from the 94 remaining null publication dates. Prioritize original publisher pages with explicit publication dates. Use date-only precision when the page does not establish a timezone.
