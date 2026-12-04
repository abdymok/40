# Stage 278 checkpoint — UNN Putyvl report date

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 277](STAGE-277-CHECKPOINT.md)

## Finding

The source record `PUTYVL-UNN-2026-11-04` for the Nov. 4 Putyvl community drone strike had null publication metadata. UNN's original English and Ukrainian article pages are both dated **4 November 2026** and display **21:22 Kyiv time**.

The pages do not specify a UTC offset. The ledger therefore records date-only publication metadata and does not infer an offset.

## Correction made

- Set `published_at: 2026-11-04`.
- Updated the source note to record the matching English and Ukrainian page dates and displayed Kyiv time.
- Advanced the incident's `last_verified_date` to Dec. 4, 2026.
- Regenerated `fatality-ledger/incident-ledger.csv` because `last_verified_date` is an exported field.
- Updated the README, reconciliation, historical-inclusion queue and public change log.

## Result

The incident remains at its existing one-death ledger count. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 109 null `published_at` values before this correction and now has 108. The displayed 21:22 Kyiv time is preserved in the source note, not converted into an offset-aware timestamp.

## Resume point

Continue the source-date audit from the 108 remaining null publication dates. Prioritize original publisher pages with visible byline dates. Use date-only precision when the page does not establish an exact offset. Do not revisit the UNN Putyvl article unless contradictory evidence appears.
