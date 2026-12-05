# Stage 338 — Dec. 5 Zaporizhia fatalities and Kyiv alert reconciliation

Date: Dec. 5, 2026

## Zaporizhia incidents

Added two distinct incident records from Zaporizhia Regional Military Administration:

1. `UA-ZAP-ZAPORIZHIA-SHEVCHENKIVSKY-2026-12-05-RESIDENTIAL-STRIKES`: four people killed in strikes on the residential sector of Shevchenkivsky district. OVA posts 69604, 69605 and 69613 report the successive tolls of two, three and four. The updates are treated as revisions to one incident, not additive totals.
2. `UA-ZAP-BALABYNE-2026-12-05-FAB-3000-SHELTER`: two people killed near the radiation-protection shelter in Balabyne after a FAB-3000 strike. The site formerly operated as an underground school and humanitarian hub. It had been closed and was empty, and all 80 families with children had been evacuated. Source: OVA post 69618.

Both records are classified civilian, official_only. The six deaths increase the public running minimum and incident ledger by six. Injuries and people initially reported as possibly trapped are not added as deaths.

| Measure | Before | After |
|---|---:|---:|
| Public running minimum | 501 | 507 |
| Incident-ledger deaths | 550 | 556 |
| Incident records | 230 | 232 |
| Source records | 732 | 736 |
| Revision entries | 307 | 309 |
| Net arithmetic difference | 49 | 49 |

Dec. 5 daily ledger total: three incident records, seven deaths. The incident CSV and daily totals were regenerated from `incidents.json`.

## Kyiv air alerts

The prior completed baseline was 440 alerts and 348 hours, 49 minutes, 46 seconds through Dec. 4, 22:18. Dec. 5 has three completed citywide intervals:

- 03:39–09:21. One continuous alert; 06:13 and 06:42 were status transitions, not separate intervals.
- 09:49–10:06.
- 13:50–14:04.

The alerts.in.ua SITREP at 20:24 reports three Kyiv alerts and 6 hours, 13 minutes of alert time on Dec. 5, with no active Kyiv citywide alert. The reconciled total is 443 completed alerts and 355 hours, 2 minutes, 46 seconds (14 days, 19 hours, 2 minutes, 46 seconds) through the 14:04 all-clear. The one-minute difference between the AERIS first-interval display and the alerts.in.ua daily aggregate is disclosed; the alerts.in.ua aggregate is retained for the dashboard.

Sources: [Zaporizhia OVA posts 69604](https://t.me/zoda_gov_ua/69604), [69605](https://t.me/zoda_gov_ua/69605), [69613](https://t.me/zoda_gov_ua/69613), [69618](https://t.me/zoda_gov_ua/69618); [alerts.in.ua SITREP, Dec. 5, 20:24](https://alerts.in.ua/llm); [AERIS Kyiv event log](https://aeris-app.com/live/kyiv).

Validation required: `python3 scripts/validate_fatality_ledger.py`, `python3 scripts/export_fatality_ledger.py --check`, and `python3 scripts/check_chronology.py`.
