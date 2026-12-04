# Stage 292 checkpoint — Kharkiv Regional Military Administration publication timestamp

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 291](STAGE-291-CHECKPOINT.md)

## Finding

The source record `PLOSKE-KHARKIV-ODA-2026-11-18` had null publication metadata. The original Kharkiv Regional Military Administration page is dated **18 November 2026 at 08:32** local time. It reports the previous day's attacks and explicitly identifies the 81-year-old woman killed in Ploske.

Ukraine was on UTC+2 on Nov. 18, 2026.

## Correction made

- Set `published_at: 2026-11-18T08:32:00+02:00`.
- Updated the source note to record the original publisher's explicit date and time.
- The incident's `last_verified_date` was already Dec. 4 and did not change.
- No exported CSV field changed. The CSV was therefore not regenerated.
- Updated the README, reconciliation, historical-inclusion queue and public change log.

## Result

The incident remains at one documented death. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 90 null `published_at` values before this correction and now has 89.

## Resume point

Continue the source-date audit from the 89 remaining null publication dates. Prefer original publisher pages that state both date and local publication time, and use the historically correct Kyiv UTC offset.
