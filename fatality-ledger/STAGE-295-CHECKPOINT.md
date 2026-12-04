# Stage 295 checkpoint — Censor.NET Sloviansk report date

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 294](STAGE-294-CHECKPOINT.md)

## Finding

The source record `SLOVIANSK-16-CENSOR-2026-11-18` had null publication metadata. Censor.NET's English-language edition of the same article ID (**4034334**) displays publication date and time **18 November 2026, 12:08**. The Ukrainian edition URL remains the URL recorded in the ledger, but could not be independently opened during this check. The displayed time's timezone is not specified.

## Correction made

- Set date-only `published_at: 2026-11-18`.
- Updated the source note to document the same-article-ID evidence and explain why the ledger does not infer a time or timezone.
- The incident's `last_verified_date` was already Dec. 4 and did not change.
- No exported CSV field changed. The CSV was therefore not regenerated.
- Updated the README, reconciliation, historical-inclusion queue and public change log.

## Result

The incident remains at two documented deaths in Sloviansk. The source report's wider four-death tally across Sloviansk, Yasnohirka and Shabelkivka is not assigned to this incident as a whole. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 86 null `published_at` values before this correction and now has 85.

## Resume point

Continue the source-date audit from the 85 remaining null publication dates. When a publisher has parallel language editions, use matching article IDs as corroboration but preserve date-only precision if the exact language-page timestamp or timezone cannot be confirmed.
