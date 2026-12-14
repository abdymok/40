# Stage 366 checkpoint — Dec. 14 fatality reconciliation

Date: Dec. 14, 2026
Base commit: b6d7add248fbd18ef3e84f399b106aa96afc4200

## Evidence and disposition

- Dnipropetrovsk Regional Military Administration head Oleksandr Hanzha reported one woman killed and two other women injured in a Russian attack on an electric locomotive in Dnipro. The official post was published at 09:06 Kyiv time on Dec. 14: [Telegram post 33983](https://t.me/dnipropetrovskaODA/33983).
- The Dnipro death had already been added to the public minimum, moving it from ≥556 through Dec. 12 to ≥557 on Dec. 14. The new incident-ledger record is a backfill. It does not add the death to the public minimum again.
- Donetsk Regional Military Administration head Vadym Filashkin's Dec. 14, 10:16 operational update reported three people killed on Dec. 13: two in Yasnohirka and one in Kramatorsk. [Telegram post 20079](https://t.me/VadymFilashkin/20079).
- The two Yasnohirka deaths are recorded together as one settlement-level incident. The Kramatorsk death is a separate settlement-level incident. The source does not establish specific attack mechanisms, exact sites or victim identities. No finer attribution is inferred.
- All four deaths are classified as civilian under the register's reporting convention. All three records use `official_only` evidence classification. The Donetsk post is represented by distinct source IDs on the two incident records to preserve the validator's global source-ID uniqueness rule.

## Accounting

- Public minimum: ≥556 through Dec. 12 → ≥557 after the Dnipro report → ≥560 through Dec. 14 (+3 Donetsk deaths).
- Current incident ledger: 255 records / 610 final documented deaths / 777 source records / 332 revisions.
- The three new incident records add four deaths to the ledger total of 606. The Dnipro death is already in the public minimum; the Donetsk deaths add three to it.
- Raw ledger-minus-public arithmetic difference: 50 (610 − 560). This is an aggregate comparison between datasets with different membership, not a list of 50 individually identified missing deaths.
- The immutable v1.0.3 review snapshot remains unchanged.

## Files updated together

- `incidents.json`: three records, four deaths.
- `incident-ledger.csv`: regenerated from the canonical JSON.
- `daily-totals.csv` and `DAILY-TOTALS.md`: regenerated through Dec. 14.
- `README.md` and `RESUME-HERE.md`: current inventory and handover corrected.
- `method/index.html`: public minimum, ledger totals, difference and source links reconciled.
- The chronology dashboard already displayed ≥560 through Dec. 14 and was not changed in this stage.

## Validation targets

Run after merge:
```bash
python3 scripts/validate_fatality_ledger.py
python3 scripts/export_fatality_ledger.py --check
python3 scripts/check_chronology.py
```
Expected ledger validation totals: 255 records, 610 documented deaths, 777 sources and 332 revisions. Expected CSV export check: 255 rows and 610 deaths. Confirm GitHub Actions validation and Pages deployment before treating the Method page as live.
