# Synthetic publication transaction and recovery prototype report

Date: 22 December 2026  
Status: prototype tests passed; production integration NOT_RUN  
Implementation: \`scripts/p1_v2_publication_transaction_prototype.py\`  
Tests: \`tests/test_p1_v2_publication_transaction_prototype.py\`

## Result

The isolated SQLite prototype passed all ten focused PATR-001..PATR-010 analog tests in GitHub Actions run #2700 (\`50980473251\`). The complete workflow passed 68/68 steps; PR run #2705 (\`50980709115\`) and GitLab backup #8070 (\`50980702541\`) also passed.

The prototype exercises:
1. Preparation stages an artifact and immutable attempt binding without changing the public release pointer.
2. Every required synthetic gate must be explicitly true before commit.
3. Artifact bytes, immutable release record and commit event must exist before the current-release pointer can switch.
4. A precommit gate failure leaves the prior public release unchanged.
5. A timeout after commit is recovered from durable SQLite state as COMMITTED.
6. A timeout before commit rolls back the candidate release and preserves the prior pointer.
7. Identical retries of the same attempt binding return the original outcome without creating duplicate events.
8. Reusing an attempt ID with a changed checkpoint, artifact or authorization binding is rejected.
9. An ambiguous or invalid current-release pointer is quarantined; recovery does not guess or repair it silently.
10. A postcommit correction is a new release/event that references the original; the original release and artifact remain immutable.

The implementation uses a SQLite transaction for release-event insertion, release-record creation and pointer switch. A database trigger prevents the pointer from referencing a release unless its artifact blob, release record and commit event already exist. The attempt binding pins the expected predecessor release, providing a compare-and-swap guard against committing over a changed predecessor. The event stream is hash-chained and verified during recovery.

## Boundaries

This is a synthetic storage/transaction prototype, not a production publication service.

- Gate values are synthetic booleans; the prototype does not call the real authorization, revocation, evidence, schema or ledger validators.
- Artifact bytes are stored in the same SQLite database; this does not prove external object-store durability or deployment-level replication.
- The current-release pointer is a materialized projection and is mutable; only attempt bindings, artifact blobs, release records and publication events are protected as append-only.
- No production release pointer, public page, chronology, ledger record, D/A/P measure or consumer feed was touched.
- No actual migration, authorization grant, public publication, production rollback or production recovery was performed.
- The official PATR source fixture pack remains \`NOT_RUN\`; these ten tests are a separate implementation prototype and do not mutate the authored fixture pack.

The prototype is useful evidence for transaction design, not evidence that a production release system exists or that migration is authorized.
