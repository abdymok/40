# Stage 289 checkpoint — Associated Press Komyshuvakha report date

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 288](STAGE-288-CHECKPOINT.md)

## Finding

The source record `KOMYSH-AP-2026-11-02` for the Nov. 2 Komyshuvakha humanitarian-hub attack had null publication metadata. The Associated Press original article page is dated **2 November 2026** and reports the 26-death update.

## Correction made

- Set `published_at: 2026-11-02`.
- Updated the source note to record the original AP publication date and its role as corroboration of the 24-to-26 update.
- Advanced the incident's `last_verified_date` to Dec. 4, 2026.
- Regenerated `fatality-ledger/incident-ledger.csv` because `last_verified_date` is an exported field.
- Updated the README, reconciliation, historical-inclusion queue and public change log.

## Result

The incident remains at its existing 26-death ledger count. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 93 null `published_at` values before this correction and now has 92. The AP publication date is recorded at date-only precision.

## Resume point

Continue the source-date audit from the 92 remaining null publication dates. Prioritize original publisher pages with explicit publication dates. Do not treat later AP follow-up stories as the publication date of this original dispatch.
