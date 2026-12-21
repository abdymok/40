# P1 v2 migration contract — maintainer decision log

**Date:** 21 December 2026  
**Related proposal:** `P1-V2-MIGRATION-CONTRACT-PROPOSED-2026-12-21.md`  
**Review status:** In progress. This log records only decisions explicitly confirmed by the maintainer in conversation. It does not authorize implementation, migration or publication.

## Decision 1 — preservation requirements

**Status: APPROVED by maintainer, 21 December 2026.**

Approved scope: adopt the preservation requirements in sections 2–3 of the proposed migration contract.

This approval confirms that v2 must preserve, without silent loss or reinterpretation:

- incident identity, source evidence and documented-death history;
- the independent meanings and provenance of D, A and P;
- current scope decisions, including partial, excluded and unresolved allocations;
- historical public-minimum checkpoints as published, including aggregate-only and unreconciled composition;
- dates, corrections, revision history and reasons for changes;
- unknowns, disagreements and evidence gaps as such.

The maintainer also approved the explicit safeguard that historical P checkpoints must not be recalculated from current A, and that legacy fields whose meaning cannot yet be represented safely must retain their original value and provenance rather than be discarded or reinterpreted.

**Boundary:** This is approval of preservation principles only. It does not approve the proposed representation/schema, the P1 decision-record addendum, any A calculation, canonical data edits, migration, validator changes, or public release.

## Remaining decisions

- Decision 2 — three-layer architecture and explicit quantity-allocation model: pending.
- Decision 3 — adopt P1 evidence constraints as migration inputs: pending.
- Decision 4 — prohibited-inference rules as hard migration constraints: pending.
- Decision 5 — required migration reports and dry-run fixtures: pending.
- Decision 6 — separate schema, audit, migration, validator and release gates: pending.

No pending decision is implied by approval of Decision 1.
