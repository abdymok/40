# Stage 248 checkpoint — Dymer rescue-update timestamp correction

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 247](STAGE-247-CHECKPOINT.md)

## Finding

The Dymer residential-strike record's revision history had two timestamp mismatches. The reasons and November chronology identify the eighth and ninth body recoveries at 02:15 and 02:38 on Nov. 23, but the corresponding revision timestamps were recorded as 00:15 and 00:38.

## Corrections made

- Corrected the eighth-body revision timestamp to Nov. 23, 02:15.
- Corrected the ninth-body revision timestamp to Nov. 23, 02:38.
- Filled publication timestamps for the linked official posts using the times already documented in the source notes and chronology:
  - DSNS initial two-body update: Nov. 22, 14:52.
  - Tkachenko eighth and ninth body updates: Nov. 23, 02:15 and 02:38.
  - Survivor rescue update: Nov. 23, 03:28.
  - Tenth and eleventh body updates: Nov. 23, 05:51 and 07:23.
  - Hospital death of the 79-year-old survivor: Nov. 24, 08:23.
- Advanced `last_verified_date` to Dec. 4.
- Regenerated the CSV and updated README, reconciliation and change log.

## Result

The 12-death final toll, all nine revision values, and all historical inclusion dates remain unchanged.

## Inventory after Stage 248

- 228 incident records.
- 707 source records.
- 549 final documented incident deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

## Resume point

Continue the individual-record source audit, prioritizing timestamp consistency between original official updates, revision history and the chronology. Do not revisit the Dymer timestamps unless new contradictory evidence appears.
