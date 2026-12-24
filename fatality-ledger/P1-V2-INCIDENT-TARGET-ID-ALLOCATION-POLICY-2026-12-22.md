# P1 v2 incident target-ID allocation policy — proposal — 22 December 2026

Status: DESIGN POLICY APPROVED 2026-12-22 / NOT ALLOCATED
Scope: proposal branch PR #384 only
Pinned source: `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`
Pinned source file: `fatality-ledger/incidents.json`
Legacy incident census: 291 unique keys

## Recommendation

Use opaque UUIDv4 incident IDs allocated once in a separately authorized allocation transaction, then persist the complete 291-row allocation manifest in the incident identity crosswalk. The allocation transaction must be all-or-nothing: either all 291 IDs are assigned and the manifest is committed, or none are.

Do not derive `incident_entity_id` from the legacy `incident_id`, a slug, a date, a location, a source URL, or a row ordinal. Do not reuse legacy IDs as v2 IDs. This avoids encoding mutable or semantically loaded legacy labels into the primary key and avoids making record order part of identity.

## Determinism and replay

UUIDv4 values are opaque and need not be recomputed from legacy data. Determinism is supplied by the committed allocation manifest:

1. Verify the exact pinned source commit, file blob, 291-row census and 291 unique legacy keys.
2. Generate 291 UUIDv4 values using a cryptographically secure random generator in the authorized allocation transaction.
3. Validate prefix/pattern, uniqueness, exact one-to-one coverage and absence of pre-existing assignments.
4. Write all values to the pinned crosswalk in one atomic commit; record allocator version, transaction ID, UTC creation time and authenticated principal.
5. Every retry/replay reads the committed manifest and reuses its exact IDs. It must never generate replacements for rows already assigned.
6. If allocation fails before commit, discard the uncommitted set and retry only under the same authorization. If a committed manifest is incomplete or inconsistent, fail closed; do not patch it silently.

Thus the allocation is reproducible from the persisted manifest and transaction provenance, without pretending that the random UUID values can be regenerated from legacy strings.

## Hard gates

- This policy is not approved by the earlier architecture decision; that decision approved the self-contained incident entity architecture, not the exact ID-allocation mechanism.
- No IDs are allocated by this document, the crosswalk skeleton, CI, tests or report builders.
- No production records, canonical ledger, D/A/P values, public exports or downstream feeds are changed.
- Allocation requires a separate explicit maintainer authorization after schema and field-mapping approval.
- The source crosswalk remains 291/291 legacy keys with null target IDs until that authorization.
- Allocation must not create person-level fatality records or infer merges/splits.

## Decision requested later

Approve or reject the one-time UUIDv4-plus-committed-manifest policy as the incident primary-ID allocation method. Until then, `target_incident_entity_id` remains null and allocation status remains `PENDING_SEPARATE_AUTHORIZATION`.

## Maintainer approval — 22 December 2026

Approved by the maintainer in the project conversation on 22 December 2026.

- APPROVED: one-time opaque UUIDv4 incident primary-ID allocation policy, with a single all-or-nothing allocation transaction and a committed 291-row manifest used for every replay.
- APPROVED: two-assertion event-time supersession chain for each of the nine audited date corrections (18 planned assertions; nine active corrected dates).
- This approves the design policies only. It does not authorize allocating IDs, generating target records, running a migration, modifying canonical data, changing D/A/P, freezing schemas, merging PR #384, or publishing.
- Incident ID allocation remains separately gated pending explicit execution authorization and completion of schema/field-mapping approval.
- Timing assertion IDs and target records remain ungenerated pending the same downstream construction and execution gates.
