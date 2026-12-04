# Stage 252 checkpoint — Nov. 17 Zaporizhzhia industrial-strike source and chronology audit

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 251](STAGE-251-CHECKPOINT.md)

## Finding

The Nov. 17 industrial-strike record had three sources, two with missing publication timestamps. The November chronology linked the correct initial Semikin post at 08:35 but also linked an adjacent OVA post unrelated to the strike. The two subsequent official updates were described but not linked directly.

## Corrections made

- Set the initial Semikin post `zoda_gov_ua/69100` to 08:35 Kyiv time.
- Added direct post `69101` at 08:52, when injuries rose from nine to 11.
- Added direct post `69102` at 09:47, when the second death was confirmed and injuries rose to 18.
- Set the RFE/RL live update to 09:47 Kyiv time.
- Added Ukrainska Pravda's 15:03 report, independently confirming two deaths and tracing Semikin's one-man then one-woman updates.
- Replaced the chronology's unrelated adjacent OVA link with the two correct follow-up posts.
- Clarified that the 38-injury figure in Ukrainska Pravda and the 42-injury figure in the Evidence Hub cover the wider attack sequence, including a separate later Dniprovskyi district attack, and are not incident-specific injury counts.
- Updated the incident description, revision rationale and verification date.
- Regenerated the CSV and updated the README, reconciliation, historical-inclusion queue and change log.

The two-death toll and revision timestamps remain unchanged. The two official injury-update posts use only the permitted `corroboration`, `incident_identity`, `death_count` and `count_revision` support labels; injury detail remains in notes. No public-minimum or daily-total change.

## Inventory after Stage 252

- 228 incident records.
- 717 source records.
- 549 final documented deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

## Resume point

Continue the individual-record source audit, prioritizing exact Telegram post URLs, source timestamps and incident-specific versus citywide casualty totals. Do not revisit the Nov. 17 Zaporizhzhia source corrections unless new contradictory evidence appears.
