# Stage 281 checkpoint — Ukraine Evidence Hub Kherson minibus dossier date

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 280](STAGE-280-CHECKPOINT.md)

## Finding

The source record `KHERSON-MINIBUS-EVIDENCEHUB-2026-10-25` for the Oct. 25 Kherson passenger-minibus drone strike had null publication metadata. Ukraine Evidence Hub's original case file identifies itself as a **six-page dossier, version 1, dated 27 October 2026**. The case file identifies the Oct. 25 strike and one civilian fatality.

The dossier states a version date but no publication time. The ledger records the version date as date-only publication metadata and does not infer a time.

## Correction made

- Set `published_at: 2026-10-27`.
- Updated the source note to distinguish the dossier version date from the incident date.
- Advanced the incident's `last_verified_date` to Dec. 4, 2026.
- Regenerated `fatality-ledger/incident-ledger.csv` because `last_verified_date` is an exported field.
- Updated the README, reconciliation, historical-inclusion queue and public change log.

## Result

The incident remains at its existing one-death ledger count. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 106 null `published_at` values before this correction and now has 105. The dossier's version date is retained as date-only metadata.

## Resume point

Continue the source-date audit from the 105 remaining null publication dates. Prioritize original publisher pages and versioned case files with explicit dates. Distinguish a case-file version date from the incident date, and do not infer a publication time when none is stated.
