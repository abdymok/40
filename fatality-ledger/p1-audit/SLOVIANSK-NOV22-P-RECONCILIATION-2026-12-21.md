# Nov. 22 Sloviansk P bridge — 21 December 2026

**Source pin:** incident source snapshot `40` commit `2a8a1b427df3280851151e0baef2b522c933884c`; public checkpoint evidence Stage 51–53 and Stage 133.

## Incident-to-public mapping

| Incident toll revision | Documented deaths | Public checkpoint | P contribution |
|---|---:|---|---:|
| Initial record: 0→2 | +2 | Nov. 23, 395→398 | +2 (with one Stepaniivka death in same +3 checkpoint) |
| REV-002: 2→5 | +3 | Nov. 27, 430→433 | +3 |
| REV-003: 5→10 | +5 | Dec. 2 reconciliation | +5 |

The full ten-death incident toll was included in the public minimum by Dec. 2. The initial two deaths were in the Nov. 23 checkpoint; the three further recoveries were in the Nov. 27 public sequence; the final five recoveries were added in the Dec. 2 reconciliation.

## Legacy effective-date discrepancy

REV-002 is recorded in the incident ledger as:
- `recorded_at=2026-11-26`
- `ledger_effective_at=2026-11-26`

However, Stage 133 reconstructs the public sequence after the 427 checkpoint as 427→428 (Odesa +1), 428→430 (Horodnia +1 and Kramatorsk rescuer +1), **430→433 (Sloviansk +3)**, 433→434 (Izium +1), and 434→435 (Kryvyi Rih +1). The method-page commit that records the 435 minimum is `8aad1f66e39cf2b608afc8edfa50f6587f26fce9`, committed Nov. 27 at 11:29:18 UTC (13:29:18 Kyiv).

Thus the recovered public checkpoint date is Nov. 27, one day later than the legacy `ledger_effective_at`. The deaths were reported and recovered on Nov. 26; that is not the same thing as the date the public minimum was updated. Preserve the legacy value, but v2 P checkpoint date should be Nov. 27 unless an earlier published method-page snapshot is recovered.

## P checkpoint inventory

The shared 154-row P inventory is extended with five explicit transitions from 427 to 435, bringing the inventory to 159 rows. This adds the incident-level +3 to the 430→433 step and preserves the four other additions in the same method-page sequence.

## Safety

Read-only reconciliation. No incident/revision value, legacy effective date, public minimum, method page, schema, export, dashboard, Ladder or Black Square data changed.
