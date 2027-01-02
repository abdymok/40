# Dataset guide

Updated 2 January 2027 (January reconciliation draft). The latest combined public release is the dated snapshot covering 1 October–30 December 2026. The 23 December release remains available as a historical snapshot.

## Use these two CSVs

For the latest combined 30 December release, use these two snapshot files:

1. [Reported fatalities](2026-10-01_to_2026-12-30/reported-fatalities.csv) — 355 incident or residual records, containing 765 documented deaths.
2. [Physical-damage observations](2026-10-01_to_2026-12-30/physical-damage-observations.csv) — 998 observations.

Their shared release notes are in [the 30 December release README](2026-10-01_to_2026-12-30/README.md). These are the 30 December cutoff CSVs refreshed on the January reconciliation branch; the reconciled figures are a draft until the 14 January publication. They are not the private canonical masters. The current fatality ledger's canonical incident master remains [fatality-ledger/incidents.json](../fatality-ledger/incidents.json). The private observation register is not a public CSV endpoint.

## Fatality CSV columns

| Column | Meaning |
|---|---|
| `record_id` | Stable identifier for an incident or separately reported residual toll. |
| `incident_date` | Date of the attack/incident, not necessarily the date the death was confirmed. |
| `region` | Region/oblast, or Kyiv city where applicable. |
| `district` | District within the named region or city; `not stated` means the available record does not identify it. |
| `settlement` | City, town or village named in the record. |
| `documented_deaths` | Number of deaths documented in this record; not an injury count. |
| `civilian_status` | Classification of the people in the record (for example, civilian, mixed, non-combatant personnel or unresolved). |
| `evidence` | Short description of the evidence basis. |
| `description` | Narrative description of the incident and what is known. |
| `status` | Reconciliation state: recorded, check or unresolved. Check/unresolved records are not silently treated as settled. |
| `note` | Qualification, overlap warning, revision or unresolved issue. |
| `source_count` | Number of source links recorded for the row. |
| `source_urls` | Source URLs, separated within the cell by ` | `. |

## Physical-damage CSV columns

| Column | Meaning |
|---|---|
| `record_id` | Stable identifier for one reported damage observation. |
| `entry_date` | Date the chronology entry/source update was recorded; not necessarily the date damage occurred. |
| `region` | Region/oblast or Kyiv city assigned to the observation. |
| `region_basis` | Why that geography was assigned (for example, named in the observation or taken from the register geography file). |
| `place_as_written` | Location wording retained from the source/record. |
| `category` | Broad damage class: critical infrastructure, vehicle, or other physical damage. |
| `sector` | Sector associated with the affected asset, such as energy, transport, healthcare or commercial. |
| `asset` | Type of asset reported damaged. |
| `description` | Concise description of the reported damage. |
| `evidence_text` | The specific physical damage stated in the source. |
| `attribution` | Person, authority, operator or outlet to which the report is attributed. |
| `report_type` | Type of report (for example, damage report). |
| `status` | Review state; `approved` rows are accepted for this release and `held for review` rows remain under review. |
| `possible_repeat_of` | Related record ID where a possible duplicate/repeat is identified. Blank means no link is recorded, not proof that no repeat exists. |
| `note` | Qualifications, follow-up status or reasons for holding a row. |
| `source_urls` | Source URLs, separated within the cell by ` | `. |

## Which similarly named files not to use

Several older working copies remain in the repository so that historical links and provenance are not broken. They are retained, not deleted.

- `datasets/reported-fatalities.csv` and `datasets/physical-damage-observations.csv` are loose root-level exports. They predate the 23 December release and are not the current pair.
- `datasets/civilian-fatalities (1).csv` and `datasets/critical-infrastructure-damage (1).csv` are older duplicate-named exports. The “(1)” suffix is a filename collision marker, not a newer version number.
- The files in `datasets/2026-10-01_to_2026-12-20/` belong to the earlier 20 December snapshot. Use them only when deliberately consulting that historical release.
- Files named `release-fixes-*.patch` are patch/diff material, not datasets.

Do not choose by filename alone or assume a loose file is current. Choose the pair inside the newest dated release directory and read that directory's README for its cutoff and limitations.

## Important interpretation rules

- One fatality row is an incident or separately reported residual toll, not necessarily one person. Sum `documented_deaths` only after checking status, overlap notes and the release README.
- A damage row is an observation, not a unique site, facility or attack. Repeat reports and multi-location summaries may create multiple observations.
- The release records reported information; it is not a complete national census or independent verification of every claim.
- Injuries are not included in the fatality CSV.
- Blank or `not stated` fields mean the source material did not establish that value. Do not fill them by inference.

For geography and place names, see the [overview's geography guide](../articles/overview.html#geography). For unresolved work before the project closes, see the [31 December open-items list](../articles/open-items-2026-12-31.html).
