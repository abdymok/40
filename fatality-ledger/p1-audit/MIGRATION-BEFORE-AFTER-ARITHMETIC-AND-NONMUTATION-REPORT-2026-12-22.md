# Migration before/after arithmetic and non-mutation report — 22 December 2026

Status: BLOCKED — AFTER MIGRATION NOT_RUN. This report pins the before-state and records the exact reason no after-state exists. It does not claim migration parity or production non-mutation certification.

## 1. Before-state source pin

The exact current-main source snapshot is:

- Repository: `abdymok/40`
- Commit: `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`
- `fatality-ledger/incidents.json` blob: `d3d14459599ef778f5c869629a47695444918567`
- `fatality-ledger/incident-ledger.csv` blob: `6ae7bc4ba7110af650bd4f1d4d14dd75fb93fec9`
- Incident rows: 291 in both exports
- D: 666 documented deaths, independently summed from JSON and CSV
- P: current Method/Chronology pages publish 616 through 21 December. P=609 remains the last fully crosswalked checkpoint before the new bridge; the proposal branch now carries a 227-row 22 Dec inventory and a six-row 609→610→616 crosswalk. Both increments are itemized (+1 and +6); the cumulative P616 anchor remains partially reconciled because earlier P history has unresolved components. Independent review is pending.
- A: NOT_COMPUTED in the P1 v2 migration baseline; no A value is inferred from D or legacy consumer fields

The migration-contract branch still carries the earlier 813c source snapshot (286 incidents, D=659, P=609 through 20 December). It is not the current migration source. Current main is 291 incidents/D=666; its Method page and chronology dashboard publish P=616 through 21 December. The proposal branch now carries `P-609-616-CROSSWALK-2026-12-22.csv` (six rows, five accepted incident identities, +7 accepted deaths) and `P-CHECKPOINT-INVENTORY-2026-12-22.csv` (227 rows). The 609→610 (+1) and 610→616 (+6) transitions are itemized_increment; the P610/P616 cumulative anchors remain partially_reconciled. A final dry-run must refresh the source pin and obtain independent review of the bridge and its temporal/source semantics.


## 1A. Historical source-snapshot arithmetic (not a migration after-state)

These are three distinct legacy source snapshots, not a before/after migration comparison:

| Snapshot | Incident rows | D | P | A |
|---|---:|---:|---:|---|
| Historical export baseline, commit `54171041605f9c8273268714664a86a89139b30e` | 285 | 658 | 608 | NOT_COMPUTED |
| Migration-contract source, commit `813c45758ad3189427a41ec732064dcecc67ecba` | 286 | 659 | 609 through 20 Dec | NOT_COMPUTED |
| Current-main source, commit `e2b1390884c56db3f3708ede7a8ff8482d1af8f6` | 291 | 666 | 616 published through 21 Dec; proposal-branch 609→616 bridge itemized, cumulative anchor partially reconciled | NOT_COMPUTED |

D arithmetic across these source snapshots is +1, then +7, for +8 overall. Both JSON and CSV independently sum to D=666 at current main. P arithmetic is +1 from 608→609 (fully crosswalked), then +7 from 609→616 (itemized in the proposal-branch bridge as +1 and +6). The later +7 comprises Artur Avagyan (+1; incident dated 20 Dec, hospital death reported 21 Dec) and six deaths in four incidents on 21 Dec. The disputed third Sloviansk utility-worker death is excluded. The 22 Dec proposal-branch P inventory has 227 rows and includes both itemized transitions; the P610/P616 anchors remain partially reconciled because older cumulative P history still has unresolved components. Independent review of the new bridge remains pending.

At current main, D−P=50 is a raw arithmetic difference only. It is not A, a list of missing deaths, or a case allocation. A remains NOT_COMPUTED. These historical source comparisons do not fill the migration after-state fields below.

Pinned incremental bridge artifacts: `P-609-616-CROSSWALK-2026-12-22.csv` blob `b169e4ff3077fd411ce8324791512fb5eed7f7f1`; `P-CHECKPOINT-INVENTORY-2026-12-22.csv` blob `2c5ce5b21e9a37f308099ca626c24d78a2e5a952`; bridge note blob `556c5f9bc32b9f6b0206731e64bcf8b480894fee`.

## 2. After-state

- Migration executed: NO.
- v2 production records generated: NO.
- Before/after D comparison: NOT_RUN.
- Before/after A comparison: NOT_RUN.
- Before/after P comparison: NOT_RUN.
- Partition/allocation arithmetic after migration: NOT_RUN.
- Legacy consumer outputs regenerated: NO.
- Rollback/replay test against a migrated production copy: NOT_RUN.

There is no valid after-state to compare. The report deliberately does not substitute schema meta-validation, fixture output or current legacy consumer values for an executed migration.

## 3. Non-mutation evidence available

The proposal branch has not changed the six public-site/export files pinned by the legacy-consumer preflight. Their Git blob IDs match the migration-contract base exactly:

- `index.html`: `a0baa13b6ff43a0626aa0e10585329ec7af49c6b`
- chronology page: `440d22c719ecee69ad4e7be74840677d4c5e07cf`
- archive page: `bd31d3fd4e014dfe1dc58558bd7da6018a37cd47`
- method page: `aaff31049923104d0550030ee1cbf4bb678ad3aa`
- `incidents.json`: `f3a17c958a1265c94e7848706a2428b5197d1ac7`
- `incident-ledger.csv`: `392fb40e260955c85e3c509472a0ee72895cdafd`

The bounded synthetic append-only snapshot suite previously matched 13 expected outcomes (six PASS, seven REJECT), and the synthetic D/A/P non-mutation subset is integrated into bounded CI. These are fixture-level checks. They do not prove production storage-layer append-only persistence, actual predecessor preservation, or D/A/P non-mutation through real operations.

## 4. Why the report remains blocked

The after-state cannot be generated safely until all of the following are satisfied:

1. Independent review of the post-A–D schema/migration delta and the prepared reports.
2. Approval/freeze of the complete field-level contracts for all 29 record families and the two shared infrastructure families, including issue_event, vocabulary_entry, digest preimages, typed references and consumer pin enforcement.
3. Full-history mapping and semantic validation of the exact refreshed current-main record graph.
4. Final D/A/P definitions, partition ownership and allocation arithmetic, including a computed A baseline and explicit treatment of the two P indeterminacies.
5. Production-operation proof for append-only persistence, predecessor immutability, authorization/revocation/audit and D/A/P non-mutation.
6. A reviewed migration dry-run with all ten reports complete, exact output hashes, consumer compatibility checks and tested rollback/replay.

No migration is performed by this report. No canonical incident, revision, source, assessment, D/A/P value, public checkpoint or downstream feed was changed.

## 5. Required future after-state assertions

When separately authorized, the migration report must compare the same exact source commit before and after and assert:
- all 291 source incident IDs are preserved or explicitly dispositioned; no silent loss/duplication;
- every source/revision/assessment/reference is mapped or explicitly excluded with rationale;
- D, A and P are computed independently under approved rules and reconcile to the source baseline;
- P membership and allocation are not inferred from D;
- predecessor histories remain immutable and append-only;
- legacy JSON/CSV compatibility and downstream feed pins are preserved or deliberately versioned;
- every output and rollback artifact has an exact commit/blob/hash pin.

Until those checks are actually executed, the migration after-state remains NOT_RUN.


## 24 December current-main before-state refresh

The prior candidate before-state (291 incidents/D=666/P≥616 through Dec. 21) is no longer current. Current main `1f923e6e9075feaae265ec09a99124bdf2578ceb` has 307 incidents/D=697; current public P is ≥640 through Dec. 23. D has increased by 31 and P by 24. A remains NOT_COMPUTED; no before/after A comparison is available. D−P=57 is an aggregate diagnostic only, not an allocation. No v2 migration has been run, so the after-state remains NOT_RUN and production non-mutation certification remains open.
