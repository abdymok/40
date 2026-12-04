# Stage 178 checkpoint — Horodnia and DTEK facility-overlap findings

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Horodnia: stronger same-site evidence, still not conclusive

Local reporting now confirms that both attacks were in the city of Horodnia and affected a woodworking enterprise:

- Nov. 24: a drone struck a woodworking enterprise, killing a 61-year-old man.
- Nov. 25: a separate daytime attack struck a sawmill/woodworking enterprise and injured three men aged 47, 50 and 68. One of the injured men later died in hospital.

CHE.CN.UA's Nov. 26 report places the second attack at a woodworking enterprise in Horodnia, not merely somewhere in Chernihiv district. This makes a repeat strike on the same physical site more likely. No address, business name or site identifier proves a match, however.

Disposition: keep the two attack incidents and their victims separate in the fatality ledger. Do not add a second facility group. The Nov. 25 event remains pending for exact facility identity.

Sources: [CHE.CN.UA, Nov. 24 attack](https://che.cn.ua/index.php/viyna/item/rosiiany-vdaryly-po-derevoobrobnomu-pidpryiemstvu-v-horodni-zahynuv-cholovik/); [CHE.CN.UA, Nov. 25 attack](https://che.cn.ua/index.php/viyna/item/na-chernihivshchyni-vnaslidok-atak-bpla-poraneno-trokh-cholovikiv-poshkodzheni-budynky-ta-pidpryiemstva/); [Suspilne, Nov. 25 attack](https://suspilne.media/chernihiv/1457420-na-cernihivshchini-vnaslidok-ataki-rf-zagorilasa-pilorama-travm-zaznali-troe-colovikiv/); [Suspilne, Nov. 27 death update](https://suspilne.media/chernihiv/1457979-u-likarni-pomer-odin-iz-poranenih-vnaslidok-ataki-rf-po-pilorami-u-cernihivskomu-rajoni/).

## DTEK Odesa: split the Nov. 24 and Nov. 25 events

The source trail establishes two separate events that the previous chronology entry had combined:

1. **Nov. 24 evening:** a DTEK Odesa Grids production site in Podilsk district was damaged. Windows and doors were shattered and 16 special-purpose vehicles were damaged. No employees were injured.
2. **Overnight Nov. 24–25:** DTEK distribution networks and the trunk networks of another energy company were damaged. Around 9,000 households in parts of Odesa and Bolhrad districts temporarily lost power. No individual substation or asset was identified.

The chronology archive was corrected accordingly:
- The Nov. 24 entry now describes only the production-site strike in Podilsk district.
- A separate Nov. 25 entry records the distribution-network damage and outage.
- The Nov. 25 archive section count was raised from 25 to 26.
- The Nov. 25 section is a static archive section in the current page structure and has no matching day key in the November archive-index JSON. No index key or main-page pointer was added.

## DTEK production-site overlap candidate

The Nov. 16 attack damaged DTEK energy facilities in northern Odesa region and a company production site. The Nov. 24 production-site strike is explicitly located in Podilsk district. These reports concern the same operator, same asset type and overlapping northern Odesa geography, so they are a likely repeat-site candidate.

A 2024 DTEK procurement record identifies a production site in Podilsk at Energetykiv Street 12B, but it does not prove that the Nov. 16 damage was at that address. Keep Nov. 16 and Nov. 24 as one likely site candidate pending exact confirmation, not two established facilities.

The Nov. 3 and Nov. 17 southern Odesa energy-facility reports remain possible overlaps with the Oct. 20 group of five facilities. The Nov. 20 unnamed DTEK facility serving Odesa and Rozdilna districts remains unlocated. The Nov. 25 distribution-network damage does not identify a separate site.

## Inventory effect

- No new facility group added.
- Working inventory remains 153 grouped entries.
- No fatality-ledger records, deaths, revision history, public minimum, effective dates or CSV totals changed.
- The chronology correction separates two events without changing any casualty count.

## Resume point

Continue with the remaining facility-overlap candidates and the source checks for DTEK's Nov. 3, Nov. 17 and Nov. 20 Odesa facilities. Keep all unresolved asset identities pending. The three Stage 169 manual-retrieval cases have been reviewed and are not established as dead links.


## Facility-count correction added in Stage 186

The facility count recorded above was taken from a stale subsection of the audit. The master facility list in `method/index.html` and the close-out section of `FACILITY-AUDIT-2026-12-04.md` showed 156 grouped entries before the Puri Chveni site was added. Puri Chveni was absent from the 76-entry baseline and the previous 97 linked additions. Its addition raises the correct current total to 157. This supersedes the 153 figure above.
