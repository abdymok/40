# Stage 320 checkpoint — two Dnipro dates and one source-ID mismatch

**Date:** Dec. 5, 2026  
**Repository:** `abdymok/40`  
**Previous stage:** [Stage 319](STAGE-319-CHECKPOINT.md)  
**Workstream:** Individual source publication-date audit

## Resolved

1. **`DNIPRO-16-HANZHA-1830-33400`** — `2026-11-16`. The original Dnipropetrovsk ODA Telegram channel page for post 33400 explicitly dates the evening regional summary to Nov. 16 at 18:30. The post reports two deaths in Dnipro. Date only because the channel page does not specify a timezone. [Original channel page](https://t.me/s/dnipropetrovskaODA?before=33414).
2. **`DNIPRO-16-HANZHA-0629-33413`** — `2026-11-17`. The same original channel page shows the follow-up casualty update at 06:29 in the Nov. 17 sequence. Date only because the channel page does not specify a timezone. [Original channel page](https://t.me/s/dnipropetrovskaODA?before=33414).

## New source-identity discrepancy

- **`KHORTYTSKY-ZOVA-2026-11-16-69071`** remains undated. The linked post 69071 resolves to a Nov. 16 bridge-closure update, not the casualty update described in the ledger. The source note has been corrected to flag the mismatch. Do not transfer a date from the unrelated post or substitute a guessed post ID.

## Validation note

Stages 317–319 passed fatality-ledger validation and backup. The chronology validator continued to fail because the main chronology file was 170,130 bytes, 130 bytes over its 170,000-byte limit. No chronology file is changed in this stage.

## Open identity/date questions

- Stage 307's five unresolved candidates remain open.
- `PODILSKY-KLYCHKO-2026-11-19-8180` remains unresolved because the contemporaneous Interfax report links to post 8186, not 8180.
- `KHORTYTSKY-ZOVA-2026-11-16-69071` is now a separately documented source-ID mismatch.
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
- Resolved in Stage 320: **2**
- Null source dates remaining: **34**
- Incidents / sources / documented deaths: **229 / 726 / 551**
- Public provisional minimum: **502**
- Raw public-to-ledger difference: **49**
- Revision entries: **306** (247 dated, 59 null)

**Next action:** continue from the null-source set in `incidents.json`. Do not repeat Stages 289–320.
