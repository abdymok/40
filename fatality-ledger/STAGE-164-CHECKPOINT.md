# Stage 164 checkpoint — Dec. 4 source-link audit

Base before this pass: `30ba124ac6d397557f465a4c1e56a6059892bb21`.

## Current ledger state

- Incident records: 226
- Source records: 578
- Documented deaths: 547
- Public provisional minimum: 500
- Net public-to-ledger difference: 47
- Revision entries: 292, of which 245 have effective dates and 47 remain undated
- Kyiv completed alerts: 437, totalling 346 hours, 32 minutes and 46 seconds through the Dec. 4, 03:52 all-clear
- Facility groups: 156

No incident death count or public minimum changed during this stage.

## Source-link audit

The initial scan found 21 Telegram channel-homepage or invite URLs in `incidents.json`. The ledger's structural validator accepted them, but the SOP requires a specific public post rather than a channel homepage and prohibits private invite links.

Nineteen entries were corrected:

- Eleven were replaced with specific public post URLs. These include DSNS Zaporizhia, four Kyiv mayor updates, two Dnipropetrovsk Regional Administration updates, one Zaporizhia Regional Administration update, three Bila Tserkva district updates and one Novooleksandrivka update.
- Eight were replaced with public official or news reports because the original Telegram post URL could not be recovered. These cover the Dnipro railway-station fatality update, Izium, Ladyzhyn, Druzhkivka, Lvivka, Chernihiv, the second death in the Nov. 17 Zaporizhia industrial strike and the Nov. 20 Kyiv nationwide tally.
- The private invite-only link for the Koretsky update was replaced with a public Radio Free Europe/Radio Liberty report.

Two Dec. 2 Semikin source entries, for 16:47 and 17:05, were removed. Their exact public posts could not be recovered. They supported only incident identity, date or non-fatality context and neither was referenced by a revision-history entry. The direct 17:10 Semikin post and the other Zaporizhia sources remain.

The 21 audited entries now contain no channel-homepage or invite URLs. The source inventory fell from 580 to 578. The incident-level CSV was regenerated from `incidents.json`. The daily totals CSV is unchanged.

## Validation required after merge

1. Run the fatality-ledger validator and deterministic CSV comparison.
2. Run chronology validation.
3. Confirm the GitHub Pages build and deployment.
4. Confirm the GitLab backup and main-branch ancestry.
5. Scan all remaining source URLs for reachability and non-specific social-profile links.

## Resume point

Continue the full source-link reachability audit across the remaining 578 records. Then resume the 47-death incident-membership reconciliation from Stage 159 without applying a balancing adjustment. The Oct. 8 Kyiv historical-inclusion question remains unresolved. Facility overlaps remain a separate workstream.
