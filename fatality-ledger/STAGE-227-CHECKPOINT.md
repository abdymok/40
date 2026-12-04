# Stage 227 checkpoint — Horodnia historical inclusion resolved

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 226](STAGE-226-CHECKPOINT.md)  
**Historical-inclusion queue:** [HISTORICAL-INCLUSION-QUEUE.md](HISTORICAL-INCLUSION-QUEUE.md)

## Decision

The Nov. 25 Horodnia sawmill fatality is an established exclusion from the Nov. 27 public minimum of 435 and its later additive carry-forward to the current 500 public minimum. It remains a valid one-death incident in the ledger. Its `ledger_effective_at` stays null, but the null now means established exclusion, not unresolved membership.

## Dated evidence

Suspilne Chernihiv's archive for Nov. 26 lists its report that one of the men injured in the Nov. 25 sawmill attack died in hospital at **17:49 Kyiv time**. Horodnia community head Andrii Bohdan confirmed the death. The individual incident and death are established.

The public-minimum commit history gives the following sequence:

| Commit | Commit time, Kyiv | Public minimum | What the update adds |
|---|---:|---:|---|
| `25da89e8b82e` | Nov. 26, 14:46:10 | 426 | Five specified Nov. 25–26 deaths; this predates the Suspilne death report |
| `d355623ab647` | Nov. 26, 18:05:28 | 427 | The separate Nov. 26 Zaporizhia death |
| `7bb10a17ae8a` | Nov. 27, 12:17:04 | 428 | The Nov. 26 Odesa fatality |
| `cb4bf1d005d6` | Nov. 27, 12:36:32 | 430 | The Nov. 24 Horodnia woodworking-enterprise fatality and the Kramatorsk rescuer |
| `3c817b062d25` | Nov. 27, 13:04:56 | 433 | Three later recoveries from the Nov. 22 Sloviansk strike |
| `8cef9578ee0b` | Nov. 27, 13:20:47 | 434 | The Izium death |
| `204646d8623a` | Nov. 27, 13:27:21 | 435 | The Kryvyi Rih death |

The 426 baseline was committed before the Suspilne report. The first subsequent public update was committed at 18:05:28 Kyiv time, after the report. Its 426→427 increment is explicitly attributed to the separate Zaporizhia death. The following increments to 435 are individually described and do not include the Nov. 25 Horodnia sawmill death.

The 435 Nov. 27 minimum was carried forward additively. No later public-minimum update adds this death. The evidence therefore establishes exclusion from the 435 baseline and the current 500 minimum. This is stronger than absence from a partial change list: it is a time-ordered, itemized public-update chain beginning before the death report and continuing after it.

Sources:
- [Suspilne Chernihiv, Nov. 26 archive, listing the 17:49 report](https://suspilne.media/chernihiv/archive/2026/11/26/)
- [Suspilne, report on the Horodnia sawmill death](https://suspilne.media/chernihiv/1457979-u-likarni-pomer-odin-iz-poranenih-vnaslidok-ataki-rf-po-pilorami-u-cernigivskomu-rajoni/)
- [Commit setting the 426 minimum](https://github.com/abdymok/40/commit/25da89e8b82e541733ea06ef974f6c45d1e8ac7d)
- [Commit raising 426 to 427 for Zaporizhia](https://github.com/abdymok/40/commit/d355623ab647128474b5cf4b515ecece03a40fd0)
- [Commit raising 427 to 428 for Odesa](https://github.com/abdymok/40/commit/7bb10a17ae8a262028a85ab63771a4c1784c6127)
- [Commit raising 428 to 430 for Nov. 24 Horodnia and Kramatorsk](https://github.com/abdymok/40/commit/cb4bf1d005d6f005a47f26c5da68f52c86bc17c6)
- [Commit raising 430 to 433 for Sloviansk](https://github.com/abdymok/40/commit/3c817b062d259a1406210016fbe6fc924747f505)
- [Commit raising 433 to 434 for Izium](https://github.com/abdymok/40/commit/8cef9578ee0b273880768588e7d235da0d038175)
- [Commit raising 434 to 435 for Kryvyi Rih](https://github.com/abdymok/40/commit/204646d8623a53ff5e0a8deb9ddb1aa49b11773a)

## Ledger change

Updated only the existing Horodnia incident's revision reason to record the established exclusion. No incident, source, death count, event date or revision value changed. The incident remains:

- ID: `UA-CHE-HORODNIA-2026-11-25-SAWMILL-ATTACK`
- Incident date: Nov. 25, 2026
- Documented deaths: 1
- Sources: 2
- `ledger_effective_at`: null, now established exclusion

## Updated queue and totals

- Historical-inclusion queue: **1 unresolved +1 case**, Kyiv, Oct. 8.
- Public provisional minimum: **500**.
- Incident ledger: **228 records, 687 sources, 549 final documented deaths**.
- Raw public-to-ledger arithmetic difference: **49**, unchanged.
- Conditional bridge: **49**, unchanged; the Horodnia +1 moves from unresolved to established exclusions.
- Facility inventory: **157 grouped entries**, unchanged.

No public minimum or ledger death total changes. No balancing adjustment is made.

## Resume point

Continue the Oct. 8 Kyiv citywide-row membership question only if new dated evidence can establish whether the 10:52 citywide row entered the Oct. 11 approximately-80 selected subtotal. Do not repeat Stages 136–138 or the completed 80→148 and 148→421 arithmetic. If no new source can distinguish 82 from 83, preserve that final question as unresolved.

Related records: [Stage 136](STAGE-136-CHECKPOINT.md), [Stage 138](STAGE-138-CHECKPOINT.md), [Stage 171](STAGE-171-GAP-BRIDGE.md), [Stage 225](STAGE-225-CHECKPOINT.md), [Stage 226](STAGE-226-CHECKPOINT.md), [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md), [public-to-ledger reconciliation](RECONCILIATION-2026-12-04.md), [incident ledger](incidents.json) and [Method page](../method/index.html).
