# Stage 306 checkpoint — Vinnytsia OVA Nov. 29 Telegram post

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `stage-306-vinnytsia-oda-nov29-source-date`  
**Previous checkpoint:** [Stage 305](STAGE-305-CHECKPOINT.md)

## Finding

The source record `VINNYTSIA-2026-11-29-ZABOLOTNA` had null publication metadata. Interfax-Ukraine's Nov. 29 report at 16:57 directly links the exact Telegram post and quotes Vinnytsia Regional Military Administration head Natalia Zabolotna's update that two people had been killed. A Telegram-channel index independently lists the same post on Nov. 29 at 16:38. The index's timezone is not sufficiently established to convert that time, so the source is dated at calendar-day precision only.

## Corrections made

- Set `published_at: 2026-11-29` for `VINNYTSIA-2026-11-29-ZABOLOTNA`.
- Expanded the source note to distinguish the Telegram post's date from the news report's timestamp and the mirror's unverified timezone.
- Advanced the incident's `last_verified_date` from Dec. 3 to Dec. 4.
- Updated the matching `incident-ledger.csv` row.
- Updated the README, Dec. 4 reconciliation and historical-inclusion queue.

## Result

The incident remains at two documented deaths. No incident, source or revision was added or removed. The public provisional minimum remains 500. The source-date audit had 73 null `published_at` values after Stage 305 and now has 72.

## Resume point

Continue the source-date audit from the 72 remaining null publication dates.

### Next-candidate breadcrumbs

- `SLOVIANSK-11-FILASHKIN-2026-10-12-18660`: unresolved source identity. A contemporaneous report links to post 18657, not 18660. Do not transfer the date or substitute the post without resolving identity.
- `KROPYVNYTSKYI-ODA-2026-10-15`: the ledger URL `t.me/kroprada/50389` is not corroborated by contemporaneous reporting. Interfax's Oct. 14 reports link to a different channel, `kirovogradskaODA/27664`, and a follow-up report links to `kirovogradskaODA/27666`. Treat this as a possible source-reference mismatch, not a date to fill.
- `DESNIANSKY-DSNS-2026-10-07-76920`: unresolved from Stage 267. Ukrainska Pravda links to DSNS post 76924, not 76920. Do not transfer the article timestamp.
- `LUTSK-OVA-11357`: the Oct. 14 Volyn News report says the toll rose to four later in the day, but it does not directly identify Telegram post 11357. Keep null until that exact post is independently identified and dated.
