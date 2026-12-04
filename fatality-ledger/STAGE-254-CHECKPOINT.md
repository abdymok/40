# Stage 254 checkpoint — correct Nov. 17 Zaporizhzhia source-claim labels

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 253](STAGE-253-CHECKPOINT.md)

## Finding

The Stage 253 ledger validation caught two unsupported `supports` values in the new Semikin Telegram source records added at Stage 252. The schema permits a fixed vocabulary and does not include `injury_count`.

## Correction made

- The 08:52 injury-update post now uses `corroboration` and `incident_identity`.
- The 09:47 post, which also confirms the second death, now uses `death_count` and `count_revision`.
- Injury details remain in the source notes and incident description.
- Regenerated the incident CSV and updated the README, reconciliation and change log.

## Result

This is a schema-only correction. No factual information was removed. Incident count, source count, revision count, final documented deaths and public minimum are unchanged.

## Inventory after Stage 254

- 228 incident records.
- 719 source records.
- 549 final documented incident deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

## Resume point

Require the repository validator to pass before further source additions. Continue the individual-record source audit only after the validation result is clean.
