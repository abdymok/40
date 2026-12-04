# Stage 268 checkpoint — Sloviansk Oct. 17–18 Ukrainska Pravda publication times

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 267](STAGE-267-CHECKPOINT.md)

## Finding

Two Ukrainska Pravda source records in the Oct. 17 Sloviansk high-rise strike incident had null publication metadata. Their article pages expose explicit byline timestamps.

## Corrections made

- Set `SLOVIANSK-17-UP-2026-10-17` to `2026-10-17T08:50:00+03:00`. The report gives the initial one-death, 10-injured toll in the 03:40 FAB-250 strike.
- Set `SLOVIANSK-17-UP-2026-10-18` to `2026-10-18T12:34:00+03:00`. The report gives an interim six-death total across Sloviansk airstrikes and drone attacks on Oct. 17.
- Clarified that the second report is a citywide interim update, not the final nine-death toll of the high-rise incident.
- Preserved the final nine-death incident toll, Oct. 21 first confirmed subtotal inclusion and separate three-death private-sector incident.
- Updated the README, reconciliation, historical-inclusion queue and change log.

## Result

Two source records now have explicit publication timestamps. No incident count, death count, revision, public minimum, daily total or historical-inclusion decision changed. The CSV does not export `published_at`, so its exported fields are unchanged.

## Inventory after Stage 268

- 228 incident records.
- 722 source records.
- 549 final documented incident deaths.
- 305 revision entries: 246 with non-null `ledger_effective_at`, 59 with `ledger_effective_at: null`; all 305 have `recorded_at` values.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

## Resume point

Continue the source-date audit using explicit article bylines and original post timestamps. Preserve the distinction between an incident-specific toll and interim citywide totals. Do not make superseded interim figures additive.
