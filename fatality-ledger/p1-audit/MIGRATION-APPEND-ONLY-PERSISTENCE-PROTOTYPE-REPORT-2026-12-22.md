# Append-only persistence prototype report — 22 December 2026

## Result

The isolated SQLite append-only store prototype passed its **13 focused unit tests** in GitHub Actions run #2663 (`50978855688`). The complete proposal-branch ledger workflow passed **62/62 steps**, with no failures or skips. Pull-request run #2664 (`50978862460`) also passed; GitLab backup run #8045 (`50978855854`) passed.

The prototype is synthetic and isolated. It does not read or write the canonical fatality ledger, public outputs, or any production service.

## Contract behaviors exercised

1. Append a new claim and successor claim while retaining the predecessor byte-for-byte; replay the same state after closing and reopening the database.
2. Reject direct SQL UPDATE and DELETE through database triggers.
3. Roll back a multi-record batch when a duplicate global record ID is encountered.
4. Return the original event for an identical retry without creating a second event.
5. Reject changed content bound to an existing record ID.
6. Roll back newly appended records when a later item in the same batch conflicts with an existing idempotency binding.
7. Allow a mixed batch of identical retries and new records while appending only the new records.
8. Roll back when an invalid/unsupported record follows a valid record in the proposed batch.
9. Reject records whose declared family lacks its required primary ID field.
10. Detect payload tampering after a deliberate trigger bypass and refuse replay when the hash chain is invalid.
11. Assert the primary-ID map matches all 29 record families in the proposed registry (27 ledger families and two shared infrastructure families).
12. Exercise the non-default `vocab_entry_id` alias for the `vocabulary_entry` family.
13. Enforce global record-ID uniqueness across record families.

The event log uses transactional inserts, unique event/record identities, update/delete rejection triggers, a deterministic SHA-256 hash chain and deterministic replay. Identical retries return the original event without creating a duplicate; reuse of an existing record ID with changed content is rejected, and a mixed batch rolls back atomically on an idempotency conflict. Failed batches are rolled back as a unit.

## Limits and unresolved gates

- This is a prototype of persistence behavior, not a production storage adapter or service.
- SQLite triggers are not a security boundary against an administrator who can drop triggers or rewrite the database. The hash chain detects tested tampering; it is not a signed or externally anchored audit log.
- The prototype does not establish production authorization, revocation, actor identity, access controls, backup/restore, crash recovery, concurrency behavior under load, key management or operational monitoring.
- It does not execute real claim, source, assessment, identity or correction operations against a production D/A/P projection.
- It does not prove whole-dataset v2 claim/assessment/identity lineage. The legacy source graph preflight is a separate result.
- No production data was imported, mutated, or migrated. No D/A/P value was changed.

**Status:** synthetic append-only prototype PASS; production append-only proof NOT_RUN; migration remains BLOCKED.

## Additional abrupt-exit durability tests — 22 December

Two focused tests have been added to the isolated SQLite prototype suite:

1. A committed event under WAL mode with `synchronous=FULL` survives abrupt process termination (`os._exit`) and is readable after reopen; the event chain, replay snapshot and database integrity remain valid.
2. An uncommitted transaction containing a deliberately incomplete event row is rolled back by SQLite recovery after abrupt process termination; the reopened database passes integrity and chain checks and contains zero events.

These are process-termination/reopen tests, not power-loss or physical-storage failure simulations. GitHub Actions PR run #3058 (run ID `51009445988`) passed 85/85 steps, including the expanded prototype tests; GitLab backup #8266 (run ID `51009434854`) passed. The two new cases bring the focused append-only prototype suite from 13 to 15 tests.

The production limitations above remain unchanged: no external backup/restore proof, power-loss test, production service adapter, live authorization/revocation, concurrency/load proof, or real D/A/P projection integration. Synthetic durability evidence is not production storage certification.
