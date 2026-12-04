# Stage 256 checkpoint — evidence-classification consistency audit

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 255](STAGE-255-CHECKPOINT.md)

## Finding

The incident ledger's `evidence_classification` field is intended to summarize the source types attached to each record. A full comparison against the README definitions found 29 mismatches. Some records with official and media sources were labelled `media_reported` or `official_only`; others with media-only sources were labelled `official_and_media`; and several official-only records had a media classification.

## Rule enforced

- `official_and_media`: at least one official source and at least one `news_report`.
- `official_only`: one or more official sources, without a `news_report`.
- `media_reported`: one or more `news_report` sources, without an official source.
- `monitoring_or_case_file`: monitoring report or case file, without official or media sources.
- `project_record_only`: project record only.
- `unverified`: no qualifying source type.

Official source types are `official_statement`, `official_social_post` and `official_company_statement`. Monitoring/case-file types are `international_monitoring_report` and `case_file`.

## Corrections made

Corrected 29 evidence classifications and advanced those records' `last_verified_date` to Dec. 4. No source records were added or removed. Added a corresponding consistency check to `scripts/validate_fatality_ledger.py`, so future mismatches fail validation. Regenerated `incident-ledger.csv` and updated the README, reconciliation, historical-inclusion queue and change log.

| Incident | Previous classification | Corrected classification |
|---|---|---|
| `UA-DON-KRAMATORSK-2026-10-08-TWO-BUSES-STRIKE` | `media_reported` | `official_and_media` |
| `UA-IFR-IVANO-FRANKIVSK-2026-10-08-DRONE-DEBRIS` | `media_reported` | `official_and_media` |
| `UA-KYI-KYIV-2026-10-08-MORNING-ATTACK-UNALLOCATED` | `media_reported` | `official_and_media` |
| `UA-DNE-SYNELNYKOVE-DISTRICT-2026-10-09-ATTACKS` | `media_reported` | `official_and_media` |
| `UA-ZAP-ZAPORIZHIA-2026-10-09-GUIDED-BOMB-STRIKE` | `media_reported` | `official_and_media` |
| `UA-KYI-KYIV-DARNYTSKY-2026-10-12-RESIDENTIAL-DRONE` | `official_and_media` | `media_reported` |
| `UA-KHE-KHERSON-2026-10-17-KORABELNY-DOUBLE-TAP` | `official_and_media` | `media_reported` |
| `UA-KHA-NOVA-VODOLAHA-2026-10-19-CENTRAL-PARK-DRONE` | `official_and_media` | `media_reported` |
| `UA-KYI-KYIV-HOLOSIIVSKY-2026-10-20-UAV-FALL` | `official_only` | `official_and_media` |
| `UA-DON-KRAMATORSK-2026-10-22-PRIVATE-SECTOR-STRIKE` | `official_only` | `official_and_media` |
| `UA-CHE-CHERNIHIV-2026-10-23-ENTERPRISE-DRONE-STRIKE` | `official_and_media` | `media_reported` |
| `UA-DON-SLOVIANSK-2026-10-23-FAB-250-RESIDENTIAL-STRIKE` | `official_and_media` | `media_reported` |
| `UA-DON-YASNOHIRKA-2026-10-26-STRIKES` | `official_and_media` | `media_reported` |
| `UA-KHA-IZIUM-2026-10-29-PUBLIC-HEALTH-INSTITUTION` | `official_and_media` | `media_reported` |
| `UA-VIN-LADYZHYN-2026-11-09-10-CIVILIAN-ENTERPRISE` | `official_and_media` | `media_reported` |
| `UA-ZAP-ZAPORIZHIA-2026-11-17-INDUSTRIAL-STRIKE-CLUSTER` | `official_only` | `official_and_media` |
| `UA-KYI-BILA-TSERKVA-DISTRICT-2026-11-22-DRONE-HOUSE` | `official_and_media` | `media_reported` |
| `UA-CHE-HORODNIA-2026-11-25-SAWMILL-ATTACK` | `official_and_media` | `media_reported` |
| `UA-DON-SLOVIANSK-2026-11-25-FAB-500-RESIDENTIAL-STRIKE` | `official_and_media` | `media_reported` |
| `UA-DON-SLOVIANSK-2026-11-26-FAB-250-STRIKE` | `official_and_media` | `media_reported` |
| `UA-CHE-CHERNIHIV-2026-11-27-ENTERPRISE-DRONE-STRIKE` | `official_and_media` | `media_reported` |
| `UA-CHE-NIZHYN-2026-11-27-ENTERPRISE-STRIKE` | `official_and_media` | `media_reported` |
| `UA-SUM-KRASNOPILLIA-2026-11-27-GUIDED-BOMB-RESIDENTIAL` | `official_only` | `official_and_media` |
| `UA-KYI-KYIV-SOLOMIANSKY-2026-11-28-ADMIN-BUILDING-DEBRIS` | `official_and_media` | `media_reported` |
| `UA-KYI-KYIV-SVIATOSHYNSKY-2026-11-28-DRONE-STRIKE` | `official_and_media` | `media_reported` |
| `UA-DNP-DNIPRO-2026-11-29-POLIA-AVENUE-APARTMENT-STRIKE` | `official_only` | `official_and_media` |
| `UA-DON-KRAMATORSK-2026-11-29-SHOP-FPV-STRIKE` | `official_only` | `official_and_media` |
| `UA-ZAP-ZAPORIZHIA-2026-12-02-STRIKE-TWO-KILLED` | `official_only` | `official_and_media` |
| `UA-ZAP-NOVOOLEKSANDRIVKA-2026-12-03-STRIKE` | `official_only` | `official_and_media` |

## Result

- 228 incident records.
- 722 source records.
- 549 final documented incident deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

No casualty figure, public minimum, daily total, facility count or historical-inclusion decision changed.

## Validation

The latest main-branch publication build after Stage 255 passed the fatality-ledger validator, CSV parity, chronology validation and Jekyll build. The updated validator and all 29 corrected labels must pass the same checks on the new main-branch head.

## Resume point

Continue the individual-record source audit only after the Stage 256 checks pass. Preserve the distinction between evidence classification and the underlying source claims. Do not reopen the Oct. 8 Kyiv historical-inclusion decision without new dated inclusion evidence.
