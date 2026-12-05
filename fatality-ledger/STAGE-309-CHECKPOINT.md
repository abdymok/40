# Stage 309 checkpoint — source-date audit, first two recoveries

**Date:** Dec. 5, 2026  
**Repository:** `abdymok/40`  
**Previous stage:** [Stage 308](STAGE-308-CHECKPOINT.md)  
**Workstream:** Individual source publication-date audit

## Scope and anti-duplication control

The audit worklist was regenerated directly from `fatality-ledger/incidents.json` on `main`: 71 source records had `published_at: null` at the start of Stage 309. This is the authoritative fixed worklist for the next audit pass. A source is completed only once. Stages 289–308 are closed and are not to be repeated unless contradictory evidence appears.

## Resolved

1. **`SYNELNYKOVE-HANZHA-2026-10-24-32827`** — set `published_at: 2026-10-24`. Interfax-Ukraine's Russian-language report published at 21:20 on Oct. 24 directly links the exact Dnipropetrovsk Regional Military Administration Telegram post. The date is assigned to the post at date-only precision. The Interfax article's 21:20 timestamp is not transferred to Telegram. [Interfax-Ukraine, Oct. 24, 21:20](https://ru.interfax.com.ua/news/general/1225654.html).
2. **`KHARKIV-NOVOBAVARSKY-TEREKHOV-2026-10-25-4864`** — set `published_at: 2026-10-25`. Interfax-Ukraine's report published at 00:28 on Oct. 25 directly links the exact Kharkiv mayor's Telegram post. The date is assigned to the post at date-only precision. The Interfax article's 00:28 timestamp is not transferred to Telegram. [Interfax-Ukraine, Oct. 25, 00:28](https://interfax.com.ua/news/general/1225674.html).

Neither correction changes incident identity, death count, revision history, public minimum or ledger total. `published_at` is not an exported field in `incident-ledger.csv`, so that CSV does not change.

## Investigated but unresolved

The five Stage 307 identity/timestamp candidates remain unresolved and retain null publication dates:

- `SLOVIANSK-11-FILASHKIN-2026-10-12-18660`: contemporaneous reporting links to post 18657, not 18660. No substitution or date transfer.
- `DESNIANSKY-DSNS-2026-10-07-76920`: contemporaneous reporting links to post 76924, not 76920. No substitution or date transfer.
- `KROPYVNYTSKYI-ODA-2026-10-15`: ledger post 50389 does not match the contemporaneous Interfax references to regional ODA posts 27664 and 27666.
- `LUTSK-OVA-11357`: the exact post's own date/time remains unverified.
- `KYIV-13-IFAX-2026-10-13`: the exact Interfax page remains inaccessible and no independent original-publication timestamp was found.

These are carried forward as unresolved identity/date questions, not completed records.

## Counts and resume point

- Null source dates at start: **71**
- Source dates resolved in Stage 309: **2**
- Null source dates remaining: **69**
- Incidents / sources / documented deaths: **229 / 726 / 551**
- Public provisional minimum: **502**
- Raw public-to-ledger difference: **49**
- Revision entries: **306** (247 dated, 59 null)

**Next action:** continue from the remaining null-source list in `incidents.json`, starting after the five unresolved Stage 307 candidates. Do not re-open completed Stages 289–308. Prioritize exact source identity and publisher-native dates; use date-only precision when only the calendar date is established. Leave null when evidence does not support a date.
