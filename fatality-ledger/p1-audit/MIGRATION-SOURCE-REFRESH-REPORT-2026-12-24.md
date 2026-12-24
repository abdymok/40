# P1 v2 current-main source refresh — 24 December 2026

**Status:** Read-only source-delta report; no IDs allocated, no candidate records regenerated, no production writes.  
**Current main:** `1f923e6e9075feaae265ec09a99124bdf2578ceb` (merge of chronology PR #404).  
**Purpose:** Refresh the P1 v2 migration source pin beyond the 22 December candidate snapshot without mutating the canonical ledger or reusing old identity manifests for new rows.

## 1. Current source pin

| Artifact | Current value |
|---|---|
| Repository commit | `1f923e6e9075feaae265ec09a99124bdf2578ceb` |
| `fatality-ledger/incidents.json` blob | `a05f70a40ec30c855bd0d21da4b124b1937209c5` |
| `datasets/2026-10-01_to_2026-12-23/reported-fatalities.csv` blob | `75d64fbe22e8b792f56b365cdf75babc9e5331a6` |
| `SOP.md` blob | `2e6690c7cee641da422bea018f3a0971ec7b9f07` |
| Incident records | 307 |
| Documented deaths (D) | 697 |
| Source references | 903 |
| Revision rows | 396 |
| Public minimum (P) | ≥640 through 23 December |
| Accepted contribution (A) | NOT_COMPUTED |

The JSON and CSV were parsed independently. Both contain 307 rows/records, sum to D=697, and have identical incident-ID sets (zero missing IDs in either direction).

## 2. Delta from the last P1 v2 candidate source

The prior P1 v2 candidate snapshot is current main at `5e7588083c34ae48831df5aaf4e765cb3e5ee69e`, with 291 incidents / D=666 / 866 source references / 375 revision rows. Its incident, source and revision IDs are all preserved in the 24 December source.

| Measure | Prior candidate source | Current main | Delta |
|---|---:|---:|---:|
| Incident records | 291 | 307 | +16 |
| D | 666 | 697 | +31 |
| Source references | 866 | 903 | +37 |
| Revision rows | 375 | 396 | +21 |

All 291 prior incident IDs, 866 source IDs and 375 revision IDs remain present. No duplicate incident IDs, source IDs or revision IDs were found in current main.

The 16 new incident records contain D=29. Two further documented deaths arise from revisions to existing incident records (the third Sloviansk utility worker and the second Zhmerynka victim), accounting for the remaining +2 in D. The Podilsky five-death total is represented by a new incident record with an initial four-death revision and a later +1 revision.

## 3. Sixteen new incident IDs

| Incident ID | D | Current scope label | Review note |
|---|---:|---|---|
| `ADD-2026-12-07-SLOVIANSK` | 1 | civilian | Original official post not located; two media reports cite the same regional-administration source. Retained in D; no P addition. Source/scope review remains necessary. |
| `UA-DN-NIKOPOL-2026-12-21-FPV-MAN-KILLED` | 1 | civilian | Dec. 21 event, reported Dec. 22. |
| `UA-DON-BILENKE-2026-12-21-AIRSTRIKE-TWO-KILLED` | 2 | civilian | Included in the Dec. 21 Donetsk six-death tally. |
| `UA-DN-UKRAINSKE-2026-12-22-CIVILIAN-CAR-ATTACK-TWO-KILLED` | 2 | civilian | Two people killed in a car carrying civilians. |
| `UA-DNE-BOHDANIVKA-2026-12-22-ATTACK-ONE-KILLED` | 1 | unresolved | Victim's civilian status not established. |
| `UA-DON-RAIHORODOK-2026-12-22-FPV-CAR-ONE-KILLED` | 1 | civilian | Identified as a 68-year-old man in a moving civilian car. |
| `UA-DON-SLOVIANSK-2026-12-22-UTILITY-WORKER-KILLED` | 1 | civilian | Separate from the Dec. 21 municipal-worker incident. |
| `UA-KHA-IZIUM-2026-12-22-AIRSTRIKE-ONE-KILLED` | 1 | civilian | Separate from the unresolved Dec. 5 Izium death. |
| `UA-KYI-KYIV-2026-12-22-BALLISTIC-ATTACK-ADDITIONAL-RESIDUAL` | 1 | civilian | Citywide residual; location not yet reconciled. |
| `UA-KYI-KYIV-SVIATOSHYNSKY-2026-12-22-BALLISTIC-STRIKE` | 1 | civilian | District-level death in the same attack; do not duplicate the citywide residual. |
| `UA-ZAP-ZAPORIZHIA-2026-12-22-EVENING-ATTACK-SIX-KILLED` | 6 | unresolved | Aggregate: one identified civilian woman counted once in the casualty set; five remaining deaths unresolved. No seventh death inferred. |
| `UA-DN-TOMAKIVKA-2026-12-23-AIRSTRIKE-ONE-KILLED` | 1 | civilian | One woman killed. |
| `UA-KYI-KYIV-PODILSKYI-2026-12-23-ROAD-STRIKE-FOUR-KILLED` | 5 | civilian | Initial four-death preliminary toll revised to five. |
| `UA-ZAP-ZAPORIZHIA-2026-12-23-DNIPROVSKY-RESIDENTIAL-STRIKE-THREE-KILLED` | 3 | civilian | Mother and two daughters; one incident. |
| `UA-ZAP-ZAPORIZHIA-2026-12-23-FPV-PETROL-STATION-ONE-KILLED` | 1 | civilian | Separate petrol-station strike. |
| `UA-ZAP-ZAPORIZHIA-2026-12-23-KOSMICHNY-LIBRARY-WORKER-KILLED` | 1 | civilian | Municipal library employee; separate from the morning attacks and Dec. 22 aggregate. |

Current legacy scope labels are descriptive inputs only. They do not constitute approved v2 scope allocations.

## 4. Twenty-one new revision rows

All 21 new revision IDs are unique, have an explicit legacy `revision_type`, and have non-null `ledger_effective_at`. The 318-row implicit-revision map and 61-row null-effective-date set remain unchanged and still match the older rows exactly.

| Legacy revision type | New rows |
|---|---:|
| `fatality_count` | 19 |
| `scope_classification` | 2 |
| **Total** | **21** |

The 19 count revisions include the 16 initial record entries and three later count increases: Sloviansk Dec. 21 (2→3), Zhmerynka (1→2), and Podilsky (4→5). The two scope revisions change the two Dec. 22 Kyiv incident records from `unresolved` to `civilian` under SOP §101. These legacy labels do not automatically create approved v2 A allocations.

The Zhmerynka revision is a delayed-death case: attack/injury date 21 December; death in hospital 23 December; first report 23 December; legacy `ledger_effective_at` 21 December; P contribution appears in the 23 December P close-out. Preserve these as separate temporal facts.

## 5. Thirty-seven new source references

The 37 new source IDs are unique and all prior 866 source IDs remain present. Every new source object is metadata-only: source ID, publisher, type, URL, support labels and notes. Eighteen have a `published_at` value; 19 do not. None has preserved article/body/snapshot content.

A URL is a locator, not a preserved source version. Do not generate `source_version` records or `claim_source_link` records for these sources without exact preserved content, a defensible capture timestamp, locator and digest. This leaves the existing G1 source-content lineage gate open.

## 6. Public-minimum update

P is a separate published measure. The current public minimum is **≥640 through 23 December**, supported by the later stage reconciliations:

- P=616 through Dec. 21 → P=624 through Dec. 22 (Stage 394, +8).
- P=624 → P=626 through Dec. 22 (Stage 395, +2; Kyiv deaths under SOP §101).
- P=626 → P=634 through Dec. 23 (Stage 396, +8; includes a preliminary four-death Podilsky toll).
- P=634 → P=640 through Dec. 23 (Stage 398, +6; includes the fifth Podilsky death and five other contributions).

The P609→P616 bridge remains the previously reconciled bridge. The nine partial-inclusion candidates remain bounded by their incident-specific evidence through P609; none of their IDs appears in the later named additions above. This does not allocate the earlier aggregate carry-forward to those nine cases.

## 7. D/A/P status and migration consequences

- D=697 is reproduced from the current JSON and CSV.
- P≥640 is the published public minimum through 23 December.
- **A=NOT_COMPUTED.** The v2 model requires explicit, approved quantity allocations; none exists for this new snapshot. The broad legacy scope labels and the arithmetic 690 diagnostic are not A.
- The eight currently scope-unresolved deaths remain one in Dec. 5 Izium, one in Dec. 22 Bohdanivka and six in the Dec. 22 Zaporizhia aggregate. The identified civilian woman is counted once in the casualty set; five aggregate deaths remain unresolved.
- The two Dec. 22 Kyiv scope revisions are present in the current legacy record, but they still require explicit v2 allocation/approval before contributing to A.

## 8. Identity and candidate-generation gate

The existing immutable manifests cover exactly 291 incident IDs, 866 source IDs, 375 revision IDs and 1,732 legacy-mapping occurrences at the earlier source pin. They remain valid for those rows and must not be regenerated. They do not cover the 16 new incidents, 37 new sources, 21 new revisions or the corresponding 74 additional source-mapping occurrences.

The earlier exact authorization controls are pinned to source commit `e2b1390884c56db3f3708ede7a8ff8482d1af8f6` and counts 291/866/375/1,732. They cannot be reused for the 24 December source. A new source-pinned authorization and all-or-nothing delta allocation controls are required before any new v2 identities are allocated. The candidate bundle remains the earlier 3,264-record bundle and is stale for current main.

## 9. Stop conditions

No new identity has been allocated. No target records have been regenerated. No source version or claim-source link has been created. No canonical record, D/A/P value, public export, Method page, dashboard, Ladder, Black Square or Kyiv, Interrupted output has been changed. The P1 schema/DSL freeze is already approved and applied as `P1-V2-FREEZE-2026-12-22-01` (maintainer comment 7951850964; freeze manifest status FROZEN). No freeze change is needed for this source refresh. No merge, production migration, publication or release is authorized by this report.


## P checkpoint supplement

The four later transitions from P616 to P640 are itemized in `P1-P-CHECKPOINT-SUPPLEMENT-616-640-2026-12-24.csv`. It preserves the Stage 394, 395, 396 and 398 totals and the Podilsky four-to-five revision. The earlier P609→P616 bridge remains the prior report's separate six-row crosswalk.
