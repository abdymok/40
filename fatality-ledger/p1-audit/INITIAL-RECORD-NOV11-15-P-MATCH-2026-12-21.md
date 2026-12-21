# P1 initial-record P matching — Nov. 11–15 cohort

Date: 21 December 2026

## Scope

Read-only reconciliation of 15 dated initial incident records to Stage 47 public checkpoint transitions, plus two partial-inclusion cases (Saltivsky and Chornomorsk) whose revision histories require separate treatment. No canonical effective dates or incident records are changed.

## Dated initial-record matches

| Incident | Event date | Entry D | P | Checkpoint |
|---|---|---:|---:|---|
| Chornomorsk market strike | Nov. 11 | 1 | 1 | 282→283 |
| Yahotyn initial drone strike | Nov. 11 | 1 | 1 | 284→287 |
| Yahotyn repeat strike on rescuers | Nov. 11 | 2 | 2 | 284→287 |
| Kyiv Solomiansky district residential strike | Nov. 12 | 1 | 1 | 287→288 |
| Kramatorsk attacks | Nov. 12 | 4 | 4 | 288→292 |
| Zaporizhia passenger-bus victim | Nov. 12 | 1 | 1 | 292→297 (death reported Nov. 13) |
| Odesa residential strike | Nov. 13 | 2 | 2 | 292→297 |
| Zaporizhia private-sector teen | Nov. 13 | 1 | 1 | 292→297 |
| Kosmichny industrial-facility strike | Nov. 13 | 1 | 1 | 292→297 |
| Zolota Balka drone attack | Nov. 13 | 2 | 2 | 297→301 |
| Yasna Polyana attack | Nov. 13 | 1 | 1 | 297→301 |
| Kosmichny residential-site rescuer | Nov. 13 | 1 | 1 | 297→301 |
| Pavlohrad missile strike | Nov. 14 | 1 | 1 | 301→302 |
| Mena critical-infrastructure strike | Nov. 14 | 2 | 2 | 302→305 |
| Borova strike | Nov. 14 | 1 | 1 | 302→305 |

**Result: 15 dated initial records, entry values D=22 and historical P=22.**

## Partial-inclusion cases

### Kharkiv Saltivsky district — D=2, P=1 through 421

- The first death was reported after the ≈283 dashboard baseline. Stage 97 establishes that the dashboard did not add a separate increment for this first death; its effective date was reset to null in the canonical ledger before this audit.
- The second death was reported at 13:43 UTC on Nov. 11. Commit 26a44c4287b2429832fc9f2fc26087cfe45c7e12 raised the dashboard 283→284 (+1), explicitly assigned to the 1→2 revision.
- Result: one of the two documented deaths is included in P through 421; one is excluded.

### Chornomorsk market strike — D=4, P=1 through 421

- The first person killed at the scene is included at 282→283 on Nov. 11.
- Two later hospital deaths (1→3) and the fourth victim (3→4) are not included in the historical P=421 subtotal, per Stage 47 and the revision-status register.
- Result: one of four documented deaths is included in P through 421; three are excluded through that checkpoint. Their null effective dates remain unchanged.

These are two distinct partial-inclusion cases. The Saltivsky and Chornomorsk revisions are not folded into the 15-row initial-record D/P subtotal above.

## Checkpoint sequence

- 282→283: Chornomorsk initial scene death +1.
- 283→284: Saltivsky second death +1; first death has no separate public addition.
- 284→287: Yahotyn initial strike +1 and separate repeat strike on rescuers +2.
- 287→288: Kyiv Solomiansky +1.
- 288→292: Kramatorsk +4.
- 292→297: Odesa +2, Zaporizhia passenger-bus victim +1, private-sector teen +1, Kosmichny industrial facility +1.
- 297→301: Zolota Balka +2, Yasna Polyana +1, separate Kosmichny residential-site rescuer +1.
- 301→302: Pavlohrad +1.
- 302→305: Mena +2, Borova +1.

## Integrity

- No canonical incident, revision object, schema, effective date, D/A/P total, public chronology, dashboard, Ladder or Black Square was changed.
- Only the initial-record P review, revision-status register, this report/crosswalk and handoff notes were updated.
- Source ledger remains pinned to incidents.json blob da015629f6fa6bcf0eef056696ce48c92d430619.

## Next

Continue with Nov. 16's 305→316 itemized cohort and the separate Komyshuvakha 55→72 revision (316→333). Do not conflate the Chornomorsk later hospital deaths or the Saltivsky first death with included P additions.
