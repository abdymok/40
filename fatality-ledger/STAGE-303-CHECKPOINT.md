# Stage 303 checkpoint — Kramatorsk City Council heating-workers Telegram post

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `stage-303-kramatorsk-council-source-time`  
**Previous checkpoint:** [Stage 302](STAGE-302-CHECKPOINT.md)

## Finding

The source record `KRAMATORSK-COUNCIL-2026-10-20-28367` had null publication metadata. The direct official [Telegram post](https://t.me/kramatorsk_rada/28367) is visible in the City Council's channel preview at https://t.me/s/kramatorsk_rada?before=28368. The preview displays the post at **09:13**. Its text says the guided-bomb attack happened "today"; the matching City Council website statement and contemporaneous reporting establish the date as Oct. 20, 2026. The council's separate website statement is timestamped 12:15 on Oct. 20.

The displayed 09:13 is recorded as Kyiv time (+03:00), following the direct Telegram channel-preview convention used in Stage 273. This is the timestamp displayed for the original post itself, not a time borrowed from secondary reporting.

## Correction made

- Set `published_at: 2026-10-20T09:13:00+03:00` for `KRAMATORSK-COUNCIL-2026-10-20-28367`.
- Expanded the source note to document the direct channel preview, the same-day official website statement and the timestamp basis.
- The incident's `last_verified_date` was already Dec. 4, so no CSV field changed.
- Updated the README, Dec. 4 reconciliation and historical-inclusion queue.

## Result

The Kramatorsk heating-workers incident remains at three documented deaths. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, the source inventory remains 722, revisions remain 305, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 76 null `published_at` values after Stage 302 and now has 75.

## Resume point

Continue the source-date audit from the 75 remaining null publication dates. Do not revisit this source unless contradictory original-source evidence appears.

### Next-candidate breadcrumb

The Synelnykove follow-up source `SYNELNYKOVE-HANZHA-2026-10-25-32831` remains unresolved. The ledger note and chronology cite 08:52 Kyiv time, but an accessible third-party Telegram mirror displays 07:52 without a reliable timezone statement, and the original Telegram channel preview could not be opened. Do not copy the mirror's time or retain the existing note as proof of publication time. Revisit only if the original channel preview or another authoritative timestamp becomes accessible. The source remains null; this investigation did not change the 75-source count.
