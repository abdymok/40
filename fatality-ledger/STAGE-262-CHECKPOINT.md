# Stage 262 checkpoint — Oct. 11 Zaporizhia DSNS source date

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 261](STAGE-261-CHECKPOINT.md)

## Finding

The Oct. 10 Zaporizhia residential strike record had a direct DSNS regional Telegram source for the initial 20-death report, but its publication metadata was null. The source note and post date establish Oct. 11; the channel archive does not expose a reliable exact time.

## Correction made

- Set `published_at: 2026-10-11` on `ZAP-10-DSNS-2026-10-11`.
- Kept the source date-only rather than inferring a time.
- Preserved the later local official toll of 23 and the Oct. 11 15:23 revision to 23.
- Preserved the established three-death exclusion from the Oct. 28 approximately 148 baseline and additive 421 carry-forward.
- Preserved OHCHR's separate verified count of 21 as an unresolved verification discrepancy, not a reason to alter the local final toll.
- Updated the README, reconciliation, historical-inclusion queue and change log.

## Result

The incident remains at 23 documented deaths. The initial 20-death inclusion remains dated Oct. 11. No incident count, source count, revision count, public minimum, daily total or historical-inclusion decision changed. The CSV does not export `published_at`, so its exported fields are unchanged.

## Inventory after Stage 262

- 228 incident records.
- 722 source records.
- 549 final documented incident deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

## Resume point

Continue the individual-record source audit, maintaining separate fields for local final tolls, verified monitoring counts and historical-subtotal inclusion. Do not add the later three deaths to the earlier public carry-forward without new inclusion evidence.
