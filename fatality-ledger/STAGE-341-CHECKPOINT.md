# Stage 341 checkpoint — unresolved Kyiv and Fastiv records

Date: 2026-12-08

## Additions

Two chronology incidents have been added to the structured ledger for traceability, but neither is included in the public minimum.

| Incident | Date | Recorded deaths | Status |
|---|---|---:|---|
| Kyiv morning attack | 2026-12-01 | 4 | Kyiv City Military Administration confirmed four. Z reported five. The fifth remains disputed. |
| Fastiv district apartment-building strike | 2026-12-03 | 1 | Kyiv Regional Military Administration reported one killed. Exact settlement and victim status are not established in the available report. |

Both records have `ledger_effective_at: null` and `scope_classification: unresolved`. They are held outside the public minimum pending reconciliation.

## Explicit exclusions and holds

- Dec. 1 Zaporizhia residential-building death: excluded from the civilian ledger after subsequent reporting identified the victim as a serviceman home on leave.
- Nov. 25 Kherson region daily report: one death remains a regional tally without an incident-level match. It stays in the chronology review queue and is not added as a new incident record.
- Oct. 20 Chabany: three deaths remain excluded from the current structured ledger under the prior historical-inclusion decision. Do not reintroduce them.

## Sources

- [Kyiv Mayor Vitali Klitschko, Dec. 1 updates](https://t.me/vitaliy_klitschko)
- [Kyiv City Military Administration, Dec. 1 casualty updates](https://t.me/VA_Kyiv)
- [Z, Dec. 1 statement](https://t.me/V_Zelenskiy_official/22043)
- [Kyiv Regional Military Administration, Dec. 3 update](https://t.me/kyivoda)

## Reconciliation

- Public running minimum remains 517 through Dec. 7.
- Incident ledger: 243 records and 572 final documented deaths.
- Dated public-minimum inclusion revisions remain 472 deaths.
- Difference between public minimum and dated revision sum remains 45.
- Raw ledger/public arithmetic difference is now 55 because two unresolved records totaling five deaths are held outside the public minimum.

No public counter or dashboard value changes.

## Validation

Run before merge:

- `python3 scripts/validate_fatality_ledger.py`
- `python3 scripts/check_chronology.py`

Expected chronology validator output: `Chronology validation passed`.
