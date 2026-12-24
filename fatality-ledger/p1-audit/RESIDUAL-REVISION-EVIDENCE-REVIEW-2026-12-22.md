# Residual revision evidence review — six later revisions
Date: 22 December 2026
Branch: p1-v2-schema-reconciled-2026-12-21

## Scope and handling

This note records a source-level review of the six residual rows with revision_index greater than zero in `REVISION-COVERAGE-GAP-REGISTER-2026-12-22.csv`. It is an evidence assessment only. The source register remains unchanged: all six rows remain `NOT_REVIEWED`, `UNASSIGNED`, `P_review_status=NOT_REVIEWED`, and `PRESERVE_WITHOUT_CLASSIFICATION` pending a separate disposition step.

The nine event-date corrections are outside this tranche and are not repeated here. The 42 revision_index=0 rows remain to be reviewed separately.

## Row-by-row findings

| Revision | Evidence reviewed | Finding | Suggested semantic treatment (not applied) |
|---|---|---|---|
| Krasnopillia family car, REV-002 (0→2) | Ukrainska Pravda, 11 Dec 08:48; Ukrinform, 11 Dec 10:21; incident ledger and P crosswalk | Two women, aged 41 and 22, were confirmed killed in the 10 Dec civilian-car strike. The two reports agree on community, event date, victims and count. The 11 Dec update is a confirmation of the same incident, not a new event. P crosswalk assigns +2 on 11 Dec. | Confirmed later toll update / same-incident increment (+2); not a delayed death. |
| Richky residential strike, REV-002 (1→2) | Interfax-Ukraine, 15 Dec 21:06, citing Sumy OVA head; incident ledger and P checkpoint inventory | The 13-year-old daughter died in hospital after the 14 Dec strike. The record explicitly retains 14 Dec as event date; the revision and P inclusion are dated 15/16 Dec. | Delayed death in an existing incident (+1); do not create a new event dated 15 Dec. |
| Kharkiv industrial strike, REV-002 (1→2) | Gwara Media, 16 Dec 17:46; Ukrinform, 16 Dec 16:12; incident ledger and P checkpoint inventory | Gwara reports two bodies recovered from the industrial-area debris. Ukrinform's three-death district total covers two locations and separately identifies the 85-year-old residential-building victim. The incident ledger's split between the enterprise and residential site is consistent with the source descriptions. | Same-incident recovery/toll reconciliation (+1). Maintain separate residential incident; do not assign its death to the enterprise. |
| Kharkiv industrial strike, REV-003 (2→3) | Ukrainska Pravda, 17 Dec 09:36, quoting Syniehubov; incident ledger | Ukrainska Pravda explicitly identifies the third recovered man's body as being from the destroyed production-and-warehouse building. It also distinguishes the man rescued alive and hospitalized. The district-level recovery is therefore allocated to the enterprise incident, not counted as a second district residual. | Site attribution / same-incident recovery increment (+1), with duplicate district-level row suppressed. |
| Kharkiv industrial strike, REV-004 (3→4) | Interfax-Ukraine, 17 Dec 19:58; incident ledger | Interfax reports that a 57-year-old man rescued that morning died in hospital that evening. This is a delayed death arising from the 16 Dec enterprise strike. Interfax's citywide toll of six is broader than this incident and must not be imported as the enterprise count. | Delayed death in existing incident (+1); event date remains 16 Dec, death/report date 17 Dec. |
| Kropyvnytskyi residential/industrial attack, REV-002 (2→3) | Ukrinform, 16 Dec 12:30; Suspilne Kropyvnytskyi; Interfax-Ukraine, 16 Dec 07:53; incident ledger | The initial two deaths were reported by Interfax. Later that morning Raikovych confirmed the child as the third death; Suspilne and Ukrinform corroborate the family-of-three account. This is an increment of one, not a fresh count of three. | Confirmed same-incident toll update (+1); not a delayed death. |

## Cross-checks and safeguards

- The P checkpoint inventory independently records the Richky +1 as the daughter's death first included in P on 16 Dec, and the Kharkiv industrial increments as separate +1 transitions. The P=525→557 incident crosswalk records Krasnopillia's two deaths within the 11 Dec +12 component.
- Kropyvnytskyi's first-history row records the initial two; REV-002 contributes only the third death.
- No injuries are included.
- No aggregate Kharkiv citywide or district total is substituted for an incident-level count.
- The Kharkiv industrial incident's four documented deaths remain distinct from the 85-year-old woman killed at a residential building.
- The review supports the factual content of these six revisions. It does not itself assign a final migration classification, alter P, certify the ten migration reports, or authorize production migration.

## Tranche result

Evidence reviewed: 6/6 later revisions.
Evidence-supported: 6/6, subject to the explicit site/incident boundaries above.
Register status changes: none.
P changes: none.
Remaining in this 48-row tranche: 42 first-history rows, still unreviewed.
