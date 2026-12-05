# Stage 322 checkpoint — nine November source dates

**Date:** Dec. 5, 2026  
**Repository:** `abdymok/40`  
**Previous stage:** [Stage 321](STAGE-321-CHECKPOINT.md)  
**Workstream:** Individual source publication-date audit

## Resolved

1–4. **Donetsk Filashkin post 19038** — date-only `2026-11-03` for the Bilenke, Druzhkivka, Kramatorsk and Sloviansk incident references. The direct post is identified in the source notes as the post linked by Interfax-Ukraine's Nov. 3 report covering the preceding day's Donetsk-region fatalities. Source date is Nov. 3, distinct from the Nov. 2 event date.

5. **`VYSHHOROD-TKACHENKO-2026-11-09`** — `2026-11-09`. Ukrinform's Nov. 9 report attributes the Vyshhorod district fatality to the Kyiv Regional Military Administration head's Telegram update; the ledger's direct Tkachenko post 3085 is the official update identified in the source notes. [Ukrinform](https://www.ukrinform.net/rubric-ato/4182969-woman-killed-in-russian-attack-in-kyiv-regions-vyshhorod-district.html).
6. **`SALTIVSKY-TEREKHOV-2026-11-11`** — `2026-11-11`. Ukrainska Pravda's Nov. 11 report directly links the exact Terekhov post 4988. [Ukrainska Pravda](https://www.pravda.com.ua/eng/news/2026/11/11/8062361/).
7. **`YAHOTYN-DSNS-2026-11-11`** — `2026-11-11`. LB.ua's Nov. 11, 22:14 report attributes the two rescuers' deaths during the repeat strike to the DSNS Telegram report. [LB.ua](https://en.lb.ua/news/2026/11/11/49392_two_state_emergency_service.html).
8. **`BILENKE-ZOVA-2026-11-16-69069`** — `2026-11-16`. Ukrainska Pravda's Nov. 16 report directly links the exact Zaporizhia ODA post 69069. [Ukrainska Pravda](https://www.pravda.com.ua/eng/news/2026/11/16/8063572/).
9. **`KUSHUHUM-ZOVA-2026-11-16-69096`** — `2026-11-16`. Interfax-Ukraine links the exact ODA post 69096; LB.ua's Nov. 16, 20:11 report confirms the same Semikin statement about the fatal Kushuhum strike that evening. [LB.ua](https://en.lb.ua/news/2026/11/16/50192_man_killed_russian_drone_attack.html).

All nine are date-only. Intermediary publication times are not transferred to Telegram. No incident, death, revision or public-minimum totals change.

## Open identity/date questions

- Stage 307's five unresolved candidates remain open.
- `PODILSKY-KLYCHKO-2026-11-19-8180` remains unresolved because the contemporaneous Interfax report links to post 8186, not 8180.
- `KHORTYTSKY-ZOVA-2026-11-16-69071` remains unresolved because the linked post is a bridge-closure notice, not the casualty update.
- `YAHOTYN-TKACHENKO-2026-11-11` remains undated: contemporaneous reporting links to Kyiv ODA post 65397, not the ledger's Tkachenko post 3088. Do not transfer the date until the exact post is matched.
- Other null records remain in the fixed worklist in `incidents.json`. Do not revisit completed stages.

## Validation note

Stages 317–321 passed fatality-ledger validation and backup. Chronology validation has remained blocked by the separately managed chronology page exceeding its 170,000-byte limit; no chronology file is changed by this stage.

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
- Null source dates remaining: **17**
- Incidents / sources / documented deaths: **229 / 726 / 551**
- Public provisional minimum: **502**
- Raw public-to-ledger difference: **49**
- Revision entries: **306** (247 dated, 59 null)

**Next action:** continue from the null-source set in `incidents.json`. Do not repeat Stages 289–322.

## Follow-up: chronology validator refresh

The parallel chronology update has reduced `articles/critical-infrastructure-damage.html` on `main` to **169,586 bytes**, below the 170,000-byte limit. Stage 322's first chronology check ran against the prior 170,130-byte snapshot and failed for that unrelated condition. A fresh validation run is required against the corrected main branch before merging this stage.
