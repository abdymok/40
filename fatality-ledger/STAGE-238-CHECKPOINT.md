# Stage 238 checkpoint — Oct. 7 Kyiv Darnytsky source-link correction

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 237](STAGE-237-CHECKPOINT.md)

## Finding

The Ukrinform source attached to incident `UA-KYI-KYIV-DARNYTSKY-2026-10-07-ATTACK` was mismatched. Its recorded URL opened an article about a separate daytime Oct. 7 attack in Solomiansky district, reporting injuries rather than the two deaths in the overnight Darnytsky attack.

The correct Ukrinform report is its Oct. 7, 07:42 article, [“Missile attack on Kyiv: two people killed, damage reported in several districts”](https://www.ukrinform.net/rubric-ato/4171757-missile-attack-on-kyiv-two-people-killed-damage-reported-in-several-districts.html). It explicitly reports two people killed in Darnytsky district and cites the Kyiv City Military Administration and Kyiv Mayor.

The correction is independently corroborated by:
- [Kyiv Police, Oct. 7, 11:15](https://kyiv.npu.gov.ua/news/politsiia-prodovzhuie-pratsiuvaty-na-mistsiakh-vorozhoi-ataky-u-kyievi), which identifies two guards killed at a garage cooperative in Darnytsky district.
- [State Emergency Service, Oct. 7, 10:00](https://mrckyiv.dsns.gov.ua/uk/pres-centr/foto/nadzvicaini-podiyi/kiyiv-vnaslidok-rosiiskoyi-ataki-v-nic-na-7-zovtnia-je-zagibli-ta-postrazdali-foto), which reports two bodies found during firefighting at the garage cooperative.
- [Ukrainska Pravda, Oct. 7, 06:25](https://www.pravda.com.ua/news/2026/10/07/8056800/), which reports the two Darnytsky deaths in its initial overnight-attack account.

## Correction made

- Replaced the mismatched Ukrinform URL with the correct Oct. 7, 07:42 report.
- Corrected the source publication timestamp from 18:18 to 07:42 Kyiv time.
- Expanded the publisher attribution to identify both Kyiv City Military Administration and the mayor as cited sources.
- Updated the source note and the incident's `last_verified_date` to Dec. 4.
- Regenerated `incident-ledger.csv` deterministically from `incidents.json`.
- Updated the README resume pointer and the dated change log.

The existing incident count remains **2 deaths**. The source record count remains unchanged because this is a correction of one existing source record, not an added source. No incident, revision, public-minimum or daily-total value changed.

## Current inventory

- 228 incident records.
- 688 source records.
- 549 final documented incident deaths.
- 303 revision entries: 246 dated and 57 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

## Resume point

Continue the individual-record source audit from the current main-branch ledger, prioritizing records supporting casualty-count revisions and exact incident identity. Do not revisit the Darnytsky source mismatch unless new contradictory evidence appears. Do not infer a death or apply a balancing adjustment from the raw 49-death difference.
