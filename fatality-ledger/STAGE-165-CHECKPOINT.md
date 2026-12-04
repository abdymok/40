# Stage 165 checkpoint — Dec. 4 Horodnia sawmill fatality

## Current authoritative figures

- Public civilian-fatality minimum: **500 through Dec. 4**.
- Incident ledger: **227 records**, **579 source records**, **548 final documented deaths**.
- Raw public-to-ledger arithmetic difference: **48**. This is not a list of 48 identified omissions or surplus deaths.
- Revision history: **293 entries**, of which **245 have confirmed `ledger_effective_at` dates and 48 remain null**.
- Historical-inclusion queue: **two unresolved +1 questions**, the Oct. 8 Kyiv citywide death and the Nov. 25 Horodnia sawmill death.
- Facility register: **156 grouped entries**, represented by **97 linked items** on the Method page. No additional Horodnia facility group was added.
- Kyiv completed alerts: **437**, totalling **346 hours, 32 minutes and 46 seconds** through the Dec. 4, 03:52 all-clear.

## New Horodnia fatality

Suspilne Chernihiv reported on Nov. 27 that one of three men injured in the Nov. 25 attack on a sawmill in Horodnia died in hospital. Horodnia community head Andrii Bohdan confirmed the death to Suspilne and said the man was about 40 and lived in Horodnia.

This is a separate attack and victim from the Nov. 24 strike on a woodworking enterprise in Horodnia, which killed a 61-year-old man. The Nov. 24/25 facility relationship remains unresolved: both reports identify woodworking facilities in Horodnia, but no source provides an address, business name or other discriminating site identifier. The sawmill is not counted as a second physical facility.

The Nov. 25 fatality was absent from the incident ledger and had no separate follow-up in the chronology. It has now been added as:

- Incident: `UA-CHE-HORODNIA-2026-11-25-SAWMILL-ATTACK`
- Incident date: Nov. 25
- Documented deaths: 1
- Source: [Suspilne Chernihiv, Nov. 27](https://suspilne.media/chernihiv/1457979-u-likarni-pomer-odin-iz-poranenih-vnaslidok-ataki-rf-po-pilorami-u-cernihivskomu-rajoni/), citing Horodnia community head Andrii Bohdan
- `ledger_effective_at`: null

The surviving Nov. 27 public snapshot (435) and subsequent dated project updates do not establish whether this death was already included in the public running minimum. The incident is therefore recorded in the ledger but is not added to the public minimum. The historical Nov. 27 snapshot remains unchanged. The new case is added to the historical-inclusion queue rather than treated as a confirmed omission.

The public minimum remains 500. The ledger rises from 547 to 548, and the raw arithmetic difference rises from 47 to 48. This is a separate unresolved membership question, not a balancing adjustment.

## Horodnia facility disposition

Stage 154 had already reviewed the Nov. 24 woodworking-enterprise strike and the Nov. 25 sawmill strike as a possible repeat-site pair. Stage 165 adds the later hospital death to the Nov. 25 incident record but does not change the facility decision. No second site group is added. Keep the physical-site match open unless an address, business name, operator or other discriminating identifier becomes available.

## Stage 164 source-link audit — final QA note

The source-link audit replaced 19 Telegram channel-homepage or invite URLs with specific public posts or public official/news reports and removed two Dec. 2 Semikin entries whose exact posts could not be recovered and which did not support a fatality count. Independent comparison against the base branch caught one legitimate Novooleksandrivka source that had been inadvertently dropped during the cleanup. Its direct post was restored before this checkpoint. The source inventory after that restoration was 578. The new Horodnia source brings the current total to 579.

The incident CSV and daily totals CSV were regenerated from `incidents.json`. The daily Nov. 25 total is now eight records and nine deaths. The public subtotal is unchanged.

## Validation required

1. Run the fatality-ledger validator and deterministic incident-CSV comparison.
2. Run chronology validation.
3. Confirm the historical-inclusion queue and Method page agree on 500 public / 548 ledger / 48 raw difference / two unresolved questions.
4. Confirm the Nov. 25 archive section has the added follow-up and a matching entry count.
5. Review the PR diff for any stale 547/500/47 or 226/578 references that are meant to be current rather than historical.
6. After merge, verify the GitHub Pages deployment and live page. Confirm the GitLab backup and main-branch ancestry.

## Resume point

Continue the full source-link reachability audit across the 579 source records. Then resume the incident-membership reconciliation without applying a balancing adjustment. The current raw difference is 48, and the historical-inclusion queue has two unresolved +1 cases: Kyiv on Oct. 8 and Horodnia on Nov. 25. Keep the Nov. 27 public snapshot at 435 / 473 as a historical checkpoint. Continue facility-overlap work only where new site-level evidence exists. Do not repeat the completed Nov. 24/25 Horodnia site-comparison review or the completed DTEK Odesa and Kyiv bridge reviews.

Related records: [Stage 164 source-link audit](STAGE-164-CHECKPOINT.md), [Stage 159 gap bridge](STAGE-159-GAP-BRIDGE.md), [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md), [Dec. 4 reconciliation](RECONCILIATION-2026-12-04.md), [facility audit](FACILITY-AUDIT-2026-12-04.md), [daily totals](DAILY-TOTALS.md), [incident ledger](incidents.json), [Method page](../method/index.html) and [chronology update](../articles/critical-infrastructure-archive-2026-11.html#2026-11-25-horodnia-sawmill-fatality-update).
