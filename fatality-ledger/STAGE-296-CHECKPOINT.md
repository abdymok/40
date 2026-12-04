# Stage 296 checkpoint — Reuters original Komyshuvakha dispatch timestamp

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 295](STAGE-295-CHECKPOINT.md)

## Finding

The source record `KOMYSH-REUTERS-2026-11-02` had null publication metadata. Reuters' original dispatch page carries a publication timestamp of **2 November 2026 at 17:28:45 UTC**. The visible article page displays 5:28 p.m. and says it was updated on Nov. 3.

The URL retains the original Nov. 2 headline referring to 18 deaths. The current page text was updated on Nov. 3 and reports a higher toll. The ledger must preserve the distinction between the initial dispatch and the later update.

## Correction made

- Set `published_at: 2026-11-02T17:28:45Z`.
- Updated the source note to record the original publication timestamp, the Nov. 3 update and the initial 18-death report.
- The incident's `last_verified_date` was already Dec. 4 and did not change.
- No exported CSV field changed. The CSV was therefore not regenerated.
- Updated the README, reconciliation, historical-inclusion queue and public change log.

## Result

The incident remains at 72 documented deaths in the current ledger. The original Reuters dispatch's 18-death figure is not substituted for the later reconciled total. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, and the raw difference remains 49. No daily fatality total or facility count changed.

The source-date audit had 85 null `published_at` values before this correction and now has 84.

## Resume point

Continue the source-date audit from the 84 remaining null publication dates. For evolving wire stories, retain the first publication timestamp and clearly distinguish later updates and casualty revisions from the original dispatch.
