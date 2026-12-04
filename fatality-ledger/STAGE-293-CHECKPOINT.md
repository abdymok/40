# Stage 293 checkpoint — Donetsk police report publication timestamp

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 292](STAGE-292-CHECKPOINT.md)

## Finding

One original National Police of Ukraine report is cited in two separate incident records: the Nov. 15 Druzhkivka attack and the Nov. 15 Lvivka attack. The exact NPU page already linked in both source records is dated **16 November 2026 at 09:45 Kyiv time**. The report explicitly attributes three deaths to Druzhkivka and one to Lvivka. It is therefore correctly supporting two distinct incidents, not a combined four-death incident.

Ukraine was on UTC+2 on Nov. 16, 2026.

## Corrections made

- Set `published_at: 2026-11-16T09:45:00+02:00` on `DRUZHKIVKA-FILASHKIN-2026-11-16`.
- Set the same publication timestamp on `LVIVKA-FILASHKIN-2026-11-16`.
- Rewrote both notes to identify the National Police page and its separate casualty attribution. The earlier note incorrectly described the source as a Filashkin post whose URL had not been recovered.
- Advanced both affected incidents' `last_verified_date` to Dec. 4, 2026.
- Regenerated `fatality-ledger/incident-ledger.csv` because `last_verified_date` is exported.
- Updated the README, reconciliation, historical-inclusion queue and public change log.

## Result

Druzhkivka remains at three documented deaths and Lvivka remains at one. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 89 null `published_at` values before this correction and now has 87.

## Resume point

Continue the source-date audit from the 87 remaining null publication dates. When one official report supports multiple locality-specific incidents, preserve the separate incident records and document the report's explicit attribution for each locality.
