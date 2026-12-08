# Stage 340 checkpoint — December 7 fatality additions

Date: 2026-12-08

## Scope

Three incidents already recorded in the public chronology were added to the incident ledger:

| Incident | Incident date | Deaths | Classification |
|---|---|---:|---|
| Kryvyi Rih apartment-building UAV strike | 2026-12-07 | 1 | Civilian |
| Naftogaz gas-production facility, Kharkiv region | 2026-12-07 | 1 | Civilian employee |
| Guided aerial bomb strike on private residential sector in Izium | 2026-12-07 | 2 | Civilian |

Each record is supported by a direct official statement linked from the chronology. The Kryvyi Rih record counts only the man killed in the apartment-building strike, not the separate market or infrastructure impacts. The Izium record counts the two women identified by the Kharkiv Regional Military Administration.

## Reconciliation

- Public running minimum: 513 → 517.
- Incident-ledger total: 563 → 567 documented deaths.
- Incident records: 238 → 241.
- Source records: 748 → 751.
- Revision entries: 315 → 318.
- Raw arithmetic difference: 50, unchanged.
- Incident date: Dec. 7 for all three records.
- Ledger inclusion effective date: Dec. 8.

The dashboard already displayed at least 517 civilian fatalities through Dec. 7. This stage brings the incident ledger, CSV and method page into alignment with that chronology update.

## Sources

- [Oleksandr Vilkul, Kryvyi Rih, Dec. 7, 03:00](https://t.me/vilkul/18996)
- [Naftogaz, Dec. 7, 11:07](https://t.me/NaftogazUA/3074)
- [Kharkiv Regional Military Administration, Dec. 7 updates](https://t.me/synegubov/28418)

## Validation

Run before merge:

- `python3 scripts/validate_fatality_ledger.py`
- `python3 scripts/check_chronology.py`

Expected chronology validator output: `Chronology validation passed`.
