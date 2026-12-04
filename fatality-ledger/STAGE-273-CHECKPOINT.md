# Stage 273 checkpoint — correct Kyiv Oct. 20 Klitschko source time

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 272](STAGE-272-CHECKPOINT.md)

## Finding

The source record `HOLOSIIVSKY-KLYCHKO-2026-10-20-7914` had null publication metadata. Its note said 10:18, but the direct [Telegram channel preview](https://t.me/s/vitaliy_klitschko/7914) displays the post at **07:18 on Oct. 20**. Interfax-Ukraine's separate report was published at 10:29 Kyiv time, consistent with it being subsequent coverage rather than the original post time.

## Correction made

- Set `published_at: 2026-10-20T07:18:00+03:00`, matching the displayed Telegram post time.
- Corrected the source note from 10:18 to 07:18 and recorded why.
- Advanced the incident's `last_verified_date` to Dec. 4, 2026.
- Updated the README, reconciliation, historical-inclusion queue and public change log.

## Result

The incident remains one death. Its Oct. 21 public-subtotal inclusion date is unchanged. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, and the raw difference remains 49. The CSV does not export `published_at`, so its exported fields are unchanged.

The source-date audit had 114 null publication dates before this correction and now has 113 remaining for evidence-led review. The earlier 10:18 note was not retained as a publication time.

## Resume point

Continue the source-date audit from the remaining undated source records. Prioritize direct official posts and article pages with visible publication metadata. Do not infer time zones or timestamps from secondary reporting when the original source display is available. Do not revisit this source unless contradictory evidence appears.
