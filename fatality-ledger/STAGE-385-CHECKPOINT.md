# Stage 385 checkpoint — Dec. 17 Donetsk region fatalities reported Dec. 18

Date: Dec. 18, 2026  
Branch: chrono/2026-12-18-donetsk-fatalities  
Base: main

## Finding

Donetsk Regional Military Administration head Vadym Filashkin’s morning report records one person killed in Sloviansk and one in Troitske during the preceding day. It also reports nine injuries across Sloviansk, Sukhanivka and Troitske and damage in multiple settlements of the Kramatorsk district.

Primary source: [Vadym Filashkin, Telegram post 20223](https://t.me/VadymFilashkin/20223), Dec. 18, 2026, 09:42 Kyiv time.

## Date and location treatment

- Chronology grouping: Dec. 18, the date of the official report.
- Incident date: Dec. 17, assigned to the two deaths because Filashkin reports them in the preceding-day summary. A separate KAB-250 strike on an apartment building in Sloviansk on the morning of Dec. 18 injured a woman; that injury is described in the chronology but is not entered in the fatality ledger.
- Fatality locations: Sloviansk and Troitske, both in Kramatorsk district, Donetsk region.
- The source does not identify the victims or specify the exact fatal strikes or times. The two deaths are recorded as separate settlement-level incidents, without inferring a more precise strike attribution.

## Chronology treatment

Add one Dec. 18 entry at the source publication time, 09:42. It reports the two deaths and nine injuries, and summarizes the associated damage: an apartment building, an administrative building, seven vehicles, a private house, an enterprise, infrastructure and an emergency medical vehicle. The regional report says 16 attacks were recorded and 149 people, including 19 children, were evacuated; the evacuation figure is not part of the incident record.

## Decision

Add two civilian deaths as separate official_only incidents, one in Sloviansk and one in Troitske. The official regional report is the only source currently used for both. Injuries are not included in the fatality register. No additional fatality is inferred from the regional aggregate.

## Count movement

| Measure | Before | After |
|---|---:|---:|
| Provisional public civilian minimum | ≥592 | ≥594 |
| Incident records | 272 | 274 |
| Final documented ledger deaths | 642 | 644 |
| Source records | 835 | 837 |
| Revision records | 356 | 358 |
| Raw ledger-minus-public difference | 50 | 50 |

The public minimum is a provisional project count, not a complete national total. The raw difference is an aggregate comparison between datasets with different membership, not a list of individually identified missing deaths.

## Files updated

- articles/critical-infrastructure-damage.html — Dec. 18 Donetsk regional entry, dashboard minimum and update timestamp.
- fatality-ledger/incidents.json — two new Dec. 17 settlement-level fatality records.
- fatality-ledger/incident-ledger.csv — regenerated deterministically from canonical JSON.
- fatality-ledger/daily-totals.csv and DAILY-TOTALS.md — Dec. 17 total updated to three records and three deaths.
- method/index.html — dated public-minimum reconciliation and current ledger inventory.
- articles/changes.html — dated change-log entry.
- fatality-ledger/README.md and RESUME-HERE.md — current inventory and handover.
- fatality-ledger/STAGE-385-CHECKPOINT.md — this checkpoint.

## Validation required

```bash
python scripts/validate_fatality_ledger.py fatality-ledger/incidents.json
python scripts/export_fatality_ledger.py --check
python scripts/check_chronology.py
```

Confirm 274 records, 644 final documented deaths, 837 sources and 358 revisions; confirm the public minimum is ≥594 through Dec. 17. Verify the PR checks and Pages deployment before calling the update published.
