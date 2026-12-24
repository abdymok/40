# P1 v2 Incident Identity Architecture — Decision Recommendation — 2026-12-22

Status: MAINTAINER APPROVED ARCHITECTURE / PROPOSAL IMPLEMENTATION IN PROGRESS / NOT PRODUCTION AUTHORIZATION
Applies to: PR #384 proposal branch
Source identity pin: `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`
Current registry pin: `282645b35ab552524dba3e5c16f6c6683c7c6ebf`

## Recommendation

Adopt the **self-contained incident entity** architecture as the preferred design, subject to explicit maintainer approval.

Add a proposed `incident` ledger record family with a stable v2 primary ID, and include all 291 incident entities in the whole-dataset reference graph. Preserve each legacy `incident_id` exactly as a unique, immutable external key in a lossless identity crosswalk; do not use the legacy string as the v2 primary ID and do not derive, merge, split, or otherwise infer identity.

This is the smaller semantic change to the existing model: typed references already say `record_type: incident`, and the resolver already expects typed references to resolve against registered record families. A first-class incident record makes those references truthful and resolvable by the same schema-driven graph rules used for other record families.

## Why this is preferred

1. **Reference integrity:** `claim.subject_ref` and predecessor/successor incident references resolve to actual, typed records in the same pinned dataset. No special external-reference exception is needed for the central entity.
2. **One identity authority:** the incident entity is the canonical v2 identity anchor; a separate manifest does not become a parallel identity registry whose completeness must be reconciled with the ledger.
3. **Auditability:** the legacy-to-v2 crosswalk can preserve all 291 source IDs, source pins, presence states and explicit mapping dispositions without pretending that a legacy identifier is already a v2 ID.
4. **Future operations:** identity decisions, claims, timing assertions, count cohorts and scope records can all refer to one stable incident entity. Merge/split decisions remain explicit append-only identity decisions; they do not rewrite historical records.
5. **Fail-closed behavior:** a missing incident entity, duplicate legacy key, unresolved reference, or incomplete crosswalk is a hard validation failure/blocker.

## Why not external identity anchors

The external-anchor option avoids adding a ledger schema, but it requires a second identity namespace and a separate pinned manifest, plus special reference semantics and completeness rules. It also requires changing or qualifying the existing `record_type: incident` references so they no longer imply an ordinary ledger record. That creates more bespoke machinery and a second source of identity truth. It is viable only if the maintainer explicitly wants incidents to remain outside the ledger; there is no current evidence that this is a requirement.

## Minimum contract if approved

- Add `incident` to the proposed ledger registry and define a closed JSON Schema branch with `record_type=incident`, `schema_version`, and a unique stable primary ID (proposed prefix `inc_` plus UUID).
- Define a lossless legacy identity crosswalk for all 291 incidents. Each row must pin the exact legacy source commit, file, legacy `incident_id`, target incident ID, and mapping disposition. Enforce one-to-one uniqueness unless a separately approved identity decision documents an exception.
- Preserve legacy ID bytes/value exactly. Do not synthesize a v2 ID from the legacy string. Generate opaque target IDs only in an authorized, deterministic, reproducible ID-allocation step after schema and mapping approval.
- Preserve the original incident attributes and presence states without semantic overloading: date, description, location components, documented-death aggregate, scope label, evidence-classification label, verification date, and source/revision links each retain distinct meaning. No injury field or injury tracking is introduced.
- Do not create person-level `fatality_unit` records from aggregate `documented_deaths`. Keep D, A and P separate.
- Update typed-reference declarations, whole-dataset resolver, registry coverage checks, migration mappings, report contracts and positive/negative fixtures. References must resolve to an actual incident entity in the same verified dataset.
- Require exact crosswalk coverage of 291/291, no duplicate legacy IDs, no duplicate target IDs, no dangling incident references, and reproducible source/schema pins before the incident-identity gate can pass.

## Consequences and work remaining

If approved, the design work is bounded but non-trivial: define the incident schema; update the registry and resolver; specify the identity crosswalk and ID-allocation policy; resolve the incident field-preservation contracts; then add fixtures for complete coverage, duplicates, missing targets, null/presence preservation and forbidden inference.

This recommendation does **not** confirm any of the 13 blocked incident mappings, execute mapping, generate IDs or target records, freeze a schema, approve the migration plan, or authorize production writes. All 50 mapping templates remain proposal-only until their exact target fields, cardinalities and transformations are approved.

## Maintainer decision — 2026-12-22

The maintainer approved `APPROVE_SELF_CONTAINED_INCIDENT_ENTITY` in the conversation on 2026-12-22. Proposal-branch implementation is authorized: add the incident schema and registry entry, constrain typed incident references, integrate the whole-dataset resolver, and add synthetic positive/negative coverage.

This approval is limited to design implementation on PR #384. It does not approve individual legacy field mappings, target-ID allocation, schema freeze, migration execution, production record creation, canonical data mutation, merge, publication or release. Those remain separate gates requiring explicit approval.
