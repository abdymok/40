# Stage 299 checkpoint — Suspilne Maslii report timestamp

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 298](STAGE-298-CHECKPOINT.md)

## Finding

The source record `MASLII-SUSPILNE-2026-11-26` had null publication metadata. Suspilne Kharkiv's own Nov. 25 archive lists the exact article at **20:31 local time**. The article identifies the 42-year-old driver killed near Fesky at about 11:30 and separately mentions the two deaths near Dovzhyk.

The source ID suffix `2026-11-26` is not the article's publication date. The publisher's archive establishes Nov. 25. Ukraine was on UTC+2.

## Correction made

- Set `published_at: 2026-11-25T20:31:00+02:00`.
- Updated the source note to record the archive timestamp, distinguish the two separate attacks and clarify the misleading source ID suffix.
- Advanced the incident's `last_verified_date` to Dec. 4, 2026.
- Regenerated `fatality-ledger/incident-ledger.csv` because `last_verified_date` is an exported field.
- Updated the README, reconciliation, historical-inclusion queue and public change log.

## Result

The incident remains at one documented death. The two Dovzhyk deaths remain a separate incident and are not assigned to Maslii. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 80 null `published_at` values before this correction and now has 79.

## Resume point

Continue the source-date audit from the 79 remaining null publication dates. Use publisher archive timestamps rather than source-ID suffixes when the two disagree.
