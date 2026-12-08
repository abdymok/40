# Near and Far — derived dataset v1

This is an isolated working dataset for the mobile "Near and Far" graphic. It was generated from the main-branch fatality ledger on 8 December 2026. The source files remain unchanged.

## Source snapshot

- [Authoritative incident records](https://github.com/abdymok/40/blob/main/fatality-ledger/incidents.json)
- [Flattened incident CSV](https://github.com/abdymok/40/blob/main/fatality-ledger/incident-ledger.csv)
- [Public chronology](https://abdymok.github.io/40/articles/critical-infrastructure-damage.html)

The snapshot contains 241 incident records and 567 final documented deaths, dated 5 October through 7 December 2026. The CSV and JSON agree on all 241 incident IDs and on the checked date, final-count, scope and evidence fields.

## Measures must remain separate

The 567 figure is the sum of final incident-level ledger tolls. It is not the public running minimum. The public chronology reported a separate minimum of at least 517 through 7 December. This file retains that public figure as a reference only. It does not distribute the 517 across incidents or claim that the two measures reconcile.

The `historical_subtotal_signal` field is a cautious annotation of revision-history clues. Its values are not final inclusion decisions:
- `revision_has_effective_date`: at least one revision has a non-null `ledger_effective_at`.
- `revision_reason_indicates_historical_exclusion`: revision wording indicates a historical exclusion.
- `historical_membership_indeterminate`: revision wording identifies an indeterminate membership question.
- `no_determination_from_ledger`: the ledger alone does not establish a status.

A non-null effective date for a revision is not proof that the whole final incident toll belongs in the public minimum. A null date is not proof of exclusion. Do not use these signals to calculate or reconstruct the public minimum.

## Calendar

The file contains a 92-day calendar from 1 October through 31 December 2026. Each day includes incident-record count, the sum of final ledger tolls assigned to that incident date, and incident IDs.

Calendar states distinguish:
- `ledger_records_present`
- `no_ledger_record_screening_unknown`
- `after_ledger_cutoff_not_yet_reconciled`
- `future_not_yet_occurred`

A day with no ledger record is not a verified zero-death day. The ledger does not supply daily screening status. No day should be displayed as "screened, zero" until separately checked against the chronology and supporting records.

Incident descriptions and full source records are retained, including source URLs, source types, claims supported, notes and revision histories. The data are incident-level, not a victim-level register. One incident may represent multiple deaths.

## Validation recorded at build

- 241 JSON records
- 241 CSV rows
- 241 unique incident IDs
- zero missing CSV IDs
- zero mismatches in checked fields
- 567 final documented ledger deaths
- 92 calendar days
- 61 dates with one or more ledger records

This is a working data export, not a publication-ready national fatality total or a forensic geographic dataset. The source ledger has no coordinates. No geographic coordinates have been invented.

## Licence

The source ledger README states that the compilation is licensed under CC BY 4.0 and should be attributed to Stefaniia Byrne, compiler and maintainer of ukraine@war. Third-party source material and linked reporting remain subject to their respective rights and terms.
