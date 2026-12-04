# Stage 300 checkpoint — Interfax Zaporizhzhia bus report timestamp

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 299](STAGE-299-CHECKPOINT.md)

## Finding

The source record `ZAP-BUS-IFAX-2026-11-12` had null publication metadata. Interfax-Ukraine's original article page is dated **12 November 2026 at 15:36 Kyiv time**. It reports the passenger-bus strike and three injured women, one in serious condition.

The later death of one injured passenger is documented by the Nov. 13 regional-administration updates. This initial Nov. 12 Interfax report is not treated as having reported the death.

## Correction made

- Set `published_at: 2026-11-12T15:36:00+02:00`.
- Updated the source note to distinguish the initial injury report from the later fatality update.
- Advanced the incident's `last_verified_date` to Dec. 4, 2026.
- Regenerated `fatality-ledger/incident-ledger.csv` because `last_verified_date` is an exported field.
- Updated the README, reconciliation, historical-inclusion queue and public change log.

## Result

The incident remains at one documented death. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 79 null `published_at` values before this correction and now has 78.

## Resume point

Continue the source-date audit from the 78 remaining null publication dates. For multi-day casualty updates, preserve the initial report's original publication timestamp and document later fatality changes as separate updates.
