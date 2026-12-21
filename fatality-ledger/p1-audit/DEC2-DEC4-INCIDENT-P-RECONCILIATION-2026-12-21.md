# Dec. 2–4 incident-to-public-minimum reconciliation — 21 December 2026

**Source:** current `40/main` canonical incident records, `RECONCILIATION-2026-12-02.md`, `RECONCILIATION-2026-12-03.md`, Stage 139 and later reallocation notes. The CSV records incident-level P operations; it does not claim to allocate every death in the aggregate public transitions.

## Findings

### Kharkiv bus station — six, not nine

Terekhov reported an interim toll of three at 10:16 on Dec. 2, then revised it to six at 10:17. The three-death update was superseded and was not separately added to P. The public minimum included the final six once in the 427→484 Dec. 2 increase. Thus the P cohort is +6 from the incident's initial state, not +3 plus another +6. The ledger's REV-002 delta is +3, but the P addition is six because the initial three were also not separately counted.

### Dnipro office and Nikopol district — separate deaths

The Dec. 2 regional report identified one person killed at an office building in Dnipro and one separate person killed in Nikopol district. Both were added to P on Dec. 2. The Dnipro incident's event date was later corrected from Dec. 2 (report date) to Dec. 1 (attack date); its P-effective date remains Dec. 2.

### Zaporizhia Dniprovsky building — count increase, then reallocation

- Initial two deaths: P addition on Dec. 2.
- Toll 2→4: two further deaths added by the Dec. 3 citywide update.
- Toll 4→5: the fifth building death was resolved from the already-counted citywide residual. It is a reallocation, not a new death and not a P addition. The citywide toll remains six: five at the building and one in the separate Oleksandrivsky private sector.

### Kyiv Oasis and citywide residuals

The Oasis strike's initial three deaths and fourth death were included once as a four-death incident contribution in the Dec. 3 public minimum. Do not add three and then four. The fifth Kyiv resident killed on Dec. 3 is a separate unidentified citywide residual, added after the 494 checkpoint to reach 495; it is not assigned to Oasis.

The separate Holosiivsky district residual adds one death beyond the two already assigned to the roadway-debris incident. It raises P from 493 to 494. The Dec. 2 Kyiv citywide residual is different: the ninth death was already in Klitschko's public citywide aggregate, so the later ledger record is a backfill with no new P addition.

### National Opera — one death added to both

The 80-year-old orchestra member killed near the National Opera was missing from both the public subtotal and the incident ledger. Ministry of Culture, Interfax-Ukraine and Reuters confirmed the death. The Dec. 3 correction adds one to both P and D.

## Data-model implications

These cases demonstrate four distinct operations:
1. interim toll replacement (Kharkiv bus station);
2. count increase with a new P cohort (Zaporizhia 2→4);
3. reallocation of an already-counted residual (Zaporizhia 4→5);
4. ledger backfill for a death already in a public aggregate (Dec. 2 Kyiv residual).

A single legacy `ledger_effective_at` cannot express these differences. V2 must store checkpoint-level publication events and quantity-level incident allocations, while event-date corrections remain separate from P timing.

## Safety

Read-only reconciliation. No canonical incident, revision, effective date, public minimum, dashboard, schema, export, Ladder or Black Square data changed.
