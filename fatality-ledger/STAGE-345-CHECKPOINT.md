# Stage 345 checkpoint — flat fatalities map register

Date: 2026-12-08

## Deliverable

Created `fatality-ledger/fatalities-map-register-2026-12-08.csv` from the reconciled `chronology-map-fatalities-2026-12-08.json` map records, joined to canonical `incidents.json` for source counts and last-verified dates.

One row represents one unique incident ID. The CSV contains:
- incident ID and date
- settlement, district and region
- final documented deaths
- dated public-minimum contribution as a separate field
- scope and evidence classifications
- source count and first listed source URL
- last verified date
- latitude and longitude fields
- geographic precision, chronology-link status and map-inclusion note

No injuries are included. Coordinates are blank because no verified coordinates exist in the source map register. No coordinates were inferred.

## Current inventory

- Map-register rows: 216
- Incident date range: 2026-10-06 to 2026-12-07
- Dated public-minimum contributions represented: 472
- Final documented deaths across these records: 526
- Records with verified coordinates: 0
- Unmatched IDs against canonical incidents.json: 0

Scope breakdown:
- civilian: 213 incidents; 397 dated public-minimum deaths; 451 final documented deaths
- non_combatant_emergency_personnel: 1 incidents; 2 dated public-minimum deaths; 2 final documented deaths
- mixed_non_combatant: 1 incidents; 72 dated public-minimum deaths; 72 final documented deaths
- unresolved: 1 incidents; 1 dated public-minimum deaths; 1 final documented deaths

## Important distinctions

`documented_deaths` is the latest incident-level documented toll. `public_minimum_deaths` is the contribution already represented in the dated public running minimum. They are deliberately separate because later incident revisions are not automatically additions to the public running minimum.

The map file contains 472 dated public-minimum deaths. The public running minimum is 517, leaving 45 not yet allocated to incident-level dated inclusion revisions. That residual remains unallocated and must not be assigned to locations or markers.

This is the first flat CSV export, not a claim that the entire Oct. 1–Dec. 31 register is complete. The current map records begin Oct. 6. The Oct. 1–4 external discovery queue remains separate: ten leads were identified, two held for date/identity/overlap checks, and none has yet been incorporated into this map register. The ledger's 27 records without dated public inclusion also remain outside this map feed pending their individual dispositions.

## Validation status

CSV was generated directly from the existing map register and canonical incident ledger. Row count, ID joins, date range, source count, death totals and coordinate nulls were checked during generation. Repository validators have not yet been run in a local checkout in this stage.

## Next required work

1. Resolve Oct. 1–4 external leads and decide which should be added to the chronology and ledger.
2. Disposition the 27 ledger records without dated public inclusion.
3. Reconcile the 45-death public-minimum residual.
4. Geocode only after incident locations and map precision are settled.
