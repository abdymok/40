# Stage 305 checkpoint — Volyn OVA Lutsk initial Telegram post

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `stage-305-volyn-ova-lutsk-initial-post-date`  
**Previous checkpoint:** [Stage 304](STAGE-304-CHECKPOINT.md)

## Finding

The source record `LUTSK-OVA-11356` had null publication metadata. Ukrainska Pravda's Oct. 14 report, published at 14:06, directly links to the official Volyn Regional Military Administration Telegram post 11356 and quotes its three-death update from Volyn OVA head Roman Romaniuk. The Telegram embed confirms the exact post ID but the accessible page does not expose the post's publication date or time.

The same-day report establishes the source's calendar date as Oct. 14. The article's 14:06 timestamp is not transferred to the Telegram post. Date-only precision is used.

## Correction made

- Set `published_at: 2026-10-14` for `LUTSK-OVA-11356`.
- Expanded the source note to explain the direct link, quoted official update and date-only precision.
- The incident's `last_verified_date` was already Dec. 4, so no CSV field changed.
- Updated the README, Dec. 4 reconciliation and historical-inclusion queue.

## Result

The Lutsk incident remains at six documented deaths. The initial Volyn OVA update reported three deaths, before later updates raised the final toll. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, the source inventory remains 722, revisions remain 305, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 74 null `published_at` values after Stage 304 and now has 73.

## Resume point

Continue the source-date audit from the 73 remaining null publication dates.

### Next-candidate breadcrumb

The Sloviansk Oct. 11 candidate `SLOVIANSK-11-FILASHKIN-2026-10-12-18660` remains unresolved and needs a source-identity check before any date is assigned. A contemporaneous Novosti Donbas report published Oct. 12 at 08:33 links to Filashkin Telegram post 18657, not 18660. Do not transfer the date or time to 18660 without establishing that it is the same statement. The linked post 18657 is a different ID and should not be substituted silently. The source-date audit should next establish what post 18660 contains or correct the source reference with explicit evidence.

The other early candidate `DESNIANSKY-DSNS-2026-10-07-76920` remains unresolved from Stage 267: the related Ukrainska Pravda article links to DSNS post 76924, not 76920. Do not transfer the article timestamp to 76920.
