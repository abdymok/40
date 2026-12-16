# Stage 368 checkpoint — Dec. 16 Mariivka fatality

Date: Dec. 16, 2026
Base commit: current main after the Kharkiv high-rise update

## Evidence and disposition

- Zaporizhia Regional Military Administration reported that a 56-year-old man was killed when Russian forces struck a private home in the village of Mariivka, Zaporizhia district.
- Official source: [Telegram post 70046](https://t.me/zoda_gov_ua/70046), published Dec. 16 at 12:16 Kyiv time.
- The death is classified as civilian and supported by an official social post. No injuries are added to the fatality count.
- The incident date is Dec. 16, 2026. It is separate from the Dec. 15 Zaporizhia city attack and from other Dec. 16 incidents.

## Accounting

- Public minimum: ≥577 through Dec. 16 → ≥578 through Dec. 16 (+1).
- Current incident ledger: 263 records / 626 final documented deaths / 788 source records / 341 revisions.
- The new Mariivka incident adds one record, one documented death, one source and one revision.
- Raw ledger-minus-public arithmetic difference: 48 (626 − 578). This compares datasets with different membership and is not a list of 48 individually identified missing deaths.
- The unresolved Kamianske death remains in the ledger and excluded from the public civilian minimum.
- The immutable v1.0.3 review snapshot remains unchanged.

## Files updated together

- `articles/critical-infrastructure-damage.html`: Dec. 16 chronology entry, fatality dashboard and update history.
- `fatality-ledger/incidents.json`: one Dec. 16 incident record.
- `fatality-ledger/incident-ledger.csv`: regenerated from canonical JSON.
- `fatality-ledger/daily-totals.csv` and `DAILY-TOTALS.md`: regenerated through Dec. 16.
- `method/index.html`: public minimum, current ledger totals, source links and audit trail.
- `fatality-ledger/README.md` and `RESUME-HERE.md`: current inventory and handover.
- This checkpoint records the source and accounting.

## Validation targets

Run after commit:
```bash
python3 scripts/validate_fatality_ledger.py
python3 scripts/export_fatality_ledger.py --check
python3 scripts/check_chronology.py
```
Expected ledger validation totals: 263 records, 626 documented deaths, 788 sources and 341 revisions. Expected CSV export check: 263 rows and 626 deaths. Confirm GitHub Actions validation and Pages deployment before treating the pages as live.
