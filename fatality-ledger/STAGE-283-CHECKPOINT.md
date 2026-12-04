# Stage 283 checkpoint — OHCHR October 2026 report publication date

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 282](STAGE-282-CHECKPOINT.md)

## Finding

Four source records in the ledger cite the OHCHR/HRMMU October 2026 *Protection of Civilians in Armed Conflict* update:

- `PRYLUKY-OHCHR-OCT2026`
- `KRAMATORSK-BUS-OHCHR-2026-10`
- `KRAMATORSK-09-OHCHR-OCT2026`
- `KHERSON-17-OHCHR-OCT2026`

The original OHCHR report page identifies the October 2026 update and is dated **16 November 2026**. The four source records had null publication metadata.

## Correction made

- Set `published_at: 2026-11-16` on all four report references.
- Added a source note identifying the direct OHCHR publication page and explaining that no publication time is stated.
- Advanced the four affected incidents' `last_verified_date` to Dec. 4, 2026.
- Regenerated `fatality-ledger/incident-ledger.csv` because `last_verified_date` is an exported field.
- Updated the README, reconciliation, historical-inclusion queue and public change log.

## Result

Four undated source records are now dated. The incident counts and deaths are unchanged: the Pryluky incident remains 22, Kramatorsk Oct. 8 remains at its existing count, Kramatorsk Oct. 9 remains one, and Kherson Oct. 17 remains two. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 104 null `published_at` values before this correction and now has 100. The report's 16 November publication date is recorded at date-only precision.

## Resume point

Continue the source-date audit from the 100 remaining null publication dates. Search for original publisher pages and reports that explicitly state their publication dates. Do not infer a date from the incident date or a URL path alone.
