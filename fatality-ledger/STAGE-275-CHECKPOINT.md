# Stage 275 checkpoint — Ukrainska Pravda Kharkiv report date

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 274](STAGE-274-CHECKPOINT.md)

## Finding

The source record `KHARKIV-OSNOVIANSKY-UP-2026-10-28` for the Oct. 28 Osnoviansky district drone strike had null publication metadata. Ukrainska Pravda's original article page is dated **28 October 2026** and displays **13:46** beside the byline.

The page does not state a timezone. To avoid assigning an unsupported offset, the ledger records the date only and does not encode the displayed time as a timestamp.

## Correction made

- Set `published_at: 2026-10-28`.
- Updated the source note to preserve the displayed 13:46 while explaining why it is not encoded as an exact timestamp.
- Advanced the incident's `last_verified_date` from Nov. 26 to Dec. 4, 2026.
- Regenerated `fatality-ledger/incident-ledger.csv` because `last_verified_date` is an exported field.
- Updated the README, reconciliation, historical-inclusion queue and public change log.

## Result

The incident remains one death. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 112 null `published_at` values before this correction and now has 111. The displayed 13:46 is retained in the note, not converted into an offset-aware timestamp.

## Resume point

Continue the source-date audit from the 111 remaining null publication dates. Prioritize original publisher pages with visible byline dates. Use date-only precision when the page does not establish its timezone or exact timestamp semantics. Do not revisit the Ukrainska Pravda article unless contradictory evidence appears.
