# P1 initial-record source-review closeout — Dec. 21, 2026

**Status:** Row-level source review complete; one incident-attribution exception remains open. This is an audit closeout, not approval of the proposed semantic map, a schema decision, or a migration instruction.

## 1. Closeout result

The 249 structurally inventoried initial records have all received a row-level contemporaneous source-content review.

- **249/249 reviewed** in the initial-record inventory.
- **248** have source-content review recorded without an unresolved incident-attribution flag.
- **One** has source-content review recorded with unresolved incident attribution: `UA-KYI-KYIV-SVIATOSHYNSKY-2026-12-02-RESIDENTIAL-DEBRIS-STRIKE`.
- **Zero** initial records remain marked `SOURCE_CONTENT_NOT_REAUDITED`.
- The inventory's `review_status` field is synchronized with the 318-row status register for all 249 initial records.

This is row-level source-content review, not a claim that every underlying source document in the repository has been exhaustively re-audited or independently re-authenticated. Where the sources disagree or do not establish a site, date, age, or victim-level match, that limit is retained in the row notes rather than resolved by inference.

The 69 non-initial revision rows also have source/timing review recorded. The proposed 318-row semantic map remains **PROPOSED_NOT_APPROVED**:

| Proposed semantic kind | Rows |
|---|---:|
| `initial_record` | 249 |
| `fatality_count_increase` | 55 |
| `delayed_death` | 10 |
| `fatality_count_decrease` | 3 |
| `source_evidence_update` | 1 |
| **Total** | **318** |

## 2. P-disposition completeness

The 318-row status register contains an explicit P disposition or bounded historical outcome for every row.

- 318 rows checked.
- Zero blank P dispositions.
- Zero `UNREVIEWED`, `NULL_DATE_REVIEW`, or `MASTER P MAP` placeholders.
- All 32 null-effective-date initial candidates have explicit outcomes; no null `ledger_effective_at` was populated.

P-disposition completeness does not mean every historical P membership is known. The two formal indeterminacies below remain open at the evidence boundary.

## 3. Two historical P-membership indeterminacies

These are deaths whose occurrence is documented, but whose membership in a historical rounded or aggregate public subtotal cannot be established.

1. **Kyiv morning fatality, Oct. 8** — `UA-KYI-KYIV-2026-10-08-MORNING-ATTACK-UNALLOCATED`. The morning death is distinct from the three Solomiansky shop victims; its exact site and inclusion in the Oct. 11 ≈80 selected-incident subtotal remain indeterminate.
2. **Bilenke fatality, Nov. 12** — `UA-DON-BILENKE-2026-11-12-ATTACK`. The death is confirmed, but the Kramatorsk/Bilenke reporting windows cannot be reconciled to a victim-level contribution in the 288→292 public increment.

Both retain null `ledger_effective_at`. Neither is a confirmed inclusion or a confirmed exclusion. Reopen only if the specific evidence conditions in `P-HISTORICAL-MEMBERSHIP-EVIDENCE-LIMITS-2026-12-21.md` are met. The 421→609 bridge's complete arithmetic does not resolve membership at the earlier Oct. 11 or Nov. 12 checkpoints.

## 4. Separate incident-attribution exception: Kyiv, Dec. 2

**Record:** `UA-KYI-KYIV-SVIATOSHYNSKY-2026-12-02-RESIDENTIAL-DEBRIS-STRIKE`.

The death itself is confirmed, but attribution to this specific Sviatoshynsky residential-debris incident is not established by the recovered source trail. The Kyiv City Military Administration initially reported a fatality in Sviatoshynsky district and then retracted that information. The mayor later confirmed that a seriously injured person had died in hospital, but the later citywide report does not unambiguously identify the incident site. Contemporaneous reports discuss the hospital death alongside the Dniprovskyi infrastructure strike; none provides an unambiguous victim-level link to the Sviatoshynsky building.

**Disposition:** `INCIDENT_ATTRIBUTION_UNRESOLVED`. Preserve the existing P disposition and all D/A/P totals. Do not transfer the death to another incident, subtract it, or infer a site during P1. This is separate from the two historical P-membership indeterminacies: it concerns incident attribution, not whether a documented death entered a rounded historical subtotal.

## 5. Post-P1 editorial correction candidate: Zaporizhia, Dec. 2

**Record:** `UA-ZAP-ZAPORIZHIA-2026-12-02-STRIKE-TWO-KILLED`.

The contemporaneous source allocation supports **five deaths at the Dniprovsky-district residential building** and **one death in the separate Oleksandrivsky-district private-house strike**. Patrol Police Department chief Oleksiy Biloshytsky's Dec. 3 clarification distinguishes the two cohorts. The current Dniprovsky incident description contains a stale contradictory sentence saying the sixth citywide death was allocated to the building while also describing the separate Oleksandrivsky death.

The incident's documented death count remains five. The separate Oleksandrivsky record remains one. The public city total remains six. Treat the contradictory sentence as a post-P1 editorial correction candidate; do not edit the canonical incident description during this read-only audit.

## 6. Other bounded historical discrepancies retained

- **Oct. 14–16 subtotal sequence:** nine distinct additions are described across the 82→92 sequence while the displayed subtotal rises by ten, a conditional one-death overstatement. The Oct. 16 Kharkiv market checkpoint recorded P=3 while current D=2, with no historical -1 subtraction evidenced. These are separate historical discrepancies; do not subtract two from current P=609.
- **121→123:** the +2 is a scope/method change without incident allocation; do not assign it to deaths.
- **Chabany:** temporary inclusion/removal and later P-only re-inclusion remain separate historical events.
- **421→609 carry-forward:** 88 additive transitions sum exactly +188. Eight partial-inclusion cases retain 14 deaths outside P through 609; Nova Vodolaha is fully included. The withdrawn and overlapping summary rows are excluded from additive arithmetic.
- **Kyiv Dec. 2 citywide total:** Klitschko's nine-death total is allocated to eight identified incident deaths plus one citywide residual. MIA/SES reports of ten remain unreconciled at victim level; do not add a tenth death without evidence.
- **Holosiivskyi Dec. 2:** the district's three deaths are represented as two at the roadway-debris site plus one district residual with no established precise site. Do not add the district subtotal to the two site deaths.
- **Sloviansk Dec. 9:** the FAB-250 incident's one identified death is separate from one additional citywide residual; the latter's incident and site are not established.
- **Dec. 5 Izium Lancet death:** documented in D but remains outside civilian A/P pending scope adjudication. This is a scope issue, not a historical P-membership indeterminacy.

## 7. Non-change and next approval gates

No canonical incident, revision object, `ledger_effective_at`, schema, D/A/P total, historical P checkpoint, chronology, dashboard, Ladder, Black Square, canonical ledger export or public output was changed by this closeout.

PR #382 remains open and unmerged. The proposed semantic map and proposed P1 decision-record addendum remain unapproved. The next gates are maintainer review of the original decision record and proposed addendum, approval of the exact v2 schema/sidecar design, and a separate migration/validator plan. No merge or downstream publication is authorized by this audit note.
