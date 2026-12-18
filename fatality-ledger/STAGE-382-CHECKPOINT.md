# Stage 382 checkpoint — Dec. 16 Kharkiv enterprise fatality confirmed after hospital death

Date: Dec. 18, 2026  
Branch: `dec18-2026-chronology-ledger-refresh`  
Base: `main`

## Finding

A 57-year-old man rescued from rubble at the production-and-warehouse building in Kharkiv's Kyivsky district on Dec. 17 died in hospital later that evening.

Primary statement: [Oleh Synehubov, Telegram post 28767](https://t.me/synegubov/28767), published Dec. 17 at 19:57 Kyiv time. Corroboration: [Ukrinform](https://www.ukrinform.ua/rubric-regions/4196469-u-harkovi-pomer-se-odin-postrazdalij-vnaslidok-vcorasnoi-ataki-rf.html), Dec. 17, 19:57; [Interfax-Ukraine](https://en.interfax.com.ua/news/general/1254266-amp.html), Dec. 17, 19:58. The earlier [Ukrinform rescue report](https://www.ukrinform.net/amp/rubric-ato/4196253-death-toll-from-kharkiv-enterprise-strike-rises-to-three-as-rescuers-recover-another-body-from-rubble.html) identifies the rescue site as the production-and-warehouse building.

## Location and dates

- Incident date: Dec. 16, 2026.
- Date of death: Dec. 17, 2026.
- Reconciliation date: Dec. 17, 2026.
- Location: production-and-warehouse building, Kyivsky district, Kharkiv.

## Decision

Update the existing incident `UA-KHA-KHARKIV-2026-12-16-KYIVSKYI-MISSILE-STRIKE` from three to four documented deaths. Do not create a second incident record. The rescued man's later death is linked to the same enterprise strike through the official statement and the earlier rescue report.

Interfax-Ukraine reported that the citywide death toll from the Dec. 16 attacks had risen to six. The ledger records the four men killed at the enterprise and the separately recorded 85-year-old woman killed in a residential-building strike. The remaining citywide aggregate difference is not assigned to a separate incident without incident-level evidence and is not added again.

## Count movement

| Measure | Before | After |
|---|---:|---:|
| Public civilian minimum | ≥590 | ≥591 |
| Incident records | 271 | 271 |
| Documented deaths | 640 | 641 |
| Source records | 830 | 834 |
| Revision records | 354 | 355 |
| Raw ledger-minus-public difference | 50 | 50 |

The public minimum remains a provisional project minimum, not a complete national count. The raw difference is an aggregate comparison between datasets with different membership, not a list of individually identified missing people.

## Files updated

- `fatality-ledger/incidents.json` — existing Kharkiv enterprise record updated to four deaths, four source records and one revision added.
- `fatality-ledger/incident-ledger.csv` — regenerated from canonical JSON.
- `fatality-ledger/daily-totals.csv` and `DAILY-TOTALS.md` — regenerated from canonical JSON.
- `articles/critical-infrastructure-damage.html` — Kharkiv entry reconciled, three Dec. 17 infrastructure/transport entries added, reporting cutoff advanced to Dec. 18, public minimum updated.
- `method/index.html` — dated fatality reconciliation and current inventory updated.
- `articles/changes.html` — Dec. 18 editorial and Kyiv alert check recorded.
- `fatality-ledger/README.md` and `RESUME-HERE.md` — current inventory and handover updated.

## Kyiv air-alert check

The supplied alerts.in.ua feed's latest completed Kyiv interval is Dec. 17, 04:04–04:13. The main dashboard already includes it: 477 completed alerts and 15 days, 16 hours, 47 minutes and 53 seconds under alert. No later Kyiv interval is present in the supplied feed, so no alert count or duration was added.

## Validation required

```bash
python scripts/validate_fatality_ledger.py
python scripts/export_fatality_ledger.py --check
python scripts/check_chronology.py
```

Confirm 271 records, 641 deaths, 833 sources and 355 revisions. Confirm the dashboard minimum is ≥591, the latest Method reconciliation is ≥591, and the live Pages deployment succeeds. The chronology must preserve all existing IDs and archive links.
