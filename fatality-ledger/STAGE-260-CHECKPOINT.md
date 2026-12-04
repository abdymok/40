# Stage 260 checkpoint — Komyshuvakha Nov. 5–8 interim-update timestamps

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 259](STAGE-259-CHECKPOINT.md)

## Finding

The 72-death Komyshuvakha record had incomplete publication metadata for the Nov. 5–8 interim updates. The source pages and official Telegram channel archives establish exact times for the 42-, 43- and 55-death updates, while the Nov. 8 regional confirmation can be dated but not timed.

## Corrections made

- Interfax's police report of 42 recovered bodies: `2026-11-05T11:00:00+02:00`.
- President's official Telegram post confirming 43 deaths: `2026-11-05T12:11:00+02:00`.
- DSNS post reporting 55 deaths: `2026-11-07T06:42:00+02:00`.
- Zaporizhia Regional Military Administration confirmation of 55 recovered bodies, 29 identified and 45 still missing: date-only `2026-11-08`, with no invented time.
- Updated the 42→43 and 53→55 revision timestamps to the earliest official reports. The 40→42 revision remains at 11:00 on Nov. 5.
- Preserved the Nov. 8 `ledger_effective_at` date for the public-subtotal increase.
- Updated the README, reconciliation, historical-inclusion queue and change log.

## Result

The incident's final toll remains 72. Missing persons remain excluded. No incident count, source count, revision count, public minimum, daily total or historical-inclusion decision changed. The CSV does not export `published_at`, so its exported fields are unchanged.

## Inventory after Stage 260

- 228 incident records.
- 722 source records.
- 549 final documented incident deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

## Resume point

Continue the individual-record source audit, preserving exact source timestamps and the distinction between a reported casualty update and the date when it entered the public subtotal. Do not count missing persons or treat successive tolls as additive.
