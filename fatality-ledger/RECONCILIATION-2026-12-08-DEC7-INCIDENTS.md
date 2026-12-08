> SUPERSEDED WORKING COPY — do not merge this branch. The canonical reconciliation already exists in [PR #197](https://github.com/abdymok/40/pull/197), on branch `reconcile-dec-7-civilian-incidents-2026-12-08`. PR #197 includes the same three incident records, the generated `incident-ledger.csv`, a detailed checkpoint and passing CI. Use PR #197 as the sole review and merge path. This branch was created during a parallel continuation and is retained only as an audit breadcrumb. No PR was opened from this branch.

# Dec. 7 civilian incident reconciliation — 8 December 2026

## Purpose and scope

This checkpoint records the addition of three civilian fatality incidents already present in the 8 December incident-register CSV and in the chronology. It is on a separate working branch. It does not change `main`, the live chronology, or the map repository.

Repository: https://github.com/abdymok/40
Working branch: `reconcile/dec-7-civilian-incidents-2026-12-08`
Base: `main`
Source incident-register CSV blob: `2d604a28ac00e01d03517c962c65435dedbda508`
Base incidents.json blob: `c27512069d19bdd12ff968c27e4be698f6c41540`

## Records added

| Incident ID | Location | Civilian deaths | Official source |
|---|---|---:|---|
| `UA-DNE-KRYVYI-RIH-2026-12-07-APARTMENT-DRONE-STRIKE` | Kryvyi Rih, Dnipropetrovsk region | 1 | https://t.me/vilkul/18996 |
| `UA-KHA-IZIUM-2026-12-07-GUIDED-AERIAL-BOMB-PRIVATE-RESIDENTIAL-SECTOR` | Izium, Kharkiv region | 2 | https://t.me/synegubov/28418 |
| `UA-KHA-KHARKIV-REGION-2026-12-07-NAFTOGAZ-GAS-FACILITY-EMPLOYEE` | Kharkiv region, settlement not identified | 1 | https://t.me/NaftogazUA/3074 |

The records use the existing incident IDs from the CSV. The chronology supplies the incident descriptions and source context:

- Kryvyi Rih: the 03:00 update reports one man killed and six injured in the direct hit on an apartment building. Other UAV impacts in the city remain outside this incident record.
- Izium: the 10:00–11:25 update sequence reports two women killed, aged 45 and 56. Later figures distinguish physical injuries from acute stress reactions. The fatality count remains two.
- Naftogaz: the 11:07 company statement reports one employee killed at a gas-production facility in Kharkiv region and three injured. No settlement or district is supplied, so neither is inferred.

All three records are classified `civilian` and `official_only`. Each has one official source record and one initial fatality-count revision effective on 7 December. The records were last verified on 8 December.

## Deliberate exclusions

Two other CSV-only incident IDs remain classified `unresolved` and are not added to `incidents.json` or the civilian pin layer:

- `UA-KYI-KYIV-2026-12-01-MORNING-ATTACK-FOUR-CONFIRMED`
- `UA-KYI-FASTIV-DISTRICT-2026-12-03-APARTMENT-BUILDING-STRIKE`

No scope reclassification was made. No map pins or CSV rows were deleted or altered.

## Inventory after this branch change

- 241 incident records
- 751 source records
- 567 final documented deaths across all scope classifications
- 318 revision records

These are incident-ledger inventory totals, not the public civilian minimum. The Dec. 7 four civilian deaths were already present in the incident-register CSV and public-minimum fields. This branch brings `incidents.json` into alignment with those three CSV incident IDs.

## Source-access limitation

The Telegram URLs could not be opened directly by the available browser retrieval service. The descriptions, times and source attribution above were checked against the current chronology HTML and the CSV's source URLs and classifications. This is a source-record reconciliation against the repository's published chronology, not an independent re-fetch of the original Telegram posts. A human/source-side review of the three official posts remains advisable before merging.

## Changes made

- Added the three incident records to `fatality-ledger/incidents.json`.
- Updated the inventory paragraph and added this checkpoint pointer in `fatality-ledger/README.md`.
- Left the CSV unchanged because all three records were already present there.
- Left the two unresolved CSV-only records untouched.
- Made no changes to `main`, the chronology HTML, the map repository, PR #2, or any live deployment.

## Validation and next steps

The JSON was parsed before writing. Incident IDs and source IDs were checked for collisions against the existing ledger before append. A post-write structural validation is still required using `python3 scripts/validate_fatality_ledger.py`, followed by `python3 scripts/check_chronology.py` if any chronology files are later changed.

Next:
1. Run the fatality-ledger validator against this branch's `incidents.json`.
2. Review all three source records against the original official posts where accessible.
3. Confirm the inventory counts and CSV-to-JSON parity.
4. Only then consider merging this source-data branch. Do not merge or deploy without explicit approval.

## Reproduction

The three IDs are the exact rows in `fatality-ledger/fatalities-incident-register-2026-12-08.csv` that are classified `civilian`, have 7 December incident dates, and are absent from the base `incidents.json`. The two additional absent IDs are classified `unresolved` and were deliberately excluded.
