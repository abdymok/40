# Stage 152 checkpoint — Dec. 3, 2026

## Incident-ledger structural integrity audit

Audited the current `fatality-ledger/incidents.json` directly. This was a structural and referential-integrity check, not a new factual review of every linked report.

### Confirmed inventory

- 225 incident records.
- 571 source records, with 571 unique source IDs.
- 290 revision-history entries.
- 47 revisions with null `ledger_effective_at`.
- The 47 null revisions have a net arithmetic change of +93 deaths.
- All 47 null revisions remain classified in the existing historical reconciliation; only one revision entry (+1) remains an unresolved historical-inclusion question. The other 46 entries are already classified as interim/superseded tolls, downward corrections or established exclusions.

### Checks passed

- No duplicate incident IDs.
- No duplicate source IDs, either within or across incidents.
- Every source record has a source ID, publisher, source type, non-empty `supports` list and an HTTP(S) URL.
- Every revision-history entry has a unique revision ID.
- Every source ID referenced by a revision exists in that same incident's source list.
- No malformed non-null `ledger_effective_at` values were found.
- The 571 source records, 290 revisions and 47 null effective dates agree with the current README inventory.

### Limits

This check establishes internal structure and source-link presence, not that every external URL still resolves, that every source remains accessible, or that every linked source independently supports the recorded claim. It does not establish whether any null revision belongs in the historical public subtotal.

### Disposition

No incident, death toll, source record, revision, effective date or public subtotal was changed. The public minimum remains 495 through Dec. 3; the incident ledger remains 225 records and 542 final documented deaths. The 47-death net difference remains a separate, unresolved aggregate comparison and is not adjusted by this structural audit.

### Resume point

Next substantive work should be source-level matching of the remaining facility candidates only where a named asset, location or other discriminating evidence is available. The DTEK Odesa reports (Nov. 3, 17, 20 and 24) remain pending site-level matching; the Oct. 20 five-facility group remains one grouped entry. Do not repeat the completed DTEK source review or the closed Kyiv bridge audit. The Oct. 8 Kyiv citywide one-death historical-inclusion question also remains open and unchanged.

Related records: [Stage 151](STAGE-151-CHECKPOINT.md), [incident ledger](incidents.json), [README](README.md), [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md), and [facility audit](FACILITY-AUDIT-2026-12-03.md).
