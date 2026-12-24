## Latest authoritative checkpoint — 22 December 2026, full validation restored

This block supersedes earlier status statements in this file where they conflict. Historical entries are retained as an audit trail.

Validated code/test head: `57593f7b958e759613c7b5ba1ec8267f19c8fb4f`. PR #384 remains draft, open and unmerged; subsequent checkpoint/register edits are documentation-only.

### Candidate bundle and consumer previews
- Candidate workflow #25: SUCCESS; artifact ID `17554466205`, bundle `p1-v2-candidate-records-and-reports-2026-12-22` (expires 21 January 2027). Run: https://github.com/abdymok/40/actions/runs/51076072242.
- Candidate set: 3,264 records across four families (291 incidents, 866 sources, 375 revision annotations, 1,732 legacy mappings).
- Ten reports: 848 rows, 38 source pins, 13 frozen target-contract pins.
- Compatibility tally: 22 compatible, 19 not applicable, one not tested. The remaining item is full-output acceptance; this tally does not constitute report-specific acceptance.
- Ladder v2 preview: data-contract and browser checks PASS.
- Black Square v2 preview: data/build and browser/touch checks PASS.
- Consumer PRs remain drafts. Production r3 sites/feeds remain unchanged.

### CI at the validated code/test head
- Full push validation #3761: SUCCESS, 122/122 steps, zero failures.
- PR validation #3762: SUCCESS, 65 executed steps passed, 55 conditional skips, zero failures.
- GitLab backup #8716: SUCCESS.
- The 22 December inventory regression tests, endpoint-matrix checks and 227-row proposed disposition-register checks are in code/test head `57593f7b958e759613c7b5ba1ec8267f19c8fb4f`. They validate audit inputs only; they do not allocate IDs or execute migration.
- The earlier #3755 failure was one incorrect expectation about a later numeric match for 192→192. The matrix, README and test were corrected to distinguish no numeric match (80→81) from no earlier predecessor (192→192). The corrected full push #3757 passed; validation was not weakened.

### Supplemental P-family transformation proposal — 22 December
- Proposed specification committed at `5aae5ab9ebb97ad4177c6d4e52b5426ebe49e0be`: `fatality-ledger/p1-audit/P1-V2-P-FAMILY-TRANSFORMATION-SPECIFICATION-0.1.0-PROPOSED-2026-12-22.md`.
- It defines source-row dispositions, checkpoint/transition identity and idempotency proposals, transition semantics, special-row handling, frozen-schema constraints and acceptance invariants.
- No IDs allocated; no candidate P records generated. `p_contribution` remains blocked.
- Four maintainer decisions are requested in the proposal: publication-series ID, separate UUIDv4 allocation manifests, pinned source-row identity rule, and row-disposition/semantic rules.
- Known non-candidates: two withdrawn anchors (500/502), approximate `≈80` anchor, non-additive 525→557 summary, withdrawn 495→499 row. The 80→81 and 192→192 transitions remain blocked pending endpoint/semantic resolution.
- The P-family proposal remains read-only and unapproved. The numeric endpoint candidate matrix covers all 203 transitions and lists numeric matches only; no graph edges or identities are selected. The 227-row proposed disposition register assigns 20 exact anchors to checkpoint-candidate review, 198 transitions to pending graph review, and explicit conservative dispositions to all withdrawn, approximate, non-additive, unmatched, zero-delta and correction rows. Full push #3761, PR validation #3762 and backup #8716 passed at code/test head `57593f7b958e759613c7b5ba1ec8267f19c8fb4f`. No P-family IDs or candidate records were generated.

### Gate state
- G1: schema/DSL freeze `P1-V2-FREEZE-2026-12-22-01` CLOSED. Source-version/claim-source lineage remains blocked for 866 URL-only metadata references; do not fabricate preserved source versions or links.
- G2: 29 canonical writers approved; candidate construction currently covers four field-capture families. Remaining target-family construction and mapping execution/acceptance remain incomplete.
- G3: 10 reports structurally validated (848 rows). Report-specific full-output acceptance remains NOT_RUN; reports remain BLOCKED and migration gate remains BLOCKED.
- G4: Ladder and Black Square v2 preview checks PASS. Draft PRs only; no production release.
- G5: synthetic append-only, scoped authorization/revocation, rollback and backup/restore prototypes PASS. Production adapter, real authorization/revocation, whole-graph resolution and production recovery remain NOT_RUN.
- G6: CLOSED for accepted review scope. No second Credis review.
- G7: OPEN. No certification, merge, production migration or release.

D=666; P=616 through 21 December (cumulative history PARTIAL); A=NOT_COMPUTED. No canonical ledger mutation, D/A/P change, public export change or production write occurred.

---

## Latest authoritative checkpoint — 22 December 2026, consumer previews and candidate bundle verified

This block supersedes earlier status statements in this file where they conflict. Historical entries are retained as an audit trail.

Code/test evidence head: `7039ceb2872b54c54c7a4104c8e00386158dabfb`. The checkpoint/register documentation updates are committed at `f062b4339881fe1d2cd7ebc6512b3390b7a65878` and `7746d5bcb9fa832da38d9873ca90527136faa8c7`; these are documentation-only changes. PR #384 remains draft, open and unmerged.

### Verified candidate and consumer work
- Candidate generation workflow #24: SUCCESS; artifact ID `17552269165`, bundle `p1-v2-candidate-records-and-reports-2026-12-22` (expires 21 January 2027). Run: https://github.com/abdymok/40/actions/runs/51074551699.
- Candidate set remains 3,264 records across four families: 291 incidents, 866 sources, 375 revision annotations and 1,732 legacy mappings.
- Ten reports regenerated: 848 rows, 38 source pins and 13 frozen target-contract pins. Compatibility tally: 22 compatible, 19 not applicable, one not tested. The remaining not-tested item is full-output acceptance; this tally is not ten-report acceptance.
- Black Square v2 preview: data/build and browser/touch checks PASS.
- Ladder v2 preview: data-contract and browser checks PASS; the manifest-integrity check hashes the exact response bytes.
- Consumer PRs remain drafts. No consumer production site or feed was changed.

### Latest CI evidence at this head
- PR validation #3730: SUCCESS.
- GitLab backup #8698: SUCCESS.
- Full push validation #3729: IN PROGRESS, not a pass. Latest observation: 99/121 steps successful, zero failures; Black Square r3 desktop/mobile/touch compatibility tests were running. Do not report completion until the workflow concludes.

### Gate state
- G1: schema/DSL freeze `P1-V2-FREEZE-2026-12-22-01` CLOSED. Source-version/claim-source lineage remains blocked for the 866 URL-only metadata references; no source versions or claim-source links may be fabricated.
- G2: all 29 canonical writers approved; candidate generation covers four field-capture families only. Remaining target-family construction and mapping execution/acceptance are not complete.
- G3: ten reports are generated and structurally validated (848 rows). Compatibility tally is 22/19/1 as above; report-specific full-output acceptance remains NOT_RUN and the migration gate remains BLOCKED.
- G4: Ladder and Black Square v2 preview checks PASS. Consumer PRs remain drafts; production r3 remains unchanged and no release is authorized.
- G5: synthetic append-only, scoped authorization/revocation, rollback and backup/restore prototypes PASS. Production persistence adapter, real authorization/revocation, whole-graph resolution and production recovery remain NOT_RUN.
- G6: CLOSED for accepted review scope. No second Credis review.
- G7: OPEN. No certification, merge, production migration or release.

D=666; P=616 through 21 December (cumulative history PARTIAL); A=NOT_COMPUTED. No canonical ledger mutation, D/A/P change, public export change or production write occurred.

---

## Latest authoritative update — 22 December 2026, shared consumer preview generated

Current branch head before this checkpoint: `6d258a2ccb53fff80655f718b7909e331bbd3b07`. PR #384 remains draft/open/unmerged.

### Candidate consumer feed
- Candidate workflow #18 SUCCESS; artifact ID `17552036679`: https://github.com/abdymok/40/actions/runs/51069425034.
- Shared proposed preview feed for The Ladder and Black Square: `consumer-preview/p1-v2-shared-consumer-preview-0.1.0-proposed.json`.
- Feed-contract tests PASS: 291 incidents, 866 metadata-only source references; D=666; A=NOT_COMPUTED; P=616 through 21 Dec, cumulative history PARTIAL, no per-incident P allocation.
- Feed explicitly imports no legacy accepted-contribution value, creates no source versions or claim-source links, and creates no timing assertions. Contract status is `PROPOSED_NOT_FROZEN`; this is not a public feed or consumer release.
- Compatibility report rows COMP-036 and COMP-039 now record the preview and data-contract test evidence. Both remain `not_tested` pending actual downstream integration and browser/touch tests. The exact six-incident / D=8 gap from Ladder r3 remains documented.

### Current candidate/report state
- Candidate set: 3,264 records (291 incidents / 866 sources / 375 revision annotations / 1,732 legacy mappings).
- Ten reports: 848 rows; 38 source pins; 13 frozen target-contract pins. Candidate reports remain BLOCKED and report-specific acceptance remains NOT_RUN.
- Source versions=0; claim-source links=0. URL-only sources remain metadata-only until exact preserved content and defensible capture provenance exist.
- D=666; P=616 through 21 Dec (cumulative history PARTIAL); A=NOT_COMPUTED.

### Validation at this head
- Push validation #3712: SUCCESS.
- PR validation #3713: SUCCESS.
- GitLab backup #8686: SUCCESS.
- Candidate workflow #18: SUCCESS, including the new D/A/P consumer preview and its five contract tests.

Gates: G1 freeze CLOSED, source lineage open; G2 29 writers approved, execution NOT_RUN; G3 report acceptance NOT_RUN; G4 feed contract preview PASS but consumer integration/browser tests NOT_RUN; G5 synthetic safety prototypes PASS, production adapter/recovery NOT_RUN; G6 CLOSED; G7 OPEN. No production/canonical data, D/A/P, public export or downstream consumer release was changed.

---

## Authoritative state — 22 December 2026, after freeze, consumer reconciliation and safety prototype

Branch head at this checkpoint: `c254d86408111112927f2c678ccf751ec1bde53a`. PR #384 remains draft/open/unmerged.

### Frozen contract and candidate evidence
- Maintainer-approved freeze: `P1-V2-FREEZE-2026-12-22-01`; manifest `fatality-ledger/p1-audit/P1-V2-FREEZE-2026-12-22-01.json`.
- Nine schemas, frozen registry, 29-writer transformation catalog and RFC8785-JCS-SHA256-v1 digest implementation are pinned. The registry, catalog and freeze manifest all verify FROZEN.
- Candidate workflow #14 SUCCESS; artifact ID `17550331494`, run https://github.com/abdymok/40/actions/runs/51066582220 (expires 21 Jan 2027).
- Candidate counts: 291 incidents, 866 sources, 375 revision annotations, 1,732 legacy mappings (3,264 total). Ten reports: 848 rows; 38 source pins and 13 frozen target-contract pins.
- Candidate status remains `CANDIDATE_ONLY_NOT_PRODUCTION`; all ten reports are structurally generated/validated, but report-specific acceptance remains NOT_RUN and all reports remain BLOCKED.
- Source versions=0 and claim-source links=0: external URLs remain metadata-only absent preserved content, immutable locator, digest and defensible capture provenance.

### Consumer reconciliation
- Exact anti-join: current `40/main` has 291 incidents / D=666; Ladder r3 has 285 / D=658. Six current incidents absent from r3 total D=8; exact IDs and quantities are recorded in the compatibility report.
- Ladder r3 `accepted_incident_contribution=658` is a legacy consumer assessment, not v2 A. A remains NOT_COMPUTED; do not carry over or infer that value.
- Black Square production remains pinned to r3 (2,046 marks); its D-based v2 candidate would require 2,054 marks before any separate publication decision. No downstream production repository/page/feed was modified.

### Operational safety evidence
- Synthetic append-only SQLite tests now cover scoped write authorization, authorization audit-chain integrity, revocation, wrong-scope/expired-grant rejection, atomic rollback, and SQLite backup/restore preserving both event chains and revocation state.
- These tests pass in the full validation run. This remains a synthetic prototype, not a production storage/authentication adapter or production recovery certification.
- Existing candidate staging transaction, 3,264-record append/replay/reopen and issue/vocabulary append-only prototypes also pass.

### Current validation at this head
- Push validation #3704: SUCCESS.
- PR validation #3705: SUCCESS.
- GitLab backup #8678: SUCCESS.
- Black Square r3 desktop/mobile/touch browser checks: SUCCESS.
- Read-only source preflight: SUCCESS; frozen registry status check now expects FROZEN.

### Gate state
- G1: schema/DSL freeze CLOSED; source-version/claim-source evidence lineage remains open.
- G2: 29 canonical field writers approved; mapping execution remains NOT_RUN.
- G3: 10 reports / 848 rows structurally validated; report-specific acceptance NOT_RUN; BLOCKED pending authorized target-output acceptance.
- G4: NOT_RUN; Ladder and Black Square v2 adapters/browser tests remain open.
- G5: synthetic safety prototypes PASS; production adapter, real authorization/revocation, full-graph resolution and production rollback/restore remain NOT_RUN.
- G6: CLOSED for accepted review scope; no further Credis review.
- G7: OPEN; no certification, merge or release.

D=666; P=616 through 21 Dec (cumulative history PARTIAL); A=NOT_COMPUTED. No canonical/production data mutation, D/A/P change, public export change, PR merge or release.

---

## Authoritative current state — freeze approved; compatibility pin corrected — 22 December 2026

Maintainer approved freeze `P1-V2-FREEZE-2026-12-22-01`. The exact nine-schema, registry, 29-writer transformation catalog and RFC8785-JCS-SHA256-v1 digest contract are frozen. Manifest: `fatality-ledger/p1-audit/P1-V2-FREEZE-2026-12-22-01.json`. Registry and transformation catalog governance statuses are FROZEN. No schema bytes, paths or semantics changed.

The freeze exposed a stale PROPOSED registry pin in the older 50-row target-path verifier. The mapping plan now pins the frozen registry blob `55dab26b3bf4d52fe062ac7a3b6cd973eaf9997c` and marks its registry/schema pins FROZEN; the verifier and unit fixtures now assert the frozen state. This is a compatibility alignment only. The 50 mapping inventory remains proposal structure; 29 canonical writers retain their explicit maintainer approval; execution status remains NOT_RUN.

Validation at code/test head `7e68a3507b6bf811b64b409302c821037c70b291`:
- PR validation #3672: SUCCESS, 120 steps, zero failures.
- GitLab backup #8654: SUCCESS.
- Intermediate push validation #3671 failed because it ran after the registry pin update but before the verifier/test update. The subsequent PR run validates the complete corrected state. Do not treat the intermediate failure as a current-head failure.

Gate state: G1 schema/DSL freeze CLOSED; target construction/evidence lineage remains open within G1. G2 CLOSED. G3 ten reports remain structurally valid (10 reports / 844 rows) but report-specific acceptance is NOT_RUN and migration gate BLOCKED because accepted target-output evidence does not yet exist. G4 Ladder and Black Square v2 feed certification NOT_RUN. G5 production adapter, authorization/revocation, rollback/replay and backup/restore remain NOT_RUN. G6 remains CLOSED for accepted review scope; no further Credis review. G7 certification/release remains OPEN.

Candidate-only records remain 3,264; source versions and claim-source links remain zero because preserved content evidence is absent. No production or canonical ledger mutation, D/A/P change, public export change, PR merge or release. D=666; P=616 through 21 December (cumulative history PARTIAL); A=NOT_COMPUTED.

---

## Current consolidated status — 22 December 2026

This status supersedes earlier provisional G1 notes below. The branch head is `c57779cd28f3a0727f93f70f453771babb7ff6cf`.

- Canonical writer policy: APPROVED and implemented; 16 projection groups have one canonical writer each. Nested duplicate paths are no-write assertions; 2 collection expansions are expansion-only; 2 parent-array rows are grouping assertions.
- Embedded `supports` labels: source-record ownership APPROVED. LMAP-031/032 are ASSERT_ONLY; LMAP-048/049 are the sole source writers.
- Source-version policy: APPROVED and implemented. Metadata-only sources keep `current_version_id=null`; every `source_version` requires a preserved-copy locator, 64-character digest and capture timestamp; a URL alone is insufficient; claim-source links require a source-version ID.
- Synthetic fixture packs were aligned: 95 source-version fixture records now carry synthetic-only preserved-copy evidence. The fixture-wide validator checks all packs and has a negative test for missing copy evidence.
- Core schema pin in the mapping plan updated to schema commit `c42fe83fc417b989e7ff91fc4f14891aa3f41335`, blob `c50d234529bbbd1c1a6094a2e7056870a02655fd`.
- Latest PR validation #3496: PASS. GitLab backup #8536: SUCCESS. Full push #3495 remains in progress at the Chromium installation step; no full-push PASS is claimed.
- All 50 mappings remain PROVISIONAL. No IDs allocated, no target v2 records generated, no production migration, no canonical ledger mutation, no D/A/P change, no schema freeze or PR merge.

Next bounded task: prepare the target-specific transformation specification and pinned test/evidence reference package for the 29 canonical field-writing rows. Then request one independent semantic delta review and explicit per-field approval. Do not repeat the completed raw captures, 70-scenario suite, pointer audit, projection-collision work or source-version policy tests absent a changed input or contract.

---

## Current authoritative correction — 22 December 2026

This block supersedes any earlier status text in this checkpoint that says Decisions 7–10 are unapproved, or that describes earlier validation runs as the latest.

- Current head at this checkpoint update: `7c4fceb9a152eb019c0b193bcd8b99c080843ca1` (single outstanding-gates register added).
- Immediately preceding code-and-test head `536eb4b745291a1d5788339c85444c7f3ed8ee7c): GitHub Actions push #3341 PASS, 97/97; PR validation #3342 PASS, 51 executed / 44 skipped; GitLab backup #8442 SUCCESS.
- The full run included passing tests for the four approved identity/provenance decisions, mapping-plan validation, pinned source preflight, 375-row exact raw-token capture, all 70 synthetic migration scenarios, ten-report generation and pinned validation, and Black Square r3 desktop/mobile/touch compatibility. The 70-scenario, ten-report, preflight, raw-capture and browser/touch artifacts are preserved by that run.
- Decisions 7–10 are APPROVED as design defaults only. Their precise terms and implementation tests are recorded in the decision log and `P1-V2-OUTSTANDING-GATES-REGISTER-2026-12-22.md`. No production IDs allocated, target records generated, migration executed or canonical data changed.
- The legacy-field readiness report has been reconciled to these approvals; the deterministic helper and tests are included in the passing run.
- The single authoritative open-work list is now `P1-V2-OUTSTANDING-GATES-REGISTER-2026-12-22.md`. It closes the four decisions and identifies G1–G7: mapping/schema approval; residual revision formal disposition; production report acceptance; compatibility; production operational safety; bounded post-PASS independent review; and final certification/authority.
- Current measures remain D=666; P=616 through 21 December with cumulative history PARTIAL; A=NOT_COMPUTED. PR #384 remains draft/open/unmerged; no production migration or release is authorized.

## Latest authoritative state — 22 December 2026 (supersedes earlier status summaries in this checkpoint)

- Latest fully validated proposal head before this checkpoint refresh: `5205ce5cdea9966254a72e6ca715f7a03ca0eaf6`.
- GitHub Actions full push validation #3330: PASS, 96/96 steps. Pull-request validation #3331: PASS (51 executed steps passed; 43 conditional steps skipped). GitLab backup #8433: PASS.
- The provisional mapping inventory is complete at 50/50: 50 PROVISIONAL, zero BLOCKED, zero CONFIRMED, zero EXECUTED; all 50 have candidate target families and candidate target fields. Cardinality is fully specified at proposal level: 46 one-to-one, two variable one-to-many, two narrowly registered many-to-one raw-array groupings; zero undetermined.
- The two many-to-one rules preserve nested legacy source-ID array items in the parent raw array at original source ordinals. They create no evidence references or source relationships. Semantic aggregation remains rejected.
- Publication-time mapping is reconciled with Decision 128: preserve the exact legacy `published_at` value and presence state in `source.legacy_field_captures`, retaining date-versus-datetime lexical kind. Do not create a `timing_assertion` from a legacy timestamp alone. A normalized publication-time assertion requires a `publication_time` claim, linked timing assertion and exact source-version evidence lineage. No midnight, timezone or precision is inferred.
- Pinned legacy source snapshot: 291 incidents, 866 embedded source objects, 866 distinct legacy source IDs; 57 URL values are reused by more than one source object. URL-based source deduplication is prohibited.
- The 291-row incident identity crosswalk is complete as a skeleton: 291 unique legacy identities, 291 pending rows, zero target IDs allocated, and target-ID allocation authorization is false.
- The 866-row source identity crosswalk passes exact pinned-source reconciliation: 866/866 source objects, 866 unique legacy source IDs, 57 repeated URL values, zero target IDs allocated. The validator fetched the exact pinned commit and checked its Git blob SHA, byte SHA-256, source order and exact IDs.
- Candidate source-ID namespace `d1a7f67e-d01f-4f3a-ae4f-4d1809602ffc` and candidate revision-annotation namespace `6c400ff2-2e7d-4883-ada4-d7b78e7b95bb` are proposals only and are NOT APPROVED. No source, incident or revision-annotation target IDs have been generated or allocated.
- Exact raw-token capture is source-pin-verified across all 375 legacy revision rows: 3,000 presence-aware captures and 2,682 token digests. The pinned source has 375 unique revision IDs and 375 unique incident/revision pairs. This is provenance capture, not mapping execution or semantic revision classification.
- Synthetic evidence: 70/70 migration scenarios and 28/28 report-schema scenarios matched expected outcomes. The ten-report candidate set has 844 rows, 34 verified source pins and zero structural, semantic or cross-report validation issues in its latest generated artifact; all ten reports nevertheless remain BLOCKED as migration candidates and report-specific acceptance remains NOT_RUN.
- V2 record-creation time has a conservative proposal: actual UTC migration-transaction commit time plus authenticated migration principal; metadata-only source objects retain `current_version_id=null` and create no source-version/observation record without captured content evidence. This timestamp/actor policy is NOT APPROVED.
- D=666 documented deaths; P=616 published through 21 December, with historical P coverage still PARTIAL; A=NOT_COMPUTED. D/A/P remain separate.
- Migration gate remains BLOCKED; independent migration certification NOT_RUN. No v2 target records have been generated; no mapping has been executed; no canonical ledger or production data has been mutated. PR #384 and parent PR #383 remain draft/open/unmerged.
- The post-Credis-PASS delta package is prepared at `p1-audit/INDEPENDENT-REVIEW-POST-PASS-DELTA-PACKAGE-2026-12-22.md`; it has NOT been sent. It requests review only of later changes, not a repeat of the already completed review.
- Remaining gates include approval of both candidate namespaces and ID algorithms; revision-annotation inclusion and index conventions; v2 record-creation time/actor policy; final field/transformation approvals; production report acceptance; compatibility inventory/testing; production persistence, authorization/revocation, rollback/replay and backup/restore proof; independent review of post-PASS changes; and explicit authorization for merge, schema freeze and migration execution.


### Pinned-source revision field census and latest full report-set rerun — 22 December

- A read-only parse of the exact source pin `e2b1390884c56db3f3708ede7a8ff8482d1af8f6` confirms 291 incident records and 375 revision rows. Across 375 rows: `recorded_at`, `reason`, `source_ids`, `new_value`, `revision_id` present 375/375; `revision_type` present 57 / absent 318; `old_value` present 85 / explicit null 290; `ledger_effective_at` present 314 / explicit null 61. These states remain distinct.
- Exact token capture helper has 12 synthetic tests. GitHub Actions PR #3082 (run ID `51010390620`) SUCCESS, 85/85; full push #3081 (run ID `51010383653`) SUCCESS, 87/87; GitLab backup #8280 (run ID `51010383671`) SUCCESS.
- The helper has not yet been run across all 375 source rows; source byte/blob pin verification and production mapping-engine integration remain NOT_RUN. Census counts are parsed presence evidence, not token-digest execution.
- Latest full ten-report candidate set from #3081: 844 rows, 34 verified source pins, nine proposed-schema pins; 10/10 reports; zero schema errors, zero semantic errors, zero cross-report issues. Report-set SHA-256 `563a02fcc6b47632b403f4c1996a0e09f2d4c9557f6dba4568c427c67a35c61f`; artifact `17524629962`.
- D=666; P=616 through 21 Dec, cumulative history PARTIAL; A=NOT_COMPUTED. All ten reports blocked, acceptance NOT_RUN; migration gate BLOCKED; certification NOT_RUN; no target v2 records generated and no production mutation.

### Full pinned-source raw revision token capture — PASS — 22 December

- Added a CI runner that retrieves the exact source with `git show <commit>:<path>`, verifies the Git blob SHA-1 and exact byte SHA-256, then captures eight raw revision fields across all 375 revision rows.
- GitHub Actions full push #3097 (run ID `51011135188`) SUCCESS, 91/91; GitLab backup #8290 (run ID `51011135149`) SUCCESS. The run includes the exact-token capture step and artifact upload.
- Source pin verified: commit `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`, path `fatality-ledger/incidents.json`, blob SHA-1 `d3d14459599ef778f5c869629a47695444918567`, byte SHA-256 `64ad1cae0df7fb7136275b8ba65820676474d9630fb67e62b3989c3d3ae763ba`.
- Captured 291 incidents, 375 revision rows, eight fields per row = 3,000 presence-aware captures. 2,682 exact token digests were generated; 318 absent `revision_type` values correctly have no token digest. Field presence matches the prior source census exactly.
- Artifact `p1-v2-revision-raw-token-capture`, ID `17525014724`, JSON size 1,693,615 bytes, SHA-256 `77b39e11c49a092226773125fd1f69320e9a65d6e0a7dc603b3dbe5880d8f9ef`.
- This closes source-token capture and source pin verification for legacy revision history. It does not approve revision kinds, target mappings, annotation IDs, cardinality or transformations. Mapping execution NOT_RUN; no v2 target records generated; no production data mutated.
- Latest full report set from the same run: 844 rows, 34 source pins, nine proposed-schema pins; 10/10 reports; zero schema errors, zero semantic errors, zero cross-report issues. Report-set SHA-256 `ea15383d18594caeabe409ec943f3e19b721499a50cc55c9a6b10fbad07c3676`; artifact `17525884120`.
- D=666; P=616 through 21 Dec, cumulative history PARTIAL; A=NOT_COMPUTED. All ten reports blocked and acceptance NOT_RUN; migration gate BLOCKED; certification NOT_RUN.

### Next architecture blocker: incident identity model — 22 December

- Read-only analysis `fatality-ledger/P1-V2-INCIDENT-LEVEL-MAPPING-AND-IDENTITY-GAP-ANALYSIS-2026-12-22.md` identifies a real model gap: the 27-family ledger registry has no `incident` record family, while proposed typed references use `record_type=incident` for claims and incident-identity predecessor/successor references.
- Do not infer or mint new incident IDs, treat legacy IDs as resolved v2 records, or mark these references compatible without an explicit identity model.
- Two options are documented: (1) add a self-contained proposed `incident` record family/schema and load incident entities into the whole-dataset graph; or (2) define incidents as external identity anchors with a pinned, versioned identity manifest and clarify typed-reference semantics.
- The 291-incident source census, D=666, 375-revision raw-token capture and all source pins are now evidenced. Incident mapping remains blocked pending this architecture choice; no incident target records were generated.
## 22 December current-state correction — supersedes stale summaries below
### Raw-token capture and abrupt-exit recovery extensions — 22 December

- Added `scripts/p1_v2_raw_token_capture.py`: read-only RFC 6901 token extraction from exact UTF-8 source bytes, preserving `present`, `explicit_null`, and `absent`; hashes the exact lexical token bytes rather than a reserialized value. Twelve synthetic tests cover empty values, explicit null, absent, escaped strings, empty arrays, pointer traversal/escaping, duplicate keys, invalid pointers/UTF-8, trailing content, and non-JSON numeric constants.
- GitHub Actions PR #3066 (run ID `51010034544`) SUCCESS, 85/85; GitLab backup #8272 (run ID `51010024745`) SUCCESS. Evidence: `fatality-ledger/p1-audit/RAW-LEGACY-TOKEN-CAPTURE-REPORT-2026-12-22.md`.
- Added two isolated SQLite append-only prototype tests: committed FULL-WAL event survives abrupt process termination and reopen; uncommitted WAL transaction is rolled back on reopen. Both tests were included in GitHub Actions PR #3058 (run ID `51009445988`) SUCCESS, 85/85; GitLab backup #8266 (run ID `51009434854`) SUCCESS. Focused append-only prototype suite increases from 13 to 15 tests. Evidence added to `fatality-ledger/p1-audit/MIGRATION-APPEND-ONLY-PERSISTENCE-PROTOTYPE-REPORT-2026-12-22.md`.
- These remain synthetic/prototype checks. Raw-token source pin verification is separate; helper is not wired to production mapping. WAL process termination is not power-loss/backup-restore proof. No production storage, authorization, target generation or D/A/P mutation is certified.
- Latest fully regenerated report-set evidence remains run #3044 / artifact `17526390499` (844 rows; 34 source pins; nine proposed-schema pins; 10/10; zero schema/semantic/cross-report issues; digest `31a337f539c5a540505eff658914e7d78f38f58d48609191a81982607f487fae`). Newer documentation and helper commits have not yet been reflected in a later complete report-set artifact.

### Whole-dataset reference graph and fresh full validation — 22 December

- Added `resolve_dataset` to the cross-record reference resolver. It indexes the full supplied record array before resolution, allowing legitimate references across record partitions to resolve in one graph.
- Four new synthetic tests cover cross-partition resolution, unlisted dangling targets (V2-REF-003), explicitly declared external targets (V2-REF-005 blocker until loaded), and rejection of an external declaration without a matching pinned source. Existing schema-derived fixed-target and typed-reference rules remain; UUID-looking free text is not inferred.
- External declarations do not make targets pass. The resolver explicitly reports dataset pin verification and production dataset pin verification as NOT_RUN. No complete production v2 record set exists yet, so no whole-production-graph PASS is claimed.
- Test report: `fatality-ledger/p1-audit/WHOLE-DATASET-CROSS-RECORD-RESOLVER-REPORT-2026-12-22.md`.
- GitHub Actions PR #3045 (run ID `51008866554`) SUCCESS, 85/85; push #3044 (run ID `51008858245`) SUCCESS, 87/87; GitLab backup #8259 (run ID `51008858054`) SUCCESS.
- The same full run regenerated the ten blocked report candidates: 844 rows, 34 source pins, nine proposed-schema pins; 10/10 report-set validation, zero schema errors, zero semantic errors, zero cross-report issues. Report-set SHA-256 `31a337f539c5a540505eff658914e7d78f38f58d48609191a81982607f487fae`; artifact `17526390499`.
- D=666; P=616 published through 21 Dec, cumulative history PARTIAL; A=NOT_COMPUTED. All ten report candidates remain blocked, acceptance NOT_RUN; migration gate BLOCKED; certification NOT_RUN; no target v2 records generated and no production mutation.

### Revision-annotation raw metadata preservation and full validation — 22 December

- Proposed `revision_annotation` now has four distinct required presence-aware raw captures: `legacy_recorded_at_raw`, `legacy_reason_raw`, `legacy_revision_type_raw`, and `legacy_source_ids_raw`. They use the shared `raw_value_capture` shape and remain distinct from v2 `recorded_at`, `proposed_revision_kind`, and typed `evidence_refs`.
- Schema-family coverage test asserts the four required fields and semantic separation. A follow-on schema validation test constructs a revision annotation with present, explicit-null, absent and present-empty-array states, and negative controls for invalid state/value combinations.
- GitHub Actions PR #3039 (run ID `51008190886`) SUCCESS, 85/85; GitHub Actions push #3038 (run ID `51008179052`) SUCCESS, 87/87; GitLab backup #8256 (run ID `51008179128`) SUCCESS.
- Latest full report set regenerated and validated: 10/10 reports, 844 rows, 34 verified source pins and nine proposed-schema pins; zero schema errors, zero semantic errors, zero cross-report issues. Report-set SHA-256 `afa258f600a5dd19a7b162b302e9b1782cdd0973719e799621cf29a00ef2b922`; artifact `17524738108`.
- D=666; P=616 published through 21 Dec, cumulative history PARTIAL; A=NOT_COMPUTED. All ten report candidates remain blocked and acceptance not run; migration gate BLOCKED; certification NOT_RUN. No v2 target records generated; no production data mutated.
- The raw metadata omission is closed at the proposed-schema level only. Target schema approval/freeze, source-to-target field pointers and cardinalities, mapping approval, transformation DSL and target generation remain open. No mapping is confirmed or executed.

### Residual proposal exact-identity tests and full validation — 22 December

- Added exact tests for all five accepted P609→P616 bridge incident identities and quantities (1, 2, 1, 2, 1 = +7), with the 37 identities already in P through P609 left without a new increment.
- Added exact tests for the six later residual revision IDs and their evidence-review candidate kinds: three fatality-count-increase candidates, two delayed-death candidates, and one `manual_type_review`. All six remain proposal-only; the source register stays `NOT_REVIEWED / UNASSIGNED / PRESERVE_WITHOUT_CLASSIFICATION`, and the proposal rows remain `PROPOSED_NOT_APPLIED`.
- Full GitHub Actions #3020 (run ID `51005987305`) SUCCESS, 87/87; pull-request run #3021 (`51005999532`) SUCCESS; GitLab backup #8247 (`51005987310`) SUCCESS.
- Read-only source preflight: PASS, 25/25 checks (artifact `17524098369`). It reconciles 291 initial + 75 later non-date + nine separate event-date corrections = 375; the 318-row review register and 48-row residual-gap register are disjoint/exhaustive. All 48 proposal IDs match the gap register; all source-register states remain unchanged. The P crosswalk remains 37 already through P609 plus five accepted bridge identities totalling +7; the separate disputed Sloviansk third worker remains excluded. The earlier false rejection treated accepted and excluded components within one incident as mutually exclusive; this is corrected, with accepted components compared separately from the excluded component.
- The run regenerated the ten blocked reports: 844 rows, 34 source pins VERIFIED and nine proposed-schema pins; 10/10 report-set validation, zero schema errors, zero semantic errors, zero cross-report issues. Report-set SHA-256 `e4627a119cdf4e6ee33933e3e7eb0f04e69f066cabd350c86f72d20fcb6275b9`; artifact `17524977281`.
- Synthetic migration scenarios: 70/70 expected outcomes matched (37 PASS / 33 REJECT); report schema fixtures: 28/28 matched (13 PASS / 15 REJECT). Fixture packs remain authoring metadata `NOT_RUN`; production report acceptance remains NOT_RUN.
- D=666; P=616 through 21 Dec, cumulative history PARTIAL; A=NOT_COMPUTED. Migration gate BLOCKED; certification NOT_RUN; no target v2 records or production mutation.
- The current-state gate list in `P1-V2-JSON-SCHEMA-COVERAGE-MATRIX-2026-12-21.md` supersedes earlier stale numbered gate lists in this historical checkpoint.
- Legacy mapping readiness (read-only): 50 field templates; 16 blocked / 34 provisional / 0 confirmed / 0 unmapped exceptions; 37 candidate target-family labels, zero candidate target-field pointers; all 50 cardinalities undetermined; zero approvals, transformations or executed mappings. The metadata validator PASS is not mapping approval or execution; target generation remains unauthorized. It separates completed bounded evidence from the remaining production blockers; no gate is marked complete solely because a prototype or synthetic fixture passed.
- Revision mapping schema gap: the proposed `revision_annotation` lacks distinct raw captures for legacy `recorded_at`, `reason`, `revision_type` and `source_ids`. The similarly named v2 fields have different semantics; no substitution is permitted. The readiness report now records these required presence-aware raw captures (or an equivalent lossless legacy payload) before any affected mapping can be confirmed.
- Latest scenario artifact `17524866604`; schema-fixture artifact `17525355161`; read-only preflight artifact `17524098369`.
### FULL-WAL durability and reopen/recovery prototype — 22 December

- Both isolated SQLite prototypes now explicitly set WAL mode, `synchronous=FULL`, and a 5,000 ms busy timeout. Both expose database integrity checks and explicit FULL WAL checkpoints.
- Append-only store tests assert synchronous mode 2, `integrity_check=ok`, checkpoint `busy=0`, valid hash-chain replay, and successful reopen with the same replay snapshot.
- Publication transaction prototype test PATR-011 verifies FULL synchronous mode, integrity check, checkpoint completion, durable current-release pointer after reopen, and recovery of the committed attempt as `COMMITTED`.
- These remain isolated synthetic prototypes. No process-kill/power-loss test, external backup/restore proof, production service adapter, live authorization/revocation, or real publication integration is established.
- Full GitHub Actions #2988 (run ID `51003047172`) SUCCESS, 87/87; pull-request run #2989 (`51003051701`) SUCCESS; GitLab backup #8230 (`51003047109`) SUCCESS.
- The same run regenerated the ten blocked report candidates: 844 rows, 34 source pins VERIFIED, nine proposed-schema pins; 10/10 report-set validation, zero schema errors, zero semantic errors, zero cross-report issues. Report-set SHA-256 `ff9009eac440e4adf7b9ba56a20017b6ca3366a68c5b718794bab1ef98781500`; artifact `17523742383`.
- D=666; P=616 published through 21 Dec, cumulative history PARTIAL; A=NOT_COMPUTED. All ten reports remain blocked; migration gate BLOCKED; certification NOT_RUN; no target v2 records or production data mutation.
- Latest synthetic scenario artifact `17523273900`; report schema fixture artifact `17523044621`; read-only preflight artifact `17523976496`.
### RPT-03 complete-population envelope and clean report-set rerun — 22 December

- Fixed the final report-envelope builder so the complete RPT-03 totals survive the final `totals_by_type` construction; an older duplicate totals definition had been overwriting the expanded 375-ID accounting. The earlier GitHub Actions #2940 failure on this exact assertion is retained as a failed run; no result from it is represented as passing.
- Clean rerun on branch head `a0dfb77aa9e01d9f61a272430d0a76695f84c0e5`: GitHub Actions #2978 (run ID `51002467494`) SUCCESS, 87/87 steps; pull-request run #2979 (`51002476192`) SUCCESS; GitLab backup #8224 (`51002467516`) SUCCESS.
- RPT-03 now reports 75 non-initial revision rows; 291 initial rows separately accounted (249 review-status + 42 residual-gap); 75 later revisions (69 review-status + six residual-gap); nine event-date corrections separately; 375 source revision IDs total; `coverage_reconciled=true`. All 48 residual source-register rows remain proposed/not applied; no source register disposition changed.
- The cross-report validator now independently checks RPT-03 population arithmetic and the blocked state of residual later rows (stable issue `RPTSET-016`); synthetic positive and negative tests cover inconsistent totals and an improperly unblocked residual row. The final 38e41 run reports 10/10, zero schema errors, zero semantic errors, zero cross-report issues, and 34 source pins VERIFIED.
- RPT-03 now has a dedicated Draft 2020-12 `revisionTotals` schema definition with required non-negative integer fields, `coverage_reconciled=true`, fixed mapping-status keys and `mapping_status=provisional_or_blocked`. All four mapping statuses are emitted, including explicit zeroes: confirmed 0, provisional 68, blocked 7, unmapped 0. The validator checks the fixed vocabulary and exact row counts.
- Ten-report set: 844 rows total (34 source-pin, 291 incident-preservation, 75 revision-map, 61 null-date, nine partial-inclusion, 233 historical-P, 12 indeterminacy/exception, 84 delayed-death-timing, three before/after arithmetic, 42 compatibility); 34 verified source pins and nine proposed-schema pins.
- Added independent RPT-03 cross-report arithmetic validation: 291 initial = 249 reviewed + 42 residual; 75 later = 69 reviewed + six residual; review register 318; residual gap register 48; nine date corrections separate; source history 375. Mapping-status counts must match all 75 rows and every residual later row must remain blocked. Negative tests reject inconsistent totals and unblocked residual rows.
- Latest full GitHub Actions #2960 (run ID `51001854552`) SUCCESS, 87/87 steps; GitLab backup #8214 (run ID `51001854409`) SUCCESS. Cross-report validation PASS: 10/10 reports; zero schema errors, zero semantic errors and zero cross-report issues. Report-set SHA-256 `d92c7876d96636e9be34b21a5e956c964efc3ad280b268427ece66c84a955458`; artifact ID `17522408244`.
- All 70 synthetic migration acceptance scenarios executed: 37 expected PASS and 33 expected REJECT; all 70 outcomes matched, zero mismatches. Source fixture specifications remain `NOT_RUN`; no target v2 records were generated.
- The v0.3 migration-report schema fixture runner executed 28 scenarios: 13 PASS, 15 REJECT, all expected outcomes matched, zero mismatches. The fixture pack remains `NOT_RUN` and production report acceptance remains `NOT_RUN`.
- D=666; P=616 published through 21 Dec with cumulative history PARTIAL; A=NOT_COMPUTED. Migration gate remains BLOCKED; certification NOT_RUN; production_data_mutated=false. PR #384 remains draft and unmerged.
- Latest report-set artifact ID `17521644751`; synthetic scenario artifact `17522523239`; schema-fixture artifact `17522657481`. Full report-set run summary pins baseline commit `813c45758ad3189427a41ec732064dcecc67ecba` and source commit `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`.
- Strict RPT-03 schema/validator follow-through: the schema requires all typed population totals and all four mapping-status keys (including zeros); the report-set validator recomputes the distribution and rejects inconsistent totals or residual later rows not marked blocked. Negative tests cover both cases. GitHub Actions #2978 (ID `51002467494`) SUCCESS, 87/87; GitLab #8224 (ID `51002467516`) SUCCESS. Latest artifact `17521644751`: 10/10, 844 rows, 34 source pins, zero schema/semantic/cross-report issues; SHA-256 `30faeb5062a23cf1ce65f1b01ad0e792b9ed965f57965214b4952ec11a35ccc6`. Migration gate BLOCKED; certification NOT_RUN; no production mutation.

- Full pinned-current-main lineage preflight now passes all 25 checks. GitHub Actions #3012 (ID `51005391214`) SUCCESS, 87/87; GitLab backup #8243 (ID `51005391169`) SUCCESS. Preflight artifact ID `17525041108`, with 30 pinned source/audit/engine inputs. It verified D=666 across 291 incidents, 866 unique sources, 375 unique revisions and 752 revision-to-source links; no duplicate or dangling source/revision identities. Revision coverage reconciles disjointly and exhaustively: 291 initial +75 later non-date +nine event-date corrections =375; 318 review-status rows +48 residual rows +nine date-correction rows =375. All 48 residual proposal IDs match the gap register; source statuses remain unchanged. The five P609→P616 bridge identities match the accepted P crosswalk at +7; the disputed third Sloviansk worker remains excluded; the six earlier residual revisions total +7 historical P increments. This supersedes the earlier 286/858/370 branch-local integrity snapshot. No v2 records generated; no production data changed.

### Residual revision evidence review — 22 December
### First-history residual reconciliation — 22 December
### Issue error-catalogue reconciliation — 22 December
### Full report generation and synthetic acceptance run — 22 December
### Compatibility-count correction and clean rerun — 22 December
### v0.3 timing and D/A/P arithmetic semantic coverage — 22 December
### 48-row residual revision disposition proposal and CI integration — 22 December
### Append-only operation prototype: D/A/P isolation guard — 22 December

- Extended the isolated SQLite append-only prototype with a recursive payload guard for identity, claim, source, assessment, revision-annotation and issue operation records. Such operation records cannot directly carry D/A/P values or delta fields, including nested payloads.
- Added integration-style prototype tests that append synthetic protected D, A and P records, append identity/claim operations, and verify the protected predecessor payloads remain byte-for-byte equivalent in replay. Separate negative tests reject direct `D` and nested `p_delta` injection while leaving the existing snapshot intact.
- These are tests of the isolated append-only prototype only. They do not execute production identity/claim/source services, production storage or live D/A/P operations; production operation integration remains NOT_RUN.
- Full GitHub Actions run #2930 (ID `50999188656`) passed 87/87 steps; GitLab backup #8198 (ID `50999188807`) passed.
- Latest v0.3 fixture artifact ID `17522436126`: 28/28 expected outcomes matched (13 PASS / 15 REJECT; zero mismatches). Latest report-set artifact ID `17521821909`: 10/10 reports, zero schema errors, zero semantic errors, zero cross-report issues; SHA-256 `42fa1fcdf3e2a4e811bc126931a00ab01bc0df7ca9da68df5503820123d52d7a`. Migration gate remains BLOCKED; certification NOT_RUN; production_data_mutated=false.


- Created `fatality-ledger/p1-audit/RESIDUAL-REVISION-DISPOSITION-PROPOSAL-2026-12-22.csv` and its explanatory note. The proposal covers all 48 residual rows exactly once: 42 initial-history rows and six later revisions.
- The 42 initial rows are proposed as initial records, not count revisions. P crosswalk: 37 identities already represented through P609 (no new P increment assigned from their raw initial values); five identities in the P609→P616 bridge contribute +7 (1+2+1+2+1).
- The six later rows are source-evidence reviewed and supported, with proposed classifications: three same-incident toll/recovery updates, two delayed deaths and one site-attribution/manual-type-review increment. Their historical P increments total +7 and are already represented in existing checkpoint history; this is distinct from the separate P609→P616 +7.
- Every proposal row retains source-register status `NOT_REVIEWED / UNASSIGNED / PRESERVE_WITHOUT_CLASSIFICATION` and `disposition_state=PROPOSED_NOT_APPLIED`. The 42-row P crosswalk is not represented as source-content review. No source register or canonical data was changed.
- Added unit tests for exact 48-row coverage, 42/6 partition, five bridge identities/+7, 37 through-P609 identities, six reviewed later rows/+7 and non-mutation. Wired the test into the proposal-branch workflow and renamed the report fixture execution step to 28 scenarios.
- Full GitHub Actions run #2925 (ID `50998549940`) passed 87/87 steps; GitLab backup #8195 (ID `50998549947`) succeeded. The new 48-row proposal test passed.
- The v0.3 report fixture artifact (ID `17520908749`) again matched 28/28 outcomes (13 PASS / 15 REJECT; zero mismatches); pack remains NOT_RUN. Latest report-set artifact (ID `17521596586`) validated 10/10 reports with zero schema errors, zero semantic errors and zero cross-report issues; SHA-256 `69ec0ca931553639bd812a4d494d9870598793944c895a91591fb7f2af2c0bdc`. Gate remains BLOCKED; certification NOT_RUN; production_data_mutated=false.
- Formal disposition application and independent review of this new proposal remain open. No D/A/P or public output changed.


- Preserved the v0.2.0 fixture pack unchanged and created a versioned v0.3.0 pack with four additional scenarios (MRPT-025–MRPT-028). The new pack remains `execution_status=NOT_RUN`; execution evidence is separate and the runner does not mutate the pack.
- Extended the synthetic report-fixture runner to validate RPT-08 temporal value-kind consistency: date-only values, offset-aware datetimes, interval endpoints/order and explicit unknown values. Contradictory typed values are rejected.
- Extended RPT-09 checks: exactly one row each for D, A and P; definition-version/measure consistency; exact `delta = after_value - before_value`; unknown before/after values must retain null delta (no zero or residual).
- Full workflow on branch head `42d9037addb77ab9096ce50091636328a2e98e88`: GitHub Actions #2917 (run ID `50997639627`) SUCCESS, 86/86 steps; duplicate validation run #2918 (`50997647543`) SUCCESS; GitLab backup #8190 (`50997639683`) SUCCESS.
- v0.3 fixture execution artifact `p1-v2-migration-report-schema-fixture-results`, ID `17521940118`: 28/28 expected outcomes matched; 13 PASS / 15 REJECT; zero mismatches. MRPT-025 rejected conflicting date/datetime values; MRPT-026 accepted a valid date interval; MRPT-027 rejected an incorrect arithmetic delta; MRPT-028 rejected numeric zero for uncomputed A. Fixture pack status remained NOT_RUN before and after; production migration certification remains NOT_RUN.
- Latest regenerated ten-report candidate artifact ID `17520884336`: 10/10 reports, zero schema errors, zero semantic errors, zero cross-report issues; report-set SHA-256 `c552aaaee74710c66413410d0514afefd448cf7cb98ee3749ba10c49347f0954`. All ten reports remain blocked; migration gate BLOCKED; certification NOT_RUN; production_data_mutated=false.
- No production records or public outputs were changed.


- The first generated report set exposed stale text in the compatibility preflight: the COMP-042 row still stated 831 rows / 28 source pins, and the generated blocker said four untested items although the 42-row inventory contained three. The underlying 42-row classifications were 20 compatible, 19 not applicable and three not tested.
- Corrected the source compatibility preflight and the report generator's blocker description. The three genuinely untested items are the Ladder v2 feed, Black Square v2 feed, and production acceptance of the proposed v2 output/schema/runner. The pinned Black Square r3 browser/touch behavior is tested for the existing r3 snapshot; it is not v2-feed certification.
- Full rerun: GitHub Actions #2902 (run ID `50995673815`) SUCCESS, 86/86 steps; GitLab backup #8182 (run ID `50995673876`) SUCCESS.
- Regenerated report set: 10 reports, 834 rows, 30 verified source pins and nine proposed-schema pins. Compatibility report now states 20 compatible / 19 not applicable / 3 not tested, and its blocking issue says three.
- Cross-report validation: PASS, 10/10 reports, zero schema errors, zero semantic errors, zero issues. Report-set SHA-256 `ad7daaea0465b5b521cf09c65762110e6e5667f5c04e028b712de63610fe8b39`.
- All ten remain blocked and acceptance `not_run`; migration gate remains BLOCKED and migration certification NOT_RUN. D=666, P=616 through 21 Dec with cumulative history PARTIAL, A=NOT_COMPUTED. No target v2 records generated and no production data mutated.
- Latest report-set artifact: `p1-v2-blocked-migration-report-set`, artifact ID `17520373418`. The run also retained fresh preflight, synthetic scenario, schema-fixture, bounded-validation and Black Square r3 compatibility artifacts.


- GitHub Actions run #2897 (run ID `50995194793`) completed SUCCESS, 86/86 steps; GitLab backup run #8179 (run ID `50995194788`) completed SUCCESS.
- The read-only runner generated all ten blocked report candidates from pinned inputs: 834 rows total (30 source-pin, 291 incident-preservation, 69 revision-map, 61 null-date, 9 partial-inclusion, 233 historical-P, 12 indeterminacy/exception, 84 delayed-death-timing, 3 before/after arithmetic, 42 compatibility).
- Cross-report validator: PASS; 10/10 reports present; zero schema errors; zero semantic errors; zero source-pin errors; one shared migration run ID; report-set SHA-256 `b38e55f2e16f22a0d845498f296b225f88ffa4f2179c00bce4691bef147ed81f`.
- All ten report candidates correctly remain `status=blocked` and `acceptance.result=not_run`, each with its explicit blocking issue. The validator explicitly returned `migration_gate=BLOCKED` and `migration_certification=NOT_RUN`.
- The 70 synthetic acceptance scenarios were executed: 37 expected PASS and 33 expected REJECT; all 70 observed outcomes matched expectations, with zero mismatches. The source fixture specifications remain `NOT_RUN` (the execution results are in the CI artifact), no target v2 records were generated, and no production data was mutated.
- The workflow also passed the mapping-field inventory verifier, pinned legacy field-census comparison, and read-only migration source preflight. These are structural/preflight results, not production migration certification.
- Artifacts are retained in GitHub Actions run #2897: `p1-v2-read-only-migration-preflight`, `p1-v2-blocked-migration-report-set`, `p1-v2-70-scenario-acceptance-results`, `p1-v2-migration-report-schema-fixture-results`, `p1-v2-bounded-validation-run-report`, and Black Square r3 compatibility results.
- No canonical data, public output, target store, migration state, or production publication was changed. PR #384 remains draft and unmerged.


- The proposed v1.0.0 catalogue intentionally contains `V2-ISS-001` through `V2-ISS-003` only. The pinned checker uses approved issue/vocabulary/reference codes for the relevant conditions, and its tests explicitly assert that `V2-ISS-004` and `V2-ISS-005` are absent from the emitted-code map. This is a deliberate catalogue boundary, not a missing code to invent.
- The bounded finding and resolution are documented in `fatality-ledger/p1-audit/V2-ISSUE-ERROR-CATALOGUE-RECONCILIATION-2026-12-22.md`. No schema, catalogue, fixture, runner or production state was changed. The full semantic and production validation gates remain open.


- All 42 `revision_index=0` residual rows have been compared with the pinned P checkpoint inventory and the P609→P616 bridge. The detailed read-only crosswalk is `fatality-ledger/p1-audit/FIRST-HISTORY-42-ROW-P-RECONCILIATION-2026-12-22.md`.
- 37 rows match incident identities already represented in P through P609. Five rows match the five accepted incident identities in P609→P616 and account for +7. The disputed third Sloviansk utility worker remains excluded at zero.
- No P increment beyond P616 is indicated by this comparison. No canonical data, public-minimum figure, or residual-register status was changed. All 42 remain `NOT_REVIEWED` / `UNASSIGNED` pending formal disposition; this is a P-membership evidence crosswalk, not a disposition mutation.


- Six of the 48 residual rows with `revision_index > 0` have now received a bounded source-level evidence review. Findings are recorded in `fatality-ledger/p1-audit/RESIDUAL-REVISION-EVIDENCE-REVIEW-2026-12-22.md`.
- All six are evidence-supported at the incident-level boundaries documented there: Krasnopillia +2 confirmed same-incident update; Richky +1 delayed death; Kharkiv enterprise +1 second recovery; Kharkiv enterprise +1 third recovered body with site attribution; Kharkiv enterprise +1 delayed hospital death; Kropyvnytskyi +1 child confirmed as third death.
- No register status, P value, incident record, canonical data, or report output was changed. The six rows remain `NOT_REVIEWED` / `UNASSIGNED` pending formal disposition. The 42 first-history rows remain unreviewed.


This is the authoritative current position as of proposal-branch head `86ae8d4aa30e62e79463427e47583c309c641ce3`. Earlier dated entries below are retained as historical breadcrumbs; where they conflict with this section, this section controls.

- Latest full proposal-branch GitHub Actions run #2880 (`50992491456`): **86/86 steps passed**. GitLab backup #8170 (`50992491447`): success.
- Revision source coverage is **318 + 9 + 48 = 375**, pairwise disjoint. The residual queue is **48 rows across 43 incidents**: 42 at revision index 0 and six later revisions (four index 1, one index 2, one index 3). This is positional accounting, not semantic classification. All 48 remain `NOT_REVIEWED`, `UNASSIGNED`, `P_review_status=NOT_REVIEWED`, `PRESERVE_WITHOUT_CLASSIFICATION`. The nine event-date corrections remain in their separate crosswalk. Do not repeat their review.
- P609→P610→P616 is itemized as +1 then +6, total +7 across five accepted incident identities. The disputed third Sloviansk worker remains excluded at zero. Cumulative P history remains PARTIAL; A remains NOT_COMPUTED.
- The ten-report candidate set remains structurally validated with source pins verified, but all ten reports are blocked and report-specific acceptance remains NOT_RUN. No target v2 records or production after-state have been generated.
- Credis's original 21 Dec PASS on the pinned A–D package remains preserved. Her 22 Dec reply gives **PASS** on the bounded post-review delta package (`fatality-ledger/p1-audit/INDEPENDENT-REVIEW-DELTA-PACKAGE-2026-12-22.md`). The concise reply and its scope/limitations are recorded in `fatality-ledger/p1-audit/INDEPENDENT-REVIEW-DELTA-CREDIS-2026-12-22.md`. Do not repeat either review.
- PR #384 remains open, draft and unmerged. Its description has been corrected to the 48-row partition and latest CI position. No migration, canonical edit, merge, or publication is authorized.

**Next action:** complete the bounded 48-row evidence review and resolve the ten-report envelope/error-catalogue mismatch. Credis's delta PASS is recorded; production-operation persistence, D/A/P non-mutation, authorization/revocation, rollback/replay, and certification remain separate unrun gates.

---

## 22 December update — final non-self-referential candidate report snapshot

The non-self-referential review package is pinned and the latest validation run completed successfully. GitHub Actions push run #2878 (`50992191186`) passed **86/86 steps**; PR run #2879 (`50992198089`) passed; GitLab backup #8169 (`50992191203`) passed.

Candidate report artifact: `p1-v2-blocked-migration-report-set`, ID `17519830448`; archive SHA-256 `d0a2084866059ed6348d2478712150f0679956f37dee95ef2771fc22f1d5c1d9`. Audit commit `eb42e4be3d80be815b550f35f91f7b78864bf6e6`; pinned source commit `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`.

The report set contains ten reports, 834 rows, 30 verified source pins and nine proposed-schema pins. RPT-07 has 12 issue rows, including the 48-row residual revision gap and bounded independent-review delta. Compatibility remains 20 compatible, 0 incompatible, 19 not applicable and 3 not tested.

The generated summary explicitly records `GENERATED_BLOCKED_CANDIDATE_REPORT_SET`, all ten reports blocked, all report acceptance NOT_RUN, no target v2 records generated and no production data mutation. D=666; P=616 through 21 Dec with cumulative history PARTIAL; A=NOT_COMPUTED. This is the current verified proposal snapshot, not a migration.

## 22 December update — stable, non-self-referential delta review package

The independent-review delta package now points to the current ten-report candidate set through the PR/checkpoint rather than embedding its own generated artifact ID. This removes a self-reference: the report set pins the review package, while the PR and checkpoint identify the generated artifact.

The branch-head run #2876 (`50991757009`) passed **86/86 steps**; PR run #2877 (`50991763568`) passed; GitLab backup #8168 (`50991757020`) passed.

Current candidate report artifact: `p1-v2-blocked-migration-report-set`, ID `17519177612`; archive SHA-256 `fabe27e39034bcb8eec1cd5782fa9041bc71303660d721378217a0147723d42f`. It was generated from audit commit `9285221bf92a23feb8607f3ebbff6c30f79f1665`, with source commit `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`.

The set contains ten reports and 834 rows, 30 verified source pins and nine proposed-schema pins. D=666; P=616 through 21 Dec with cumulative history PARTIAL; A=NOT_COMPUTED. Structural validation is PASS and source pins are VERIFIED, but all ten reports remain blocked, every report acceptance result remains NOT_RUN, no target v2 records were generated and production data was not mutated.

## 22 December update — latest branch-head validation and report artifact

The latest branch-head workflow, GitHub Actions push run #2870 (`50991247273`), passed **86/86 steps**. It includes the corrected three-way revision partition test, the pinned Black Square r3 browser/touch suite, report generation, schema validation and source-pin verification. PR run #2871 (`50991256817`) passed; GitLab backup #8165 (`50991247263`) passed.

The branch-head candidate report artifact is `p1-v2-blocked-migration-report-set`, ID `17518268618`; archive SHA-256 `c370ac7303ccf1626eeccc792a04649962f1ec7ae7841d26ee7740288df15aa2`. It is generated from audit commit `41d595af575f2af6d5352ebb584260026adb35ad` and source commit `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`.

Its ten reports contain 834 rows: RPT-01 30 source pins; RPT-02 291 incident rows; RPT-03 69 non-initial map rows; RPT-04 61 null-effective-date rows; RPT-05 nine partial-inclusion rows; RPT-06 233 historical-P rows; RPT-07 12 issue rows; RPT-08 84 timing rows; RPT-09 three separate D/A/P arithmetic rows; RPT-10 42 compatibility rows. Nine target schema pins are recorded. D=666; P=616 through 21 Dec with cumulative history PARTIAL; A=NOT_COMPUTED.

The artifact explicitly reports `GENERATED_BLOCKED_CANDIDATE_REPORT_SET`, `all_reports_blocked=true`, `all_acceptance_not_run=true`, `target_v2_records_generated=false` and `production_data_mutated=false`. Structural validation and source-pin verification are PASS/VERIFIED; migration remains BLOCKED and certification NOT_RUN.

## 22 December execution update — 70 synthetic acceptance scenarios executed; whole proposal CI green

GitHub Actions validation run #2866 (`50990772122`) completed **86/86 steps successfully** at commit `d0584f642293c706182752a3c5af0c6cf2e63f17`. Pull-request validation #2867 (`50990779424`) passed. GitLab backup #8163 also passed. This run includes the pinned read-only source preflight, report-set generation/validation, the separate 70-scenario synthetic acceptance execution, legacy field-census mapping-plan verification and current Black Square r3 browser/touch compatibility checks.

The seven-pack synthetic acceptance runner executed 70 scenarios: **70/70 expected outcomes matched** (37 PASS, 33 REJECT, zero mismatches). This is an execution result for the seven synthetic acceptance contracts only. It does not mutate or promote the source fixture packs: their authoring/execution status remains `NOT_RUN`. Production authorization, publication, transformation and migration certification were not performed.

Artifacts from run #2866:
- `p1-v2-70-scenario-acceptance-results`, ID `17518239236`: 70/70 expected outcomes matched; seven pinned fixture packs; production data mutation false.
- `p1-v2-blocked-migration-report-set`, ID `17518009950`: ten JSON report candidates, 834 rows, 30 source pins and nine proposed-schema pins; schema errors 0, semantic errors 0, source-pin checks pass. Report set SHA-256: `4bd5521756d1f90718051024d32423233a88b5dbc49022cab61ad3f44d5a52c2`.
- `p1-v2-read-only-migration-preflight`, ID `17517369774`: pinned current-main source snapshot, 291 incidents, D=666, 866 sources, 375 revisions and 752 revision/source links; P bridge itemizes +7; A remains NOT_COMPUTED.
- `p1-v2-black-square-r3-browser-touch-compatibility`, ID `17518257649`: pinned production r3 consumer test output.

The ten JSON reports remain explicitly `blocked`; the report-set validator records `migration_gate=BLOCKED` and `migration_certification=NOT_RUN`. The 48 residual revisions across 43 incidents remain `NOT_REVIEWED/UNASSIGNED`; the nine event-date corrections remain a separate crosswalk. Independent review of the post-Credis delta, including the P609→P616 bridge and the 48-row residual treatment, remains pending. The 70 synthetic passes do not close those source-review or production-operation gates.

Current measure boundary remains D=666; P=616 published through 21 Dec with cumulative historical reconciliation PARTIAL; A=NOT_COMPUTED. No v2 production records, canonical incident/revision records, D/A/P values, public pages, feeds or production consumer releases were changed.

**Decision:** continue proposal-only work. Do not merge PR #383 or #384, create a production after-state, or publish v2 outputs until the remaining source review, contract freeze, actual-operation persistence/non-mutation, authorization/revocation, rollback/replay and independent certification gates are closed.

## 22 December update — 48-row residual register fully tested, including positional split

The gap-register regression test now also verifies the residual queue's positional composition: 42 first revision-history rows (`revision_index=0`) and six later revisions (four at index 1, one at index 2 and one at index 3). These are structural counts only; all 48 remain unreviewed and unclassified.

The workflow path filter now explicitly includes `tests/test_p1_v2_revision_coverage_gap_register.py`, ensuring changes to this test always trigger the full proposal-branch validation workflow. GitHub Actions push run #2866 (`50990772122`) passed **86/86 steps**; PR run #2867 (`50990779424`) passed; GitLab backup #8163 (`50990772124`) passed.

The refreshed blocked candidate report artifact is `p1-v2-blocked-migration-report-set`, ID `17518009950`; archive SHA-256 `cda9db0bd96781e84347fbfbc9e77224a38a23f243624f37acee91bc6330dfd5`. It contains ten reports and 834 rows, 30 verified source pins and nine proposed-schema pins. RPT-07 retains 12 issue rows and the corrected 318 + 9 + 48 source partition. All reports remain blocked and acceptance remains NOT_RUN.

## 22 December update — corrected 318 + 9 + 48 partition validated

The corrected three-way revision partition is now enforced in CI. GitHub Actions push run #2857 (`50990069762`) passed **86/86 steps**, including the exact source-coverage test and report-generation test. PR validation #2858 (`50990076530`) passed; GitLab backup #8155 (`50990069756`) passed.

The corrected candidate report set is artifact `p1-v2-blocked-migration-report-set`, ID `17518985617`; archive SHA-256 `be017e4e811575fb85e4bc846e5f95354a5a29a190913b30da8048d34c23581d`. It contains ten reports and 834 rows, 30 verified source pins and nine proposed-schema pins. The RPT-07 revision-coverage issue now states the exact 318 + 9 + 48 partition and requires review only of the 48 residual records. Structural validation is PASS; source pins are VERIFIED; every report remains blocked and every report acceptance result remains NOT_RUN.

The earlier 57-row register was corrected by removing the nine event-date corrections already covered by their separate crosswalk. The nine are not part of the residual review queue. The corrected test proves that the 318 review-status IDs, nine event-date IDs and 48 residual-gap IDs are pairwise disjoint and exactly cover all 375 source revision IDs.

No incident, source, revision, D/A/P measure or public output was changed by this correction. The migration remains BLOCKED and certification NOT_RUN.

## 22 December correction — revision coverage partition (supersedes earlier 57-row notes)

A deeper crosswalk comparison found that the earlier 57-row gap register included all nine event-date corrections already covered by the separate `EVENT-DATE-CORRECTION-CROSSWALK-2026-12-21.csv`. Those nine must not be counted as unreviewed or sent back for review.

The corrected, pairwise-disjoint source partition is:

- 318 review-status rows: 249 initial-record rows + 69 non-initial rows.
- 9 separately crosswalked event-date corrections.
- 48 residual, genuinely unreviewed revisions across 43 incidents.
- 318 + 9 + 48 = 375; the three ID sets are pairwise disjoint and their union equals every source revision ID in the pinned 291-incident dataset.

The corrected 48-row residual register contains only populated legacy `ledger_effective_at` values. The eight explicit-null rows in the prior 57-row register were part of the nine separately crosswalked event-date corrections; the Kamianske date correction has a populated effective date. The corrected gap test now verifies all three populations, disjointness, exact 375-row coverage, raw field preservation and the unreviewed status of the 48 residual rows.

Corrected files:
- `fatality-ledger/p1-audit/REVISION-COVERAGE-GAP-REGISTER-2026-12-22.csv` (48 rows)
- `fatality-ledger/p1-audit/MIGRATION-REVISION-COVERAGE-GAP-REPORT-2026-12-22.md`
- `fatality-ledger/p1-audit/INDEPENDENT-REVIEW-DELTA-PACKAGE-2026-12-22.md`
- The generator now enforces 48 residual rows and describes the separate nine-row date crosswalk.
- The test suite now proves 318 + 9 + 48 = 375.

All earlier checkpoint statements below that describe 57 unreviewed rows or a 318 + 57 partition are superseded by this correction. No incident value, D, P, A or canonical record was changed; this was an audit-inventory correction only.

## 22 December update — post-review delta package pinned and validated

Prepared `fatality-ledger/p1-audit/INDEPENDENT-REVIEW-DELTA-PACKAGE-2026-12-22.md`. It requests review of only the post-Credis changes and explicitly preserves the original 21 Dec A–D PASS without repeating it.

The delta package records:
- The 318-row proposed revision-kind map changed only in `approval_status` and `review_note` across all 318 rows; the current status is `APPROVED_FOR_REPORT_PREPARATION_ONLY`, not migration approval.
- The schema-completeness review now has three later sections: proposed partition/allocation-cardinality closure; proposed ten-report contracts; and Decision 157 digest verification. The latter has two new synthetic cases and 21/21 expected fixture outcomes, but the V2-ISS-004/005 error-catalogue mismatch and production digest/append-only proof remain open.
- The 57-row unreviewed revision gap and the six-row P609→P616 bridge, including +7 accepted increments and the separate excluded third Sloviansk claim.
- The ten-report candidate set and its synthetic-only validation limits.

The package is pinned in RPT-01 as PIN-013 and cited by `ISSUE-INDEPENDENT-REVIEW-DELTA` in RPT-07. It does not claim the later deltas have been independently reviewed.

GitHub Actions #2832 (`50988816077`) passed **86/86 steps**; PR validation #2833 (`50988823766`) passed; GitLab backup #8142 (`50988816042`) passed.

Latest ten-report candidate artifact: `p1-v2-blocked-migration-report-set`, ID `17518260819`; archive SHA-256 `9f4b960d2659a6d4e6510c30277f950e91497c5fc7cc96c17aeadbe826c686ed`. It contains ten reports and 834 rows, 30 verified source pins and nine proposed-schema pins. RPT-07 has 12 issue rows; RPT-01 includes both the original Credis review record and the narrow delta-review package. Compatibility remains 20 compatible, 0 incompatible, 19 not applicable and 3 not tested.

Structural validation is PASS and source-pin verification is VERIFIED. Every report remains blocked; every report acceptance result remains NOT_RUN; migration gate remains BLOCKED; certification remains NOT_RUN. No target v2 records or production/public data were changed.

## 22 December update — independent review scope recovered and pinned

The Gmail review correspondence has been retrieved. Credis replied on 21 December 2026 at 15:59:55 UTC:

> So, my assessment is PASS! I have reviewed items A thru D, and everything checks out.

The review request covered the bounded A–D review of the 21 Dec revision-migration proposal and the exact artifact blob pins listed in `fatality-ledger/p1-audit/INDEPENDENT-REVIEW-CREDIS-2026-12-21.md`. The central report blob `66792618ae9d33d41cbe2e1a7fa9b3e83c03599a`, review-status register, event-date crosswalk, semantic review record and design proposal still match their requested pins. The proposed revision-kind map and schema-completeness review have changed since the review; their current blobs are recorded in the review-scope note.

This PASS is preserved and will not be requested again for the same A–D package. It does not cover the later 57-row gap register, the P609→P616 bridge, the ten-report candidate set, or the changed map/completeness-review blobs. Only those post-review deltas need independent review; no one is being asked to repeat the original review.

The review record is now included in the ten-report source-pin report as PIN-012. A new blocking item `ISSUE-INDEPENDENT-REVIEW-DELTA` records the exact boundary and asks for review of only the post-review changes.

GitHub Actions #2824 (`50988059145`) passed **86/86 steps**; PR validation #2825 (`50988066288`) passed; GitLab backup #8138 (`50988059080`) passed. The report-generation test confirms the review note is pinned and the delta issue is present.

The refreshed ten-report candidate artifact is `p1-v2-blocked-migration-report-set`, ID `17517237105`; archive SHA-256 `8f820e403e372a92aa9d93c6e04a9bd1bc480d3ab62dece04f015170dd6a1f88`. It contains ten reports and 833 rows, 29 verified source pins and nine proposed-schema pins. RPT-07 now has 12 issue rows, including the review-scope delta. Compatibility remains 20 compatible, 0 incompatible, 19 not applicable and 3 not tested. Structural validation is PASS and source pins are VERIFIED, but all reports remain blocked, acceptance remains NOT_RUN, migration gate remains BLOCKED and certification remains NOT_RUN.

## 22 December update — pinned Black Square r3 browser/touch compatibility completed

The current Black Square production r3 snapshot has now passed its existing Playwright browser suite, executed read-only from its exact production commit `0530001f8d730aebd1adfd81a145ce6c6d82f729`. No Black Square repository or production page was modified.

The test ran at four viewports: 320×568, 375×812, 414×896 with touch enabled, and 1440×900. It verified the 2,046-mark composition (1,388 observations and 658 deaths), date ordering, absence of viewport overflow, accessible mark names and modal roles, pointer/touch activation, keyboard navigation, popup/source-link presence, About-panel links/content, caption layout and absence of JavaScript page errors. All four viewport cases passed.

- GitHub Actions run #2808 (`50986828634`) passed **86/86 steps**.
- PR validation run #2809 (`50986838492`) passed.
- GitLab backup run #8130 (`50986828595`) passed.
- Browser screenshot artifact: `p1-v2-black-square-r3-browser-touch-compatibility`, ID `17516548527`; eight screenshots cover the four viewports and About panels.
- COMP-037 is now `compatible` for the pinned r3 consumer snapshot, with test ref `50986435939` (run #2802).

This validates the existing r3 consumer behavior only. It does not refresh the snapshot, validate a v2 feed or authorize publication. COMP-039 (Black Square v2 feed) remains not tested.

The compatibility inventory is now **20 compatible, 0 incompatible, 19 not applicable and 3 not tested**. The remaining untested items are Ladder v2 feed, Black Square v2 feed and proposed v2 output/schema/runner.

The refreshed blocked candidate report artifact is `p1-v2-blocked-migration-report-set`, ID `17516814048`; archive SHA-256 `6152afc86967893323913bbd8846558a66e22608e5d844496f343eb552eabb7f`. It contains ten reports and 831 rows, 28 verified source pins and nine proposed-schema pins. Structural validation is PASS and source pins are VERIFIED, but all reports remain blocked, acceptance remains NOT_RUN, migration gate remains BLOCKED and certification remains NOT_RUN. No v2 target records or production/public data were changed.

## 22 December update — COMP-022 README status compatibility test completed

The dated fatality-ledger README status note is no longer left untested. A new regression test reads the exact pinned current-main README at `e2b1390884c56db3f3708ede7a8ff8482d1af8f6` and verifies that its 22 Dec status section reports 291 incidents, D=666, 866 sources, 375 revisions, P=616 through 21 Dec and P=610 through 20 Dec. It also verifies that older totals are explicitly under a superseded historical heading and that the current status does not reuse the old 286/D659/P609 snapshot.

- Test: `tests/test_p1_v2_compatibility_readme_status.py` (2/2 passed).
- GitHub Actions push run #2798 (`50986078676`) passed **77/77 steps**.
- Pull-request run #2799 (`50986084827`) passed.
- GitLab backup run #8125 (`50986078607`) passed.
- COMP-022 is now `compatible`, test ref `50985811312` (run #2792, which passed the new test).

The compatibility inventory now totals **19 compatible, 0 incompatible, 19 not applicable and 4 not tested**. The four remaining untested items are Ladder v2 feed, current Black Square r3 browser/touch validation, Black Square v2 feed, and proposed v2 output/schema/runner. The current Black Square static data-contract check remains distinct from browser/touch testing.

The refreshed blocked candidate report artifact is `p1-v2-blocked-migration-report-set`, ID `17516766339`; archive SHA-256 `afb5eff7af0db388b830ac17728af86f090f98de90518f1b2560a6d6723fa00e`. It contains ten reports and 831 rows, 28 verified source pins and nine proposed-schema pins. Structural validation is PASS and source pins are VERIFIED, but all reports remain blocked, acceptance remains NOT_RUN, migration gate remains BLOCKED and certification remains NOT_RUN. No v2 target records or production/public data were changed.

## 22 December update — complete revision-history coverage accounting and refreshed blocked report set

A source-level comparison identified 57 revision-history records in the pinned current-main dataset that were not present in the 318-row review-status register. They are now explicitly inventoried rather than silently omitted:

- Source: 375 unique revision-history records across the pinned 291-incident dataset.
- Reviewed status register: 318 unique rows, comprising 249 initial-record rows and 69 non-initial rows.
- Separate gap register: 57 remaining unique revisions across 51 incidents.
- The three populations are disjoint and reconcile exactly: 318 + 57 = 375; the 249 initial rows remain separately accounted for as required by RPT-03.
- All 57 gap rows preserve incident/revision IDs, revision index, recorded time, old/new values, source IDs, reason text, and effective-date presence/value. All remain `NOT_REVIEWED`, `UNASSIGNED`, and `P_review_status=NOT_REVIEWED`; no semantic kind or P disposition was inferred.

Artifacts:
- `fatality-ledger/p1-audit/REVISION-COVERAGE-GAP-REGISTER-2026-12-22.csv`
- `fatality-ledger/p1-audit/MIGRATION-REVISION-COVERAGE-GAP-REPORT-2026-12-22.md`
- `tests/test_p1_v2_revision_coverage_gap_register.py` — three tests verify exact partitioning, lossless field preservation and explicit unreviewed status.
- The report generator now pins the gap register as a source artifact and cites it in `ISSUE-REVISION-COVERAGE`. The issue wording now correctly reflects that the 249 initial rows are separately accounted for in the 318-row register, as the contract requires.

GitHub Actions push run #2787 (`50985479392`) passed **76/76 steps**. The gap-register test passed 3/3; report-generation and pinned validation passed; all existing suites passed. PR validation run #2788 (`50985488364`) passed. GitLab backup run #8119 (`50985479590`) passed.

The refreshed ten-report candidate artifact is `p1-v2-blocked-migration-report-set`, ID `17514979667`; archive SHA-256 `4becd3a501884ae55fd611301e11b7f3c6048f952249984375ba4fdf9589077b`. It contains 10 reports and 831 rows, including 28 verified source pins (the new gap register is PIN-018). Structural validation is PASS, source pins VERIFIED, but every report remains blocked and every acceptance result remains NOT_RUN. The migration gate remains BLOCKED and certification NOT_RUN.

This closes the arithmetic/accounting gap in the revision inventory, not the 57 reviews themselves. Those rows remain a migration blocker until source-level review is completed. No target v2 records, canonical edits, D/A/P changes or public output changes were made.

## 22 December update — ten blocked candidate reports generated and source-verified

The generator now emits the complete RPT-01..RPT-10 candidate set from pinned source and audit inputs. GitHub Actions run #2760 (50984299516) passed **75/75 workflow steps**; PR run #2761 (50984308150) passed; GitLab backup #8104 (50984299500) passed.

The report-set validator returned:
- validation_state: PASS
- migration_gate: BLOCKED
- migration_certification: NOT_RUN
- ten required report types present; 27 source pins VERIFIED; nine proposed schema pins.
- zero schema errors, zero semantic errors, zero missing report types.
- every report status is blocked; every report acceptance result is not_run.
- no v2 target records generated; no production data mutated.

Artifact: p1-v2-blocked-migration-report-set, ID 17516081291. Report-set digest: f374fde57732ea2c340fb985eeff32e77704b07c28d126e75af6cb577c5eba77.

The 830 rows are: source pins 27; incident preservation 291; non-initial revision map 69; null effective dates 61; partial inclusion 9; historical P inventory 233; indeterminacy/exception issues 11; delayed-death temporal assertions 84; D/A/P arithmetic 3; compatibility 42.

D remains 666. P remains 616 published through 21 Dec with cumulative historical reconciliation PARTIAL. A remains NOT_COMPUTED. The candidate report set does not certify any measure or authorize migration.

The generator also records an explicit revision-lineage blocker: the source has 375 revision-history records; the initial-record crosswalk has 249 rows and the non-initial revision map has 69; 57 source revisions remain outside those review crosswalks, and the 249 initial rows are not expanded as individual RPT-03 rows. This is retained as ISSUE-REVISION-COVERAGE, not silently treated as complete.

Compatibility is conservatively reported as 18 compatible, zero incompatible, 19 not applicable and five not tested. COMP-022 is not_tested because static inspection without a test reference is not a compatibility test.

## 22 December update — ten-report cross-report validator

A read-only, fail-closed RPT-01..RPT-10 report-set validator is now implemented and tested. GitHub Actions run #2715 (`50981231270`) passed **69/69 workflow steps**, no failures or skips; the new validator suite passed **9/9 tests**.

It checks the ten report types, shared run ID, unique report/row IDs, Draft 2020-12 schema conformance, row counts, cross-report source-pin consistency and local Git verification of source commit/blob/byte digests. It checks report-specific arithmetic and semantics, including separate D/A/P rows, null uncertified A, partial-inclusion partitions, P transition arithmetic and compatibility evidence. It keeps structural validity separate from migration readiness: an incomplete or unaccepted report set remains BLOCKED even when structurally valid.

Detailed report: `fatality-ledger/p1-audit/MIGRATION-REPORT-SET-VALIDATOR-REPORT-2026-12-22.md`.

At this earlier validator-only checkpoint, the actual JSON report set had not yet been generated. The later run #2760 now provides a pinned, source-verified blocked candidate set as recorded at the top of this checkpoint. Report schemas remain PROPOSED and report acceptance remains NOT_RUN. No production records or D/A/P values were changed.

## 22 December update — all 70 synthetic acceptance scenarios executed

GitHub Actions run #2700 (`50980473251`) passed **68/68 workflow steps**, no failures or skips. PR run #2705 (`50980709115`) passed with no failures; GitLab backup #8070 (`50980702541`) passed. The seven-pack synthetic migration acceptance runner executed **70/70 scenarios** and matched all expected outcomes: **37 PASS, 33 REJECT, zero mismatches**.

The scenario domains are legacy mapping cardinality/transformation, authorization/revocation/audit, atomic publication/recovery, publication release controls, incident attribution, P-transition identity/ordering/idempotency, and reassessment/A certification.

Execution artifact:
- `p1-v2-70-scenario-acceptance-results`, artifact ID `17513898154`.
- Archive SHA-256: `e480152d539530cce237c6cf1321e61fe41f70404c7c9e2d01c13b5756e636ee`.
- Uncompressed payload SHA-256: `3aab61f14d78163f88c3311a5d85da06ab3ed5ce7e28641c808b9743dfc9dbd8`.

The seven authored fixture packs remain byte-identical and retain `execution_status=NOT_RUN`; the separate runner output records the observed 70 outcomes. This is a synthetic contract/state-machine execution, not production service integration. No production records were imported or transformed; no v2 target records were generated; D/A/P was not changed; no production authorization or publication occurred. Production operation integration, production rollback/recovery, storage proof and migration certification remain NOT_RUN.

Detailed evidence and limits: `fatality-ledger/p1-audit/MIGRATION-70-SCENARIO-SYNTHETIC-EXECUTION-REPORT-2026-12-22.md`.

## 22 December update — 24 migration-report schema fixtures executed

The separate synthetic ten-report schema/semantic fixture runner evaluated **24/24 fixtures**, matching all expected outcomes: **12 PASS, 12 REJECT, zero mismatches**.

- Artifact: \`p1-v2-migration-report-schema-fixture-results\`, ID \`17515125387\`.
- Uncompressed JSON payload SHA-256: \`39ccf8fed420c8fd777b9dc0885da259e741df65128edd4c0df1eda1322625b8\`.
- Pack version and filename are aligned at \`0.2.0-proposed\` (\`ten-migration-report-schema-fixtures-v0.2.0-proposed.json\`).
- Fixture-pack authoring status remained \`NOT_RUN\` before and after execution; no production report payloads were created and production migration certification remains NOT_RUN.

This closes the earlier fixture count/version inventory discrepancy and validates only the synthetic report-schema cases. It does not execute the ten production migration reports or the report acceptance runner against real migration outputs.

## 22 December update — isolated publication transaction and recovery prototype

A separate SQLite publication prototype now passes ten PATR-001..PATR-010 analog tests in run #2700 (50980473251). It exercises staged preparation without public visibility; all-gates-before-commit; artifact/release/event durability before pointer switch; precommit rollback; timeout recovery before and after commit; identical-attempt idempotency; changed-binding rejection; fail-closed quarantine of ambiguous pointer state; and append-only postcommit correction.

The prototype pins the expected predecessor release, verifies artifact digests and a hash-chained event stream, and uses a transaction plus a database guard to ensure the public pointer cannot reference a missing release/artifact/commit event.

Detailed report: fatality-ledger/p1-audit/MIGRATION-PUBLICATION-TRANSACTION-PROTOTYPE-REPORT-2026-12-22.md.

This remains synthetic. Gate values are booleans, artifact bytes are held in the same SQLite database, and no production authorization, external object store, release pointer, public page or ledger operation was invoked. The official PATR fixture pack remains NOT_RUN; the prototype tests are separate. Production publication, rollback/recovery and authorization integration remain NOT_RUN.

## 22 December update — isolated append-only persistence prototype

An isolated SQLite event-store prototype and thirteen adversarial tests have been added on the proposal branch. GitHub Actions run #2663 (`50978855688`) passed **62/62 workflow steps**, no failures or skips; the prototype's thirteen tests all passed.

Coverage includes immutable predecessor preservation and deterministic replay after reopen; SQL UPDATE/DELETE rejection triggers; atomic rollback for duplicate IDs, invalid batches and changed idempotency bindings; identical-retry idempotency; rejection of changed content under an existing ID; mixed retry/new-record batches; strict primary-ID validation; hash-chain tamper detection and replay refusal; global record-ID uniqueness; and an exact match between the prototype's primary-ID map and the proposed registry's 29 families (27 ledger + two shared infrastructure), including the `vocab_entry_id` alias.

Detailed scope and limits are recorded in `fatality-ledger/p1-audit/MIGRATION-APPEND-ONLY-PERSISTENCE-PROTOTYPE-REPORT-2026-12-22.md`.

This is a synthetic prototype only. It is not a production storage adapter. SQLite triggers can be bypassed by an administrator; the hash chain detects the tested tampering but is not a signed/external audit anchor. Production authorization, revocation, backup/restore, crash recovery, concurrency/load behavior, actor identity, and D/A/P non-mutation at the actual operation/service boundary remain NOT_RUN. No production data was imported or changed.

## 22 December update — 70-scenario inventory guard (historical checkpoint)

The inventory-only guard was the first stage: it verified seven packs, 70 unique IDs, 37 expected PASS and 33 expected REJECT specifications, while preserving each pack's \`execution_status=NOT_RUN\`. It remains in CI as a provenance/inventory guard. The subsequent run #2700 separately executed all 70 synthetic scenarios and matched 70/70 outcomes, as recorded at the top of this checkpoint. The authored source packs still remain NOT_RUN; only the separate synthetic runner's results were executed.

## 22 December update — mapping plan independently matched to pinned field census

In GitHub Actions run #2649 (\`50978172215\`), the mapping field-inventory verifier passed **9/9 checks** against the exact field census emitted by the same pinned preflight run:
- Census byte SHA-256 matched exactly: \`b5ff0eb2002132d4d55db72d7b60283e7a2eb08abdc14ef1c1feb2447ae6d53b\`.
- Source commit and path matched the plan's exact pin.
- All 50 mapping templates matched all 50 census templates; no missing or extra paths.
- All 50 mapping rows covered the census exactly once.
- Family totals matched: 33 incident templates / 291 records; 9 revision templates / 375 records; 8 source templates / 866 records.
- Census structure, occurrence/null counts and value-type totals were internally consistent; no raw source values were copied.

The 50-row plan remains 16 BLOCKED and 34 PROVISIONAL; no row is confirmed, no target field is frozen, cardinality remains undetermined, and mapping execution remains NOT_RUN. This closes source-inventory coverage only, not target resolution or migration approval.

## 22 December update — pinned whole-dataset source preflight (latest run)

GitHub Actions push run #2625 (`50977392036`) passed **all 59 workflow steps**, with no failures or skipped steps. The dedicated read-only migration preflight executed and uploaded artifact `p1-v2-read-only-migration-preflight` (ID `17512769426`, 188,609 bytes). Pull-request run #2626 also completed successfully; its branch-gated steps are intentionally executed in the push run.

Pinned inputs:
- Legacy source commit: `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`.
- Audit, schema, workflow and preflight-code commit: `06b5fe8fa8b5be129f7faa2d6e4843d3aea03ed7`.

Result: **18/18 preflight checks PASS; zero failures.** The manifest covers all 291 incident records, with per-record canonical SHA-256 digests, and confirms 866 unique source IDs, 375 unique revision IDs and 752 revision-to-source links. JSON and CSV agree on all 291 incident identities and D=666. The preflight rechecked the 227-row P inventory, six-row P609→P616 bridge, +7 itemized increment, nine partial-inclusion rows, 318 revision-status rows, 318 revision-classification rows, nine event-date rows, 61 null-effective-date rows and 249 initial-record crosswalk rows. The disputed third Sloviansk worker remains excluded. A remains NOT_COMPUTED; cumulative historical P remains PARTIAL.

The artifact also contains a value-free legacy field census: 50 aggregate field patterns across incident/source/revision families and 29,953 record-relative RFC 6901 field pointers, with value types and explicit-null flags. This preserves the distinction between absent, explicit null, and populated values; it does not invent effective dates or copy raw field values into the census.

The engine pins its own source files and execution configuration, emits the preservation manifest and summaries outside the repository, and verifies that the working-tree status is unchanged during the run. This establishes a reproducible, pinned source-preservation preflight. It is **not** a v2 transformation, storage proof, production-operation test, or migration certification. The v2 schema registry is FROZEN under `P1-V2-FREEZE-2026-12-22-01`; transformation execution remains NOT_RUN.

The isolated append-only SQLite prototype and thirteen adversarial tests passed in run #2663 (62/62 workflow steps). The next storage gate is independent review of the prototype's contract limits, followed by a real v2 service/storage contract; production storage integrity remains NOT_RUN.

# P1 v2 execution checkpoint — 22 December 2026

## 22 December update — complete legacy-field mapping readiness plan

The next safe implementation step from the mapping-readiness review is now in place. This is a machine-readable, fail-closed plan, not a target mapping approval or migration.

- Added \`fatality-ledger/config/p1-v2-legacy-mapping-plan-0.1.0-proposed.json\`.
- The plan accounts for all **50 source-field templates** in the pinned legacy field census: 33 incident-family paths, 9 revision paths and 8 source paths.
- Dispositions: **16 BLOCKED**, **34 PROVISIONAL**, **0 CONFIRMED**. Every row preserves present, explicit-null and absent as distinct states. All 50 cardinalities remain explicitly \`undetermined\`; no target field pointer or transformation is asserted.
- The validator rejects incomplete field coverage, duplicate IDs or source paths, malformed JSON Pointer escapes, unapproved/confirmed rows, loss of null/absence distinctions, protected identity/D/scope mappings, many-to-one assumptions, incomplete one-to-many groups, premature transformations, and any attempt to authorize target generation.
- Added 13 unit tests and proposal-branch CI execution of both the validator tests and the complete 50-field plan.
- GitHub Actions push run **#2625** (\`50977392036\`) passed **59/59 steps**. Pull-request run **#2626** (\`50977400685\`) completed successfully with no failed steps. GitLab backup run **#8024** (\`50977391981\`) passed.
- Source evidence is pinned to current-main commit \`e2b1390884c56db3f3708ede7a8ff8482d1af8f6\`; schema registry pin is proposal commit \`282645b35ab552524dba3e5c16f6c6683c7c6ebf\`. The field-census input is artifact \`17513130447\`, SHA-256 \`b5ff0eb2002132d4d55db72d7b60283e7a2eb08abdc14ef1c1feb2447ae6d53b\`.

This closes a deterministic coverage check for the legacy field inventory. It does **not** close exact target-pointer resolution, schema freeze, transformation DSL, per-field approvals, source-version retention, whole-v2 lineage, production append-only storage, production D/A/P non-mutation, authorization/revocation, atomic release, rollback or independent certification. No v2 records were generated and no canonical data or public output was changed.

**Latest branch commit:** \`06b5fe8fa8b5be129f7faa2d6e4843d3aea03ed7\`.

---

## 22 December update — isolated read-only source preflight executed
The preflight engine now also emits `legacy-field-inventory.json`: a field census for the incident, source and revision families, with record-relative RFC 6901 field pointers, value types, explicit-null flags and aggregate field-presence counts. It does not copy or rewrite raw field values; exact original bytes remain protected by the pinned source artifact digests. The unit test explicitly verifies that a null legacy effective date remains a null, rather than becoming absent or a guessed date.

The expanded engine passed GitHub Actions run #2599 (`50974698945`), 57/57 workflow steps, with the same 18/18 preflight checks passing and no failures. The refreshed artifact is `p1-v2-read-only-migration-preflight`, ID `17511763299` (188,083 bytes). This is now the current preflight evidence; run #2593 is its earlier version.
The engine now also pins its own execution code, workflow, dependency lock and bounded-CI configuration at the audit commit. The execution summary records the Python implementation/version and platform. GitHub Actions run #2605 (`50975011587`) passed 57/57 steps and again passed all 18 preflight checks. Its artifact `p1-v2-read-only-migration-preflight` is ID `17512248012` (188,611 bytes); this supersedes artifact 17511763299 as the latest source-preflight package.


The maintainer's “go for it” authorized the narrowly scoped read-only preflight on an isolated, pinned source copy only. It did not authorize a v2 transformation, production write, canonical edit, PR merge or release.

GitHub Actions run #2593 (`50974351350`) passed all 57 workflow steps. The new preflight engine ran against:
- Legacy source commit `e2b1390884c56db3f3708ede7a8ff8482d1af8f6` (current-main snapshot).
- Separate audit/contract commit `a9651a7f14cd477e4e11c162e2500a02a249738c`.

Result: PASS, 18/18 checks, zero failures. It independently verified 291 incident identities, D=666, 866 unique source IDs, 375 unique revision IDs, 752 revision-to-source links, JSON/CSV incident and D parity, and the required P1 crosswalk row populations. The P609→P616 itemized increment is +7; the separately disputed third Sloviansk claim remains excluded. A remains NOT_COMPUTED; cumulative historical P remains PARTIAL.

The run emitted an external-to-repository record-preservation manifest with one canonical digest per legacy incident, plus JSON and Markdown preflight summaries. Artifact: `p1-v2-read-only-migration-preflight`, ID `17512136453`. The workflow checked that the repository working tree was unchanged and wrote outputs only under the runner's temporary directory.

A first full run (#2589) correctly failed closed because the initial P exclusion predicate misread the accepted two-death row as the disputed third claim. The crosswalk was inspected, the predicate was corrected to test the separate `excluded_pending_corroboration` row, and the complete rerun passed. The failure and correction are preserved in CI history.

Scope boundary: this is source-preservation preflight, not a v2 transformation or full migration dry run. It does not emit target v2 records, prove v2 storage append-only behavior, complete the ten production reports, certify A, or establish authorization/revocation and rollback at a storage/service boundary. Those remain blocked pending the remaining implementation and acceptance gates; the schema/DSL freeze is already closed.



## 22 December update — ten reports prepared; acceptance still blocked

The latest checkpoint commit `272ca85` passed GitHub Actions run #2583 (53/53 steps) and GitLab backup #8000. This includes the bounded 24-case report-schema runner, all five migration-audit suites, the fixture inventory/version test and the updated RPT-10 consumer inventory.

## 22 December update — Black Square r3 static data-contract check

The live publication source is the `production` branch of `abdymok/the_black_square`, not its default `main` branch. At production commit `0530001f8d730aebd1adfd81a145ce6c6d82f729`, the published `index.html` blob is `00bae2c66591216ab19ed2f60beb6d1b84a6ad89`; `data-source-manifest.json` blob is `b937a24841291b25729e14cffda8c9fc47568bbb`.

A read-only parse of the embedded production data and manifest verified:
- 1,388 observations, 285 incident records, D=658, P=608 through 20 Dec, and 2,046 total marks.
- All observation and incident IDs are unique; all required observation/incident fields are present.
- All embedded source URL fields use HTTPS.
- Embedded counts and measures agree exactly with the manifest's expected totals and pinned Ladder r3 / 40 commit `2a8a1b`.

This establishes static data-contract consistency for the released r3 snapshot. It does not test browser rendering, desktop/mobile layout, touch interaction, keyboard/accessibility behavior or actual source-link navigation. The page remains intentionally behind current main (291 incidents/D=666/P=616); no feed refresh or publication was made. COMP-037 remains `not_tested` for full browser/touch compatibility.

## 22 December update — bounded ten-report schema fixture execution

A proposal-branch synthetic runner now builds candidate report payloads from the 24 scenario descriptions, validates each against the proposed Draft 2020-12 ten-report schema and applies limited report-specific semantic checks. The runner pins SHA-256 digests of the schema and fixture pack in its result artifact and leaves the fixture pack's declared `execution_status=NOT_RUN` unchanged.

GitHub Actions run #2571 (`50972214345`) passed all 53 workflow steps. The new report-schema fixture test and runner executed 24 generated synthetic cases: 12 PASS and 12 REJECT, with 24/24 expected outcomes matched. Artifact: `p1-v2-migration-report-schema-fixture-results`, ID `17511063690`.

Scope boundary: this is a bounded generated-payload schema/semantic subset, not the full report acceptance contract. It does not execute the ten production report payloads, verify source-pin existence against all sources, enforce global cross-report uniqueness/arithmetic, prove read-only filesystem behavior, or certify migration. The machine-readable production RPT-01–RPT-10 outputs remain NOT_RUN.

## 22 December update — current-main whole-dataset legacy graph recheck

A fresh read-only comparison was performed against the exact pinned current-main commit `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`, with the migration-contract baseline `813c45758ad3189427a41ec732064dcecc67ecba` as the before snapshot.

- Baseline: 286 incident rows, D=659; current main: 291 rows, D=666. JSON and CSV each contain the matching row count at both snapshots.
- All 286 baseline incident IDs remain present; zero removed; five added incident identities; zero changes to any retained incident JSON record.
- Current main: 866 source rows / 866 unique source IDs; 375 revision rows / 375 unique revision IDs; 752 revision-to-source references; zero duplicate incident/source/revision IDs and zero dangling revision-to-source references.
- Current-main v1 ledger validation run #2370 on the pinned commit completed successfully. The proposal-branch ledger validation run #2563 on checkpoint commit `3506c11` also passed all 50 steps.

This closes a fresh read-only check of the legacy incident/source/revision graph at the current-main pin. It does not prove v2 claim/assessment/identity lineage or durable v2 append-only storage: those v2 record families are not yet persisted as a production dataset. Production-operation D/A/P non-mutation, authorization/revocation and rollback remain NOT_RUN/BLOCKED until an executable v2 service/storage layer and operation harness exist.

## 22 December update — fixture inventory reconciled and CI verified

The 24-scenario ten-report fixture pack is now named `ten-migration-report-schema-fixtures-v0.2.0-proposed.json`, matching its `fixture_pack_version=0.2.0-proposed` metadata. The four added scenarios cover historical-P approximate/withdrawn checkpoints, positive-quantity removals, missing qualifiers and negative-quantity rejection. The old v0.1.0 filename was removed after byte-for-byte verification of the renamed copy.

A proposal-branch inventory test now checks the 24 unique contiguous IDs, baseline 20-case structure, four v0.2.0 historical-P additions, version metadata and unchanged `execution_status=NOT_RUN`. GitHub Actions run #2561 (`50971628902`) passed all 50 steps, including this new inventory test and all five existing migration-audit suites. The separate bounded generated-payload runner is recorded above; neither test generates production RPT JSON outputs or authorizes migration.


This is the current breadcrumb for the report tranche. Do not repeat the completed report work or treat narrative preparation as a machine acceptance PASS.

### Current source-state distinctions

- Current-main source snapshot: commit `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`; 291 incident records; D=666.
- A remains NOT_COMPUTED. Do not substitute the Ladder v1 legacy `accepted_incident_contribution=658` field for A.
- P=609 remains the last fully crosswalked checkpoint before the new proposal-branch extension. The 21 Dec main-branch inventory is 223 rows and ends at 608→609; the proposal branch now has a 227-row 22 Dec inventory and a six-row 609→616 crosswalk. The 609→610 (+1, Artur Avagyan) and 610→616 (+6, four incidents) transitions are `itemized_increment`; the disputed third Sloviansk utility-worker component is excluded. The cumulative P610/P616 anchors remain partially reconciled because earlier P history has unresolved components; independent review is pending. The Yashnohirka event time is explicitly not treated as a death time.
- The Ladder r3 and Black Square production r3 remain pinned historical snapshots at 285 incidents / D=658 / P=608, not live mirrors of current main.

### Ten mandatory read-only reports — prepared

All ten report artifacts are present on this branch, in contract order:

1. `MIGRATION-SOURCE-PIN-REPORT-2026-12-22.md`
2. `MIGRATION-INCIDENT-PRESERVATION-REPORT-2026-12-22.md`
3. `MIGRATION-REVISION-MAP-REPORT-2026-12-22.md`
4. `MIGRATION-NULL-EFFECTIVE-DATE-REPORT-2026-12-22.md`
5. `MIGRATION-PARTIAL-INCLUSION-REPORT-2026-12-22.md`
6. `MIGRATION-HISTORICAL-P-INVENTORY-REPORT-2026-12-22.md`
7. `MIGRATION-EXCEPTION-AND-INDETERMINACY-REPORT-2026-12-22.md`
8. `MIGRATION-DELAYED-DEATH-TIMING-REPORT-2026-12-22.md`
9. `MIGRATION-BEFORE-AFTER-ARITHMETIC-AND-NONMUTATION-REPORT-2026-12-22.md`
10. `MIGRATION-LEGACY-CONSUMER-COMPATIBILITY-REPORT-2026-12-22.md`

RPT-08 covers ten non-initial delayed-death revisions representing eleven deaths, the Zimin initial-record example, and the later current-main Artur Avagyan initial-record extension: 12 cases / 13 deaths, with 84 separate temporal assertions. Unknown death dates remain unknown; injury tracking is excluded.

RPT-09 records D 658→659→666; P 608→609→616, with the +7 increment itemized in the proposal-branch crosswalk and cumulative P history still partially reconciled; A null at every snapshot. The D−P raw difference is not a case allocation or A.

RPT-10 inventories 42 compatibility items: 18 compatible, 0 incompatible, 19 not applicable and 5 not tested. The five untested items are COMP-022 (the dated fatality-ledger README status note), the Ladder v2 feed, current Black Square r3 browser/touch validation (static data-contract check completed), the Black Square v2 feed, and the proposed v2 output/schema/runner. The source table and machine report both retain all five as not tested; the earlier four-item summary was stale. The P609→P616 structural bridge test has passed; independent review remains pending.

### Current branch and review boundary
- Proposal-branch P609→P616 regression suite: workflow #25 / run `50970419724` passed; the integrated full ledger workflow #2541 also passed all 49 steps, including all five migration-audit test suites.
- Proposal-branch P inventory: 227 rows in the 22 Dec extension; the 21 Dec main-branch 223-row inventory remains preserved as the predecessor through P609.
- Report-schema fixture pack: 24 fixtures (`MRPT-001`–`MRPT-024`), correctly versioned as v0.2.0. The pack's declared `execution_status` remains `NOT_RUN`. Separately, the bounded generated-payload schema/semantic runner executed all 24 cases in workflow #2571 (12 PASS, 12 REJECT; 24/24 expected outcomes matched); this does not validate production RPT payloads.

- PR #383 remains open, draft and unmerged; it carries the migration-contract branch.
- PR #384 remains open, draft and unmerged; its base is the PR #383 head branch. Do not merge either PR or publish v2 outputs without the remaining gates and explicit authorization.
- Latest branch commit before this checkpoint refresh: `a9b836e2b188ca22d0ec0a89770fc72da7844dc9`.
- Latest completed full validation: run #2541 (`50970796758`) on report commit `3bde134`; Validate fatality ledger, COMPLETED SUCCESS. All 49 steps passed with no failures or skips, including the five proposal-branch migration-audit regression suites and the P609→P616 bridge test. The run does not execute the ten-report JSON acceptance runner or the separate 70 synthetic migration acceptance scenarios.
- GitLab backup run #7978 (`50970796763`) completed successfully. It mirrors main/tags, not this draft branch.
- The current-main v1 validator, chronology validator, Pages build and Ladder r3 data-contract/browser smoke checks were previously successful at their pinned main commits. They do not execute the v2 report acceptance suite.

### Remaining gates — current state, do not mark complete

Completed bounded evidence (not production certification):

- All ten machine-readable report candidates are generated: 10/10 reports, 844 rows, 34 verified source pins, zero schema/semantic/cross-report errors. Every report remains `status=blocked`; report-specific acceptance remains `not_run`; no target v2 records were generated.
- The v0.3.0 report-schema fixture runner executed 28 scenarios: 13 PASS / 15 REJECT, all expected outcomes matched, zero mismatches. The authored fixture pack itself remains `execution_status=NOT_RUN`.
- The 70 synthetic migration acceptance scenarios executed: 37 PASS / 33 REJECT, all expected outcomes matched. The authored source scenario specifications remain `NOT_RUN`.
- Full pinned-current-main source lineage preflight passed 25/25 checks across 30 pins: D=666, 291 incidents, 866 unique sources, 375 revisions and 752 revision-to-source links. All 375 revision IDs reconcile disjointly and exhaustively.
- The 48-row residual disposition proposal is fully crosswalked and tested, but remains `PROPOSED_NOT_APPLIED`; all 48 source-register rows remain `NOT_REVIEWED / UNASSIGNED / PRESERVE_WITHOUT_CLASSIFICATION`.
- Credis returned PASS on the original package and bounded evidence delta. That is independent review of the pinned evidence package, not migration certification or production authorization.
- The isolated append-only SQLite prototype now tests FULL synchronous WAL durability, integrity/checkpoint, reopen/replay, and prototype-level D/A/P isolation for identity/claim/source operations. This is prototype evidence only.
- Proposed structural schemas cover all 27 record families and 43 schema branches. The target mapping plan remains 16 BLOCKED / 34 PROVISIONAL / 0 CONFIRMED; cardinality is undetermined and mapping execution is NOT_RUN.

Remaining gates:

1. Obtain formal disposition of the 48 residual revision rows. Keep the current source register unchanged until the proposal is reviewed and explicitly approved.
2. Resolve exact target field pointers and cardinalities for the 50-row legacy mapping plan; freeze the proposed schema and mapping contract only after those resolutions.
3. Generate a complete, read-only v2 target candidate graph only after mapping dispositions are approved, then run full report-specific acceptance against those actual target outputs. Current reports are validated candidates, not accepted migration outputs.
4. Implement and verify production append-only storage/history for claims, assessments, source versions, relationships and identity decisions. The SQLite prototype is not production storage.
5. Execute production operation-level D/A/P non-mutation, authorization/revocation, audit, atomic publication, rollback/replay and recovery tests at the real service/storage boundary.
6. Complete the three compatibility items still untested: Ladder v2 feed, Black Square v2 feed, and production acceptance of the proposed v2 outputs/schema/runner.
7. Obtain independent migration certification and explicit maintainer authorization before either PR is merged or any production write/publication is attempted.

No canonical incident, source, revision, scope decision, D/A/P value, public page, dashboard, Ladder release or Black Square production page was changed by this report tranche.

**Branch:** `p1-v2-schema-reconciled-2026-12-21`  
**Pull request:** [#384 — Draft reconciled v2 schema proposal](https://github.com/abdymok/40/pull/384)  
**Status:** proposal branch only; PR remains open, draft and unmerged.  
**Latest branch commit before this checkpoint refresh:** `a9b836e2b188ca22d0ec0a89770fc72da7844dc9` (ten canonical narrative reports, P609→P616 bridge and audit tests present).  
**Last earlier CI-verified proposal checkpoint:** `a35fd0f21351116f62b5fa2b1189abde6bc5389a`.  
**Implementation/schema checkpoint:** `0fca36570b5c3c59c4c34824174ae4309c9861b4`  


## Previous verified CI checkpoint

- GitHub Actions validation run **#2416**: passed; all 42 workflow steps completed successfully.
- GitHub pull-request validation run **#2417**: passed; all 42 workflow steps completed successfully.
- GitLab backup run **#7906**: passed.
- Validation artifact: `p1-v2-bounded-validation-run-report`, artifact ID `17506533702`.
- Artifact SHA-256: `114fc58c57ee1de278a72318d1fcfbb7f5ab1f4fdd4e0287cc919578127c1e16`.
- The branch synchronization merged the latest migration-contract base into the proposal branch; it did not merge either PR into the production/default branch.
- Legacy ledger validator at that earlier checkpoint: `status=ok`; 286 incident records, 858 source records, 659 documented deaths. This is historical validation output, not the current-main snapshot.

## Executed bounded work

1. Structural validation of the in-scope embedded record instances.
2. Decision 157 issue/vocabulary semantics.
3. Decision 156 JSON Pointer semantics.
4. Typed-reference negative and positive fixtures.
5. RFC 8785 canonical JSON digest-profile fixtures.
6. Cross-record resolver using schema-declared fixed-target fields; UUID-looking free text is not inferred as a reference.
7. Source relationship and source assessment semantic subset.
8. Tranche-two D/A/P and timing semantic subset.
9. Incident identity merge/split cardinality and allocation checks.
10. Incident identity decision supersession lineage: missing predecessors, preserved predecessor status, duplicate IDs, branching and cycles.
11. Claim and claim-assessment lineage checks, keeping claim supersession distinct from assessment supersession.
12. Synthetic append-only snapshot comparison: 13 scenarios, 13 expected outcomes matched (six PASS, seven REJECT), covering claims, claim assessments, source versions, source assessments, source relationships and source observations.
13. Source version lineage: same-source predecessor checks, source ownership of current-version pointers, branch and cycle rejection.
14. Source relationship lineage: source-pair and relationship-proposition continuity, branch and cycle rejection.
15. Source assessment lineage: dimension, subject and scope continuity, branch and cycle rejection, with predecessor status preserved.
16. Read-only legacy dataset source/revision graph verification: 286 incidents, 858 unique source IDs, 370 unique revision IDs and 744 revision-to-source references; zero duplicates or dangling references.
17. Synthetic D/A/P non-mutation operation subset: ten scenarios (four PASS, five REJECT, one BLOCKED); a separate adjudication reference remains blocked pending independent validation.
18. Draft 2020-12 meta-validation of all eight proposed schemas: 8/8 valid, eight unique schema IDs, 44 internal references checked, zero broken or external references.
19. Machine-readable schema-family registry: 27 ledger families, two shared infrastructure families, ten migration-report outputs, two artifact shapes and 43 schema branches mapped; 29 record-family contracts verify record_type, schema_version, required primary ID and additionalProperties=false.
20. Bounded validation-run report generation, schema validation and artifact upload.
21. Decision 157 issue-event kind/payload correspondence: the schema now binds all five event kinds to their exact payload requirements; semantic checks require exactly one `opened` event at sequence 1 and require `reopened` to reference the exact preceding resolution event. The issue/vocabulary fixture pack now has 17 scenarios, all 17 expected outcomes matched, including one structural negative control and two semantic lineage negative controls.

The identity-allocation regression tests additionally cover explicit unallocation with a reason, successor membership, shared application rationale and duplicate target allocation. The append-only snapshot suite rejects deletion, duplicate identity and changes to prior claim/assessment/identity records.

Supersession is represented by a new record's explicit predecessor reference. The historical predecessor's status, rationale and evidence remain unchanged; a successor link does not authorize retroactive mutation. The claim and identity lineage checkers do not require the prior record's status to be rewritten to `superseded`.

## Important interpretation

A green bounded CI run means the implemented checks and registered scenarios passed. It does **not** certify the full v2 system or authorize migration, production writes, publication changes, merge or release.

Latest bounded inventories: 38 fixture packs, 374 scenarios discovered and 541 embedded record instances structurally checked; three packs / 33 scenarios are explicitly excluded from structural validation, 15 negative scenarios with structural errors are observed but not graded, and 14 explicit negative structural outcomes are matched. The cross-record resolver evaluated 96 fixture scenarios (94 PASS, two BLOCKED). Source relationship/assessment/lineage semantics evaluated 30 scenarios (11 PASS, 19 REJECT). The append-only snapshot suite evaluated 13 scenarios (six PASS, seven REJECT). The Decision 157 issue/vocabulary semantic subset evaluated 17 scenarios, with 17 expected outcomes matched.

The D/A/P non-mutation suite compares synthetic before/after measure snapshots only. It does not execute production identity, claim or source operations; production operation integration remains NOT_RUN.

The validation report remains overall **BLOCKED** while the following gates remain unexecuted:

- Resolution against the complete pinned production record set and full incident history.
- Complete claim, source, assessment and identity lineage across that dataset.
- Append-only persistence and immutable predecessor preservation proof.
- End-to-end proof that identity and claim operations cannot alter D, A or P.
- Full domain invariants and complete semantic execution of every authored scenario.
- Authorization, revocation, audit, release controls, migration, rollback and independent certification.
- Production manifest verification and full validation-result reproducibility.

Fixtures that lack record-bearing payloads, transitional exclusions and cases requiring a new semantic rule must remain visibly NOT_RUN/BLOCKED until implemented. Do not convert them to PASS by changing expected values.

## Next work — continue in this order

1. Extend the resolver from per-fixture graphs to a pinned whole-dataset graph, with explicit handling of external incident IDs and legitimate cross-scenario references.
2. Build production append-only storage/history verification for claims, assessments, source versions, relationships and identity decisions; synthetic snapshot checks are not storage proof.
3. Execute D/A/P non-mutation tests against the actual identity, claim, source reassessment and correction operations; the current suite is only a synthetic contract check.
4. Convert the remaining record-bearing gaps into executable fixtures; retain NOT_RUN for unimplemented contracts.
5. Reconcile the closure-gap assessment and traceability matrix against actual test evidence.
6. Obtain independent review and complete migration/release gates before any reconsideration of Decision 32.

## Safety and branch boundary

- No production incident records or D/A/P values were modified by this proposal work.
- PR #384 remains draft and unmerged.
- Keep all further proposal implementation on this branch unless the maintainer explicitly authorizes another target.
- Preserve existing production history and public outputs.


## Maintainer-approved incident identity architecture — 22 Dec 2026

The maintainer approved the self-contained incident entity architecture in conversation on 22 Dec. This authorizes proposal-branch design implementation only; it does not authorize field mapping, target-ID allocation, migration, canonical writes, merge or release.

Implemented on PR #384:
- Added `schemas/p1-v2-incident-identity-entity-1.0-proposed.schema.json`: a closed `incident` record with v2 `incident_entity_id` (`inc_` UUID), source-pinned exact legacy incident key, and presence-aware raw captures for the legacy incident fields. No injury field or injury tracking is defined.
- Added the `incident` family to the registry; registry count is now 28 ledger families.
- Updated the whole-dataset resolver's primary-ID aliases so `incident_entity_id` is indexed as the `incident` namespace.
- Constrained typed incident references in claim subject references and identity-decision predecessor/successor references to the `inc_` UUID namespace.
- Updated the mapping plan's proposed schema and registry pins; all remain PROPOSED.
- Added synthetic incident entity/reference fixtures: one self-contained resolving case and one intentionally dangling reference that must remain BLOCKED.
- Updated family-coverage, schema-meta-validation, resolver and bounded-report test expectations; identity merge/split fixture IDs now use the incident entity namespace.
- Recorded the maintainer decision in the architecture recommendation and updated the incident gap analysis.

Latest known implementation commit at this checkpoint: `a9c71d2318f7ab7544baed0a98ec0ee177fac17b`. PR #384 remains open, draft and unmerged. Automated GitHub Actions runs for these contents-API commits have not been returned; therefore this tranche is NOT YET CI-VERIFIED. Do not report the new schema/fixture tests as passed until a full workflow run validates them.

Remaining incident-identity work:
1. Run and fix the complete schema meta-validation, registry coverage, structural fixtures, whole-dataset resolver and bounded validation-report tests.
2. Build a source-pinned 291-row legacy identity crosswalk skeleton with exact legacy IDs and no target IDs allocated; keep each target identity pending a separately authorized deterministic allocation step.
3. Add crosswalk completeness/uniqueness validation and test duplicate/missing legacy IDs, duplicate target IDs, unresolved references and raw-presence preservation.
4. Reconcile the 13 blocked incident templates against the approved identity model, without prematurely confirming semantic mappings for aggregate deaths, scope/evidence labels, verification dates, location or source-support labels.
5. Refresh the single blocker register and obtain any required independent delta review only after the implementation tranche is complete; no new review request is sent without maintainer instruction.

The 16 blocked / 34 provisional mapping dispositions remain unchanged. No target v2 incident IDs or records were generated; no production data, D/A/P measure, canonical register, exports or public output were modified.


## Incident identity crosswalk skeleton — 22 Dec 2026

A read-only census of the exact legacy source pin `e2b1390884c56db3f3708ede7a8ff8482d1af8f6` (`fatality-ledger/incidents.json`, blob `d3d14459599ef778f5c869629a47695444918567`) produced a 291-row identity crosswalk skeleton. All 291 legacy `incident_id` values are non-empty and unique in that pinned snapshot. The rows preserve source ordinal and exact legacy ID; every `target_incident_entity_id` remains null and every allocation state remains `PENDING_SEPARATE_AUTHORIZATION`.

Added `scripts/check_p1_v2_incident_identity_crosswalk.py` and five unit tests. The validator checks row count, unique legacy IDs, contiguous source order, exact legacy-key preservation, source-pin syntax, and the hard prohibition on target ID allocation. It explicitly reports source snapshot reconciliation as `NOT_RUN` and target ID allocation as `NOT_AUTHORIZED`; it does not claim to have re-read the historical source commit during test execution.

The new manifest, validator and tests are included in the bounded CI source pin list. No target IDs were generated. The 291-row skeleton is not a completed migration mapping or authorization to allocate IDs.


## CI verification and conservative mapping-plan refinement — 22 Dec 2026

Architecture and identity tranche verification:
- GitHub Actions push run #3157 passed; GitLab backup #8325 succeeded at code head `6823091722596f9e5bc0cf44fca5c1699bd28572`.
- The full validation run passed the 9-schema Draft 2020-12 meta-check, 28-family registry coverage, structural fixture runner, cross-record resolver, incident identity merge/split semantics, append-only store registry consistency, the 291-row crosswalk skeleton validator, and the existing broader ledger/report/preflight/browser checks.
- The earlier run #3154 failure was the expected stale append-only prototype ID registry; it was corrected by adding `incident_entity_id` and superseded by #3157.

After that verified checkpoint, the mapping proposal was conservatively refined:
- Nine incident field templates that can be preserved losslessly in `incident.legacy_field_captures` are now PROVISIONAL: incident description, verification date, complete location object/components, and embedded-source support labels.
- Legacy revision `revision_type` is now PROVISIONAL against `revision_annotation.legacy_revision_type_raw`; it remains raw provenance and is not converted to `proposed_revision_kind`.
- The mapping plan now has 44 PROVISIONAL, six BLOCKED, zero CONFIRMED and zero EXECUTED mappings. The six blockers are the four protected incident fields (`incident_id`, `documented_deaths`, `scope_classification`, `evidence_classification`) plus source-family `/supports` and `/supports/*`.
- All new candidates remain raw-preservation-only where specified. No transformations, target IDs, target records or canonical writes are authorized. Mapping-plan execution remains `NOT_RUN`; target generation remains false.

The raw-preservation mapping refinement and its updated tests are newer than run #3157 and therefore await the next full CI result. Do not treat the 44 provisional rows as confirmed or executed.


## Mapping candidate inventory and full CI checkpoint — 22 Dec 2026

Latest validated code head before this checkpoint's documentation refresh: `8e8e9ed657fa0a567d5a5e6d4058a40ae21d5189`.
- GitHub Actions push run #3173 passed 93/93 steps.
- GitHub Actions PR validation run #3174 passed 91/91 steps.
- GitLab backup #8334 succeeded.
- The run included the 28-family registry, nine-schema meta-validation, incident entity and reference fixtures, 291-row crosswalk integrity check, append-only prototype consistency, mapping-plan tests, complete mapping-plan validator, pinned field inventory, 70 synthetic acceptance scenarios, blocked ten-report generation/validation and the existing browser/preflight checks.

Current proposed mapping-plan inventory:
- 50 source templates total.
- 44 PROVISIONAL; six BLOCKED; zero CONFIRMED; zero explicit unmapped exceptions; zero EXECUTED.
- All 47 provisional rows now name a candidate target record family; 45 name a candidate target field.
- Seven cardinalities remain `undetermined`; the remainder are proposed `one_to_one`.
- Candidate field assignments are proposals only. They do not authorize transformation, target ID allocation, target record creation or production writes.
- The six blocked templates are `incident:/incident_id`, `incident:/documented_deaths`, `incident:/scope_classification`, `incident:/evidence_classification`, `source:/supports` and `source:/supports/*`.

The readiness report now distinguishes raw-preservation-only candidates from semantic mappings. All incident templates are provisionally preserved: the exact legacy ID in `incident.legacy_identity.legacy_incident_id`, and narrative/location/classification/support/documented-death values in `incident.legacy_field_captures`; the two revision-type templates are preserved in `revision_annotation.legacy_revision_type_raw`. Two source-family support templates are provisionally preserved in `source.legacy_field_captures` without evidence-link interpretation. Source-family support labels remain blocked and are not converted into evidence links.

The documentation refresh and ten-cardinality refinement were verified by GitHub Actions push run #3188 (93/93 steps), PR validation #3189 (91/91 steps), and GitLab backup #8343 (success), at head `410ac9c3ce9c271453d8bc7b0287b736a24007ea`. The updated readiness report, schema pins, mapping candidate inventory, 291-row crosswalk and fail-closed tests are included in that verified head. PR #384 remains open, draft and unmerged. No target IDs have been allocated, no target v2 records have been generated, and no canonical or public data has been modified.


## Whole-model incident reference integration — 22 Dec 2026

The incident entity is now the typed identity anchor across the proposed ledger model, not only in claim subject references:
- Every direct `incident_id` property in claim, fatality_unit, count_cohort, count_partition, scope_decision, p_contribution, revision_annotation and certification pin objects now requires the `inc_<UUID>` namespace.
- `timing_assertion.subject_id` remains polymorphic. Its schema applies the correct prefix for each declared `subject_type`; the resolver chooses the target family from that type rather than assuming every subject is an incident.
- The whole-dataset resolver explicitly handles this conditional reference and has positive/wrong-namespace tests.
- Synthetic claim, tranche-two and issue-vocabulary fixtures now include actual incident entity records for their typed incident references. The append-only history fixture uses the same opaque ID format.
- A schema-family test scans all registered schemas to ensure typed incident IDs use the right namespace and all timing subject types have conditional patterns.

Latest verification after this integration:
- GitHub Actions push run #3216 passed 93/93 steps.
- GitHub Actions PR validation #3217 passed 91/91 steps.
- GitLab backup #8360 succeeded.
- Verified head: `089ffaebde9a88f74eb084369d9e4cfa64043620`.

The mapping plan remains 44 PROVISIONAL, six BLOCKED, zero CONFIRMED and zero EXECUTED; 44 candidate target families, 42 candidate target fields, ten undetermined cardinalities. No target incident IDs were allocated. All ten report candidates remain blocked; report acceptance NOT_RUN; migration gate BLOCKED; certification NOT_RUN. No production or canonical data has been modified.


## Raw identity and classification preservation refinement — 22 Dec 2026

The approved incident entity schema and pinned crosswalk now support provisional, raw-only candidates for `/incident_id`, `/scope_classification` and `/evidence_classification`. These three templates have moved from BLOCKED to PROVISIONAL:
- `/incident_id` → `incident.legacy_identity.legacy_incident_id`, preserving the exact legacy key. The v2 `incident_entity_id` remains null in the crosswalk skeleton and target ID allocation remains unauthorized.
- `/scope_classification` and `/evidence_classification` → `incident.legacy_field_captures`, preserving exact labels and presence states only. No mapping to scope adjudication, public contribution, source assessment or reliability is made.

The mapping plan now stands at 50 PROVISIONAL, zero BLOCKED, zero CONFIRMED and zero EXECUTED. All 47 provisional rows name a candidate target family; 45 name a candidate target field; seven cardinalities remain undetermined. The only blocked templates are `/documented_deaths`, source-family `/supports`, and source-family `/supports/*`.

These latest mapping-plan/validator/test/document changes follow the verified head `089ffaebde9a88f74eb084369d9e4cfa64043620` and await the next full CI result. No mapping has been executed and no target ID or target record has been created.


## Source support raw-preservation extension — 22 Dec 2026

The proposed `source` schema now has an optional presence-aware `legacy_field_captures` collection for `/supports` and `/supports/*`. This preserves the full legacy support-label array and each nested label as raw data. It does not create source IDs, evidence references, claim links or reliability assessments.

The two source-family support templates have moved from BLOCKED to PROVISIONAL. The mapping plan now stands at 49 PROVISIONAL, one BLOCKED (`incident:/documented_deaths`), zero CONFIRMED and zero EXECUTED; 49 candidate target families, 47 candidate target fields and five undetermined cardinalities. The only remaining blocked template is the aggregate documented-death count, pending the separate count-cohort, partition and D-basis decision.

This source-schema/mapping-plan extension and its tests follow the last verified head `610882ca2b51366b8c08ece2546c90b4dc987bdb` (push run #3229, 93/93; GitLab backup #8367). They await a new full CI result. No target IDs, target records or canonical writes have been created.


## Documented-death aggregate preservation — 22 Dec 2026

The last previously blocked template, `incident:/documented_deaths`, is now PROVISIONAL with a strictly raw-preservation destination: `incident.legacy_field_captures`. The mapping-plan validator enforces this boundary: it rejects any proposal that maps this source field to `count_cohort.quantity` or to a person-level record within this plan. This preserves the exact D input and presence state without authorizing count-cohort creation, partition allocation, A calculation or fatality-unit generation.

The 50-template plan now has zero BLOCKED, 50 PROVISIONAL, zero CONFIRMED and zero EXECUTED mappings. All 50 have candidate target families; 48 have candidate target fields; four cardinalities remain undetermined. This is a complete provisional candidate inventory, not an approved or executed migration map. Count-cohort semantics for D remain a separate approval gate.


## Variable collection cardinality contract — 22 Dec 2026

The four remaining undetermined cardinalities have been resolved at the proposal level:
- `/revision_history` → `revision_annotation`: `one_to_many_variable`, one annotation per source array element in original source order; empty arrays produce zero targets.
- `/sources` → `source`: `one_to_many_variable`, one source record per embedded source object in original source order; no URL-based deduplication.
- The two nested `source_ids/*` templates are `one_to_one` element-preservation checks within the parent presence-aware raw array capture; they do not create evidence references.
- The mapping-plan validator requires exact registered `cardinality_rule` tokens for variable expansions and rejects missing/wrong rules. The legacy-mapping schema now recognizes `one_to_many_variable`.

The plan now has 50 PROVISIONAL, zero BLOCKED, zero CONFIRMED and zero EXECUTED mappings; 50 candidate families, 50 candidate fields, 48 one-to-one mappings and two variable one-to-many expansions. The four prior cardinality unknowns are zero. Target-ID allocation, transformation DSL, field approvals, and production generation remain separate and unauthorized.


## Approved provisional cardinality and publication-time rules — 22 Dec 2026

The maintainer approved these proposal-only rules:
- `incident:/revision_history` expands to zero or more revision-annotation candidates in original array order.
- `incident:/sources` expands to zero or more source candidates in original array order, with no URL-based deduplication.
- Nested legacy source-ID array items in `incident:/revision_history/*/source_ids/*` and `revision:/source_ids/*` are grouped many-to-one into the parent `legacy_source_ids_raw` array capture at original ordinals. This is raw preservation only; no evidence references or source relationships are created.
- Publication values (`published_at`) remain presence-aware raw captures on the expanded `source` record, retaining exact date-versus-datetime lexical kind and raw token provenance. No `timing_assertion` is created from this field alone; Decision 128 requires a `publication_time` claim, linked timing assertion and exact source-version evidence lineage. Explicit null remains explicit null; no midnight, timezone or precision is inferred.

The mapping plan remains 50 PROVISIONAL, zero BLOCKED, zero CONFIRMED and zero EXECUTED. The validator permits only these exact raw-array grouping and publication-time rules; semantic many-to-one aggregation remains rejected. The update is under full CI validation. No target IDs, target records, canonical writes or production migration have been made.


## Publication-time reconciliation — Decision 128 (22 Dec 2026)

The maintainer-approved date-versus-datetime preservation rule is implemented at the legacy-capture layer, not as direct creation of a `timing_assertion`. The legacy `published_at` values are preserved with exact presence state and raw token provenance in `source.legacy_field_captures`, with date-versus-datetime kind retained from the exact source value. This is required by the earlier approved Decision 128: normalized publication time is claim-only and requires a `publication_time` claim, a linked `timing_assertion`, and exact source-version evidence links/locators. A legacy timestamp alone cannot manufacture that evidence chain. No midnight, timezone or precision is inferred; no timing assertion is created by this mapping row.


## Final design-candidate validation checkpoint — 22 Dec 2026

The complete proposal state at head `90c4b89090abbaa61f1daf7e5faff0cefd205bcc` passed:
- GitHub Actions push validation #3306: 93/93 steps.
- GitHub Actions PR validation #3307: 91/91 steps.
- GitLab backup #8421: success.
- The mapping-plan validator, mapping-field inventory verifier and pinned legacy-field census verifier all passed. The 28-family schema registry, source/incident raw-capture schemas, typed-reference resolver and synthetic acceptance checks passed.

Mapping proposal inventory:
- 50/50 templates have provisional target families and target fields.
- Zero blocked; zero confirmed; zero executed.
- 48 one-to-one mappings; two explicit variable one-to-many collection expansions; zero undetermined cardinalities.
- `documented_deaths` is raw-preserved only; the validator rejects count-cohort or person-level mapping within this plan.
- `published_at` is raw-preserved only pending Decision 128 claim/evidence lineage; no timing assertion is created.
- Source support labels are raw-preserved only; no evidence links are inferred.

This is the design-candidate inventory, not a confirmed migration map. All target IDs remain unallocated; no v2 target records or production store have been generated. All ten report candidates remain blocked, report acceptance NOT_RUN, migration gate BLOCKED and certification NOT_RUN. Production persistence, operation-level D/A/P non-mutation, authorization/revocation, rollback/replay/recovery, compatibility and independent migration certification remain open. The earlier Credis PASS does not cover all subsequent architecture and mapping changes; no new review request has been sent.


## Maintainer design decisions 7–10 — 22 December 2026

The maintainer has now approved the four previously outstanding design defaults, recorded in `P1-V2-MIGRATION-DECISION-LOG-2026-12-21.md`:

1. Source IDs: namespace `d1a7f67e-d01f-4f3a-ae4f-4d1809602ffc`; `src_` + UUIDv5 of the exact legacy `source_id` UTF-8 string. No trimming, normalization, URL canonicalization or URL deduplication.
2. Revision annotation IDs: namespace `6c400ff2-2e7d-4883-ada4-d7b78e7b95bb`; `rann_` + UUIDv5 of the compact, ordered, two-element UTF-8 JSON array `[legacy incident_id, legacy revision_id]`. No whitespace or Unicode normalization; index excluded from identity.
3. Revision preservation: one raw-preservation annotation candidate for each of all 375 source revision-history elements, including initial rows and nine separately crosswalked date corrections; original zero-based array position stored as `legacy_revision_index`. No semantic classification or P change is implied.
4. Creation provenance: v2 creation timestamp is the actual UTC migration-transaction commit time; creator is the authenticated migration principal. Legacy revision timestamps remain raw captures only.

**Closed:** four design-decision blockers. **Still prohibited:** production ID allocation, target-record generation, migration, canonical-ledger mutation, merge, schema freeze and release. These approvals do not change D=666, P=616 or A=NOT_COMPUTED.

Next bounded work: implement and test the deterministic derivation helper against exact UTF-8/JSON test vectors; then update the single outstanding-gates register and proceed to report acceptance, compatibility and production operational-safety evidence. Do not reopen Decisions 7–10 absent a concrete failing test or source contradiction.


## Current authoritative progress — 22 December 2026, after G1 identity/date proposal work

- Latest completed full validation before this proposal tranche: GitHub Actions #3380 PASS; GitLab backup #8466 SUCCESS. The preceding #3379 failure was isolated to the read-only migration source preflight; #3380 passed.
- New proposal tranche commit: `19d534867b7a8b243e706fba26b6bc31504cc584`.
- New full validation #3391 and GitLab backup #8474 are pending at this checkpoint; do not report them as passed until completed.
- Incident architecture: self-contained incident entity was already approved for proposal implementation. The crosswalk skeleton contains 291 unique legacy keys and zero target IDs.
- New ID-allocation recommendation: one-time opaque UUIDv4 allocation in a separately authorized all-or-nothing transaction, with exact committed manifest replay. The maintainer approved this design policy on 22 Dec; actual ID allocation remains separately gated and no IDs are allocated.
- Nine event-date corrections: the maintainer approved a design that models 18 timing assertions as nine initial/corrected supersession chains, leaving one active corrected event date per incident. All nine date pairs and P treatment are guarded by a read-only checker and synthetic tests added to CI. No count, P effective date, D/A/P metric or canonical source is changed.
- All 50 mapping templates remain PROVISIONAL; zero confirmed or executed. No schema freeze, production ID allocation, target generation, migration, merge or release is authorized.
- Pinned measures remain D=666; P=616 through Dec 21 (cumulative history PARTIAL); A=NOT_COMPUTED.


## Maintainer approvals and latest validation — 22 December 2026

- Maintainer approved the UUIDv4-plus-committed-manifest incident-ID allocation policy and the nine two-assertion event-date correction chains. Both approvals are design-only; actual ID allocation, target generation and production migration remain separately gated.
- Corrected the read-only preflight to distinguish approval in the migration review register from unchanged canonical source-register status. Added regression tests for the approved state, source-status mutation rejection and unapproved disposition rejection.
- Full GitHub Actions push validation #3412: PASS, 103 successful steps, zero failures, commit `98ba9f4b5cb4fce030a44ee1d48973a7b8f2fa38`.
- PR validation #3413: PASS. GitLab backup #8486: SUCCESS.
- D=666; P=616 through Dec 21 (cumulative history PARTIAL); A=NOT_COMPUTED. No canonical data or D/A/P values changed.


## Latest full validation — 22 December 2026

- GitHub Actions full push validation #3416 (run ID `51034678319`): **PASS, 100 successful steps, zero failures**, at head `b6d8c9f208dbd27a656a06804e5d3f688c7bbf98`.
- GitHub Actions PR validation #3417: **PASS**. GitLab backup #8489: **SUCCESS**.
- The full run includes the fail-closed incident-ID allocator tests and read-only dry run, source/identity crosswalk checks, 50 mapping pointer and cardinality checks, all nine event-date correction checks, 70 synthetic migration acceptance scenarios, ten blocked-report generation and validation, pinned source preflight and Black Square r3 browser/touch checks.
- The allocator dry run generated no IDs. The 291-row incident crosswalk still has zero target IDs. No target v2 records, production store, canonical mutation, D/A/P change, schema freeze, merge or migration execution occurred.
- All 50 mappings remain PROVISIONAL; zero CONFIRMED and zero EXECUTED. The schema registry and mapping DSL remain PROPOSED / NOT_FROZEN. G1–G7 remain open as recorded in the single outstanding-gates register; G2 is closed at the review-register-only boundary.
- D=666; P=616 through 21 December (cumulative history PARTIAL); A=NOT_COMPUTED.


## Breadcrumb — field mapping work consolidated, 22 December 2026

- The 50-row mapping disposition register is now at `fatality-ledger/P1-V2-FIELD-MAPPING-DISPOSITION-REGISTER-2026-12-22.md`. It lists every mapping ID, exact source pointer, candidate target pointer, role/cardinality, transformation family, semantic boundary and remaining acceptance gate. Use this as the working index; do not recreate the 50-row inventory.
- The legacy mapping plan remains `PROPOSED / NOT_RUN`; all 50 rows remain PROVISIONAL (44 field captures, two collection expansions, two expanded-record captures, two parent-array grouping assertions). No field-level mapping is approved or executed.
- LMAP-031/032 remain incident-level raw captures of the original nested `/sources/*/supports` paths. Both incident and source schemas permit support-label raw captures, but their path contexts differ. No dual-write is proposed; semantic ownership remains an explicit G1 question. Regression coverage now pins this current proposal and prevents accidental dual-writing. Do not repeat the schema inspection unless a new schema pin changes.
- The source-family `/supports` and `/supports/*` rows (LMAP-048/049) remain source-level raw captures. Support labels are not evidence references, claim-source links or source IDs.
- Exact raw-token capture for all 375 revision-history rows is already complete and pinned (3,000 presence-aware captures; 2,682 token digests; 318 absent revision_type values). Do not rerun that work absent source-pin or extractor changes. The raw-token helper is `scripts/p1_v2_raw_token_capture.py`; it is not yet run across all remaining incident/source mapping templates.
- The 866-row source identity crosswalk skeleton and 291-row incident identity crosswalk skeleton remain unallocated. Approved UUIDv5/UUIDv4 design policies are not authorization to allocate IDs.
- Source-version boundary: current source metadata does not prove an archived external content copy. The source mapping analysis proposes `current_version_id=null` and no `source_version` until verified content/copy evidence exists; this remains a proposal and must not be silently promoted.
- Latest code validation: full push #3422 PASS; PR validation #3423 PASS; GitLab backup #8493 SUCCESS at `ec2ad1f69c5170a51196562478e9d83e94f113aa`. Support-ownership regression test changes then passed PR validation #3430 and GitLab backup #8499 at `934a0419e4199d9e8694d38a4d7f2039e1fd3720`. The later disposition/readiness/checkpoint updates are documentation-only.
- D=666; P=616 through Dec 21 (cumulative history PARTIAL); A=NOT_COMPUTED. No canonical data or public output changed.
- Next bounded work: exact raw-token capture for incident/source templates; field-specific transformation fixtures; resolve embedded support-label ownership; formalize evidence/test/approval references for every proposed target. Then independent delta review. Do not repeat the 375-row revision capture, 70 synthetic acceptance scenarios, 50 pointer resolution, or Black Square r3 baseline unless inputs or contracts change.


## Latest verified capture and full validation — 22 December 2026

- Latest full GitHub Actions push validation #3452 (run ID `51039144685`): **PASS, 108 completed steps, zero failures**, head `9a7e3b7407a1d6880935904bc21d26120febfe7d`.
- PR validation #3453: **PASS**. GitLab backup #8514: **SUCCESS** at the same head.
- The incident/source capture runner was rerun with strict crosswalk source-pin, status, cardinality, order, identity and zero-allocation checks. It passed against the actual 291/866 source population.
- Latest capture artifact: `p1-v2-incident-source-raw-token-capture`, ID `17538832295`; JSON SHA-256 `923835fe51624e53ad2f78fc186cf16bf81b9df6a6546d860568884a23108638`.
- It records 16,357 exact token digests: 7,472 incident-context and 8,885 source-context captures. The source Git blob SHA-1 and whole-file SHA-256 both match the pinned source.
- Both identity crosswalk skeletons remain PROPOSED_NOT_ALLOCATED / NOT_RUN, with zero target IDs. No target v2 records, canonical mutation, D/A/P change, schema freeze, merge or production migration occurred.
- Continue from the 50-row disposition register and the no-repeat register below. The exact-token capture task is closed; do not rerun it absent source-pin, crosswalk or extractor changes.


## G1 target-write collision checkpoint — 22 December 2026

- New audit: `fatality-ledger/P1-V2-MAPPING-TARGET-WRITE-COLLISION-AUDIT-2026-12-22.md`. It identifies 17 same-value projection pairs between incident-nested and flattened revision/source families; 15 pairs share a target field, two support-label pairs target separate raw-capture collections.
- This is a semantic collision not caught by JSON Pointer resolution. No target writer can be confirmed until a canonical-source policy and no-write projection assertion role are defined.
- Recommendation is to use the flattened `revision` and `source` child-family views as the canonical target writers and convert incident-nested child rows to no-write provenance assertions, while retaining the original nested arrays as expansion/byte provenance. The maintainer has not yet approved this choice.
- The mapping schema correction (nullable approval for provisional targets, confirmed requires approval, cardinality/group/rule constraints, unmapped status/cardinality consistency) is implemented proposal-only. The 50-row synthetic provisional record-shape test is in CI.
- Latest completed full push #3466: PASS, 109 steps; PR #3467: PASS; GitLab backup #8521: SUCCESS at `2b1696f7c8c24f1225794777f6b01a4486295b61`.
- No mapping records or target records generated; no IDs allocated; no schema freeze, canonical change, D/A/P change, merge or migration.


## Canonical-writer decision implemented — 22 December 2026

Maintainer approval received for the projection policy. The proposal-only mapping plan now contains 16 projection groups with exactly one canonical writer each. Seventeen nested scalar/object rows are no-write source-projection assertions; LMAP-022/042 are no-write ordinal assertions against LMAP-041. LMAP-012/024 are expansion-only. Support labels are written only on expanded source records. Nested publication-time LMAP-027 is assertion-only against LMAP-044.

New validator: `scripts/check_p1_v2_mapping_projection_contract.py`; tests: `tests/test_p1_v2_mapping_projection_contract.py`. It checks 50-row coverage, 16 canonical writers, 19 assertion members, 2 expansions, 21 total no-field-write rows, 29 field writers, and rejects duplicate canonical writes or target pointers on assertion rows. Target-path verification resolves 29 actual writer paths; no-write rows are counted separately. Governance schema and 50-row synthetic schema tests were extended for these roles.

The first full push after implementation exposed one interaction with the existing publication-time guard: nested LMAP-027 still needed to be recognised as ASSERT_ONLY against LMAP-044. That guard was corrected and a focused regression test added. The corrected full validation is pending at this checkpoint.

This closes the projection collision decision and proposal-only implementation gate only. It does not approve any mapping row. All 50 remain PROVISIONAL. Remaining work: per-field semantic/evidence/test/approval package and source-version/claim lineage. No IDs allocated, no target records generated, no production migration, no canonical mutation, no D/A/P change, no PR merge.


## Approved source-version evidence rule — 22 December 2026

Maintainer approved: metadata-only legacy source objects retain `current_version_id=null`; no `source_version` is created until an exact archived copy/verified content snapshot is available with a verifiable locator, content digest and capture timestamp. A URL alone is insufficient. `claim_source_link` requires a real `source_version_id`; URLs and legacy `supports` labels never create evidence links. Legacy `published_at` remains raw metadata only.

The core schema now requires every proposed `source_version` to carry a non-null preserved-copy reference, non-empty digest and capture timestamp. The policy validator and focused regression tests enforce the rule. No source versions, claim links or target records were generated; all mappings remain PROVISIONAL.


The first run of the strengthened source-version schema correctly rejected legacy synthetic fixture payloads that had represented source versions with null preserved-copy references. Those fixtures were updated with explicitly synthetic, internally consistent artifact locators, 64-character digest placeholders and capture timestamps. These are test fixtures only, not evidence about real sources. The semantic outcomes remain unchanged; the corrected suite must pass before the policy gate is considered validated.


The policy validator now scans every evidence-model fixture pack for source-version records and verifies that each synthetic source version has a non-empty locator, 64-character digest, capture timestamp and matching version identifier. The first validation run identified 23 old synthetic records in the relationship/tranche-two packs; these and the 21 source-lineage fixture records have been updated with synthetic-only copy evidence. No production evidence was introduced.

The fixture-wide source-version evidence validator identified additional pre-existing synthetic source-version records in the core-evidence, incident-fact/claim, publication-time, source-assessment, source-observation and source-relationship/identity packs. They have been updated with synthetic-only preserved-copy references, digests and capture timestamps. This completes the fixture alignment with the approved evidence rule; no real source evidence or production records were created.


The fixture-wide validator now checks all 95 synthetic source-version instances across the evidence-model packs. Its negative test uses an isolated temporary fixture directory so it actually feeds a deliberately missing copy reference to the validator rather than mutating an in-memory object that the file-based scanner does not read.


## Target-specific transformation catalog prepared — 22 December 2026

Created `fatality-ledger/config/p1-v2-target-transformation-specification-catalog-0.1.0-proposed.json` with one bounded candidate specification for each of the 29 canonical field writers. Each row carries the exact source/target pointer, operation, deterministic/pure declaration, three-state presence policy, pinned test references and pinned source/raw-capture evidence references. The 21 assertion/expansion/grouping rows are deliberately excluded from field writers. The catalog validator rejects missing/extra rows, pointer drift, missing tests/evidence, any approval claim or execution/target generation claim.

The catalog is a proposal and evidence index, not an executed migration or approval. All 50 mapping rows remain PROVISIONAL. LMAP-003 remains a date-only candidate with no time/timezone inference; LMAP-025 identity derivation remains separately gated from allocation; no incident/source/annotation IDs or target records were generated.

## 22 December 2026 — transformation semantic review closed; next gates isolated

This entry supersedes the earlier "next bounded task" wording above where it says to prepare the 29-row catalog or request its first semantic review.

- Candidate transformation catalog: `fatality-ledger/config/p1-v2-target-transformation-specification-catalog-0.1.0-proposed.json`, exact reviewed snapshot `56dd21cdd7d42fdbd4ae31bd346e8a68f264b1d4`.
- Structural catalog checks: 29/29 canonical field writers covered; 21 assertion/expansion/grouping rows excluded from field writes; all 29 target paths resolve; plan alignment and source pin checks pass. Full push #3499 and PR validation #3500 passed.
- Independent semantic review: Credis returned PASS for the bounded 29-row catalog review, as reported by the maintainer. The scope and limitations are recorded in PR #384 comment #7949773972. Do not repeat this review for the same snapshot.
- LMAP-003 received explicit reviewer attention: retain the date-only source value; infer no time or timezone; do not create a semantic timing assertion without the required evidence lineage.
- All 50 mapping templates remain PROVISIONAL / NOT_APPROVED / NOT_RUN. The semantic PASS is not per-field maintainer approval, schema freeze, ID-allocation authorization, target-record-generation authorization, migration authorization, merge approval or release certification.
- Existing no-repeat evidence remains closed: pinned 291-incident / 866-source raw-token capture; 375-row revision capture; 70 synthetic migration scenarios; 50 pointer/cardinality checks; projection-collision contract; source-version evidence policy; and Black Square r3 baseline. Re-run only if a relevant input, implementation or acceptance contract changes.
- Immediate G1 work now narrows to: (1) obtain explicit maintainer approval or rejection for each of the 29 canonical writers; (2) finish any target-construction fixture/runner gaps without creating production records; (3) resolve actual source-version/claim-source lineage only for independently preserved external content. Metadata-only sources remain versionless. No source version or claim link may be fabricated from a URL or legacy supports label.
- G3 remains blocked until an authorized target-output dry run exists; then execute report-specific acceptance against that exact output. G4 requires Ladder and Black Square v2 consumer tests against exact proposed output. G5 requires isolated production-like persistence, authorization/revocation, rollback/replay and backup/restore evidence. G7 requires independent migration certification and separate explicit authority.
- D=666; P=616 through 21 December (cumulative history PARTIAL); A=NOT_COMPUTED. These measures remain separate and unchanged.
- No IDs allocated, no target records generated, no canonical ledger mutation, no public output change, no schema freeze, no migration, no merge or release.

No-repeat instruction: the semantic review is now closed for the exact catalog snapshot above. Do not ask Credis to repeat it. If a material change is made to any of the 29 transformations, prepare a delta-only review package containing only changed rows and affected contracts.

## G1 evidence-reference hardening — 22 December 2026

- Strengthened `scripts/check_p1_v2_target_transformation_catalog.py` so a non-empty locator string is no longer sufficient evidence.
- Test references must now be `git_commit` locators with a full 40-character lowercase commit SHA and repository-relative path.
- Source evidence commit references must match the catalog's exact pinned legacy source commit. URL-only evidence is rejected because a URL does not establish a preserved content version.
- CI artifact evidence must carry an immutable GitHub Actions artifact ID and a 64-character SHA-256 content digest.
- Added negative tests for malformed test pins, URL-only evidence, and malformed artifact digests. This is a proposal-only validator/test change; it creates no source versions, claim-source links, target records or IDs.
- Commits: validator hardening `0edbf7a43da31f46bd0d74413c3647c67466be94`; test additions `27254880ef6f32baf72bc25f31a3b9b23c8b120f`; initialization correction `288e9d68e98c821d9c343527877e0103188d012d`.
- Validation is pending for head `288e9d68e98c821d9c343527877e0103188d012d`. Do not treat this change as PASS until the push and PR workflows complete successfully.
- This closes a reference-format weakness only. It does not prove that every cited commit/path exists, that an external source has been preserved, or that any mapping is approved. Those require the pinned artifacts, actual source-version evidence where available, and explicit maintainer decisions.

### Evidence-reference negative control extension

- Added one further negative test proving that a source-evidence commit different from the pinned legacy source commit is rejected (`TSC-017`).
- Latest code/test head: `7e91edb0dd959a60060a3c3e5f205e01c8f3f878`.
- The workflow lookup has not yet returned a run for this latest head. Validation status remains PENDING; no PASS is claimed.


## Maintainer approval of all 29 canonical writers — 22 December 2026

- Explicit maintainer approval received for all 29 canonical field-writing mappings.
- Durable approval evidence: PR #384 comment `7949913111`.
- Catalog row-by-row approval recorded with `MAINTAINER_APPROVED` and `PR-384-comment-7949913111` on every writer. The 21 no-write assertion/expansion/grouping rows remain excluded from field writes.
- Catalog validator and tests updated to require the exact PR approval evidence, all 29 row-level approval references, and continued non-execution. Missing/fabricated approval refs fail validation.
- Commits: catalog approval `739f9ba8800da09df6559756801c0941db76665f`; validator `4b6c25d235e2030ef5fb96741a2654fc809316c8`; tests `482bfe514becc9ed642c07e9ea0f769df924205d`.
- G1 field-approval subgate is CLOSED. Overall G1 remains OPEN for target construction/evidence lineage and schema/DSL gates. ID allocation, source-version/claim-link creation and target generation remain separately unauthorized. No production data, IDs or D/A/P values changed.


## Explicit production-migration authorization received — 22 December 2026

- The maintainer explicitly authorized incident-ID allocation, evidence-qualified source-version and claim-source-link creation, target-record generation, and writes to the new v2 ledger. Durable PR record: comment 7950011818.
- This supersedes prior statements that these actions were separately unauthorized. It does not waive technical acceptance gates or authorize merge, public export changes, publication or release.
- The 29 canonical field writers remain MAINTAINER_APPROVED; the 21 no-write rows remain non-writers. Latest branch head at authorization recording: `c849365206518c3aa4489bf4e2467db67ca87f16`. Push validation runs 51051646834 (GitLab backup) and 51051646874 (ledger validation), plus PR validation run 51051653708, completed successfully at the authorization-recording head.
- Execution is not yet performed. The only available allocator writes a new crosswalk manifest; it is not wired to a dispatchable migration execution workflow in the current connected GitHub interface. The append-only SQLite and publication components explicitly identify as synthetic contract prototypes, not production storage adapters. The transformation catalog validator is read-only and requires every row to remain `execution_status=NOT_RUN`; target schemas remain PROPOSED and the transformation DSL remains NOT_FROZEN.
- First execution stage, once a controlled runner is available: run the approved allocator against the pinned 291-row skeleton, with the PR authorization comment as `authorization_ref`, authenticated maintainer identity and timezone-aware authorization timestamp; verify all 291 unique `inc_` UUIDv4 values; commit the immutable replay manifest as a new artifact without overwriting the skeleton. Do not allocate source/revision IDs or create target records in this step.
- Stop condition: do not create source versions without an exact preserved copy, locator, digest and capture timestamp; do not create claim-source links without a real source-version ID; do not write target records until target-specific construction fixtures, schema/DSL freeze, whole-dataset validation and production storage/authorization/recovery gates pass.
- D=666; P=616 through 21 December (cumulative history PARTIAL); A=NOT_COMPUTED. No IDs allocated, no target records generated, no production ledger write, no canonical data mutation, no D/A/P change.


## 291 incident IDs allocated — 22 December 2026

- Guarded allocation workflow run 51052462057 completed SUCCESS. It verified the exact maintainer authorization comment 7950011818 and the pinned 291-row source skeleton before allocation.
- Committed immutable manifest: `fatality-ledger/p1-audit/INCIDENT-IDENTITY-CROSSWALK-ALLOCATED-2026-12-22.json`; manifest blob SHA: `5dbff22ab2ebdb806b6215b75b697052b4dc3ee0`; allocation commit: `9d3c29414ca8fcd6d64bb13a39fd6e0b565b18a3`.
- Verified 291/291 unique valid `inc_` UUIDv4 values, exact source pin, row order and legacy identity preservation, timezone-aware transaction metadata, explicit authorization reference and immutable replay rule. Original unallocated skeleton remains unchanged. Do not regenerate; reuse this exact manifest.
- Added CI validation and negative tests for the allocated manifest. Full push validation #3540: PASS, 117/117 steps; PR validation #3541: PASS; GitLab backup #8564: SUCCESS at code/document head `77f1ffd9f07cc6d9ed94ce1bb9f9792ab402d250`.
- This closes incident entity ID allocation only. No target records, source versions, claim-source links, revision annotations, source IDs, production storage writes, canonical ledger changes, public export changes or D/A/P changes were made.
- D=666; P=616 through 21 December (cumulative history PARTIAL); A=NOT_COMPUTED.


## All v2 identity classes allocated — 22 December 2026

The maintainer's explicit authorization now covers all v2 identity classes needed by the approved 29 field writers. The following immutable manifests are committed and must be reused exactly; no IDs may be regenerated:

- Incident entity IDs: 291/291 unique `inc_` UUIDv4; manifest blob `5dbff22ab2ebdb806b6215b75b697052b4dc3ee0`; allocation workflow run 51052462057.
- Source IDs: 866/866 unique deterministic `src_` UUIDv5 from exact legacy source_id strings; manifest blob `fcfa21ed407265efaa8d8d87399fa494ffd965da`; allocation workflow run 51053882698.
- Revision-annotation IDs: 375/375 unique deterministic `rann_` UUIDv5 from compact ordered UTF-8 JSON identity pairs; manifest blob `07caf64b3be30c4ad961408d1773f89e37e8c776`; same atomic workflow run 51053882698.
- Legacy-mapping IDs: 1,732/1,732 unique `lmap_` UUIDv4, comprising 866 LMAP-043 `/notes` occurrences and 866 LMAP-046 `/source_id` occurrences; manifest blob `eba686764e4c60a659946b98e9c9997b1a0db71e`; allocation workflow run 51054844714.

The source/revision identity workflow verified all 866 source rows against the pinned source snapshot, all 375 revision identity pairs, the 57 repeated URL values without deduplication, and joins to incident IDs. The legacy-mapping ID manifest is keyed by the exact tuple `(canonical_mapping_plan_id, legacy_source_id, source_field_path)`. Each allocation is all-or-nothing with a committed replay rule.

Identity allocation is complete. Record construction is not. No incident, source, revision_annotation or legacy_mapping records have yet been generated; no source_version records or claim_source_links have been created; no target records have been written to a production store; no canonical ledger, public export or D/A/P value has changed. LMAP-003 remains a date-only candidate capture: do not create a timing_assertion, infer a time, or infer a timezone. No source-version or claim-source link may be created without exact preserved content, locator, digest and capture timestamp.

The remaining blockers are target-specific construction/lineage acceptance, schema and transformation DSL freeze, ten-report acceptance against generated candidate output, v2 consumer compatibility, production persistence and operational-safety acceptance, and independent final certification. D=666; P=616 through 21 December (cumulative history PARTIAL); A=NOT_COMPUTED.


## Candidate record generation PASS — 22 December 2026

- Staging-only workflow run 51056445864 completed SUCCESS. Exact pinned raw-token capture and all four committed identity manifests were used.
- Candidate artifact: `p1-v2-candidate-record-sets-2026-12-22`, artifact ID `17546091536`, SHA-256 `d8f3d09eb57cd1f13d64709d124ae478a4e55215115af1c7b44408108144021b`, retained until 21 January 2027.
- Proposed-schema validation PASS; cross-record identity validation PASS; candidate acceptance tests 8/8 PASS.
- Candidate population: 291 incident records, 866 source records, 375 revision_annotation records, 1,732 legacy_mapping records; 3,264 total.
- All 866 source.current_version_id values are null. Zero source_version records, zero claim_source_links, zero timing_assertions. LMAP-003 is preserved as a date-only raw capture; no time or timezone is inferred.
- State remains `CANDIDATE_ONLY_NOT_PRODUCTION`. No production store, canonical ledger or public export was changed. D=666; P=616 through 21 Dec (history PARTIAL); A=NOT_COMPUTED.
- This passes candidate construction and proposed-schema validation only. It does not freeze schemas/DSL or satisfy ten-report acceptance, consumer compatibility, production persistence/authorization/revocation/rollback/replay/restore, or independent certification.


## Latest full validation and candidate/report checkpoint — 22 December 2026

Code head: `31b082e6ed157c2df707b0df452302cd003c07e5`.

- Full push validation #3598: SUCCESS (117 workflow steps; no failures).
- PR validation #3597: SUCCESS (119/119 steps).
- GitLab backup #8605: SUCCESS.
- Staging candidate + ten-report workflow #5 (run 51057381389): SUCCESS. Proposed-schema validation and cross-record identity validation PASS; candidate acceptance 8/8 PASS; ten-report set structural validator PASS.
- Candidate/report bundle artifact ID `17546641175`, SHA-256 `0128e5e019735b18d58fde4d1d6a5e0867308a0314f3ea9100e984b70a0f18e8`, expires 21 January 2027. It contains the 3,264 candidate records and ten blocked reports (844 rows).
- All ten report acceptance states remain NOT_RUN, all production target_refs remain empty, and the migration gate remains BLOCKED. Candidate records are not production output.

All four identity classes remain allocated and immutable: 291 incident, 866 source, 375 revision-annotation, and 1,732 legacy-mapping IDs. No source_version records or claim_source_links were created; no timing_assertions were generated. All source current_version_id values are null. No production data, canonical ledger or public export changed. D=666; P=616 through 21 Dec (cumulative history PARTIAL); A=NOT_COMPUTED.

Remaining gates: bounded independent delta review of candidate generation/report integration (do not repeat the accepted 29-mapping review); schema and transformation DSL freeze; report-specific acceptance against the candidate output; Ladder and Black Square v2 feed/data-contract and browser/touch compatibility; production persistence and operational safeguards (append-only, authorization/revocation, rollback/replay, backup/restore/recovery); final independent certification. PR #384 remains draft and unmerged.


## Current authoritative execution state — 22 December 2026, 14:35 Kyiv

This section supersedes earlier historical status statements in this file where they conflict. Historical entries below are retained as an audit trail.

- Maintainer approval of all 29 canonical field writers: CLOSED (PR #384 comment 7949913111). The 21 no-write rows remain non-writers.
- Explicit authorization for v2 identity allocation, candidate/target construction and production-ledger writes: RECORDED (PR #384 comment 7950011818), subject to all technical gates and with no D/A/P, canonical-source, public-export, merge or release mutation authorized.
- All four immutable identity manifests allocated and committed: 291 incident IDs; 866 source IDs; 375 revision-annotation IDs; 1,732 legacy-mapping occurrence IDs. Reuse exact manifests; never regenerate.
- Staging candidate generation: PASS, 3,264 records (291/866/375/1,732), proposed-schema and cross-record identity validation PASS, candidate tests 8/8. Bundle artifact ID 17546641175, SHA-256 0128e5e019735b18d58fde4d1d6a5e0867308a0314f3ea9100e984b70a0f18e8 (workflow run 51057381389).
- Ten reports: 10/10 generated and structurally validated, 844 rows. They remain BLOCKED / acceptance NOT_RUN; production target_refs are empty. The report generator has not performed report-specific acceptance against production output.
- Full push validation at code head 6410d5eca7cbcae9dc52303f1a9bdd9699096afa: run #3600 SUCCESS, 117/117 steps. GitLab backup #8606 SUCCESS. PR validation #3599 was cancelled by a later branch update; do not claim it passed at this head. Previous PR validation #3597 passed at 31b082e6ed157c2df707b0df452302cd003c07e5.
- Current main advanced to 5e7588083c34ae48831df5aaf4e765cb3e5ee69e; its incidents.json blob remains d3d14459599ef778f5c869629a47695444918567 and CSV blob remains 6ae7bc4ba7110af650bd4f1d4d14dd75fb93fec9, identical to the pinned source. No new IDs are required for the current migration snapshot.
- Bounded independent delta review of candidate generation/report integration has been requested from Credis by email; awaiting response. Do not repeat the already accepted 29-mapping review or prior A–D review.

Still open: schema/DSL freeze; source-version and claim-source lineage only where exact preserved content, locator, digest and capture timestamp exist (currently zero source versions and zero claim-source links); report-specific acceptance against a valid dry-run output; Ladder v2 and Black Square v2 feed/data-contract/browser/touch compatibility; production storage adapter and whole-dataset graph resolution; production authorization/revocation, append-only, rollback/replay, backup/restore and recovery acceptance; final independent migration certification. The connected repository tooling currently provides CI and artifacts, not a production storage adapter. No production ledger write has occurred.

Invariants unchanged: D=666; P=616 through 21 Dec (cumulative history PARTIAL); A=NOT_COMPUTED. No injuries, person-level allocation, unsupported timing assertions, fabricated source versions or links, canonical ledger mutation, public export change, merge or release.

## Candidate bundle staging-transaction and final CI update — 22 December 2026

Latest code/test head: `8e10bbc93df850f627d1ee9a336291df8d2d576b`.

- Candidate workflow #6 / run 51058444522: SUCCESS (17/17 steps), including candidate generation, ten-report integration, and a new actual-bundle append-only SQLite staging transaction test.
- The staging transaction test used a temporary CI-runner database and explicitly synthetic gate/authorization values. It verified prepare-without-exposure, commit, artifact digest, append-only event hash chain, close/reopen recovery, and UPDATE/DELETE rejection. This is not production persistence or real authorization/revocation acceptance.
- Full push validation #3609: SUCCESS (117/117); PR validation #3608: SUCCESS (119/119); GitLab backup #8612: SUCCESS.
- Latest candidate/report artifact ID `17547750707`, SHA-256 `ca73fd7cb6245653c0716fbdd7f36675d065b196bc13343d6b3f5162bca0524e`, expires 21 January 2027.
- The internal delta record is updated at `fatality-ledger/p1-audit/INDEPENDENT-REVIEW-CANDIDATE-CONSTRUCTION-DELTA-2026-12-22.md`. No second Credis review is requested; the prior post-PASS PASS remains accepted. The record separates genuinely new candidate-generation work from material already reviewed.

All candidate records remain staging-only. Ten report-specific acceptance states remain NOT_RUN; migration gate remains BLOCKED; production target_refs remain empty. No source_version, claim_source_link or timing_assertion was created; no production/canonical/public data changed. D=666; P=616 through 21 Dec (history PARTIAL); A=NOT_COMPUTED. Report-specific acceptance, current-source delta identities and candidate refresh, Ladder/Black Square v2 compatibility, real production persistence and operational safeguards, and final certification remain open. The schema/DSL freeze is closed. PR #384 remains draft and unmerged.

## Record-level candidate append-only staging acceptance — 22 December 2026

Candidate workflow #7 (run 51059340655) passed, including the new record-level integration test. The test appended all 3,264 candidate records (291 incident, 866 source, 375 revision_annotation, 1,732 legacy_mapping) in one transaction to a temporary isolated SQLite append-only store; verified the 3,264-event hash chain, replay counts, SQLite integrity and WAL checkpoint; retried the entire batch idempotently without duplicate events; and reopened the database to verify the same replay snapshot digest. A recursive scan confirmed that candidate payloads contain no direct D/A/P measure fields. The append-only prototype now applies the D/A/P operation guard to incident records as well.

Both staging tests passed: bundle publication transaction/reopen (1/1) and record-level append/replay/reopen (1/1). Candidate workflow artifact ID 17548180441, SHA-256 b06a98801e74835c9274354136f3c3ff799002b67ddf2b64260e2d7137c0ac8f, expires 21 January 2027. Workflow run: https://github.com/abdymok/40/actions/runs/51059340655.

This is synthetic staging evidence only. The SQLite database was temporary to the CI runner; no production adapter or real authorization/revocation service was used. It does not close G5. Ten report-specific acceptance states remain NOT_RUN, production target_refs remain empty, and no production write or D/A/P mutation occurred. No second Credis review is requested; the accepted post-PASS PASS remains on file.

## Shared infrastructure JSON Schema validation PASS — 22 December 2026

A dedicated executable JSON Schema validator has been added for the three Decision 157 shared infrastructure record families: `issue_event`, `vocabulary_entry`, and `vocabulary_release_manifest`. It is distinct from the prior semantic fixture runner.

- 21 fixtures inspected; 136 records checked (42 issue_event, 74 vocabulary_entry, 20 vocabulary_release_manifest).
- 44 records in expected-PASS fixtures across all three record families; zero schema errors. Two schema-invalid records in negative fixtures were rejected as expected.
- Validator read-only; no vocabulary registry mutation. Schema status remains `PROPOSED_NOT_FROZEN`.
- Full push validation #3636: SUCCESS (119/119); PR validation #3635: SUCCESS (121/121); GitLab backup #8629: SUCCESS at code head `bc61dd9b393d60920e9eaa9a8482dceb647f48ea`.

This closes the missing executable JSON Schema check for the three shared infrastructure families. Storage-level append-only proof for issue_event/vocabulary tables remains OPEN; the separate candidate-artifact SQLite transaction test does not close that gate. No second Credis review is requested; the prior post-PASS PASS remains accepted.

## Decision 157 issue/vocabulary append-only staging acceptance — 22 December 2026

PR validation #3650 (run 51061081993) passed 121/121 at `154d1034f11ac2eae4ec25d2df4d21ee9a9c0f7c`. The dedicated temporary SQLite prototype test passed 2/2 tests using actual issue_event, vocabulary_entry and vocabulary_release_manifest fixture records. It validates proposed schemas; append-only UPDATE/DELETE triggers; vocabulary supersession and release membership; content digests; active event-kind membership; contiguous issue-event predecessor chains; close/reopen recovery; and atomic release-bundle behavior. An intentionally invalid event chain caused the complete bundle transaction to roll back with zero rows.

This is synthetic staging evidence only. No production registry/storage, authorization/revocation, whole-production graph resolution or production backup/restore/recovery was tested. Schemas remain PROPOSED_NOT_FROZEN; no production registry or ledger mutation occurred. G5 remains OPEN.
## Source-content preservation inventory — 22 December 2026

A read-only inspection of the pinned canonical source snapshot (`e2b1390884c56db3f3708ede7a8ff8482d1af8f6`, `fatality-ledger/incidents.json`, blob `d3d14459599ef778f5c869629a47695444918567`) found 291 incidents and 866 source references. All 866 source references have a URL; none contains embedded source content or a preserved body/snapshot field. The current legacy source objects carry metadata only (`source_id`, publisher, type, publication timestamp, URL, support labels and notes).

Therefore no source_version or claim_source_link can be responsibly constructed from the current legacy objects alone. A URL is a locator, not a preserved content version. Do not generate hashes for fetched pages and represent them as historical originals without a defensible capture date, content provenance and preservation policy. Preserve metadata-only sources as versionless until exact content can be lawfully and reproducibly captured; create claim-source links only after a valid source_version exists. This is an explicit G1 blocker, not a missing script step.

## Issue-event/vocabulary append-only prototype PASS — 22 December 2026

At code/test head `d74ff0daa04ffb7fd8e5757b406e90c1312b641c`, the new type-aware SQLite prototype test passed. It validated schema-conformant issue_event, vocabulary_entry and vocabulary_release_manifest records; inserted five entries, a digest-verified release and four hash-verified events; tested a superseding vocabulary entry as a new immutable row and a second release; verified active vocabulary membership, contiguous event chain, digests and reopen recovery; and confirmed UPDATE/DELETE rejection on all three tables plus rejection of duplicate codes, bad manifest digests and unknown release references.

Push validation #3657 passed (122 steps), PR validation #3658 passed, and GitLab backup #8644 succeeded. This is an isolated temporary SQLite prototype, not production storage. The shared-infrastructure schema validator also passes: 136 records across 21 fixtures, 44 expected-PASS records with zero errors, two expected negative schema rejects. Schemas remain PROPOSED_NOT_FROZEN.

Remaining: production persistence and real authorization/revocation, rollback/replay and backup/restore acceptance; schema/DSL freeze; ten-report acceptance; Ladder/Black Square v2 compatibility; final certification. No second Credis review is requested; prior PASS remains accepted. PR #384 remains draft/unmerged.


## Schema/DSL freeze — approved and applied

Freeze decision `P1-V2-FREEZE-2026-12-22-01` was explicitly approved by the maintainer in PR #384 comment 7951850964 on 22 December 2026. The freeze manifest is `fatality-ledger/p1-audit/P1-V2-FREEZE-2026-12-22-01.json` (status FROZEN). It pins the nine schema blobs, the frozen registry blob, the frozen transformation-catalog blob, and the RFC8785-JCS-SHA256-v1 digest implementation. Registry and catalog governance status are both FROZEN. No schema paths, schema IDs or schema semantics changed during the freeze. The 29 canonical field writers remain approved; execution remains NOT_RUN. The freeze closes the schema/DSL contract gate only; report acceptance, source lineage, delta identities, candidate refresh, consumer compatibility, production persistence and final certification remain separate gates.


## Current-main source refresh — 24 December 2026

The canonical source has advanced beyond the last P1 v2 candidate snapshot. The new read-only refresh report is `fatality-ledger/p1-audit/MIGRATION-SOURCE-REFRESH-REPORT-2026-12-24.md`.

- Current `main`: `1f923e6e9075feaae265ec09a99124bdf2578ceb` (merge of chronology PR #404).
- `incidents.json` blob: `a05f70a40ec30c855bd0d21da4b124b1937209c5`; 307 incidents / D=697.
- `reported-fatalities.csv` blob: `75d64fbe22e8b792f56b365cdf75babc9e5331a6`; 307 rows / D=697; JSON and CSV incident-ID sets match exactly.
- Current source graph: 903 source references and 396 revision rows. Relative to the last P1 v2 candidate source (291 / D=666 / 866 / 375), all prior incident, source and revision IDs are preserved; the delta is +16 incidents, +31 D, +37 sources and +21 revisions.
- The 21 new revision rows are explicitly typed (19 `fatality_count`, two `scope_classification`) and have non-null legacy `ledger_effective_at`. The existing 318-row implicit revision map and 61-row null-date map remain unchanged and match the older revision rows.
- All 37 new sources are metadata-only. No preserved source bodies/snapshots exist, so no source_version or claim_source_link may be fabricated.
- P is now ≥640 through 23 December: P616→624 (Stage 394), 624→626 (Stage 395), 626→634 (Stage 396), 634→640 (Stage 398). The previous P609→P616 bridge remains valid.
- A remains NOT_COMPUTED. The 690 arithmetic from legacy broad scope classifications is not v2 A; all 697 deaths remain unallocated in the v2 model until explicit approved quantity allocations exist.

The existing immutable identity manifests and exact authorization controls are pinned to the earlier 291/866/375/1,732 source snapshot. Do not regenerate or reuse them for the new delta. A new exact source-pinned authorization and all-or-nothing delta allocation controls are required for 16 incident IDs, 37 source IDs, 21 revision IDs and 74 additional source-mapping occurrences. The existing 3,264-record candidate bundle is stale for current main.

The schema/DSL freeze is already approved and applied as `P1-V2-FREEZE-2026-12-22-01` (maintainer comment 7951850964; freeze manifest status FROZEN). The outstanding source-delta identity authorization is separate. No freeze, new ID allocation, candidate regeneration, production write, canonical data mutation, D/A/P change, merge, public export or release has occurred. Stop before these actions until the new source-pinned delta authorization and remaining technical gates are satisfied; the schema/DSL freeze is already approved and closed.


## 24 December report refresh and validation checkpoint

The 24 December current-main delta has now been appended to all ten report documents (Reports 1–10). Supporting row-level artifacts are:

- `fatality-ledger/p1-audit/P1-V2-SOURCE-DELTA-2026-12-24.csv` — 37 new metadata-only source references.
- `fatality-ledger/p1-audit/P1-V2-REVISION-DELTA-2026-12-24.csv` — 21 new explicitly typed, non-null-effective-date revision rows.
- `fatality-ledger/p1-audit/P1-P-CHECKPOINT-SUPPLEMENT-616-640-2026-12-24.csv` — four later P transitions, 616→624→626→634→640.
- `fatality-ledger/p1-audit/MIGRATION-SOURCE-REFRESH-REPORT-2026-12-24.md` — exact current source pin and delta analysis.

Latest PR validation at code head `540105abd295a129a7467a87d59b3cce4c0ee54c`: GitHub Actions run #3921 / 51527900958 completed SUCCESS. The workflow had 120 steps: 65 passed, 55 migration-specific steps were skipped, and zero steps failed. In particular, the ten-report acceptance, P inventory regression, delayed-death/exception checks, source-pin capture, migration preflight, 70-scenario execution, candidate report generation and consumer browser tests were skipped by workflow conditions. This is a successful structural/PR validation run, not migration acceptance or certification.

The 3,264-record candidate bundle and all four immutable identity manifests still pin the older 291/866/375/1,732 source snapshot. No delta identities or new candidate records have been generated. A new exact source-pinned authorization is required for the 307/903/396 current source. The schema/DSL freeze is already approved and applied as `P1-V2-FREEZE-2026-12-22-01` (maintainer comment 7951850964; freeze manifest status FROZEN). A remains NOT_COMPUTED; no production write, canonical mutation, D/A/P change, merge or release occurred.
