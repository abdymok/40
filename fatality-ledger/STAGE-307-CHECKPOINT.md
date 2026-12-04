# Stage 307 checkpoint — Reuters Kyiv ballistic-attack report

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `stage-307-reuters-kyiv-ballistic-source-time`  
**Previous checkpoint:** [Stage 306](STAGE-306-CHECKPOINT.md)

## Finding

The source record `KYIV-BALLISTIC-REUTERS-2026-10-21` had null publication metadata. The StreetInsider page hosting the Reuters report explicitly displays **October 21, 2026 4:07 PM EDT**. This is the publication timestamp of the Reuters report/reprint itself. It is not a timestamp for the underlying mayoral Telegram updates.

## Corrections made

- Set `published_at: 2026-10-21T16:07:00-04:00` for `KYIV-BALLISTIC-REUTERS-2026-10-21`, preserving the page's displayed EDT timezone.
- Advanced the incident's `last_verified_date` from Nov. 26 to Dec. 4.
- Updated the matching `incident-ledger.csv` row.
- Updated the README, Dec. 4 reconciliation and historical-inclusion queue.

## Result

The incident remains at one documented death. No incident, source or revision was added or removed. The public provisional minimum remains 500. The source-date audit had 72 null `published_at` values after Stage 306 and now has 71.

## Resume point

Continue the source-date audit from the 71 remaining null publication dates.

### Next-candidate breadcrumbs

- `SLOVIANSK-11-FILASHKIN-2026-10-12-18660`: unresolved source identity. A contemporaneous report links to post 18657, not 18660. Do not transfer the date or substitute the post without resolving identity.
- `KROPYVNYTSKYI-ODA-2026-10-15`: possible source-reference mismatch. The ledger points to `kroprada/50389`, while contemporaneous Interfax reports reference `kirovogradskaODA/27664` and `/27666`. Do not silently substitute.
- `DESNIANSKY-DSNS-2026-10-07-76920`: unresolved from Stage 267. Ukrainska Pravda links to DSNS post 76924, not 76920. Do not transfer the article timestamp.
- `LUTSK-OVA-11357`: later report raised the toll to four, but the exact post's own date/time remains unverified.
- `KYIV-13-IFAX-2026-10-13`: Interfax page 1217542 is inaccessible in the available browser. Search did not establish its own displayed publication timestamp. Keep null rather than borrowing a related article's date.
