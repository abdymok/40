# Append-only persistence prototype report — 22 December 2026

## Result

The isolated SQLite append-only store prototype passed its nine focused unit tests in GitHub Actions run #2649 (`50978172215`). The complete proposal-branch ledger workflow passed **62/62 steps**, with no failures or skips.

The prototype is synthetic and isolated. It does not read or write the canonical fatality ledger, public outputs, or any production service.

## Contract behaviors exercised

1. Append a new claim and a successor claim while retaining the predecessor byte-for-byte; replay the same state after closing and reopening the database.
2. Reject direct SQL UPDATE and DELETE against the event log through database triggers.
3. Roll back a multi-record batch completely when a duplicate global record ID is encountered.
4. Roll back when an invalid/unsupported record follows a valid record in the proposed batch.
5. Reject records whose declared family lacks its required primary ID field.
6. Detect payload tampering after a deliberate trigger bypass by recomputing the event hash chain; refuse replay when the chain is invalid.
7. Assert the store's primary-ID map exactly matches all 28 record families in the proposed machine-readable schema registry (26 ledger families and two shared infrastructure families).
8. Exercise the non-default `vocab_entry_id` primary-ID alias for the `vocabulary_entry` shared family.
9. Enforce global record-ID uniqueness across record families.

The event log uses transactional inserts, unique event/record identities, update/delete rejection triggers, a deterministic SHA-256 hash chain and deterministic replay. Failed batches are rolled back as a unit.

## Limits and unresolved gates

- This is a prototype of persistence behavior, not a production storage adapter or service.
- SQLite triggers are not a security boundary against an administrator who can drop triggers or rewrite the database. The hash chain detects tested tampering; it is not a signed or externally anchored audit log.
- The prototype does not establish production authorization, revocation, actor identity, access controls, backup/restore, crash recovery, concurrency behavior under load, key management or operational monitoring.
- It does not execute real claim, source, assessment, identity or correction operations against a production D/A/P projection.
- It does not prove whole-dataset v2 claim/assessment/identity lineage. The legacy source graph preflight is a separate result.
- No production data was imported, mutated, or migrated. No D/A/P value was changed.

**Status:** synthetic append-only prototype PASS; production append-only proof NOT_RUN; migration remains BLOCKED.
