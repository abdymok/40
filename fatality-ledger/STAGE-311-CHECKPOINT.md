# Stage 311 checkpoint — four directly dated reports

**Date:** Dec. 5, 2026  
**Repository:** `abdymok/40`  
**Previous stage:** [Stage 310](STAGE-310-CHECKPOINT.md)  
**Workstream:** Individual source publication-date audit

## Resolved

1. **`ODESA-2026-11-29-UNN`** — `2026-11-29T02:54:00+02:00`. UNN's original article page displays Nov. 29, 2026, 02:54 Kyiv time. [UNN](https://unn.ua/en/news/night-attack-on-odesa-claims-the-life-of-an-elderly-woman).
2. **`ZAPORIZHIA-2026-11-29-UNN`** — `2026-11-29T03:01:00+02:00`. UNN's original article page displays Nov. 29, 2026, 03:01 Kyiv time. [UNN](https://unn.ua/en/news/strike-on-zaporizhzhia-a-woman-was-killed-a-child-was-pulled-from-the-rubble).
3. **`VINNYTSIA-2026-11-29-REUTERS`** — `2026-11-29`. Reuters' original page displays November 29, 2026, 4:50 PM and an update on Nov. 30. No timezone is specified, so date-only precision is used. [Reuters](https://www.reuters.com/world/russia-says-it-struck-philip-morris-tobacco-factory-kharkiv-2026-11-29/).
4. **`IZIUM-2026-11-27-KHARKIV-ODA`** — `2026-11-27T09:22:00+02:00`. The original Kharkiv Regional Military Administration page displays Nov. 27, 2026, 09:22. It is used as a separate regional summary source; it does not add another fatality to the Izium incident. [Kharkiv Regional Military Administration](https://kharkivoda.gov.ua/news/138112).

No incident, source, death, revision or public-minimum totals change. The incident CSV is unchanged because source publication metadata is not among its exported columns.

## Prior completed work retained

- Stage 309: Synelnykove post 32827 (Oct. 24) and Kharkiv mayoral post 4864 (Oct. 25).
- Stage 310: Synelnykove post 32831 (Oct. 25), date-only because the available archive timestamps conflict.
- Stage 307's five unresolved source-identity/date candidates remain unresolved. No substitution or date transfer is made.

## Counts and resume point

- Null source dates at start of Stage 309: **71**
- Resolved in Stage 309: **2**
- Resolved in Stage 310: **1**
- Resolved in Stage 311: **4**
- Null source dates remaining: **64**
- Incidents / sources / documented deaths: **229 / 726 / 551**
- Public provisional minimum: **502**
- Raw public-to-ledger difference: **49**
- Revision entries: **306** (247 dated, 59 null)

**Next action:** continue from the null-source set in `incidents.json`. Do not revisit Stages 289–311 unless new contradictory evidence appears.
