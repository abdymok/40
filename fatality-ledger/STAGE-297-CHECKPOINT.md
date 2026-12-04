# Stage 297 checkpoint — Censor.NET Bila Tserkva report date

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 296](STAGE-296-CHECKPOINT.md)

## Finding

The source record `BILA-TSERKVA-CENSOR-2026-11-25` had null publication metadata. Censor.NET's original Ukrainian article page is dated **25 November 2026 at 06:45**. It reports the fatality in Bila Tserkva district and damage to two trucks and a commercial premises. The displayed time's timezone is not specified.

## Correction made

- Set date-only `published_at: 2026-11-25`.
- Updated the source note to record the original article's displayed date and time and explain why no offset was inferred.
- Advanced the incident's `last_verified_date` to Dec. 4, 2026.
- Regenerated `fatality-ledger/incident-ledger.csv` because `last_verified_date` is an exported field.
- Updated the README, reconciliation, historical-inclusion queue and public change log.

## Result

The incident remains at one documented death. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 84 null `published_at` values before this correction and now has 83.

## Resume point

Continue the source-date audit from the 83 remaining null publication dates. For Censor.NET articles, record the displayed date and time, but do not infer a timezone offset when the page does not specify one.
