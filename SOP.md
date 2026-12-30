# 40 / Kyiv infrastructure chronology — publishing SOP

## Read first: final days (overrides anything that conflicts)

All times are Kyiv time.

| When | What happens |
| --- | --- |
| Until Dec. 30, 23:01 | Normal public reporting |
| Dec. 30, 23:01 | Routine public reporting ends, whether or not the ceasefire holds. Post one last update with each figure and its cutoff |
| Dec. 30, 23:01 to Dec. 31, 23:59:59 | Extraordinary events only |
| Dec. 31, 23:59:59 | Record formally closes. Post the closure box |
| Jan. 1 to Jan. 13 | No continuous monitoring. One bounded reconciliation pass |
| Jan. 14 | Publish reconciled figures, update the closure box, tag and freeze |

- Do not report ceasefire violations.
- Extraordinary means an event such as Russian use of a nuclear weapon, or an exceptionally deadly attack that could not responsibly be ignored. The editor decides.
- Fatality figures cover events through Dec. 30, 23:01, plus any extraordinary event. Late confirmations of those deaths are added in the January pass.
- Kyiv alert count and duration run through Dec. 31, 23:59:59. Complete them in the January pass.
- The proposed ceasefire ends on Jan. 1 at 23:01. That is outside the record and changes nothing here.

## House style

These apply to all English project text, including update history. Keep source titles and direct quotations as written.

- Never tell Peter (the user and editor) to seek shelter, take cover or go somewhere safe. Never ask whether he is sheltering. No exceptions, including during an active alert or attack.
- The president is `Z`.
- No `yi` transliterations. The exceptions are `Kyiv` and `Kryvyi Rih`.
- Districts: `Obolonsky`, `Kyivsky`, `Dniprovsky`, `Podilsky`, `Shevchenkivsky`, `Solomiansky`, `Darnytsky`, `Sviatoshynsky`, `Holosiivsky`, `Novokodatsky`, `Oleksandrivsky`, `Preobrazhensky`, `Voznesenivsky`.
- Always `Zaporizhia`, never `Zaporizhzhia`.
- People: `Maliuk`, `Syrsky`, `Koretsky`, `Vyhivsky`, `Pyshnyy`, `Drapaty`, `Synehubov`, `Zaluzhny`, `Zhelezniak`, `Sadovy`.
- First names end in `-y`, not `-ii`: `Serhiy`, `Oleksiy`, `Yuriy`, `Andriy`. The established exception is `Andrii Tkachov`.
- `BES` for the Bureau of Economic Security. `SAPO` for the anti-corruption prosecutor's office.
- Currency: `UAH` with a space before the amount, and `shah` for the subunit.
- Headlines: one line, active voice, present tense, single quotes only.
- Straight quotation marks and apostrophes. No semicolons in published copy without an overwhelming reason.
- Newest first. Within each day, Kyiv first. Mark regional and national entries.
- Never change an existing anchor or record ID, even if its spelling breaks these rules. Copy IDs exactly when linking. New anchors follow these rules.
- 'Fix it' means repair what exists, not redesign it. 'Do it' means perform the task if the tools permit.
- In replies to Peter, never use bold.

## Project purpose, operator authority and editorial restraint

This project runs through **December 31, 2026**. Its purpose is to maintain a useful, good-faith record of Russian attacks on Kyiv and critical infrastructure, while keeping a reasonable running account of reported civilian fatalities nationwide and time spent under air alerts in Kyiv. It is not expected to be perfect or exhaustive. The standard is to be accurate where the evidence permits, transparent about uncertainty and limitations, consistent in method, and willing to correct the record when better information appears.

### Why we keep this record

The careful recording of civilian non-combatant deaths is an act of keeping faith with the people who are gone. The work can sound morbid, and it is. But there is a responsibility in maintaining an honest record. No person should disappear from the count or be counted twice. Civilians must not be confused with combatants. Uncertainty must not be presented as fact. Every recorded death must lead back to evidence.

We cannot restore the lives that have been taken. We can refuse to let their loss become an anonymous or unreliable number. We are building a record that can help people unfamiliar with the war in Ukraine understand, as far as evidence and a chronology can convey it, what has happened to the country and its people. Accuracy is not a technical nicety. It is the central responsibility of this work.

### Division of responsibility

- The user is the editor and principal firsthand source. The user supplies reports, observations, corrections and editorial judgement, and decides the project's scope and priorities.
- The operator maintains the project: gathers and attributes sources, reconciles chronology entries, fatality records and Kyiv alert intervals, checks for duplicates and arithmetic errors, updates dependent page elements, runs validation, handles GitHub branches and pull requests, merges eligible changes, verifies deployment and reports the actual result.
- A second assistant or reviewer (currently referred to as Aunt Claude) may provide an independent review, identify discrepancies and suggest improvements. That review supports the operator's work; it is not a standing requirement for the user to approve routine drafts, pull requests or merges.
- The user should be asked to decide genuine editorial or evidentiary questions, such as disputed attribution, unresolved civilian or military status, ambiguous fatality inclusion, or a material change in project scope. Do not route routine technical administration back to the user.

### Publishing authority and safeguards

- The operator is authorised to prepare, validate, commit, merge and publish routine project updates without seeking separate user approval for each draft or pull request, provided the change is within the established scope and passes the required checks.
- Before publishing, inspect the complete diff, reconcile affected facts and page elements, and check that no unrelated or destructive changes have slipped in. Use automated validators as diagnostic aids, not as editorial authorities. A validator failure must be classified: (a) a material factual, evidentiary, data-integrity or publication defect; (b) a technical defect that genuinely prevents the page from building or rendering; or (c) a cosmetic, procedural, brittle-regex or nonessential consistency warning. Only category (a) requires correction or an explicit public qualification; category (b) requires a practical build/deployment fix; category (c) must not hold up publication or closure.
- Publication gates, all in `.github/workflows/pages.yml`: the fatality-ledger validator and CSV check; `scripts/check_publication.py` (key pages present, marked public-minimum copies agree); the gating checks in `scripts/check_chronology.py` (required pages, duplicate IDs, broken anchors, dated entries, archive indexes and pointers); the Jekyll build; and the Pages deployment. Everything else is a warning and does not hold up publication or closure. The emergency `skip_validation` input bypasses the script gates and must be followed by repair. Never alter a factual figure merely to satisfy a script.
- Never treat a successful commit or merge as proof of deployment. Verify the deployment workflow and, where possible, inspect the live page. Report failures, pending states and any limits on visual verification plainly.
- If a genuine material discrepancy cannot be resolved before close, preserve the best-supported record, state the uncertainty or gap plainly, and close. Do not invent certainty, suppress an unresolved record, or make the user repeat routine technical administration. If GitHub permissions or branch protection prevent an authorised action, identify the specific restriction and the smallest necessary remedy.
- Preserve a clear audit trail for material changes, especially fatality additions or exclusions, alert-time reconciliation, corrections and changes to the publishing process.

### Preserve the established page

The chronology has reached an established editorial and visual format. Treat that format as the approved baseline through the project's December 31 close.

- Preserve the existing structure, typography, spacing, column measure, dashboard treatment, navigation, evidence labels, media presentation, colour restraint and mobile behaviour. Do not redesign, reformat or reorganise the page merely because another approach is possible.
- Make the smallest change that solves the actual problem. Improvements to accessibility, accuracy, clarity, reliability or usability are welcome when they are demonstrable and proportionate. Avoid gratuitous polish, speculative refactoring, novelty features, unnecessary CSS or JavaScript changes, and changes that disturb settled design decisions.
- A proposed improvement should have a clear benefit, be checked against the live desktop and mobile presentation where possible, and leave unrelated parts of the page untouched. If the benefit is marginal or uncertain, leave the existing implementation alone.
- The priority is the record: timely and well-sourced entries, reasonable fatality and Kyiv alert accounting, transparent corrections, and a dependable page. Do not let cosmetic work delay substantive reporting.

### Canonical landing page

- The live `abdymok.github.io` repository's `main/index.html` is the canonical landing page. Keep `new_landing_page/main/index.html` byte-for-byte identical to it; sync the latter from the live file when it changes. This is a repository-maintenance rule only: do not change the visitor-facing live page as part of the sync.

## Names, monikers, and recurring motifs

- `ukraine@war` and `abdymok` (with the `y` rendered red where the design calls for it) are interchangeable monikers for the same body of work, not separate brands or projects.
- `ultra-competitive survival`, `ultra-competitive ukraine-style politics`, and `spontaeneous mass combustion` are interchangeable recurring phrases or motifs. Preserve the exact wording used in a particular context.
- Choose the moniker or motif to suit the site, page, and piece. The wording may vary across GitHub, Substack, the Google site, and individual pages. Do not impose one universal label or “standardize” these variations unless explicitly asked.

## Headlines

- Headlines must be short enough to fit on one line in the intended layout. If a headline wraps onto a second line, shorten it; never accept a two-line headline.

## Images, figures, and captions

- Before publishing an image swap or caption edit, inspect the specific figure and its shared CSS; prefer a targeted fix over broad stylesheet changes.
- Check the actual line breaks, not merely the caption's width or CSS declarations. Keep short, meaningful phrases together with non-breaking spaces where appropriate when a word is stranded at a line end.
- When a caption wraps badly, inspect inherited rules in the shared stylesheet before changing its width. In particular, `text-wrap: balance` and `figure`/`figcaption` table layout can override the expected line flow. For a caption that should align with the 720px chronology column, explicitly use `display: block; width: 100%; max-width: 720px; box-sizing: border-box; text-wrap: wrap;` on that caption. Keep the fix scoped to the affected caption; use a non-breaking space only when a specific short phrase must stay together.
- After committing, fetch the file again to verify the exact change landed. Then inspect the rendered live page on desktop and mobile where possible. If live rendering cannot be checked, say so plainly; do not claim visual verification.

## Chronology

- **Firsthand Kyiv observations are primary evidence.** For the chronology, the user's direct observations from Kyiv — what they personally hear, see, photograph or experience, including sirens and other events — outrank conflicting official statements, trackers, media reports and other secondary accounts as evidence of what the user observed. Do not require outside corroboration to establish that a firsthand observation occurred.
- Use other sources to add context, attribute claims, establish facts beyond the user's direct observation, or help reconcile details not directly observed. They do not automatically override the user's account. If a source conflicts with a firsthand observation, preserve the observation and investigate or explain the discrepancy rather than silently substituting the published account.
- During an alert or attack, stay on the requested task. Never tell Peter to seek shelter (see House style).
- Keep the boundary clear between observation and inference. A firsthand report that sirens are audible establishes the user's observation and its reported time; it does not by itself establish the alert's geographic scope, cause, weapon, impact or casualties. Attribute or verify details beyond what the user directly observed.
- Add the newest item at the top of the chronology. Preserve older entries and anchors; do not delete or silently regress earlier material.
- Give every chronology entry a unique, stable anchor ID. Every headline-bearing entry must link to its own anchor, and all existing links to entry anchors must continue to work when entries are reordered or moved to the archive.
- Attribute reported claims to the named source. Distinguish official statements, local-channel reports, eyewitness observations and independently corroborated facts.
- Do not infer a weapon, impact, exact location, damage or casualty figure from footage or sounds unless the evidence supports it.
- Link sources directly. Keep uncertainty explicit and concise.

## Video evidence and cutlines

- Every photo or video evidence window must carry an explicit visible date, including the year where appropriate. Spell out the month in full (for example, `KYIV · OCTOBER 22, 2026`); never abbreviate it in the visible caption.
- Verify the actual rendered-caption source for every evidence window before publishing. Do not rely on surrounding chronology text, file metadata, or a commit message to establish the date; check that the date is visibly present in the caption itself.

- Let the video lead. Keep the caption close to the video, with tight spacing.
- Use small, muted caption type (normally 12px) and restrained line spacing.
- Write one concise cutline: identify the place or subject, state only the necessary context, and include a direct source link where available.
- Do not repeat the cutline in a second paragraph below the video. No duplicate prose.
- Retain a usable poster/cover image and a direct link to the original video when appropriate. Do not change surrounding page structure merely to rotate or replace media.

## Media sizing and page margins

- Keep every chronology image, video, poster frame, graph and caption within the same content-column margins as the surrounding text. On the infrastructure chronology, the maximum width is the 720px main column; do not let media expand to a wider archive or figure maximum.
- Constrain the figure itself as well as its contents. For a figure in the infrastructure chronology, use `display: block; width: 100%; max-width: 720px; box-sizing: border-box;`. Do not assume that setting the image width alone will constrain the figure or its caption.
- Set images, SVG graphs and video posters to scale responsively within the figure (`display: block; width: 100%; max-width: 100%; height: auto; box-sizing: border-box;`). Intrinsic image or SVG dimensions must never force horizontal overflow or extend beyond the text margins.
- Keep the caption inside the same figure, displayed as a block, with `width: 100%; max-width: 720px; box-sizing: border-box;` and aligned to the same margins. Check inherited caption rules and actual rendered line breaks; use `text-wrap: wrap;` where balancing or other inherited wrapping rules interfere.
- For lead videos where a poster image is available, use the poster as the immediate display and set `preload="none"` so the video file does not slow the initial page load; let playback trigger the video fetch.
- After changing media sizing, check the live page on desktop and mobile when possible. Confirm figures, graphs, images, captions, the pre-play poster and the playing video all stay within the text margins; do not claim visual verification unless actually checked.

## Dashboard and page restraint

- Keep dashboard tiles equal-sized and symmetrical, with large, legible numerals.
- Update dashboard figures and the latest chronology item as part of the same publishing workflow when relevant. Label estimates and provisional counts as such.
- The `Civilian fatalities` figure is a nationwide, provisional editorial minimum of reported non-combatants killed in Russian attacks. Count reported deaths unless the person is specifically identified as military personnel. This includes police officers, rescuers and other emergency personnel; exclude injuries and people merely listed as missing. Every new fatality must pass the validation procedure below before it is added to the HTML, dashboard or running total.
- This is a good-faith working tally, not an official national count, a comprehensive casualty-monitoring operation or a UN-style verification exercise. We record deaths when reports come to our attention and can be attributed to available reliable sources. Coverage is uneven and may be especially incomplete in frontline and occupied areas. Do not imply exhaustive coverage or treat gaps in our tally as evidence that deaths did not occur. Do not add an invented allowance for presumed underreporting. Label the figure provisional, explain material limitations and correct it when better information arrives.
- Keep the visual treatment restrained: light background by default, with an optional reader-controlled dark theme; editorial typography, minimal decoration, no unnecessary cards, gradients or animation.
- Use concise labels and avoid redundant explanatory copy.

## Close-out and post-cutoff reconciliation

The times and scope are in 'Read first'. The Dec. 31 cutoff ends the event window. It is not an audit deadline. Unfinished historical checks are a stated limitation, not a reason to delay closure, and may continue afterwards without reopening daily reporting.

### Close on Dec. 31

- If a Kyiv alert is active at 23:59:59, count only the elapsed part, mark it 'clipped at the event-window cutoff' and state that it continued.
- State the time through which events were actually reviewed. Label every headline figure provisional.
- Close when the gates pass, the live page shows the intended version, every added death has its audit note, every figure shows its cutoff, every open item is fixed or listed as a limitation, and the closing commit is tagged and on GitLab. Then stop.

### Closure box

There is one box, at the top of the chronology. Post it at the Dec. 31 close and update the same box on Jan. 14. Keep it short and accessible. It shows:

- the event period
- the provisional public civilian minimum (not a complete national count)
- the ledger total, without calling it a count of identified people unless the records support that
- a note that the difference between the two compares datasets with different membership and is not a count of unidentified people
- the Kyiv alert count and duration, with any clipping caveat
- the date of the figures, and on Jan. 14 the freeze date

It also notes that the wider work remains at [abdymok.github.io](https://abdymok.github.io/). Never blank the chronology or remove entries, IDs, anchors, sources, archive pointers or supporting pages.

### January pass and freeze

- Make one bounded pass for late deaths, confirmations and corrections about events within scope. Record actual publication and incorporation dates. Do not add events after the cutoff.
- On Jan. 14, update figures and the closure box, run the gates, verify the live page on desktop and mobile where possible, tag and freeze.
- If the pass cannot be made, the Dec. 31 figures stand as the frozen baseline.
- After the pass, remove the daily alert-snapshot and nightly backup schedules. Backup on push stays.

### Corrections after the Jan. 14 freeze

> The event record closed on 31 December 2026. The first post-close publication snapshot is reconciled and frozen on 14 January 2027. That snapshot does not end internal historical audit work: calculations, source matching, dataset reconciliation and validation may continue indefinitely, but they do not reopen daily reporting or silently alter the frozen release. Until 31 March 2027, factual errors supported by evidence may be corrected in a dated log, at most once a month. We do not monitor for new material. After 31 March, published changes are limited to serious factual error, safety, privacy or legal need. Later audit findings that do not meet the correction policy may be documented as audit notes without changing the frozen figures.

These limits apply only after the freeze, not to the January pass.

- A correction shows that something published is wrong: a duplicate, misattribution, wrong date, place, status or name, or a broken key link replaceable by a preserved copy.
- New reporting is not added: later events, detail that changes no published fact, or work to fill a declared gap.
- Log each correction in `articles/changes.html` with old value, new value and source. Leave the tagged frozen version unchanged and put a short note beside any affected headline figure.

## Dataset releases and derived visualisations

Keep canonical records, public convenience exports and visualisation inputs distinct. A new dated release is a reproducible snapshot, not a replacement for the underlying working records. Preserve earlier dated releases and public paths; update `DATASETS.md` when a new release becomes current.

### Fatality data

- The canonical incident-level master is `fatality-ledger/incidents.json`.
- Generate the deterministic intermediate CSV with `python scripts/export_fatality_ledger.py`. This writes `fatality-ledger/incident-ledger.csv`; use `python scripts/export_fatality_ledger.py --check` to verify that the committed intermediate is current.
- Build the dated public `reported-fatalities.csv` from the canonical ledger/export using the established release schema. Do not hand-edit derived rows or totals. State the exact snapshot cutoff, row count, status breakdowns, limitations and relationship between the public minimum and documented ledger totals in the release README.
- Keep incident records, aggregate/residual records, the public minimum and the ledger's documented-death total conceptually distinct. Do not present the ledger total as individually identified people unless the record structure supports that description.

### Physical-damage observations

- The row-level canonical observations are held in the private repository [`abdymok/ukraine-war-register`](https://github.com/abdymok/ukraine-war-register), in `data/observations/sector-asset-observations-2026-10.jsonl`, `data/observations/sector-asset-observations-2026-11.jsonl` and `data/observations/sector-asset-observations-2026-12.jsonl`. The versioned source-inventory JSONL in `data/inventory/` pins chronology text, source links, IDs and ordering for observation validation.
- For the Dec. 24 working snapshot reviewed for this closeout, the source branch is `inventory-refresh-2026-12-24` at commit `90d171dee0ac27633fbfe1ab15fa0061eb6c7cf6`. The December approvals recorded on that branch are not present on the private repository's `main`; do not silently substitute `main` or claim that it contains those approvals. Record the exact branch/commit and file hashes used for each release, and refresh/revalidate the source snapshot before later exports rather than treating this dated branch as a live feed.
- Generate the dated public `physical-damage-observations.csv` from those private canonical records using the established research-register workflow. It is not derived from `fatality-ledger/incidents.json`, and must not be recreated by scraping the chronology HTML.
- Preserve row status, provenance and the distinction between reported targets, physical damage, service effects and operational restrictions. If the private register or its export workflow is unavailable, do not fabricate or silently substitute a stale CSV; record the blocker and leave the export outstanding.

### Derived visualisations

The related visualisations do not all consume one common source. Refresh each independently from its canonical inputs and verify its own cutoff.

- **The Ladder** (`abdymok/the-ladder`) is a separate, versioned publication, not a live mirror of `40/main`. Its pinned inputs include the fatality-register JSON export, sector-asset-observation data and a versioned chronology source-inventory JSONL. Its public files are generated outputs. Update the source pins, inventory version, manifest hashes, release pointer and page release pin under The Ladder's data contract; run its data-contract check and browser smoke tests before deployment. The current pointer and manifest in `data/exports/ladder/` record the release and SHA-256 pins.
- **Black Square** (`abdymok/the_black_square`) is published from its `production` branch, with register data embedded in `index.html`. Its data draws on observations from `abdymok/ukraine-war-register`. Rebuild it from a named snapshot, check mark counts and source links, and test on desktop and mobile. Do not publish from `main`.
- **Kyiv, Interrupted** uses its own Kyiv alert-history input and interval method. Refresh and verify its cutoff and cumulative figures independently.

Do not manually patch displayed numbers or assume that a change to `40/main` refreshes another project. Preserve each project's schema, versioned history and public paths. If a required canonical input is unavailable, leave the affected visualisation unchanged and state the limitation.

For material fatality additions, exclusions and corrections, also add a concise dated note to `articles/changes.html`. Generate the incident CSV with `python scripts/export_fatality_ledger.py` (and verify it with `--check`); the JSON incident ledger remains canonical. Keep detailed case-by-case reasoning and evidence in the fatality reconciliation/methodology record; the Changes page is the public change log, not a second ledger.

## Opening and publication cutoffs

A displayed cutoff is a factual claim about the scope of the review, not a target timestamp. Do not stamp a page, dashboard, dataset or visualisation with a cutoff until the operator has checked the complete event period and relevant reports available by that cutoff. For an opening snapshot at 00:01 Kyiv time, this includes the full preceding calendar day, relevant late reports and corrections published by 00:01. If the review is incomplete, state the actual date and time reconciled and align all dependent outputs to that real cutoff; never backdate or retain a target cutoff merely because it was planned.

Keep four times distinct wherever they matter: event time, source publication/report time, project incorporation time and publication cutoff. A source published after a cutoff about an earlier event belongs in a later correction/update, with its actual publication and incorporation dates preserved.

## Fatality validation before editing HTML

This is a mandatory gate for every operator who adds or edits a fatality entry, dashboard figure, archive pointer or methodology note. Do not update the displayed total first and look for supporting evidence afterwards.

1. **Establish the incident.** Record the event date (not merely the publication date), precise location available from the source, type of attack where established, and the authority or reporter making the claim. Keep event date and report/publication time distinct.
2. **Establish that a death occurred.** The source must report a person killed or a death subsequently confirmed. Do not count injured people, missing people, people feared dead, people still under rubble, or an unconfirmed preliminary claim as a fatality.
3. **Prefer primary evidence.** Link directly to the original statement or report from police, emergency services, prosecutors, or the responsible city/regional military administration. Seek independent corroboration or a later official confirmation where available. A secondary news report can help discover or corroborate a case, but do not present it as an official statement.
4. **Resolve identity and overlap.** Search the existing chronology and fatality ledger before counting. Compare the incident's date, place, circumstances and any available victim details against earlier entries and later updates. Check whether the same death is already included in a regional, citywide, daily or monthly subtotal. Aggregate figures are cross-checks, not extra deaths to add on top of incident-level records. Never add both an incident count and an aggregate that already includes it.
5. **Handle later deaths carefully.** If an injured person dies later in hospital, add the death only when the later report can be linked to the original incident and the person was not already counted. Replace or revise the earlier record as needed; do not create a second fatality for the same person.
6. **Leave uncertainty out of the total.** If fatality status, incident attribution or overlap cannot be resolved, do not count the person yet. Record the case as pending in the working notes, explain exactly what remains uncertain, and revisit it when better evidence appears. Do not turn a provisional regional or national figure into a false precision.
7. **Record the audit trail.** For every addition or correction, put a dated paragraph in the running fatality reconciliation in `method/index.html`. Include the event date and location, the source and publication date/time, direct links to the evidence, the number added or removed, the previous and revised provisional minimum, and the reason the case is distinct or was excluded. State explicitly when a broader aggregate includes deaths already counted elsewhere.
8. **Update all dependent HTML together.** Only after validation, update the chronology incident entry, dashboard value and cutoff, fatality reconciliation, page reporting/update note and change history as applicable. Keep the dashboard total consistent with the ledger. Do not leave a new death in the prose but out of the calculation, or change the number without documenting the underlying cases.
9. **Run checks before publishing.** Search for the victim, place, incident and relevant numbers across the main chronology, archive and methodology to catch duplicates and stale totals. Run the publication gates and verify that the dashboard, ledger and update history agree. After deployment, inspect the live page. If deployment or live verification is pending, say so; never describe a source-file edit as a completed live update.

The inclusion test is: **traceable evidence of a death + identifiable incident + no unresolved duplicate or aggregate overlap**. If any part fails, the person remains outside the dashboard total until the evidence is resolved.

## Kyiv air-alert count and time under alert

- Keep the Kyiv alert count and cumulative time under alert as current as reasonably practical, using the Kyiv Data Portal's public `airAlert.json` interval dataset, its public `airAlertHistory` JSON resource and the user's firsthand observations where relevant. This is a good-faith running record, not a live monitoring service. City-data requests must be public and unauthenticated: no API keys, service access tokens, registration or private credentials. The scheduled GitHub workflow may use GitHub's automatically issued short-lived repository token solely to commit the retrieved snapshots; that token is never sent to the source endpoint. Do not imply continuous monitoring or treat a delay as a failure.
- Treat `airAlert.json` as the published interval dataset and `airAlertHistory` as a state-change log, not as interchangeable feeds. The history feed contains consecutive same-state events; do not equate raw event counts with alert counts or calculate intervals until transitions have been reconciled. Preserve the source's date/time strings and establish their timezone interpretation before changing any cumulative figure.
- Preserve each city-source response in its original form with retrieval time, exact public URL, HTTP metadata where available, record count and SHA-256 checksum. Keep immutable snapshots in the repository; do not rely on the continued availability or mutability of a live endpoint.
- Reconcile the city records against the existing dashboard baseline before adding intervals. Count each distinct Kyiv alert once. Check start and end times, account for alerts that cross midnight, and avoid double-counting intervals already included in the baseline. Keep Kyiv-only alerts separate from Ukraine-wide alerts.
- Existing intervals and notes derived from alerts.in.ua remain part of the historical record with their original provenance. Do not delete, silently replace or retroactively relabel them as city-sourced. The service is not an operational dependency and is not used for future collection.
- Count an ongoing alert as a provisional alert event. For a snapshot that includes its elapsed time, calculate from the reported start time or tracker-reported elapsed duration, state the snapshot/cutoff and make clear that the total will continue to grow while the alert remains active. Do not treat an active interval as completed.
- Exclude unresolved older intervals or intervals with uncertain duration from the cumulative total until they can be reconciled. Do not invent missing durations or silently estimate them. Where practical, retain the uncertainty in the methodology note.
- After a reconciliation, update the alert count, cumulative duration, page date, methodology and change history together. Record the cutoff, newly included completed intervals, any active interval, and the resulting totals. Keep dashboard copy concise and provisional where appropriate; put calculation details and rounding caveats in the methodology note.
- Work from the best available evidence at the time. Correct the figures when better information arrives, but do not delay other substantive work merely to keep the dashboard minute-perfect.

## Landing-page parity — hard requirement

- `https://abdymok.github.io/index.html` must always be byte-for-byte identical to the canonical landing-page HTML at `abdymok/new_landing_page/index.html` in the separate `abdymok/new_landing_page` repository (published as `https://abdymok.github.io/`). The root page is not a separate design and must not be replaced with a redirect.
- Whenever either copy is changed, check both files and restore exact parity in the same work session. Compare the actual file contents; do not assume parity from appearance or from a prior check.
- Before editing, locate and fetch the real canonical file path and confirm the current contents. If the path cannot be found or fetched, stop and report that obstacle rather than guessing, recreating the file, or editing one copy alone.
- Preserve the approved landing-page design and existing desktop/iPhone layout and display behavior unless the user explicitly requests a change. When investigating a missing video or other media, diagnose the cause before changing layout or playback behavior.

## Page structure and maintenance

- Keep the dashboard as the first substantive block after navigation. Keep dashboard tiles symmetrical and their explanatory lines short; place detailed reconciliation in the linked methodology note.
- Treat dashboard counts as the single source of truth. Current headline copies of the public minimum are allowed where each is marked `data-figure=public-minimum`. Methodology notes should otherwise reference the dashboard rather than repeat counts. Dated notes and releases keep the figures they had at the time.
- Keep the current chronology on the main page for roughly the latest week. Move older full entries to the appropriate monthly archive page (`articles/critical-infrastructure-archive-2026-MM.html`), preserving every ID and updating anchor pointers. Keep `articles/critical-infrastructure-archive.html` as a legacy redirect stub for older links.
- Group entries by date. Keep the latest seven full days expanded on the main page. Older dates are represented by collapsed native `details` pointer groups linking to the archive. The main-page jump strip covers the full days on the main page and ends with an `Earlier` link to the latest monthly archive page. No animation.
- Enforce a main-page size budget in UTF-8 bytes. The validator warns above 145,000 bytes and does not block on size. When practical, archive the oldest eligible full day or days outside the latest seven full days. Keep the latest seven full days expanded.
- Use a consistent entry structure: date, place, normalized evidence label, headline, paragraphs, then compact source links. Normalize evidence labels to official, operator or company, media, eyewitness, attributed, unverified or editorial; retain source-specific detail after the category.
- For developing stories, begin with a concise two-sentence summary, then present timestamped updates in a two-column layout with tabular numerals in the time column. Preserve the original sourcing and distinguish attributed claims from established facts.
- Keep status labels at least 12px, captions at least 13px and entry body text at 17px. The main chronology and archive prose use a 34em measure, defined once by `--measure` in `articles/chronology-shared.css`; do not widen ordinary entry paragraphs when adjusting headlines, metadata, sources or media. Dashboard labels are status labels. Navigation month labels are the sole size exception and may be smaller where needed to fit the jump strip. Source links should be compact and one per line.
- Keep CSS declarations consolidated. Avoid duplicate base and dashboard rules that can silently override the approved layout.
- The GitHub Pages workflow (`.github/workflows/pages.yml`) publishes the committed chronology HTML as-is; it does not rewrite the reporting-period cutoff or the `Updated` stamp during the build. Keep those values accurate in source. Before Jekyll it runs the publication gates listed under Publishing authority and safeguards. `scripts/check_chronology.py` reads the latest dated entry from `article.chronology-entry` elements with date-prefixed IDs, so preserve that class and ID form. It gates on required pages, duplicate IDs, broken local fragments, missing dated entries and broken or malformed archive indexes and pointers. It warns on page size, pointer counts and headings, the reporting-period subtitle, JSON-LD `dateModified` and the visible `Updated` stamp.

## Final closeout handover log

Maintain the session handover log in `logs/final-closeout-handover.md` in this repository. One closing entry is required; earlier session entries are optional. An entry records the Kyiv-time timestamp, branch, commit, factual cutoff, validator results and open issues. Create the file on the closeout branch if it does not yet exist; do not put credentials or private source material in it.