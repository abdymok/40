# Stage 364 checkpoint — Dec. 9 Chernihiv shopping-centre fatality

**Date:** Dec. 10, 2026  
**Branch:** `main`  
**Decision:** Add the documented death to the canonical incident ledger; leave historical public-minimum membership indeterminate.

## Incident record

- ID: `UA-CHN-CHERNIHIV-2026-12-09-SHOPPING-CENTRE-STRIKE`
- Incident date: Dec. 9, 2026
- Location: Chernihiv, Chernihiv region
- Documented deaths: 1 (a woman)
- Scope: `civilian`
- Evidence classification: `media_reported`
- Sources: [Reuters, Dec. 9](https://www.reuters.com/world/russian-strike-shopping-centre-northern-ukraine-injures-16-local-official-says-2026-12-09/) and [National Police of Ukraine, Dec. 9 at 20:15](https://npu.gov.ua/news/politsiia-dokumentuie-naslidky-rosiiskoho-udaru-po-tsentru-chernihova-ie-poraneni).

Reuters reports that one person was killed and that a woman's body was recovered from the rubble after several hours of rescue operations, attributing the update to Chernihiv City Military Administration head Dmytro Bryzhynskyi. The National Police's 20:15 update reported 16 injured as of 19:30 and damage to the shopping centre, pharmacy and other premises, but did not yet report a death. Reuters' page supplies a date but no precise publication time. The exact Bryzhynskyi Telegram post has not yet been recovered.

## Duplicate and classification checks

- No matching Dec. 9 Chernihiv fatality existed in the 244-record main ledger.
- The incident is distinct from the Dec. 2 Chernihiv-region multi-site group.
- The fatality is supported by one `news_report` (Reuters). The National Police `official_statement` supports attack identity, date and location, and documents the earlier injury and damage picture, but does not support the death count.
- The existing Ladder v1.0.4 record is reconciled to this same incident ID; the ledger is now the canonical source record.

## Historical public-minimum treatment

The death is documented in the incident ledger. Available dated snapshots do not establish whether it was included in the public running minimum. Keep `ledger_effective_at: null`, classify the membership question as open, and do not change the Method page's public minimum of 523 through Dec. 9. The raw arithmetic difference is now 50 (573 ledger deaths minus 523 public minimum). This is not a balancing adjustment.

## Updated inventory

- 245 incident records
- 573 final documented deaths
- 759 source records
- 322 revision records
- Public minimum: 523 through Dec. 9, unchanged
- Historical-inclusion register: one open question (Chernihiv) and two formally closed indeterminate cases (Oct. 8 Kyiv and Nov. 12 Bilenke)

The deterministic incident CSV and daily totals were regenerated from `incidents.json`. Daily total for Dec. 9 is now two records / two deaths. The fatality validator, CSV parity check and chronology validator must pass before this checkpoint is considered complete.

## Re-entry

Start with [RESUME-HERE.md](RESUME-HERE.md), [the historical-inclusion register](HISTORICAL-INCLUSION-QUEUE.md) and [the Dec. 10 fatality dataset crosswalk](../notes/FATALITY-DATASET-CROSSWALK-2026-12-10.md). Keep v1.0.3 immutable. Reconcile Ladder v1.0.4 to this ledger before generating a new dated derived snapshot.


## Evidence-classification clarification — Dec. 10

The Chernihiv incident's `evidence_classification` is `media_reported`, not `official_and_media`. Reuters is the source supporting the death. The National Police's earlier update supports the attack's identity, date and location and documents 16 injuries and property damage, but does not report a death. Its presence as an official source must not upgrade the classification of the fatality itself. The exact Bryzhynskyi Telegram post remains unrecovered. The validator now determines evidence classification from sources that explicitly support `death_count` or `count_revision`, rather than from the mere presence of an official source in the incident record. This preserves official context without implying official confirmation of the death.
