# Migration source pin report — 22 December 2026

Status: prepared, read-only, review pending. This report pins three distinct snapshots so the historical export baseline, the migration-contract snapshot and the later current-main snapshot are not conflated. It does not authorize migration or alter canonical data.

## 1. Snapshot summary

| Snapshot | Commit | Incident rows | Documented deaths (D) | Public minimum (P) | Accepted contribution (A) |
|---|---|---:|---:|---:|---|
| Historical export baseline, before Berislav addition | `54171041605f9c8273268714664a86a89139b30e` | 285 | 658 | 608 | NOT_COMPUTED |
| Migration-contract source snapshot | `813c45758ad3189427a41ec732064dcecc67ecba` | 286 | 659 | 609 through 20 December 2026 | NOT_COMPUTED |
| Later current `main` snapshot | `e2b1390884c56db3f3708ede7a8ff8482d1af8f6` | 291 | 666 | Last separately pinned checkpoint remains 609 through 20 December 2026; no later P checkpoint is pinned here | NOT_COMPUTED |

D was calculated independently by summing the `documented_deaths` field in `incidents.json` and the `documented_deaths` column in `incident-ledger.csv`. Both representations agree at each snapshot. P is not calculated from D or from the CSV; it is taken only from the separate P-checkpoint/crosswalk evidence listed below. A is deliberately not inferred or calculated in this report.

The current `main` snapshot is newer than the migration-contract snapshot. Its D total is 666, while the last separately evidenced P checkpoint remains 609 through 20 December. The later documented deaths must not be presumed to have entered P. A refreshed P checkpoint and a new source pin are required before any future migration dry-run is treated as current.

## 2. Canonical source file pins

Git blob IDs below are exact Git object IDs from the named commits. Sizes are byte counts from the Git tree.

### Historical export baseline — commit `54171041605f9c8273268714664a86a89139b30e`

| Path | Git blob ID | Bytes |
|---|---|---:|
| `fatality-ledger/incidents.json` | `da015629f6fa6bcf0eef056696ce48c92d430619` | verified from tree at pinned commit |
| `fatality-ledger/incident-ledger.csv` | `67969f2cdee6202a91faec0badad3044af75233e` | verified from tree at pinned commit |

Observed rows: 285 in each representation. D sum: 658 in each representation. P checkpoint: 608, as recorded in the migration contract's historical export baseline. A: NOT_COMPUTED.

### Migration-contract snapshot — commit `813c45758ad3189427a41ec732064dcecc67ecba`

| Path | Git blob ID | Bytes |
|---|---|---:|
| `fatality-ledger/incidents.json` | `f3a17c958a1265c94e7848706a2428b5197d1ac7` | 1,014,139 |
| `fatality-ledger/incident-ledger.csv` | `392fb40e260955c85e3c509472a0ee72895cdafd` | 269,050 |

Observed rows: 286 in each representation. D sum: 659 in each representation. The P=608→609 transition is pinned by the P-608/609 bridge and incident crosswalk below. A: NOT_COMPUTED.

### Later current-main snapshot — commit `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`

| Path | Git blob ID | Bytes |
|---|---|---:|
| `fatality-ledger/incidents.json` | `d3d14459599ef778f5c869629a47695444918567` | 1,027,660 |
| `fatality-ledger/incident-ledger.csv` | `6ae7bc4ba7110af650bd4f1d4d14dd75fb93fec9` | 272,935 |

Observed rows: 291 in each representation. D sum: 666 in each representation. No later P checkpoint is included in this report; the last separately pinned P checkpoint is 609 through 20 December. A: NOT_COMPUTED.

## 3. P and migration-evidence pins

The following audit artifacts are pinned at migration-contract commit `813c45758ad3189427a41ec732064dcecc67ecba`. They are separate from the incident export and must not be treated as fields derived from D.

| Audit artifact | Git blob ID | Bytes |
|---|---|---:|
| `P-CHECKPOINT-INVENTORY-2026-12-21.csv` | `55565b5b35a4bff512d81cf16f630ebf3394e7d6` | 85,517 |
| `P-608-609-BRIDGE-2026-12-21.md` | `ed7f14401d3dec52fcad8a94b174b105190c17b5` | 921 |
| `P-608-609-INCIDENT-CROSSWALK-2026-12-21.csv` | `5ba303ec2994129b6a4e2e43b5c4dbe626e398ce` | 469 |
| `PARTIAL-INCLUSION-CROSSWALK-2026-12-21.csv` | `0288defa4a46813052cd09ed23fa3895ce096d03` | 11,504 |
| `PARTIAL-INCLUSION-CARRYFORWARD-421-609-2026-12-21.csv` | `b33d61d63605ac97493eb2709c009177d267e82a` | 6,668 |
| `IMPLICIT-REVISION-REVIEW-STATUS-REGISTER-2026-12-21.csv` | `27f39a7eb88656454773fbe82d18644c44d316ed` | 313,263 |
| `IMPLICIT-REVISION-CLASSIFICATION-2026-12-21.csv` | `d4fcea558bdd6c4d34d36662f8ab81e5e031263c` | 184,990 |
| `EVENT-DATE-CORRECTION-CROSSWALK-2026-12-21.csv` | `c656d36414b8711a42d8f7127876915602570202` | 6,916 |
| `NULL-EFFECTIVE-DATE-CLASSIFICATION-2026-12-21.csv` | `ed2f1c2de5e64a1679d8b2eb535437b850d9174d` | 59,543 |
| `INITIAL-RECORD-CROSSWALK-2026-12-21.csv` | `5aafebea5f9df1047b46b7c59736753132f05e53` | 148,802 |

The P audit supports the 608→609 bridge and the contract's reviewed P1 allocation inputs. It does not establish a P increment for the later main-head additions. The P1 constraints remain: nine candidates, D=53; eight partial and one full inclusion; P=39/14 split; two P-membership indeterminacies; and the separate Kyiv attribution exception. No victim identities or missing P memberships are inferred.

## 4. Read-only checks performed

- Parsed `incidents.json` at all three source commits and summed `documented_deaths`.
- Parsed `incident-ledger.csv` at all three source commits; row counts and documented-death sums match the JSON representation.
- Recorded exact Git blob IDs and tree byte sizes for both export representations.
- Pinned the P-checkpoint, partial-inclusion, revision, event-date, null-effective-date and initial-record crosswalk artifacts separately.
- Kept D, A and P distinct. A remains NOT_COMPUTED; P is not inferred from D.

## 5. Limits and next requirements

This report is source pinning only. It does not establish full incident-preservation reconciliation, validate all 69 implicit revision rows or 61 null effective-date rows, complete all ten required reports, execute the migration, prove rollback, certify the v2 graph, prove storage-layer append-only behavior or authorize any canonical update.

Before a migration dry-run, the source pin must be refreshed to the exact then-current source commit, the later P checkpoint (if any) must be separately evidenced, A must be calculated only under its own approved acceptance rules, and the report must receive independent review. No production data, D/A/P value or public output was changed in preparing this report.
