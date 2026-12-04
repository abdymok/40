# Stage 277 checkpoint — Ukrainska Pravda Putyvl report date

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 276](STAGE-276-CHECKPOINT.md)

## Finding

The source record `PUTYVL-UP-2026-11-04` for the Nov. 4 Putyvl community drone strike had null publication metadata. Ukrainska Pravda's original English and Russian article pages are both dated **4 November 2026** and display **23:51**.

The pages do not state a timezone. The ledger therefore records date-only publication metadata and does not infer an offset.

## Correction made

- Set `published_at: 2026-11-04`.
- Updated the source note to record the matching English and Russian page dates and displayed time.
- Advanced the incident's `last_verified_date` to Dec. 4, 2026.
- Regenerated `fatality-ledger/incident-ledger.csv` because `last_verified_date` is an exported field.
- Updated the README, reconciliation, historical-inclusion queue and public change log.

## Result

The incident remains at its existing one-death ledger count. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 110 null `published_at` values before this correction and now has 109. The displayed 23:51 is preserved in the source note, not converted into an offset-aware timestamp.

## Resume point

Continue the source-date audit from the 109 remaining null publication dates. Prioritize original publisher pages with visible byline dates. Use date-only precision when the page does not establish timezone or exact timestamp semantics. Do not revisit the Putyvl Ukrainska Pravda article unless contradictory evidence appears.
