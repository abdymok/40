# Stage 285 checkpoint — Ukraine Evidence Hub Lozova dossier date

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 284](STAGE-284-CHECKPOINT.md)

## Finding

The source record `LOZOVA-EVIDENCEHUB-2026-10-22` for the Oct. 22 Lozova central-market attack had null publication metadata. Ukraine Evidence Hub's original case-file page identifies the dossier as version 1, dated **24 October 2026**. The page-generation footer is a later site timestamp and is not used as the publication date.

The dossier version date is explicit; no publication time is stated.

## Correction made

- Set `published_at: 2026-10-24`.
- Updated the source note to record the dossier version date and distinguish it from the later page-generation footer.
- Advanced the incident's `last_verified_date` to Dec. 4, 2026.
- Regenerated `fatality-ledger/incident-ledger.csv` because `last_verified_date` is an exported field.
- Updated the README, reconciliation, historical-inclusion queue and public change log.

## Result

The incident remains at its existing five-death ledger count. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 100 null `published_at` values before this correction and now has 99. The explicit dossier version date is recorded at date-only precision.

## Resume point

Continue the source-date audit from the 99 remaining null publication dates. For Ukraine Evidence Hub case files, use the explicit dossier version date, not a later page-generation footer. Do not infer publication time when none is stated.
