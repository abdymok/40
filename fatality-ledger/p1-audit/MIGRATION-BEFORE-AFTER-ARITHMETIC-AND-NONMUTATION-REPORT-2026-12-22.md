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
- P: 609 through 20 December 2026, supported by the separate 608→609 bridge
- A: NOT_COMPUTED in the P1 v2 migration baseline; no A value is inferred from D or legacy consumer fields

The migration-contract branch still carries the earlier 813c source snapshot (286 incidents, D=659, P=609 through 20 December). It is not the current migration source. A final dry-run must refresh the source pin to the exact then-current main commit and separately pin any later P checkpoint.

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
