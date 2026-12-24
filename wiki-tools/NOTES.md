# wiki-tools notes

Newest first. Current numbers are in `reports/summary.txt`.

## Handoff (2026-12-24, 13:45)

The project is ending and the 45-minute rebuild timer is cancelled. Nothing runs on its own any more. `wiki/` holds the complete 13:09 build, which passed `check.py`.

Last build, once no one is writing markdown:

1. `python3 wiki-tools/build.py` (about 15 seconds). Run one at a time.
2. `python3 wiki-tools/check.py` must report 0 dead links, 0 missing anchors and "rule and script matching: ok". It exits 1 on a problem.
3. In `reports/summary.txt`, look for rule patterns without a match, rules not mapped to a topic, 23 master scripts, and about 2,222 safety callouts.

Known and open:

- `broken-links.txt` lists one link, in the hidden `07-community-insights/_fact-check-log.md`. Readers do not see it as a dead link.
- Rule and script matching is by pattern, so a page can show a rule or the "master scripts" sentence it does not need, or miss one.
- Guides and domain pages are not checked for scripts of their own.
- Copy buttons were tested with a stand-in clipboard, not by pasting into another app.
- Some guides passed the link check but were never looked at in a browser: Canada, slow seasons, expand/buy/sell, know your client, specialty pets, content that books, run it safely.
- 27 thin pages and 62 orphans remain; see `reports/`.

## Round 5 (2026-12-24)

- `BEFORE-YOU-ACT.md` is rendered as `before-you-act.html`, linked from the home page and sidebar and found by search. Every content page has a one-line notice; pages on matching topics show up to five rules.
- Topic matching lives in `rules.py`. Rule text is never copied: it is read at build time and matched by wording. `reports/summary.txt` lists patterns that no longer match and rules no topic shows. Check both after the file is edited; it changed several times on the day this was built.
- `08-industry-data` pages get the line but no box (reference data, nothing to act on).
- Opening from `file://` is now confirmed in headless Chrome: home, rules, a type page at 500px wide, a guide, search.

- Topic patterns match folder and file names, so a loose word can put the wrong rules on a page ("handling" once put pet safety rules on phone pages). Known cases are in `MUST` and `MUST_NOT` in `rules.py`; `check.py` runs them.

### Safety callout (same day)

- Pages in 01 to 05 are getting a standard blockquote, "Safety first, on every script, price and time below." `take_safety()` lifts it out of the page and `render_content_page()` puts it back in the same place as a red callout. So it stays out of summaries, search, word counts, auto-links and link counts, including its "house rules" link.
- It is recognised by the bold opening "Safety first, on every". If that wording changes, update `SAFETY_RE`. `reports/summary.txt` shows how many pages have it.
- On those pages the rules box drops rules 1, 4 and 6 (hurt pet, before a slot, matted coats), which the callout already says, and shows two rules at most. See `CALLOUT_COVERS` in `rules.py`.
- Links to `BEFORE-YOU-ACT.md` work but are not counted in backlinks, related pages, the graph or orphans.

### Master scripts (same day)

- `MASTER-SCRIPTS.md` is rendered as `master-scripts.html`, linked from the home page and sidebar. `load_master()` puts each numbered script in a card. A script is a blockquote line in straight or curly double quotes; Copy takes only the words inside the quotes. Labels such as "If recorded:" and all notes stay visible and are not copied.
- `[MARKETING]` in a script heading becomes a line about written consent under the heading.
- Pages with ready-made wording get an extra sentence in the notice. `scripts_detect.py` decides, leaning towards yes. Community pages (07) only count by file name, because quotes there are what people said. Guides and domain pages are not checked.
- Nothing may call these scripts reviewed or approved until the source file says so.

- Files starting with `_` and marked `type: internal` (such as `07-community-insights/_fact-check-log.md`) are treated like progress logs: built, but left out of navigation, search and counts.

## Round 4 (2026-12-24, 06:20)

- Four new guides: Canada, hiring and keeping groomers, slow seasons and competitors, expand / buy / sell. The other new types were added to existing guides.
- `sourcing` may carry a note after `;` (for example "mixed; December 2026 check ..."). Only the first part is validated; the panel shows all of it.

## Round 3 (2026-12-24)

- `08-industry-data/` added. The home page has a "Key numbers" band that copies the first numbered list in `_key-numbers.md` on each build, and the sidebar links to the full page. Industry-data types are in nine guides through `ADDITIONS`.
- `07-community-insights/` rechecked with real content (229 pages): notice on every page, label in search, "What groomers and owners say" on 433 pages and 20 guides.
- Checked in a browser over localhost: home, both new domain pages, key numbers, a type page with community entries, three searches, graph. No console errors.
- Links written as `../wiki/<page>.html` now resolve to the generated page.
- Rebuilds now run every 45 minutes.

## Round 2 (2026-12-24)

- Support for `07-community-insights/`. Any `NN-*` folder is picked up automatically; `DOMAIN_META` in `build.py` only adds a nicer title and description. Nine domain colours exist.
- Domains listed in `ANECDOTE` get a notice on every page, a label in search and on cards, a separate "What groomers and owners say" section on pages they link to and on matching guides. They are never auto-link targets or glossary sources.
- Guides choose community entries by the types those entries link to, or by folder and file name.

## Round 1 (2026-12-24)

Working: generator, six domain pages, type pages, tag pages (lever, business type, angle), A-Z, glossary, search, global and local graphs, 21 curated guides (25 from round 4) plus "Start here", reports.

Checked in a browser over localhost, using a copy of the site: home, search box, search page, an entry, a type page on a phone-size screen, a guide in the light theme, glossary, graph (click-through and details panel). No console errors. `check.py`: 0 dead links, 0 missing anchors, 0 external assets.

Decisions:
- Links to pages that do not exist yet are shown dotted, not as errors; most point at types the writers have planned. Demand is ranked in `reports/wanted-pages.txt`.
- `_progress.md` and `_agent-brief.md` are rendered but unlisted.
- Hub refs to types that do not exist yet are skipped and listed in `reports/hub-refs.txt`; they appear by themselves once written.
- Build output is identical with and without `--serial`.
- `.claude/launch.json` was added for the browser check. It serves a scratch copy, because macOS stops the preview server from reading Documents. It is safe to delete.

Next:
- Rebuild every 45 minutes, run `check.py`, reread `wanted-pages.txt` and `hub-refs.txt`.
- Trim generic single words from the glossary.
- When a new type lands, add it to a guide through `ADDITIONS` in `hubs.py`.
