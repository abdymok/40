# Implicit revision classification — 21 December 2026

**Status:** Preliminary structural classification of all 318 revisions lacking a legacy `revision_type`. Every row remains unreviewed; candidate kinds are not approved semantics. No source data or schema changed.

## Source pin

- `abdymok/40` commit: `2a8a1b427df3280851151e0baef2b522c933884c`
- `fatality-ledger/incidents.json` blob: `da015629f6fa6bcf0eef056696ce48c92d430619`
- 285 incidents, 658 documented deaths, 369 revision entries.
- Revisions without explicit legacy `revision_type`: 318.

## Candidate classification

| Candidate kind | Entries |
|---|---:|
| `initial_record_candidate` | 249 |
| `fatality_count_increase_candidate` | 56 |
| `fatality_count_decrease_candidate` | 3 |
| `delayed_death_candidate` | 9 |
| `source_or_location_correction_candidate` | 1 |
| **Total** | **318** |

The mechanical classification is based on old/new values and limited reason-text patterns:
- `initial_record_candidate`: null old value;
- `fatality_count_increase_candidate`: numeric increase not identified as a delayed death;
- `delayed_death_candidate`: increase whose reason text mentions later hospital death / succumbing;
- `fatality_count_decrease_candidate`: numeric decrease;
- `source_or_location_correction_candidate`: unchanged numeric value with a non-count correction;
- `manual_type_review`: no safe pattern.

## Delayed-death candidates requiring source review

A full review of the 58 ordinary-increase candidates found two further delayed deaths that the first pass missed. The corrected list contains nine revisions representing ten deaths. The rows remain candidates pending final timing/semantic approval:

1. `UA-KHA-LOZOVA-2026-10-22-CENTRAL-MARKET` — `UA-KHA-LOZOVA-2026-10-22-CENTRAL-MARKET-REV-002`, 2→3; The Oct. 22 123 baseline predates the third death, reported on Oct. 23. The two initial deaths at the scene were added later in the 132→137 update. The remaining dated additions from 137→148 are itemized and contain no later Lozova market death. The third death is therefore an established exclusion from the Oct. 28 148 baseline and its later 421 carry-forward. Local reporting subsequently confirmed two further men died from injuries sustained in the same market strike, taking the final local toll to five; their revisions are also excluded from the 148 baseline and 421 carry-forward. See STAGE-109-CHECKPOINT.md.
2. `UA-KHA-LOZOVA-2026-10-22-CENTRAL-MARKET` — `UA-KHA-LOZOVA-2026-10-22-CENTRAL-MARKET-REV-003`, 3→4; A man injured in the Oct. 22 market strike died from his injuries. Suspilne Kharkiv reported the fourth death on Oct. 24, citing the mayor. The 123 baseline predates this revision; the 132→137 addition accounts for only the two initial market deaths, and no later mapped 137→148 update includes this death. Established exclusion from the 148 baseline and 421 carry-forward. Keep ledger_effective_at null. See STAGE-109-CHECKPOINT.md.
3. `UA-KHA-LOZOVA-2026-10-22-CENTRAL-MARKET` — `UA-KHA-LOZOVA-2026-10-22-CENTRAL-MARKET-REV-004`, 4→5; A further man injured in the Oct. 22 market strike died in hospital. The mayor's official Telegram post and Ukrinform reported the market toll at five by Oct. 25. The 123 baseline predates this revision; the 132→137 addition accounts for only the two initial market deaths, and no later mapped 137→148 update includes this death. Established exclusion from the 148 baseline and 421 carry-forward. Keep ledger_effective_at null. The separate Oct. 24 warehouse death is a different incident. OHCHR's October report independently verifies four civilians in this market strike (two women and two men), while local reporting documents five (three women and two men), including the woman who died in hospital on Oct. 23. The one-death difference remains unresolved and is retained as a source-specific verification gap, not used to reduce or supplement the local toll. See STAGE-109-CHECKPOINT.md.
4. `UA-DNE-DNIPRO-2026-10-29-RAILWAY-STATION-STRIKE` — `UA-DNE-DNIPRO-2026-10-29-RAILWAY-STATION-STRIKE-REV-003`, 14→15; At 05:17 on Oct. 30, Hanzha reported that a 40-year-old man wounded in the station attack had died in hospital, raising the toll from 14 to 15. Ukrinform and Ukrainska Pravda independently reported the update later that morning. The historical dashboard's 167→173 transition includes this delayed death.
5. `UA-ODE-CHORNOMORSK-2026-11-11-MARKET` — `UA-ODE-CHORNOMORSK-2026-11-11-MARKET-REV-002`, 1→3; The two hospital deaths that raised the Chornomorsk market toll from one to three are documented in the incident record, but are not included in the historical 421 public subtotal. The 282→283 increment counts the initial market death. The following 283→421 increments are fully mapped in Stages 47–52 and contain no Chornomorsk hospital-death addition. The method-to-ledger comparison independently identifies the three later Chornomorsk deaths as part of the +5 raw-ledger excess over the 229 public additions after 192. This 1→3 revision is therefore an established exclusion. Keep ledger_effective_at null. See STAGE-106-CHECKPOINT.md.
6. `UA-ODE-CHORNOMORSK-2026-11-11-MARKET` — `UA-ODE-CHORNOMORSK-2026-11-11-MARKET-REV-003`, 3→4; Odesa Regional Military Administration head Oleh Kiper confirmed at 18:37 that the market-strike toll had risen to four. The updated Suspilne report and Ukrainska Pravda independently report the final four-death toll; the Ukraine Evidence Hub case file records the same final figure. One person died at the scene and three later died in hospital. The three later hospital deaths remain excluded from the historical 421 public subtotal, as established in Stage 106.
7. `UA-CHN-CHERNIHIV-2026-11-16-ENTERPRISE-STRIKE` — `UA-CHN-CHERNIHIV-2026-11-16-ENTERPRISE-STRIKE-REV-002`, 2→3; A third man injured in the Nov. 16 attack died in hospital on Nov. 17. Chaus's original 09:11 Telegram post (now recovered) confirms the death; the Chernihiv City Council republished the update and Ukrainska Pravda independently reported it at 09:40. The first two deaths were already included in the Nov. 16 running minimum; this third death entered the running minimum on Nov. 17.

8. `UA-KHA-NOVA-VODOLAHA-2026-10-19-CENTRAL-PARK-DRONE` — `UA-KHA-NOVA-VODOLAHA-2026-10-19-CENTRAL-PARK-DRONE-REV-004`, 5→6; Ukrinform reported on Oct. 26 at 17:22 that 12-year-old Artem Koval died in a Kyiv hospital after injuries in the Oct. 19 park strike. The October OHCHR report independently confirms six civilian deaths. This +1 entered the public minimum on Oct. 27 (`ledger_effective_at=2026-10-27`). The exact death date is not stated in the report; do not substitute the report date.
9. `UA-KYI-DYMER-2026-11-22-RESIDENTIAL` — `DYMER-REV-009`, 11→12; a 79-year-old woman rescued alive at 03:28 on Nov. 23 and hospitalised died on Nov. 24. Tkachenko's official post at 08:23 and Ukrainska Pravda at 08:23 confirm the death. The Nov. 24 addition is included in the public minimum (`ledger_effective_at=2026-11-24`).

A broad text search falsely selected Komyshuvakha revision `KOMYSH-REV-011` because its rationale mentions two police officers who died in hospital in a **separate** Nov. 1 attack. That revision is an ordinary count increase for the humanitarian-hub incident and is not a delayed-death candidate. The broad search also missed Chornomorsk `REV-002`, whose rationale says two hospital deaths raised the toll from one to three. This illustrates why the nine rows are still unreviewed candidates, not approved revision kinds.

## Required review before migration

1. Check all 249 initial-record candidates against the incident creation and source history; identify zero placeholders and non-fatality records.
2. Review all 58 ordinary increase candidates for interim tolls, final tolls, delayed deaths, scope changes and public-minimum attribution.
3. Verify all nine delayed-death candidates against primary evidence. All 58 ordinary increase rationales have now been scanned; two additional delayed deaths (Nova Vodolaha and Dymer) were identified, with no further same-incident delayed-death rationale found in this pass.
4. Confirm the three downward corrections against the final toll and the historical public subtotal; do not infer a P subtraction from a D correction.
5. Review the same-value correction as a source/location update, not a count revision.
6. Preserve legacy `revision_type` and IDs; add normalized v2 `revision_kind` only after the complete map is reviewed and approved.

## Safety

This is a read-only inventory. All rows are marked `UNREVIEWED_CANDIDATE_ONLY`. No `incidents.json`, schema, revision, effective date, export, public total, dashboard, Ladder or Black Square file was modified.
