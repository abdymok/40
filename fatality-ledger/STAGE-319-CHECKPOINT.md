# Stage 319 checkpoint — six late-November/December source dates

**Date:** Dec. 5, 2026  
**Repository:** `abdymok/40`  
**Previous stage:** [Stage 318](STAGE-318-CHECKPOINT.md)  
**Workstream:** Individual source publication-date audit

## Resolved

1. **`ODESA-2026-11-29-MVA-3799`** — `2026-11-29`. Interfax-Ukraine's 02:39 report directly links the exact Odesa MVA post 3799. The article time is not transferred to Telegram. [Interfax-Ukraine](https://interfax.com.ua/news/general/1243960.html).
2. **`ODESA-2026-11-29-MVA-3801`** — `2026-11-29`. Interfax-Ukraine's 04:49 report directly links the exact Odesa MVA post 3801 and reproduces the fatality confirmation. [Interfax-Ukraine](https://interfax.com.ua/news/general/1243968-amp.html).
3. **`ZAPORIZHIA-2026-11-29-ODA`** — `2026-11-29`. Interfax-Ukraine's 05:07 report directly links the exact Zaporizhia ODA post 69403. [Interfax-Ukraine](https://interfax.com.ua/news/general/1243970.html).
4. **`ZAPORIZHIA-2026-11-29-FEDOROV`** — `2026-11-29`. Spravzhne's Nov. 29 report directly links the exact Fedorov post 49302. [Spravzhne](https://spravzhne.media/ukr/war/1795929948-rosiyski-aviabomby-vdarili-po-zaporizhzhyu-e-zagibla-y-poraneni).
5. **`KOROSTEN-UZ-2026-11-24`** — `2026-11-24`. KP.ua's Nov. 24 report identifies the exact Ukrzaliznytsia post 8695 as its source photograph and attributes the initial casualty account to the operator. [KP.ua](https://kp.ua/incidents/a739358-rossijane-udarili-po-zheleznodorozhnoj-stantsii-v-korostene-est-pohibshij-i-ranenye).
6. **`KHERSON-KORABELNY-2026-12-01-PROSECUTOR`** — `2026-12-01T05:28:00Z`. Telemoon's archive of the original Kherson Regional Prosecutor's Office channel identifies exact post 11948 and timestamps it Dec. 1, 05:28 UTC. [Telegram archive](https://telemoon.app/channel/phogovua/posts).

The five Interfax/press-report linked Telegram sources are date-only; no intermediary article timestamp is transferred. The prosecutor's post has an explicit UTC timestamp in the channel archive. No incident, death, revision or public-minimum totals change.

## Validation note

Stages 317 and 318 passed fatality-ledger validation and backup. The chronology validator failed because the main chronology file remained 170,130 bytes, 130 bytes over its 170,000-byte limit. Neither ledger stage changed the chronology file. Keep chronology edits with the parallel chronology work; do not change that page from this branch.

## Open identity/date questions

- Stage 307's five unresolved candidates remain open.
- `PODILSKY-KLYCHKO-2026-11-19-8180` remains unresolved because the contemporaneous Interfax report links to post 8186, not 8180. No date is transferred.
- Other null records remain in the fixed worklist in `incidents.json`. Do not revisit completed stages.

## Counts and resume point

- Null source dates at start of Stage 309: **71**
- Resolved in Stage 309: **2**
- Resolved in Stage 310: **1**
- Resolved in Stage 311: **4**
- Resolved in Stage 312: **4**
- Resolved in Stage 313: **2**
- Resolved in Stage 314: **4**
- Resolved in Stage 315: **2**
- Resolved in Stage 316: **2**
- Resolved in Stage 317: **1**
- Resolved in Stage 318: **7**
- Resolved in Stage 319: **6**
- Null source dates remaining: **36**
- Incidents / sources / documented deaths: **229 / 726 / 551**
- Public provisional minimum: **502**
- Raw public-to-ledger difference: **49**
- Revision entries: **306** (247 dated, 59 null)

**Next action:** continue from the null-source set in `incidents.json`. Do not repeat Stages 289–319.
