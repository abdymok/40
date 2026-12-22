# P1 v2 migration — single outstanding-gates register

**Updated:** 22 December 2026  
**Branch:** `p1-v2-schema-reconciled-2026-12-21`  
**Purpose:** One authoritative list of work still open. Completed evidence is not repeated unless a changed input invalidates it.

## Verified checkpoint

At commit `536eb4b745291a1d5788339c85444c7f3ed8ee7c`:

- GitHub Actions full push validation #3341: **PASS, 97/97 steps**.
- GitHub Actions PR validation #3342: **PASS, 51 executed steps passed; 44 conditional steps skipped**.
- GitLab backup #8442: **SUCCESS**.
- The new deterministic source/revision identity tests passed in full CI.
- Read-only migration preflight, pinned 375-row raw-token capture, mapping-plan validation, 70 synthetic acceptance scenarios, ten-report generation/validation, and pinned Black Square r3 browser/touch checks all passed in this run.
- Latest run artifacts: blocked migration report set `17535455113`; 70-scenario execution `17535575918`; Black Square r3 browser/touch `17535305077`; read-only preflight `17534941881`; raw revision capture `17535175315`.

These results validate proposal artifacts, synthetic scenarios and the pinned r3 consumer. They do not constitute production report acceptance, production v2 compatibility or migration authorization.

## Closed — do not reopen without a concrete failure

| Item | Closure evidence |
|---|---|
| Source ID design | Decision 7: namespace `d1a7f67e-d01f-4f3a-ae4f-4d1809602ffc`; exact legacy `source_id` UTF-8 string; no trimming, normalization or URL deduplication. |
| Revision annotation ID design | Decision 8: namespace `6c400ff2-2e7d-4883-ada4-d7b78e7b95bb`; compact ordered UTF-8 JSON pair `[legacy incident_id, legacy revision_id]`. |
| Revision preservation boundary | Decision 9: one raw-preservation candidate for all 375 elements, including initial rows and nine separate date corrections; preserve zero-based `legacy_revision_index`. |
| Creation provenance | Decision 10: actual UTC migration-transaction commit time and authenticated principal; legacy timestamp remains raw capture only. |
| Deterministic helper and focused tests | `scripts/p1_v2_identity_derivation.py`, `tests/test_p1_v2_approved_identity_derivation.py`; included in #3341 and #3342. |
| Pinned source/identity evidence | 291 incident identities and 866 source identities crosswalked/read-only verified; no target IDs allocated. |
| Synthetic acceptance | 70/70 expected outcomes matched; this is synthetic evidence only. |
| Pinned Black Square r3 browser/touch baseline | Desktop/mobile/touch checks passed; this does not test a v2 feed. |

## Open gates — work in execution order

| ID | Outstanding gate | Current evidence / exact remaining work | Exit condition |
|---|---|---|---|
| G1 | Mapping and schema approval | **IN PROGRESS.** All 50 rows carry candidate RFC 6901 target paths; read-only verifier checks them against pinned registry/schema blobs. Structural path audit: 50/50 resolve. Reconciled cardinalities: 46 one-to-one, two variable one-to-many collection expansions, two many-to-one raw-array groupings. Explicit roles now distinguish 2 collection expansions, 2 expanded-record field captures, 2 parent-array grouping assertions and 44 ordinary field captures. A new contract checker and synthetic tests cover source order, empty collections, duplicate URLs, original array ordinals and no duplicate record emission. All 50 remain PROVISIONAL; zero approved, transformed or executed. A separate required-target-field audit identifies remaining construction dependencies: incident target IDs are not allocated; timing assertions need subject identity/evidence lineage and a settled nine-date-correction chain; revision annotations need the incident crosswalk plus source pin/index and unresolved semantic fields; source records need explicit null/default handling and source-type vocabulary disposition; legacy_mapping governance records need their own generation contract. Schemas remain PROPOSED and the DSL NOT_FROZEN. | Pass CI for both new verifiers and their tests; then review semantic prerequisites and seek explicit field-level approvals. No schema freeze or execution. |
| G2 | Residual revision formal disposition | **CLOSED — migration review register only.** Maintainer approved all 48 proposed dispositions: 42 initial-history rows preserved without semantic classification; six later revisions retain their reviewed dispositions. The proposal CSV marks all 48 `MAINTAINER_APPROVED_REVIEW_REGISTER_ONLY`. The canonical source register remains unchanged; all 48 source-register statuses remain `NOT_REVIEWED / UNASSIGNED / PRESERVE_WITHOUT_CLASSIFICATION`. D/A/P unchanged. | No further action in this tranche. Any later source-register classification or canonical change requires a separate explicit decision and evidence review. |
| G3 | Ten report acceptance | Latest ten-report candidate set generated and validated against pinned Git objects. All ten remain BLOCKED; report-specific acceptance is NOT_RUN because approved target migration output does not exist. | After an authorized read-only dry-run output exists, execute every report's report-specific acceptance and cross-report reconciliation against that exact output. |
| G4 | Compatibility | Black Square r3 snapshot browser/touch checks passed. Three items remain: Ladder v2 feed, Black Square v2 feed, and production acceptance of proposed v2 output/schema/runner. Existing legacy JSON/CSV paths and static chronology/Method interfaces must remain compatible. | Consumer-specific tests against exact proposed v2 output; separately approved versioned feed refreshes; no external consumer is changed before approval. |
| G5 | Production operational safety | SQLite append-only and publication prototypes plus synthetic D/A/P non-mutation and authorization/revocation fixtures exist. Production persistence, whole-production graph resolution, operation-level D/A/P non-mutation, authorization/revocation, rollback/replay, backup/restore and recovery remain NOT_RUN. | Production-like isolated acceptance environment; fault-injection and restore/replay evidence; independent verification that D/A/P and canonical source remain unchanged. |
| G6 | Independent post-PASS review | Prior Credis PASS scopes remain accepted and must not be repeated. The four new decisions, helper/tests and resulting validation evidence are later additions. | Send one bounded delta package covering only these new artifacts and any subsequent material changes; record scope and result. |
| G7 | Final certification and authority | PR #383/#384 remain draft and unmerged. No production IDs or target records exist. No production migration, schema freeze, merge, release or publication is authorized. | Independent migration certification, maintainer's explicit separate authorization, then a controlled migration/release plan. |

## Non-negotiable invariants

- Keep D, A and P separate. At the pinned source checkpoint: D=666; P=616 through 21 December with cumulative history PARTIAL; A=NOT_COMPUTED.
- Do not infer A from D, P, D−P or legacy `accepted_incident_contribution`.
- No injury tracking or person-level fatality allocation from legacy aggregate counts.
- No production ID allocation, target-record generation, canonical-ledger mutation, public export change, PR merge or migration execution without separate explicit authorization.
- A test or review is closed once against its exact pinned inputs. Re-run only when an input, code path or acceptance contract changes; record the reason and new pin.

## Next action

Proceed through G1 only where the exact field/cardinality decision is supported; otherwise preserve as provisional. G2 is closed at the review-register boundary. G1 is being advanced with exact schema-pinned target-path checks and cardinality reconciliation. Use the generated report set as the fixed baseline for G3. Do not spend time repeating the already-passing 70 synthetic scenarios, raw-token capture, crosswalk checks or r3 browser baseline.
