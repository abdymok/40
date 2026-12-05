# Stage 302 checkpoint — KMVA Oasis Telegram source date

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `stage-302-oasis-source-date`  
**Previous checkpoint:** [Stage 301](STAGE-301-CHECKPOINT.md)

## Finding

The source record `KYIV-OASIS-2026-12-03-KMVA` had null publication metadata. Its original Telegram URL is https://t.me/VA_Kyiv/23162. The post ID falls between KMVA post 23155, dated Dec. 3 at 08:47 Kyiv time, and KMVA post 23181, dated Dec. 3 at 12:29 Kyiv time. This establishes the publication date as Dec. 3, 2026.

The exact time for post 23162 could not be recovered from the accessible public preview. No time has been inferred. The ledger therefore uses date-only precision, consistent with prior source-date decisions where a displayed date is established but a reliable time or timezone is not.

## Correction made

- Set `published_at: 2026-12-03` for `KYIV-OASIS-2026-12-03-KMVA`.
- Updated the source note to explain the post-ID bracketing and the absence of a verified exact time.
- Advanced the Oasis incident's `last_verified_date` from Dec. 3 to Dec. 4, 2026.
- Regenerated `fatality-ledger/incident-ledger.csv` to reflect the updated verification date.
- Updated the README, Dec. 4 reconciliation and historical-inclusion queue.

## Result

The Oasis incident remains at four documented deaths. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, the source inventory remains 722, revisions remain 305, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 77 null `published_at` values after Stage 301 and now has 76.

## Resume point

Continue the source-date audit from the 76 remaining null publication dates. Do not revisit the Oasis source unless an exact original Telegram timestamp becomes available; date-only publication metadata is now established and recorded.
