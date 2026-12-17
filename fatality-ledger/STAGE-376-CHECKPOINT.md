# Stage 376 checkpoint — Dec. 16 Zaporizhia Dniprovsky-district fatality

Date: Dec. 17, 2026  
Branch: `dec17-method-ledger-total-sync`  
Base: `main` at `dc9fdb7aada0d9acbd295c6711d6b60132d66d1a`

## Evidence and incident treatment

- Zaporizhia Regional Military Administration head Mykhailo Semikin reported that a woman was killed in a Russian attack on the city's Dniprovsky district.
- Primary source: [Semikin's official Telegram post](https://t.me/zoda_gov_ua/70072), published Dec. 16 at 20:13 Kyiv time.
- Corroboration: [Interfax-Ukraine](https://en.interfax.com.ua/news/general/1253487-amp.html), published Dec. 16 at 20:22, citing Semikin.
- The event date is Dec. 16. The report is distinct from the existing Mariivka incident and is not a duplicate of the earlier Zaporizhia city reports.
- The chronology entry uses the Dec. 16 event date and the official post time. No injuries are recorded.

## Reconciliation

- The incident was absent from the existing chronology and canonical ledger.
- The death was not included in the prior provisional public minimum of ≥582 through Dec. 16.
- The public minimum rises to **≥583 through Dec. 16**.
- The canonical ledger now contains **267 records / 633 final documented deaths / 807 sources / 348 revisions**.
- The raw ledger-minus-public difference remains **50 (633 − 583)**. This is an aggregate comparison between datasets with different membership, not a count of individually identified people.

## Files updated

- `fatality-ledger/incidents.json`: new canonical incident record with official and Interfax sources.
- `fatality-ledger/incident-ledger.csv`: regenerated from canonical JSON.
- `fatality-ledger/DAILY-TOTALS.md`: regenerated from canonical JSON.
- `articles/critical-infrastructure-damage.html`: Dec. 16 entry added; dashboard and footer synchronized.
- `method/index.html`: running reconciliation, source links and export totals updated.
- `articles/changes.html`: dated source and inclusion note added.
- `fatality-ledger/README.md` and `RESUME-HERE.md`: current inventory and handover updated.

## Validation required

```bash
python3 scripts/validate_fatality_ledger.py
python3 scripts/export_fatality_ledger.py --check
python3 scripts/check_chronology.py
```

Confirm the source links, unique chronology anchor, event date, public inclusion date and the current figures above. Verify GitLab backup and Pages deployment before merging.
