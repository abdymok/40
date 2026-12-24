# Migration source pin report — 22 December 2026

Status: prepared, read-only, review pending. This report pins three distinct snapshots so the historical export baseline, the migration-contract snapshot and the later current-main snapshot are not conflated. It does not authorize migration or alter canonical data.

## 1. Snapshot summary

| Snapshot | Commit | Incident rows | Documented deaths (D) | Public minimum (P) | Accepted contribution (A) |
|---|---|---:|---:|---:|---|
| Historical export baseline, before Berislav addition | `54171041605f9c8273268714664a86a89139b30e` | 285 | 658 | 608 | NOT_COMPUTED |
| Migration-contract source snapshot | `813c45758ad3189427a41ec732064dcecc67ecba` | 286 | 659 | 609 through 20 December 2026 | NOT_COMPUTED |
| Later current `main` snapshot | `e2b1390884c56db3f3708ede7a8ff8482d1af8f6` | 291 | 666 | Current Method page and chronology dashboard publish P=616 through 21 December; the structured P inventory remains crosswalked through 609 through 20 December, with the 609→616 crosswalk pending | NOT_COMPUTED |

D was calculated independently by summing the `documented_deaths` field in `incidents.json` and the `documented_deaths` column in `incident-ledger.csv`. Both representations agree at each snapshot. P is not calculated from D or from the CSV; it is taken only from the separate P-checkpoint/crosswalk evidence listed below. A is deliberately not inferred or calculated in this report.

The current `main` snapshot is newer than the migration-contract snapshot. Its D total is 666. The current Method page and chronology dashboard publish P=616 through 21 December, but the pinned structured P inventory still ends at P=609 through 20 December. The published 609→616 increase comprises Artur Avagyan (+1, incident dated 20 Dec) and six deaths in four incidents on 21 Dec; the disputed third Sloviansk utility worker is excluded. Treat P=616 as a published page claim with row-level crosswalk pending, and P=609 as the last fully crosswalked checkpoint. A remains NOT_COMPUTED.

## 2. Canonical source file pins

Git blob IDs below are exact Git object IDs from the named commits. Sizes are byte counts from the Git tree.

### Historical export baseline — commit `54171041605f9c8273268714664a86a89139b30e`

| Path | Git blob ID | Bytes |
|---|---|---:|
| `fatality-ledger/incidents.json` | `da015629f6fa6bcf0eef056696ce48c92d430619` | 1,012,049 |
| `fatality-ledger/incident-ledger.csv` | `67969f2cdee6202a91faec0badad3044af75233e` | 268,574 |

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

Observed rows: 291 in each representation. D sum: 666 in each representation. Current Method/Chronology pages publish P=616 through 21 December. The 21 Dec main-branch P inventory remains the historical 223-row inventory through P609; the proposal branch adds a 227-row 22 Dec inventory and an itemized 609→616 crosswalk. The incremental bridge is itemized; cumulative P history remains partially reconciled. A: NOT_COMPUTED.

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

The pinned P audit supports the 608→609 bridge and the contract's reviewed P1 allocation inputs. The 22 Dec proposal-branch P crosswalk now itemizes the later current-main publication: Artur Avagyan (+1) and six deaths in four incidents on 21 Dec; the disputed third Sloviansk utility worker is excluded. The 609→610 and 610→616 increments are both marked `itemized_increment` in the 227-row 22 Dec inventory. The cumulative P610/P616 anchors remain partially reconciled because earlier P membership exceptions persist; independent review remains pending. The P1 constraints remain: nine candidates, D=53; eight partial and one full inclusion; P=39/14 split; two P-membership indeterminacies; and the separate Kyiv attribution exception. No victim identities or missing P memberships are inferred.

## 4. Read-only checks performed

- Parsed `incidents.json` at all three source commits and summed `documented_deaths`.
- Parsed `incident-ledger.csv` at all three source commits; row counts and documented-death sums match the JSON representation.
- Recorded exact Git blob IDs and tree byte sizes for both export representations.
- Pinned the P-checkpoint, partial-inclusion, revision, event-date, null-effective-date and initial-record crosswalk artifacts separately.
- Kept D, A and P distinct. A remains NOT_COMPUTED; P is not inferred from D.

## 5. Limits and next requirements

This report is source pinning only. It does not establish full incident-preservation reconciliation, validate all 69 implicit revision rows or 61 null effective-date rows, complete all ten required reports, execute the migration, prove rollback, certify the v2 graph, prove storage-layer append-only behavior or authorize any canonical update.

Before a migration dry-run, the source pin must be refreshed to the exact then-current source commit, the later P checkpoint (if any) must be separately evidenced, A must be calculated only under its own approved acceptance rules, and the report must receive independent review. No production data, D/A/P value or public output was changed in preparing this report.


## Current-main publication check after the pinned P inventory

- Current-main `method/index.html` blob: `aaac4a8a8269c93cb730f60e3a2184deff1b7ed4`; it publishes P=610 through 20 Dec and P=616 through 21 Dec.
- Current-main `articles/critical-infrastructure-damage.html` blob: `24f60d0031fa1c6bb9b1c5ba8393c8c10def19ec`; the dashboard displays ≥616.
- Current-main `fatality-ledger/p1-audit/P-CHECKPOINT-INVENTORY-2026-12-21.csv` blob: `be635bd113f33b4ae7e4afb531ae60e9b518e506`; 223 data rows, with the latest transition still 608→609 through 20 Dec.

The 21 Dec main-branch inventory is preserved as the 223-row predecessor through P609. The proposal branch adds the 227-row 22 Dec inventory and the six-row P609→P616 crosswalk: 609→610 (+1) and 610→616 (+6) are itemized increments, with the disputed third Sloviansk worker excluded. The cumulative P610/P616 anchors remain partially reconciled because earlier P history contains unresolved components; independent review of the new bridge is pending. P609 remains the last fully crosswalked checkpoint before this itemized extension.


## Current proposal-branch P extension pins

- `P-609-616-BRIDGE-2026-12-22.md`: blob `556c5f9bc32b9f6b0206731e64bcf8b480894fee`.
- `P-609-616-CROSSWALK-2026-12-22.csv`: blob `b169e4ff3077fd411ce8324791512fb5eed7f7f1`; six rows, accepted component sum +7, disputed third Sloviansk component excluded.
- `P-CHECKPOINT-INVENTORY-2026-12-22.csv`: blob `2c5ce5b21e9a37f308099ca626c24d78a2e5a952`; 227 rows, including itemized 609→610 and 610→616 transitions.
- The 21 Dec main-branch inventory (223 rows, through P609) remains preserved as the prior checkpoint. The 22 Dec extension is on the proposal branch and does not alter current main or public pages.


## 24 December source refresh

Current main is now `1f923e6e9075feaae265ec09a99124bdf2578ceb`: 307 incidents, D=697, 903 sources, 396 revisions; JSON and CSV both contain 307 matching incident IDs and sum to D=697. Blobs: incidents `a05f70a40ec30c855bd0d21da4b124b1937209c5`; CSV `75d64fbe22e8b792f56b365cdf75babc9e5331a6`; SOP `2e6690c7cee641da422bea018f3a0971ec7b9f07`. P is ≥640 through Dec. 23. A remains NOT_COMPUTED. See the dedicated delta report `MIGRATION-SOURCE-REFRESH-REPORT-2026-12-24.md`. The previous 291/D666 snapshot remains a historical candidate source, not current main.
