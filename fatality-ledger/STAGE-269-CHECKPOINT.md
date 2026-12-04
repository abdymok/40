# Stage 269 checkpoint — Pavlohrad DTEK official source dates

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 268](STAGE-268-CHECKPOINT.md)

## Finding

Two official DTEK sources in the Oct. 26 Pavlohrad miner fatality record had null publication metadata. Both company pages are explicitly dated Oct. 26, 2026.

## Corrections made

- Set `PAVLOHRAD-KOTELEVSKYI-DTEK-2026-10-26` to date-only `2026-10-26`, based on DTEK Group's official English report.
- Set `PAVLOHRAD-KOTELEVSKYI-DTEK-UA-2026-10-26` to date-only `2026-10-26`, based on DTEK Energo's official Ukrainian press release.
- Left exact times unspecified because neither page exposes one.
- Preserved the one-death incident toll and all public-subtotal treatment.
- Updated the README, reconciliation, historical-inclusion queue and change log.

## Result

Two source records now have defensible publication dates. No incident count, death count, revision, public minimum, daily total or historical-inclusion decision changed. The CSV does not export `published_at`, so its exported fields are unchanged.

## Inventory after Stage 269

- 228 incident records.
- 722 source records.
- 549 final documented incident deaths.
- 305 revision entries: 246 with non-null `ledger_effective_at`, 59 with `ledger_effective_at: null`; all 305 have `recorded_at` values.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

## Resume point

Continue the source-date audit. Record explicit dates from original official company pages even when they do not expose a time. Do not infer a timestamp from page crawl or search-index metadata.
