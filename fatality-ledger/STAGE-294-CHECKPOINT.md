# Stage 294 checkpoint — National Police Izium publication timestamp

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 293](STAGE-293-CHECKPOINT.md)

## Finding

The source record `IZIUM-SYNEHUBOV-2026-11-02` had null publication metadata. The exact National Police of Ukraine page already linked in the ledger is dated **2 November 2026 at 14:30 Kyiv time**. It reports one person killed and 27 injured in the morning guided-bomb attack on Izium.

The recorded timestamp belongs to the NPU report. It is not a timestamp for the earlier Syniehubov social post, whose original URL remains unrecovered.

Ukraine was on UTC+2 on Nov. 2, 2026.

## Correction made

- Set `published_at: 2026-11-02T14:30:00+02:00`.
- Updated the source note to distinguish the NPU publication from the earlier social post.
- Advanced the incident's `last_verified_date` to Dec. 4, 2026.
- Regenerated `fatality-ledger/incident-ledger.csv` because `last_verified_date` is an exported field.
- Updated the README, reconciliation, historical-inclusion queue and public change log.

## Result

The incident remains at one documented death. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 87 null `published_at` values before this correction and now has 86.

## Resume point

Continue the source-date audit from the 86 remaining null publication dates. Distinguish an original social post from a later official police report, even when both support the same casualty update.
