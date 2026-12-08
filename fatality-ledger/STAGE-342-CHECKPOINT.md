# Stage 342 checkpoint — Nov. 24 Odesa-region chronology link

Date: 2026-12-08

## Review

Manually resolved the Podilsk fatality's same-day chronology candidate.

The Nov. 24 chronology entry, "Russian strikes kill two in Odesa region," explicitly reports two separate deaths in the evening attacks: a 41-year-old man in Odesa district and a 17-year-old boy in Podilsk. The incident ledger contains separate records for each location. The chronology crosswalk previously linked the regional entry only to the Odesa district record. It now links both incident records.

The Podilsk record remains one death, civilian, media-reported. Its dated public-minimum contribution remains one death. No incident toll, public minimum, ledger total, revision or map geography changed. Coordinates remain null.

## Reconciliation effect

- Manually reviewed article-to-incident links: 100 → 101.
- Unique ledger incidents linked to chronology: 212 → 213.
- Final documented deaths in linked incidents: 516 → 517.
- Ledger records without manual or exact chronology links: 31 → 30.
- Exact/manual public-inclusion coverage: 200 incidents / 445 deaths → 201 incidents / 446 deaths.
- Same-day candidate public-inclusion queue: 4 incidents / 5 deaths → 3 incidents / 4 deaths.
- Public running minimum: unchanged at 517.
- Dated public-minimum revisions represented in the map register: unchanged at 472.
- Unallocated revision residual: unchanged at 45.

## Evidence and method

The chronology entry itself distinguishes the two locations and deaths. The ledger's Podilsk record identifies the victim as a 17-year-old boy. The shared regional source is treated as evidence for two distinct underlying incidents, not as a third incident or a duplicate death.

## Remaining work

- 30 ledger records still lack an exact or manually reviewed chronology link.
- One chronology candidate remains unmatched: the Nov. 25–26 Kherson regional tally of one death. It must remain unallocated pending incident-level identification.
- The 45-death difference between the public running minimum and dated revision-derived map total remains unallocated.
- The 12 early-October external incident candidates remain to be reconciled before the Oct. 1–4 portion of the map register can be considered complete.

## Validation

Run before merge:
- `python3 scripts/validate_fatality_ledger.py`
- `python3 scripts/check_chronology.py`

No public dashboard or casualty totals were changed in this stage.
