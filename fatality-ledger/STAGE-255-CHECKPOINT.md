# Stage 255 checkpoint — Nov. 2 Komyshuvakha source-to-revision sequence

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 254](STAGE-254-CHECKPOINT.md)

## Finding

The 72-death Komyshuvakha incident record contained the correct final toll but its early source-to-revision mapping was incomplete. The record assigned an Associated Press dispatch reporting 26 deaths to the 1→18 revision, and it did not preserve the original official sources for the 18- and 24-death updates or the exact 21:23 presidential update to 26.

## Reconstructed Nov. 2 sequence

| Reported toll | Kyiv time | Primary source |
|---:|---:|---|
| 18 | 19:03 | President's official Telegram post |
| 24 | 19:52 | State Emergency Service post |
| 26 | 21:23 | Official presidential address |

The timestamps correspond to 17:03 and 17:52 GMT for the first two posts, and the official Presidential Office publication time for the evening address. The sequence is independently laid out in the ISS Global incident chronology. The Nov. 2 24-death update was an interim count. The dashboard's next public update on Nov. 3 replaced the 18-death subtotal with 26.

## Corrections made

- Added the President's direct 19:03 Telegram post reporting 18 deaths.
- Added DSNS's direct 19:52 Telegram post reporting 24 deaths.
- Added the official Presidential Office address published at 21:23, reporting 26 deaths.
- Corrected the revision timestamps to 19:03, 19:52 and 21:23 Kyiv time.
- Moved the Associated Press source from the 1→18 revision to the 24→26 revision because the AP dispatch reports 26 deaths.
- Clarified that Reuters' original Nov. 2 dispatch reported 18 and that its article was subsequently updated on Nov. 3 to a higher count.
- Preserved the Nov. 3 ledger_effective_at date for the 24→26 update, because that is when the public dashboard replaced the 18-death subtotal with 26.
- Regenerated the incident CSV and updated the README, reconciliation, historical-inclusion queue and change log.

## Result

The incident's final toll remains 72. The 55→72 final revision on Nov. 16 is unchanged. No incident count, public minimum, daily total or facility count changed. The source inventory rises from 719 to 722.

## Inventory after Stage 255

- 228 incident records.
- 722 source records.
- 549 final documented incident deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

## Validation

Run the ledger schema validator, duplicate-ID and revision-reference checks, CSV parity, daily-total parity and chronology checks on the new main-branch head. The latest pre-change main-branch head passed the chronology, fatality-ledger and GitLab backup workflows at Stage 254. Re-run them after this update.

## Resume point

Continue the individual-record source audit only after all validators pass. Prioritize source-to-revision mapping, exact official update timestamps and independent corroboration. Do not revisit the Komyshuvakha sequence unless new contradictory evidence appears.
