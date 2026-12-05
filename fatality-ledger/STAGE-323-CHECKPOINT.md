# Stage 323 checkpoint — five source dates, including project records

**Date:** Dec. 5, 2026  
**Repository:** `abdymok/40`  
**Previous stage:** [Stage 322](STAGE-322-CHECKPOINT.md)  
**Workstream:** Individual source publication-date audit

## Resolved

1. **`CHERVONA-KHVYLIA-PROSECUTOR-2026-11-17`** — `2026-11-17`. The original Kharkiv Regional Prosecutor's Office Telegram channel page shows the matching report of two deaths in Chervona Khvylia in the Nov. 17 sequence at 10:41. The channel page does not state a timezone; date only. [Original channel page](https://t.me/s/prokuratura_kharkiv?before=31376).
2. **`KHORTYTSKY-PROSECUTOR-2026-11-16`** — `2026-11-16`. Official prosecutor report id 435198; Inform.zp.ua's Nov. 16, 12:36 report independently attributes the Khortytsky district fatality to the prosecutor's office. [Inform.zp.ua](https://www.inform.zp.ua/uk/2026/11/16/406300_u-zaporizhzhi-cherez-rosijsku-ataku-zagynula-64-richna-zhinka-prokuratura-rozsliduvannya/).
3. **`ZOLOTA-BALKA-BERISLAV-2026-11-14`** — `2026-11-14`. Suspilne Kherson's original article states that district administration head Volodymyr Lytvynov posted the next-day update in Telegram on the morning of Nov. 14. [Suspilne Kherson](https://suspilne.media/kherson/1452733-berislavskij-rajon-pid-atakami-rf-dvoe-ludej-zaginuli-se-dvoe-pidirvalisa-na-mini/).
4. **`ZAP-INDUSTRIAL-CHANGELOG-2026-11-17`** — `2026-11-17`. The project's own changes.html entry is explicitly dated Nov. 17 and records the second death in the Nov. 17 Zaporizhia industrial strike. [Project change log](https://abdymok.github.io/40/articles/changes.html).
5. **`ZAP-2026-11-24-CHRONOLOGY`** — `2026-11-24`. The chronology entry was first added in Git commit `fa571ddbfe3c92e30bbfc68180ba90b4dcad9b0e` at 07:06:51 UTC on Nov. 24. [Git commit](https://github.com/abdymok/40/commit/fa571ddbfe3c92e30bbfc68180ba90b4dcad9b0e).

All five are date-only. No incident, death, revision or public-minimum totals change.

## Open identity/date questions

- Stage 307's five unresolved candidates remain open.
- `PODILSKY-KLYCHKO-2026-11-19-8180` remains unresolved because the contemporaneous Interfax report links to post 8186, not 8180.
- `KHORTYTSKY-ZOVA-2026-11-16-69071` remains unresolved because the linked post is a bridge-closure notice, not the casualty update.
- `YAHOTYN-TKACHENKO-2026-11-11` remains undated: contemporaneous reporting links to Kyiv ODA post 65397, not the ledger's Tkachenko post 3088.
- Other null records remain in the fixed worklist in `incidents.json`. Do not revisit completed stages.

## Validation note

The ledger validator and backup checks have passed in recent stages. The chronology validator remains blocked by the main chronology's raw 170,130-byte size, 130 bytes above its 170,000-byte limit. No chronology page is changed in this stage.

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
- Resolved in Stage 320: **2**
- Resolved in Stage 321: **8**
- Resolved in Stage 322: **9**
- Resolved in Stage 323: **5**
- Null source dates remaining: **12**
- Incidents / sources / documented deaths: **229 / 726 / 551**
- Public provisional minimum: **502**
- Raw public-to-ledger difference: **49**
- Revision entries: **306** (247 dated, 59 null)

**Next action:** continue from the null-source set in `incidents.json`. Do not repeat Stages 289–323.
