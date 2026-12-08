# Source-record reconciliation — 8 December 2026

Purpose

Record the source-backed completion of the three 7 December civilian incident records identified in the fatality-pin reconciliation. This work is isolated from the map prototype and from the live chronology.

Repository: https://github.com/abdymok/40
Branch: reconcile-dec-7-civilian-incidents-2026-12-08
Base: main
Map PR: https://github.com/abdymok/ukraine_war_atlast/pull/2

## Starting snapshots

- `fatality-ledger/incidents.json` blob: `c27512069d19bdd12ff968c27e4be698f6c41540`
- `fatality-ledger/incident-ledger.csv` blob: `3614ba0ce76246dca39f428321d7fe1a3dfcb651`
- `fatality-ledger/fatalities-incident-register-2026-12-08.csv` blob: `2d604a28ac00e01d03517c962c65435dedbda508`
- `articles/critical-infrastructure-damage.html` blob: `b38b748fa835be76e8d5ffa2d003005e082b3609`
- `fatality-ledger/incident.schema.json` blob: `3fbf9a46217976f37a31c8fd4745737511746ebe`
- `scripts/validate_fatality_ledger.py` blob: `38b0ac9bb83b6cb35bacebc589b47dc8508069a2`

The 8 December incident register already contained all three IDs as civilian, official-only records, with source URLs and dated public-minimum inclusion. The chronology page contains matching entries and the source descriptions below. The source IDs used here were checked against the existing ledger source-ID set before insertion.

## Records added

1. `UA-DNE-KRYVYI-RIH-2026-12-07-APARTMENT-DRONE-STRIKE` — Kryvyi Rih, 7 December, one death. Vilkul's 03:00 update reports one man killed after a direct hit on a multi-storey apartment building. Six injuries are excluded. The same overnight attack included other impacts, which are not counted as additional deaths in this record. Source: https://t.me/vilkul/18996
2. `UA-KHA-IZIUM-2026-12-07-GUIDED-AERIAL-BOMB-PRIVATE-RESIDENTIAL-SECTOR` — Izium, 7 December, two deaths. Synehubov reported a guided aerial bomb strike on the private residential sector. A later update identified the two dead as women aged 45 and 56. Source: https://t.me/synegubov/28418
3. `UA-KHA-KHARKIV-REGION-2026-12-07-NAFTOGAZ-GAS-FACILITY-EMPLOYEE` — Kharkiv region, 7 December, one death. Naftogaz reported that one employee was killed at a gas-production facility and three others were injured, one seriously. The source does not specify the settlement, so the location remains region-level. Source: https://t.me/NaftogazUA/3074

All three records are classified `civilian` and `official_only`, consistent with the incident register. Their first revision records the dated public-minimum inclusion on 7 December. No extra revisions or injuries were added.

## Separate exclusions retained

The two CSV-only incidents absent from `incidents.json` remain untouched and unresolved:

- `UA-KYI-KYIV-2026-12-01-MORNING-ATTACK-FOUR-CONFIRMED`
- `UA-KYI-FASTIV-DISTRICT-2026-12-03-APARTMENT-BUILDING-STRIKE`

They are not part of the civilian fatality pin layer. No attempt was made to add them or alter their scope.

## Expected reconciliation

- Canonical incident records: 238 + 3 = 241.
- Added deaths: 1 + 2 + 1 = 4.
- Canonical incident-ledger sum: 567.
- The 8 December register remains a separate source register and was not modified.
- The map PR and live map were not modified by this branch.

## Writes made

- `fatality-ledger/incidents.json`: commit `ae363188dbedbb5168ee43fc7dcdb14b15a461c0`
- `fatality-ledger/incident-ledger.csv`: commit `c20633986c6860ac5010a3234ec28bae898be3aa`

## Validation still required

Run on this branch:

```bash
python scripts/validate_fatality_ledger.py fatality-ledger/incidents.json
python scripts/export_fatality_ledger.py --check
```

Confirm the validator reports 241 records and 567 final documented deaths, and the export check reports an exact CSV match. Then run the repository's chronology validator and all applicable CI checks.

Do not merge this branch or deploy any page without explicit approval. The map PR remains a separate draft and should be updated only after this canonical-data branch has passed validation and its resulting merge commit is known.

## Resume here

1. Check both GitHub Actions results for the branch.
2. If validation fails, correct only the failing issue and append a dated note below. Do not redo the source comparison unless one of the source blobs changes.
3. Once validation passes, open a draft PR for review. Do not merge.
4. Return to the map PR and update its reconciliation note to point to the canonical records only after the data PR is merged with approval.


## CI results — 8 December 2026

Both required GitHub Actions workflows completed successfully on PR head `695869655e110406010f91826f36d4e96c978541`:

- Validate fatality ledger — run [#1505](https://github.com/abdymok/40/actions/runs/48001941805): passed. The ledger/revision-history validation and incident CSV export-freshness check both passed.
- Validate chronology — run [#1404](https://github.com/abdymok/40/actions/runs/48001941815): passed.

The three-record addition therefore passes the repository's automated fatality-ledger, revision-history, CSV parity and chronology checks. This does not independently re-fetch the three original Telegram posts. The PR remains draft and unmerged. No deployment or live-page change has occurred.

## Resume point after CI

The source-data reconciliation and automated checks are complete on this branch. The next action is human review of the three source descriptions and this PR. Do not repeat the ID comparison or regenerate the CSV unless a source blob changes. Do not merge without explicit approval. After any approved merge, update the separate map PR's reconciliation note with the resulting merge commit SHA. Real-browser map testing remains a separate task.
