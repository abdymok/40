# P1 read-only migration audit — 21 December 2026

**Status:** P-disposition review closeouts are recorded in PR #382. Maintainer review and approval are still required. No canonical data, schema, export or public total has been changed.

**Pinned source:** fatality-ledger/incidents.json, blob SHA da015629f6fa6bcf0eef056696ce48c92d430619, from the original audit snapshot at commit 2a8a1b427df3280851151e0baef2b522c933884c.
**Audit branch:** p1-initial-record-oct26-28-p-match-2026-12-21.
**PR:** https://github.com/abdymok/40/pull/382.
**Approved design baseline:** P1 schema-v2 design (PR #302); this audit does not implement it.

## 1. Snapshot integrity and scope

The original pinned snapshot contains 285 incidents, 658 documented deaths and 369 revision entries. It has 318 revisions without an explicit legacy revision_type and 61 revisions with null ledger_effective_at. The source hash remains pinned so later main-branch changes do not silently alter the audit basis.

Current main subsequently advanced to D=659 / P=609 through Dec. 20 after a separate Berislav death. That newer checkpoint is referenced only where explicitly stated; it does not replace the pinned D=658 / P=608 source snapshot. A remains uncertified.

## 2. P disposition register

The 318-row implicit-revision status register covers 249 initial records and 69 non-initial revisions. All 318 now have explicit P dispositions or bounded historical outcomes; there are no UNREVIEWED, NULL_DATE_REVIEW or MASTER P MAP placeholders.

- 217 dated initial records: 196 MATCHED, 19 MATCHED_TO, one HISTORICAL P= and one INCLUDED IN CUMULATIVE.
- 32 null-effective-date initial records: 24 confirmed exclusions through P=609, five interim/superseded initial tolls with no separate P addition, two indeterminate historical-membership cases and one zero-count placeholder.
- 69 non-initial revisions: all have P dispositions or explicit historical-boundary outcomes. The row-level register retains separate treatment for ordinary increases, delayed deaths, downward corrections and same-value source corrections.

This is a P-disposition closeout, not comprehensive source-content certification of all 249 initial entries and not final semantic assignment of legacy revision_kind/revision_type values. No null effective date has been populated.

Primary artifacts:
- IMPLICIT-REVISION-REVIEW-STATUS-REGISTER-2026-12-21.csv and .md
- INITIAL-RECORD-P-REVIEW-CLOSEOUT-2026-12-21.md
- INITIAL-RECORD-NULL-DATE-P-CLOSEOUT-2026-12-21.md
- REVISION-LEVEL-P-REVIEW-CLOSEOUT-2026-12-21.md
- NULL-EFFECTIVE-DATE-AUDIT-2026-12-21.md

## 3. Historical P membership evidence limits

Two cases remain indeterminate, not excluded:
- Oct. 8 Kyiv morning death: the event is distinct from the three Solomiansky shop victims, but the rounded Oct. 11 ≈80 subtotal does not reveal whether the citywide row was included.
- Nov. 12 Bilenke death: the death is confirmed, but official Kramatorsk/Bilenke totals cannot be reconciled to a victim-level contribution in the 288→292 public increment.

Both retain null ledger_effective_at. Reopen only if the specific evidence conditions in P-HISTORICAL-MEMBERSHIP-EVIDENCE-LIMITS-2026-12-21.md are met. The Dec. 9 Chernihiv shopping-centre death is a confirmed historical exclusion under Stage 371.

## 4. Partial inclusion — nine export candidates

The pinned Ladder export originally carried nine candidate records / 19 remainder deaths. The checkpoint audit found a materially different supported allocation:
- D=53 across the nine candidate incidents.
- Eight genuinely partial records retain 14 deaths outside P through Dec. 20.
- Nova Vodolaha is fully included (six of six).
- The 421→609 bridge has 88 additive transitions totalling +188; withdrawn/overlapping summary rows are excluded from the sum. No candidate incident ID appears in an additive transition.

The included 39 and remainder 14 are sums across each incident's own last defensible evidence boundary (P=421 or P=427), not a single common-date public checkpoint. The 14 remainder deaths are outside P through P=609.

Reports:
- PARTIAL-INCLUSION-AUDIT-2026-12-21.md
- PARTIAL-INCLUSION-CARRYFORWARD-421-609-2026-12-21.md and .csv
- PARTIAL-INCLUSION-CROSSWALK-2026-12-21.csv

The original P1 decision record has not been silently changed. A proposed addendum is available for maintainer review:
- ../P1-DECISION-RECORD-ADDENDUM-PROPOSED-2026-12-21.md

## 5. Historical subtotal discrepancies

- Oct. 14–16: two separate one-death historical overstatements are documented; the 121→123 +2 is a scope/method change, not two attributable deaths.
- Kramatorsk bus: historical P=33 versus current D=30; no explicit -3 P subtraction is evidenced.
- Kharkiv market: historical P=3 versus current D=2; no explicit -1 P subtraction is evidenced.
- Chabany temporary inclusion/removal remains a separate P-only event.

No arithmetic subtraction from current P is authorized by these findings.

## 6. Izium and delayed deaths

- Izium, Dec. 5: one documented death remains scope unresolved; D includes it, while A/P contributions remain zero pending scope adjudication. This is not a historical-membership question.
- Ten delayed-death revisions represent eleven deaths. Four later deaths have supported P inclusion; seven remain outside P through P=609: three later Lozova deaths, three later Chornomorsk market deaths and the second Kherson Korabelny death. Preserve event, injury, death, report, ledger-entry and P-effective dates separately; unknown death dates remain null.

## 7. Decision and migration gates

The audit does not authorize schema implementation or migration. The remaining gates are:
1. maintainer review of P1-DECISION-RECORD-2026-12-21.md and the proposed addendum;
2. approval of the exact schema/sidecar design;
3. separate migration mapping, preserving source lineage and both indeterminate P memberships;
4. separate implementation PRs for schema, migration and validators;
5. downstream exports/publications only after approval and validation.

## 8. Hard boundary

No changes to canonical incidents.json, revision histories, ledger_effective_at, schema, CSV/JSON exports, dashboard totals, chronology, The Ladder or Black Square were made by this read-only audit. PR #382 remains unmerged. Do not merge or publish without explicit user approval.

## 9. Proposed semantic revision-kind map

Created a complete 318-row proposed map:
- PROPOSED-REVISION-KIND-MAP-318-2026-12-21.csv
- PROPOSED-REVISION-KIND-MAP-REVIEW-2026-12-21.md

Proposed counts: 249 initial_record; 55 fatality_count_increase; ten delayed_death; three fatality_count_decrease; one source_evidence_update. All rows remain PROPOSED_NOT_APPROVED.

All 55 ordinary upward revisions have now been source-content reviewed against contemporaneous reports. Their source URLs and review notes are preserved row-by-row in the status register and proposed semantic map. The Korabelny REV-002 has been moved to delayed_death after source verification and is now included in the ten-row timing crosswalk.

The eight event-date corrections in the 61-row null-effective-date review already have explicit legacy revision_type=event_date and are outside the 318 implicit-type map. Keep their classification separate.

This map is a proposal, not an approved migration mapping. It changes no canonical revision object and does not authorize schema, effective-date or P changes.


### Source-review batch — nine ordinary increases verified, Dec. 21

The row-level status register and proposed semantic map now record contemporaneous-source checks for nine further increases: Pryluky 14→16 and 16→18; Kramatorsk bus 12→30 and 30→33 (the 30/33 conflict is retained); Solomiansky shop 2→3; Zaporizhia Oct. 10 20→23; Kyiv Holosiivsky 1→2; Kharkiv bus station 3→6; and Nova Vodolaha 3→6. Source URLs and review notes are preserved per row. This brings the 55 ordinary increases to 41 source-content-reviewed and 14 still row-inventoried. No P membership or canonical data was changed by this source review.


### Source-review batch 2 — six more ordinary increases verified, Dec. 21

Additional contemporaneous reporting was checked for Darnytsky 1→2, Lutsk 3→4 and 4→6, Sloviansk 1→6 and 6→9, and Komyshuvakha 42→43. URLs and review notes are preserved in the row-level status register and proposed semantic map. The ordinary-increase source review now stands at 47/55, with eight still row-inventoried. P dispositions remain unchanged.


### Source-review closeout — all 55 ordinary increases checked, Dec. 21

The final eight row checks cover Pryluky 18→19, 19→20 and 20→22; Kyiv Desniansky 1→2 and 2→3; Zaporizhia Dec. 2 2→4 and 4→5; and Obolon Oasis mall 3→4. All 55 ordinary increase revisions now have source-content review. The 249 initial records remain structural first-entry classifications, not a comprehensive re-audit of their original source content.


### Initial-record source-review batch 1 — eight early records checked, Dec. 21

Source content was rechecked for eight initial entries: Kramatorsk Oct. 5, Pryluky Oct. 7, Kramatorsk Oct. 8 evening car and bus incidents, Ivano-Frankivsk Oct. 8, Synelnykove Oct. 9, Zaporizhia Oct. 9 and Sloviansk Oct. 10. The 249 initial entries now comprise 162 source-content-reviewed and 87 still awaiting that review. The two historical P indeterminacies remain unchanged.


### Initial-record source-review batch 2 — seven more checked, Dec. 21

The second initial-record batch verifies Bilenke Oct. 8 (three deaths, distinct from the bus strike); the Kyiv Oct. 8 morning death (death confirmed; exact site and P membership remain indeterminate); Kharkiv Kholodnohirskyi Oct. 12 (fourth body recovered); Kyiv Darnytsky Oct. 12 (two deaths); Sloviansk Oct. 17 private-sector strike (three deaths); Sloviansk Oct. 17 residential high-rise strike (initial one-death toll); and Kherson Korabelny Oct. 17 (one ambulance driver killed). Source URLs and notes are in the row-level register. Initial-record source review now stands at 169/249, with 80 remaining. No P disposition was changed.


### Initial-record source-review batch 3 — three more checked, Dec. 21

The Uman Oct. 21 private-house incident (86-year-old woman died Oct. 26 after burn injuries), Lozova Oct. 24 warehouse missile strike (one man killed), and DTEK driver Vitalii Shcherbyna's death on Oct. 25 have been source-checked. The event/death dates are kept distinct for Uman. Initial-record source review now stands at 172/249, with 77 remaining.


### Initial-record source-review batch 4 — seven more checked, Dec. 21

Seven additional initial records were source-content reviewed: Kramatorsk Oct. 9 residential FPV strike (one death); Nova Vodolaha Oct. 19 park strike (six deaths, including the Oct. 26 hospital death); Druzhkivka Oct. 21 FPV strike (one); Komyshuvakha–Shchaslyve Oct. 21 civilian-car strike (two); Kushuhum Oct. 21 guided-bomb strike (one); Kramatorsk Oct. 22 private-sector strike (one); and Pavlohrad Oct. 26 DTEK miner Valentyn Kotelevskyi (one). The Kramatorsk Oct. 22 death is distinguished from the separate Kramatorsk death attributed to Oct. 21 in the regional daily tally. Initial-record source review now stands at 179/249, with 70 remaining. No P disposition or canonical record changed.


### Initial-record source-review batch 5 — seven more checked, Dec. 21

Seven additional initial records were source-content reviewed: Kramatorsk Oct. 26 FPV strike (one death); Sukhanivka Oct. 26 FPV strike (one); Yasnohirka Oct. 26 strikes (one); Kyiv Oct. 26 attack (one); Iverske Oct. 27 attack (one); Novodonetske Oct. 27 attack (one); and Kharkiv Osnoviansky Oct. 28 drone strike (one). The Iverske Oct. 28 police summary repeats the same Oct. 27 death. The Kharkiv victim's age differs between Oct. 28 and Oct. 29 reporting (60 vs 38); this is preserved as an age discrepancy, not a second death. Initial-record source review now stands at 186/249, with 63 remaining. No P disposition or canonical record changed.


### Initial-record source-review batch 6 — seven more checked, Dec. 21

Seven additional November initial records were source-content reviewed: Bilenke Nov. 12 (one woman killed; historical P membership remains indeterminate); Horodnia woodworking enterprise Nov. 24 (one 61-year-old man killed); Kramatorsk Nov. 24 (off-duty rescuer Ruslan Pryhodskyi killed); Horodnia sawmill Nov. 25 (one injured man later died in hospital); Bylbasivka post office Nov. 25 (one woman killed); Maslii road attack Nov. 25 (one 42-year-old driver killed, distinct from the separate Dovzhyk car attack); and Kryvyi Rih Nov. 26–27 (one person killed in jet-drone attacks). All seven source trails are now checked. Initial-record source review stands at 193/249, with 56 remaining. The Bilenke P indeterminacy and the sawmill's confirmed P exclusion are unchanged.


### Initial-record source-review batch 7 — seven more checked, Dec. 21

Seven additional initial records were source-content reviewed: Sloviansk Nov. 26 FAB-250 strike (one death); Kharkiv Kyivskyi district Nov. 26 private-house strike (one 86-year-old woman, separate from the university-building incident); Komyshany Nov. 26 civilian-vehicle drone strike (one death); Odesa/Odesa district Nov. 26 attack (one 70-year-old man who died in hospital; exact settlement unidentified); Zaporizhia Dnipro district Nov. 26 attack (one death); Chernihiv Nov. 27 enterprise attack (one man later died in hospital; age discrepancy 40/46 preserved); and Nizhyn Nov. 27 enterprise strike (seven deaths, final toll after rescue operations). Initial-record source review stands at 200/249, with 49 remaining. No P disposition or canonical record changed.


### Initial-record source-review batch 8 — seven more checked, Dec. 21

Seven additional initial records were source-content reviewed: Izium overnight residential attack Nov. 27 (one woman killed); Krasnopillia Nov. 27 guided-bomb strike (one 62-year-old woman killed); Malyn civilian-enterprise strike Nov. 27 (40-year-old Andriy Bernatsky killed); Kyiv Solomiansky administrative-building debris strike Nov. 28 (one woman killed); Kyiv Sviatoshynsky drone strike Nov. 28 (one 47-year-old woman killed); Dnipro Polia Avenue apartment strike Nov. 29 (one man killed); and Kramatorsk shop FPV strike Nov. 29 (one woman killed). Izium's six separately reported acute-stress cases are not added to fatalities. Initial-record source review stands at 207/249, with 42 remaining. No P disposition or canonical record changed.


### Initial-record source-review batch 9 — seven more checked, Dec. 21

Seven additional initial records were source-content reviewed: Odesa overnight residential strike Nov. 29 (one elderly woman killed); Vinnytsia region Nov. 29 attack (one man and one woman killed; settlement unidentified); Zaporizhia overnight residential strike Nov. 29 (one woman killed; 14-year-old girl rescued from rubble); Krasnotorka Nov. 30 civilian-car drone strike (three civilians killed); Chuhuiv Nov. 30 enterprise strike (one person killed); Dnipro Dec. 1 office-building strike (one person killed); and Nikopol Dec. 1 garage-cooperative FPV strike (one 26-year-old security guard killed). The Dnipro and Nikopol deaths are separate incidents. Initial-record source review stands at 214/249, with 35 remaining. No P disposition or canonical record changed.


### Initial-record source-review batch 10 — seven more checked, Dec. 21

Seven additional initial records were source-content reviewed: Kherson Korabelny Dec. 1 (one 61-year-old woman killed); Kyiv combined attack Dec. 1 (final citywide toll five); Kharkiv bus station Dec. 2 (six deaths, replacing the interim count of three); Kyiv Dec. 2 citywide residual (one death beyond eight specifically represented incident deaths; preserve the unresolved 9 vs 10 official totals); Kyiv Dniprovskyi infrastructure strike Dec. 2 (three deaths, including one later hospital death); Kyiv Holosiivskyi district residual Dec. 2 (one additional death beyond the two at the roadway site); and the Holosiivskyi roadway-debris site itself (two deaths). The residuals remain unassigned to unidentified locations. Initial-record source review stands at 221/249, with 28 remaining. No P disposition or canonical record changed.


### Initial-record source-review batch 11 — seven more checked, Dec. 21

Seven additional initial records were source-content re-audited: Kyiv National Opera Dec. 2 (80-year-old double bassist Oleksandr Melnyk killed); Kyiv Sviatoshynsky residential-debris incident Dec. 2 (death attribution unresolved); Zaporizhia Dniprovsky residential building Dec. 2 (five deaths); separate Zaporizhia Oleksandrivsky private-house strike Dec. 2 (one death); Kyiv Dec. 3 citywide residual (one unidentified death beyond four at Oasis); Kyiv Oasis shopping centre Dec. 3 (four deaths); and Novooleksandrivka Dec. 3 (one man killed). Two issues were recorded for later adjudication: the Sviatoshynsky death is not site-attributed in the verified source trail, and the Zaporizhia building narrative contains a stale sentence contradicting the five-at-building/one-separate-house source allocation. Initial-record source review stands at 228/249: 227 source-content reviewed without an unresolved-attribution flag, one source-content-reviewed with unresolved incident attribution, and 21 not yet reaudited. No P disposition or canonical record changed.


### Initial-record source-review batch 12 — seven more checked, Dec. 21

Seven additional initial records were source-content reviewed: Sloviansk Dec. 4 municipal utility vehicle FPV strike (one 38-year-old employee killed); Merefa Dec. 4 private-house drone strike (two women, 49 and 74, killed); Kyiv Dec. 4 evening ballistic attack (one identified private-house death plus one citywide residual); Kremenchuk Dec. 4 roadway drone strike (two deaths, final toll); Shalyhyne Dec. 4 cyclist drone strike (one 68-year-old man who died in hospital); Izium Dec. 5 Lancet strike (one death, distinct from an earlier no-casualty strike); and Khmelnytsky district Dec. 5 residential strike (one woman born in 1957; exact settlement not identified). Initial-record source review stands at 235/249: 234 source-content reviewed without an unresolved-attribution flag, one attribution unresolved, 14 outstanding. No P disposition or canonical record changed.


### Initial-record source-review closeout — all 249 checked, Dec. 21

The final seven initial records have now been source-content re-audited: Vinnytsia civilian-infrastructure strike Dec. 8 (three deaths); Zaporizhia regional-strikes fatality Dec. 8 (one 54-year-old man); Sloviansk Dec. 9 citywide residual (one additional death, site/incident not identified); Sloviansk Dec. 9 FAB-250 residential strike (one 48-year-old woman); Kanivske Dec. 9 civilian-car strike (one 70-year-old man); Krasnopillia Dec. 10 family-car drone strike (two women aged 41 and 22); and Zaporizhia Dec. 11 municipal-bus strike (20 deaths, exact district not identified). The final 249 initial records are all source-content re-audited: 248 source-content reviewed without an unresolved-attribution flag and one with unresolved incident attribution (Kyiv Sviatoshynsky Dec. 2). No `SOURCE_CONTENT_NOT_REAUDITED` initial-record rows remain. This does not mean every underlying source document in the repository has been exhaustively re-audited; it means every initial-record row now has an explicit source-content review and bounded outcome. No P disposition, canonical record, or D/A/P total changed.


### Final inventory synchronization — Dec. 21

The `review_status` field in `INITIAL-RECORD-INVENTORY-2026-12-21.csv` has now been synchronized from the 318-row status register for all 249 initial records. The inventory therefore no longer carries stale `SOURCE_CONTENT_NOT_REAUDITED` labels. All 249 rows show source-content review; 248 have no unresolved incident-attribution flag and one (Kyiv Sviatoshynsky Dec. 2) remains explicitly attribution-unresolved. This synchronization changes only audit metadata; no P disposition, canonical record, or D/A/P total changed.


## Source-review closeout artifact

- `INITIAL-RECORD-SOURCE-REVIEW-CLOSEOUT-2026-12-21.md` — row-level source review of all 249 initial records, the one unresolved Kyiv Sviatoshynsky incident attribution, the two separate historical P-membership indeterminacies, the Zaporizhia Dec. 2 narrative correction candidate, and the explicit non-change/approval gates.
