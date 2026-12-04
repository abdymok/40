# Stage 304 checkpoint — Ukrinform Ladyzhyn report publication time

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `stage-304-ukrinform-ladyzhyn-source-date`  
**Previous checkpoint:** [Stage 303](STAGE-303-CHECKPOINT.md)

## Finding

The source record `LADYZHYN-ZABOLOTNA-2026-11-10` had null publication metadata. Its URL is the Ukrinform article https://www.ukrinform.ua/rubric-regions/4183217-u-ladizini-vnaslidok-ataki-droniv-zaginuli-dvoe-ludej.html. The article page explicitly displays **10.11.2026 10:22**. On Nov. 10, Kyiv was UTC+02:00.

The report cites Vinnytsia Regional Military Administration head Natalia Zabolotna and Ladyzhyn City Council secretary Oleksandr Kolomiiets. It reports two deaths in the overnight Nov. 9–10 attack. The original ODA Telegram post URL was not recovered. The timestamp is therefore assigned to the Ukrinform article only, not to either underlying social-media statement.

## Correction made

- Set `published_at: 2026-11-10T10:22:00+02:00` for `LADYZHYN-ZABOLOTNA-2026-11-10`.
- Expanded the source note to distinguish the article's publication time from the unavailable timestamps of the underlying official social-media posts.
- The incident's `last_verified_date` was already Dec. 4, so no CSV field changed.
- Updated the README, Dec. 4 reconciliation and historical-inclusion queue.

## Result

The Ladyzhyn incident remains at two documented deaths. Its event date remains Nov. 9 for the overnight Nov. 9–10 attack, with historical inclusion effective Nov. 10. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, the source inventory remains 722, revisions remain 305, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 75 null `published_at` values after Stage 303 and now has 74.

## Resume point

Continue the source-date audit from the 74 remaining null publication dates. Do not treat this article's 10:22 timestamp as the time of the underlying social-media posts.

### Next-candidate breadcrumb

The next earlier candidate remains DSNS Telegram post `DESNIANSKY-DSNS-2026-10-07-76920`, previously left unresolved in Stage 267. The related Ukrainska Pravda article links to DSNS post 76924, not 76920. Do not transfer the 06:22 publication time or date of the article to post 76920. The other open early candidate, Hanzha post `SYNELNYKOVE-HANZHA-2026-10-25-32831`, has a conflicting third-party mirror time (07:52) and a ledger note (08:52) without an authoritative original-channel timestamp. Keep it null until the original preview or equivalent primary evidence is available.
