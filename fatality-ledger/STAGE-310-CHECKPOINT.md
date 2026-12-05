# Stage 310 checkpoint — Synelnykove follow-up source date

**Date:** Dec. 5, 2026  
**Repository:** `abdymok/40`  
**Previous stage:** [Stage 309](STAGE-309-CHECKPOINT.md)  
**Workstream:** Individual source publication-date audit

## Resolved

- **`SYNELNYKOVE-HANZHA-2026-10-25-32831`** — set `published_at: 2026-10-25` at date-only precision. A Telegram-channel archive mirror identifies the exact post (32831), reproduces its hospital-death update and dates it Oct. 25, 2026. [Telegram channel archive, post 32831](https://tgchannels.org/channel/dnipropetrovskaoda?first=31206&lang=all&size=30&start=32831).

The archive displays 07:52, while an earlier working note recorded 08:52. The time convention cannot be reconciled from the available evidence, so neither time is assigned to the source. Only the date is retained. No casualty count or incident record changes.

## Anti-duplication and remaining work

Stage 309's two resolved records remain closed:
- `SYNELNYKOVE-HANZHA-2026-10-24-32827` — Oct. 24.
- `KHARKIV-NOVOBAVARSKY-TEREKHOV-2026-10-25-4864` — Oct. 25.

The five Stage 307 discrepancies remain unresolved and must not be re-audited without new evidence. The exact remaining worklist is the set of source objects with null `published_at` in the current `incidents.json`.

## Counts and resume point

- Null source dates at start of Stage 309: **71**
- Resolved in Stage 309: **2**
- Additional resolved in Stage 310: **1**
- Null source dates remaining: **68**
- Incidents / sources / documented deaths: **229 / 726 / 551**
- Public provisional minimum: **502**
- Raw public-to-ledger difference: **49**
- Revision entries: **306** (247 dated, 59 null)

**Next action:** continue the fixed null-source list in `incidents.json` after this record. Do not repeat Stages 289–310.
