# Stage 301 checkpoint — Ukrainska Pravda Kherson publication timestamp

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 300](STAGE-300-CHECKPOINT.md)

## Finding

The source record `KHERSON-KORABELNY-2026-12-01-UP` had null publication metadata. Ukrainska Pravda's original article is dated **1 December 2026 at 07:33 Kyiv time**. It reports the overnight drone strike on a residential building in Kherson and the death of a 61-year-old woman, citing the Kherson Oblast Prosecutor's Office.

## Correction made

- Set `published_at: 2026-12-01T07:33:00+02:00`.
- Updated the source note to record the original publisher's timestamp and the report's attribution.
- Advanced the incident's `last_verified_date` from Nov. 2 to Dec. 4, 2026.
- Regenerated `fatality-ledger/incident-ledger.csv` because `last_verified_date` is an exported field.
- Updated the README, reconciliation, historical-inclusion queue and public change log.

## Result

The incident remains at one documented death. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 78 null `published_at` values before this correction and now has 77.

## Resume point

Continue the source-date audit from the 77 remaining null publication dates. Preserve original article timestamps and keep later follow-up reporting distinct from the source that first documented an incident.
