# Stage 282 checkpoint — Ukraine Evidence Hub Sloviansk case-file date

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 281](STAGE-281-CHECKPOINT.md)

## Finding

The source record `SLOVIANSK-30-EVIDENCEHUB-2026-10-31` for the Oct. 30 Sloviansk strikes had null publication metadata. Ukraine Evidence Hub's original case-file page identifies the dossier as version 1, dated **31 October 2026**, and states that the page was generated on **2 November 2026**.

The ledger uses the explicit page-generation date, Nov. 2, as the publication-date evidence. The earlier dossier version date is preserved in the source note for clarity. No publication time is stated.

## Correction made

- Set `published_at: 2026-11-02`.
- Updated the source note to distinguish the dossier version date from the page-generation date.
- Advanced the incident's `last_verified_date` to Dec. 4, 2026.
- Regenerated `fatality-ledger/incident-ledger.csv` because `last_verified_date` is an exported field.
- Updated the README, reconciliation, historical-inclusion queue and public change log.

## Result

The incident remains at its existing two-death ledger count. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 105 null `published_at` values before this correction and now has 104. The page-generation date is recorded at date-only precision.

## Resume point

Continue the source-date audit from the 104 remaining null publication dates. Prioritize original publisher pages with explicit publication or generation dates. Distinguish version dates from page-publication evidence, and do not infer a publication time when none is stated.
