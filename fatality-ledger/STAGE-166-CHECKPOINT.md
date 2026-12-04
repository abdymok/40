# Stage 166 checkpoint — Dec. 4 source specificity and Kharkiv location audit

## Current figures

- Public civilian-fatality minimum: **500 through Dec. 4**.
- Incident ledger: **227 records**, **580 source records**, **548 final documented deaths**.
- Raw public-to-ledger arithmetic difference: **48**. This is not a list of 48 identified omissions or surplus deaths.
- Revision history: **294 entries**, of which **246 have confirmed `ledger_effective_at` dates and 48 remain null**.
- Historical-inclusion queue: **two unresolved +1 questions** — the Oct. 8 Kyiv citywide death and the Nov. 25 Horodnia sawmill death.
- Facility register: **156 grouped entries**, represented by **97 linked site items** on the Method page.
- Kyiv completed alerts: **437**, totalling **346 hours, 32 minutes and 46 seconds** through the Dec. 4, 03:52 all-clear.

## Source specificity audit

The Stage 164 pass corrected 19 Telegram channel-homepage or invite URLs and removed two Dec. 2 Semikin entries whose exact posts could not be recovered and which did not support a fatality count. A later independent pattern scan found ten additional Telegram channel-preview URLs that the first scan had missed. All ten have now been replaced with specific direct post URLs or public reports:

1. DSNS — Sloviansk private-sector strike, Oct. 18.
2. Cherkasy Regional Administration — Tamara Yasynska, Oct. 26.
3. Uman City Council — Tamara Yasynska, Oct. 26.
4. Kherson Regional Administration — Central district minibus fatality, Oct. 25.
5. Kherson Regional Administration head Oleksandr Prokudin — same minibus fatality.
6. Kyiv Mayor Vitaliy Klitschko — Kyiv attack, Oct. 26.
7. Kyiv City Prosecutor's Office — Kyiv attack, Oct. 29.
8. WeUkraine — specific report on the separate university-building strike, citing Kharkiv Mayor Ihor Terekhov, Nov. 26.
9. Kharkiv Regional Prosecutor's Office — Novobavarsky high-rise strike, Nov. 26.
10. Kherson Regional Administration head Oleksandr Prokudin — Komyshany fatality, Nov. 26.

The generic Facebook profile link for the Sloviansk Nov. 26 strike was also replaced with a specific Ukrinform report. A full pattern scan now finds no Telegram channel-homepage/preview URLs and no generic Facebook profile URLs in the ledger. The source-link audit has corrected 29 Telegram links in total, removed two unsupported Telegram entries and replaced one generic Facebook profile link. This is a specificity audit, not yet a reachability check of all 580 links.
A subsequent reachability review replaced two older Telegram links with specific public sources: the Nov. 22 Bila Tserkva district death now links to the accessible Radio Free Europe/Radio Liberty report, and the Nov. 16 Dnipro morning fatality now links to the Dnipropetrovsk Regional Prosecutor's direct post. The Nov. 25 Bila Tserkva Tkachenko post was confirmed through the Ukrainska Pravda article's source link. Its source note was corrected from two deaths to one. These changes do not alter the incident count or death sum.


## Kharkiv Kyivskyi district location correction

The Nov. 26 fatality record previously attributed an 86-year-old woman's death to a strike on a university building. The Kharkiv Regional Military Administration's Nov. 26, 13:49 update locates the fatality at a private house. Its Nov. 27 daily update confirms an 86-year-old woman was killed in Kharkiv during the previous day's attacks. The university-building strike reported by Mayor Ihor Terekhov was a separate event.

The ledger record has been corrected and renamed to `UA-KHA-KHARKIV-KYIVSKY-2026-11-26-PRIVATE-HOUSE-DRONE-STRIKE`. The earlier Ukrinform attribution is retained as historical context, not as the final location source. The direct Terekhov post now identifies the separate university strike. The official Nov. 27 OVA update was added as a new source. One location-correction revision was added with an effective date of Nov. 26.

The death count remains one. The incident record count and death sum are unchanged. The new official source raises the source inventory from 579 to 580. The revision history rises from 293 to 294 entries, of which 246 are dated and 48 remain null. The public minimum remains 500 and the raw arithmetic difference remains 48.

## Horodnia inclusion question remains open

Stage 165 added the separately documented Nov. 25 Horodnia sawmill death to the ledger. Suspilne reported on Nov. 27 that one of three injured men died in hospital, citing Horodnia community head Andrii Bohdan. The death is established, but the surviving Nov. 27 public snapshot does not establish whether it was already included in the public minimum. Its `ledger_effective_at` remains null. Do not add it to the public minimum until the historical membership question is resolved.

## Validation required

1. Run the fatality-ledger validator and deterministic incident-CSV comparison.
2. Run chronology validation.
3. Confirm the renamed Kharkiv incident ID is unique and the revision-to-source references remain valid.
4. Confirm the current figures agree across the README, Method page, reconciliation, daily totals and historical-inclusion queue.
5. Continue a systematic reachability check across the 580 source URLs. The pattern scan does not prove that every link loads.
6. After merge, verify the GitHub Pages deployment and GitLab backup.

## Resume point

Continue the full reachability audit across the 580 source records. Then continue the incident-membership reconciliation without a balancing adjustment. The current raw difference is 48, with two unresolved +1 cases: Kyiv on Oct. 8 and Horodnia on Nov. 25. Keep the Nov. 27 historical snapshot at 435 public / 473 ledger. Continue facility-overlap work only where new site-level evidence exists. Do not repeat the completed Stage 164 source-root cleanup, Stage 165 Horodnia incident review or Stage 154 initial Horodnia facility comparison.

Related records: [Stage 164](STAGE-164-CHECKPOINT.md), [Stage 165](STAGE-165-CHECKPOINT.md), [Stage 159 gap bridge](STAGE-159-GAP-BRIDGE.md), [reconciliation](RECONCILIATION-2026-12-04.md), [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md), [facility audit](FACILITY-AUDIT-2026-12-04.md), [Method page](../method/index.html), [incident ledger](incidents.json) and [chronology archive](../articles/critical-infrastructure-archive-2026-11.html).
