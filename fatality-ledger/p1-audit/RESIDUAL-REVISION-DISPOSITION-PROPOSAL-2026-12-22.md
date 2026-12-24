# Residual revision disposition proposal — 22 December 2026

Status: PROPOSED_NOT_APPLIED. This is a non-mutating reconciliation aid; it does not alter the residual gap register, canonical incident records, source records, D/A/P values or public output.

## Population

The proposal accounts for all 48 rows in `REVISION-COVERAGE-GAP-REGISTER-2026-12-22.csv`:

- 42 rows with `revision_index=0`, proposed as initial-record rows rather than count revisions.
- Six later revisions with source-level evidence reviewed in `RESIDUAL-REVISION-EVIDENCE-REVIEW-2026-12-22.md`.

## P membership, kept separate from source classification

For the 42 initial rows:

- 37 incident identities are already represented in the public-minimum checkpoint history through P609. Their initial revision rows are not additional P contributions; no per-row quantity is inferred from an interim raw count.
- Five identities are represented in the itemized P609→P616 bridge: Artur Avagyan (+1), Voznesenivsky (+2), Zhmerynka (+1), Sloviansk utility workers (+2) and Yashnohirka (+1). These five accepted identities account for +7. The disputed third Sloviansk worker remains excluded at zero.

For the six later revisions, the source review supports the proposed same-incident/delayed-death/site-attribution distinctions. Their P increments are reconciled to their existing historical checkpoint transitions; they are not additions beyond P616. The sum of these six historical increments is +7 and must not be conflated with the separate +7 P609→P616 bridge.

## Proposed source treatment

- Krasnopillia REV-002: same-incident toll update (+2).
- Richky REV-002: delayed death in the existing 14 December incident (+1).
- Kharkiv industrial REV-002: same-incident recovery/toll reconciliation (+1), keeping the separate residential victim out.
- Kharkiv industrial REV-003: site attribution and same-incident increment (+1); suppress the duplicate district-level recovery.
- Kharkiv industrial REV-004: delayed death in the existing 16 December incident (+1).
- Kropyvnytskyi REV-002: same-incident toll update (+1).

The proposed kind for the Kharkiv site-attribution revision remains `manual_type_review`; no new controlled-vocabulary term is invented.

## Boundaries

Every row in the proposal explicitly retains the source-register state `NOT_REVIEWED / UNASSIGNED / PRESERVE_WITHOUT_CLASSIFICATION` and has `disposition_state=PROPOSED_NOT_APPLIED`. In particular, the 42 first-history rows have a P-membership reconciliation, not a source-content review. Their source classification remains open.

No canonical register row has been changed. Formal application requires a separate reviewed disposition step. D remains 666 in the pinned current-main snapshot; P remains 616 through 21 December with cumulative history PARTIAL; A remains NOT_COMPUTED. No D−P residual is allocated.
