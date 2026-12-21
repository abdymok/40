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
| `fatality_count_increase_candidate` | 58 |
| `fatality_count_decrease_candidate` | 3 |
| `delayed_death_candidate` | 7 |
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

1. `UA-KHA-LOZOVA-2026-10-22-CENTRAL-MARKET` — `UA-KHA-LOZOVA-2026-10-22-CENTRAL-MARKET-REV-002`, 2→3. The Oct. 22 123 baseline predates the third death, reported on Oct. 23. The two initial deaths at the scene were added later in the 132→137 update. The remaining dated additions from 137→148 are itemized and contain no later Lozova market death. The third death is therefore an established exclusion from the Oct. 28 148 baseline and its later 421 ca
2. `UA-KHA-LOZOVA-2026-10-22-CENTRAL-MARKET` — `UA-KHA-LOZOVA-2026-10-22-CENTRAL-MARKET-REV-003`, 3→4. A man injured in the Oct. 22 market strike died from his injuries. Suspilne Kharkiv reported the fourth death on Oct. 24, citing the mayor. The 123 baseline predates this revision; the 132→137 addition accounts for only the two initial market deaths, and no later mapped 137→148 update includes this death. Established exclusion from the 148 baseline
3. `UA-KHA-LOZOVA-2026-10-22-CENTRAL-MARKET` — `UA-KHA-LOZOVA-2026-10-22-CENTRAL-MARKET-REV-004`, 4→5. A further man injured in the Oct. 22 market strike died in hospital. The mayor's official Telegram post and Ukrinform reported the market toll at five by Oct. 25. The 123 baseline predates this revision; the 132→137 addition accounts for only the two initial market deaths, and no later mapped 137→148 update includes this death. Established exclusio
4. `UA-DNE-DNIPRO-2026-10-29-RAILWAY-STATION-STRIKE` — `UA-DNE-DNIPRO-2026-10-29-RAILWAY-STATION-STRIKE-REV-003`, 14→15. At 05:17 on Oct. 30, Hanzha reported that a 40-year-old man wounded in the station attack had died in hospital, raising the toll from 14 to 15. Ukrinform and Ukrainska Pravda independently reported the update later that morning. The historical dashboard's 167→173 transition includes this delayed death.
5. `UA-ZAP-KOMYSHUVAKHA-2026-11-02-HUMANITARIAN-HUB` — `KOMYSH-REV-011`, 42→43. The President's official Telegram post at 12:11 Kyiv time raised the incident toll from 42 to 43. Ukrainska Pravda independently reported the update at 14:52. A separate pair of police officers who died in hospital from a Nov. 1 attack near Komyshuvakha are not included in this incident record.
6. `UA-ODE-CHORNOMORSK-2026-11-11-MARKET` — `UA-ODE-CHORNOMORSK-2026-11-11-MARKET-REV-003`, 3→4. Odesa Regional Military Administration head Oleh Kiper confirmed at 18:37 that the market-strike toll had risen to four. The updated Suspilne report and Ukrainska Pravda independently report the final four-death toll; the Ukraine Evidence Hub case file records the same final figure. One person died at the scene and three later died in hospital. The
7. `UA-CHN-CHERNIHIV-2026-11-16-ENTERPRISE-STRIKE` — `UA-CHN-CHERNIHIV-2026-11-16-ENTERPRISE-STRIKE-REV-002`, 2→3. A third man injured in the Nov. 16 attack died in hospital on Nov. 17. Chaus's original 09:11 Telegram post (now recovered) confirms the death; the Chernihiv City Council republished the update and Ukrainska Pravda independently reported it at 09:40. The first two deaths were already included in the Nov. 16 running minimum; this third death entered

These seven candidates are not final. Some later hospital deaths may be represented by an ordinary count increase whose rationale does not use the matched phrases; conversely, a phrase match may refer to a count update that should not be a separate `delayed_death` kind. Verify injury date, death date, first report date, ledger record date and A-effective date independently, using the Zimin timing model.

## Required review before migration

1. Check all 249 initial-record candidates against the incident creation and source history; identify zero placeholders and non-fatality records.
2. Review all 58 ordinary increase candidates for interim tolls, final tolls, delayed deaths, scope changes and public-minimum attribution.
3. Verify the seven delayed-death candidates against primary evidence and search the other 58 increases for missed delayed deaths.
4. Confirm the three downward corrections against the final toll and the historical public subtotal; do not infer a P subtraction from a D correction.
5. Review the same-value correction as a source/location update, not a count revision.
6. Preserve legacy `revision_type` and IDs; add normalized v2 `revision_kind` only after the complete map is reviewed and approved.

## Safety

This is a read-only inventory. All rows are marked `UNREVIEWED_CANDIDATE_ONLY`. No `incidents.json`, schema, revision, effective date, export, public total, dashboard, Ladder or Black Square file was modified.
