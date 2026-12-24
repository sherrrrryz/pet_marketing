---
title: The rest of Local SEO Skills — brief, dispatch, geogrid, schema, keywords, suspension, tool skills (garrettjsmith/localseoskills)
domain: skills
type: seo-and-local-seo
angle: cluster--garrettjsmith-localseoskills-rest
skill_name: brief; dispatch; geogrid-analysis; local-schema; local-keyword-research; gbp-suspension-recovery; local-markets; 12 tool skills; others
publisher: Garrett Smith (garrettjsmith)
source_url: https://github.com/garrettjsmith/localseoskills
kind: skill-pack
runs_on: [claude-code, claude-ai, cowork, cursor, codex, any-agent-skills-client]
requires: [Local SEO Data MCP by default (paid credits); optional Local Falcon, BrightLocal, Ahrefs, Semrush, DataForSEO, SerpAPI, Search Console, GA4, Screaming Frog]
licence: MIT
cost: free skills; data from $0 (400 free credits) then pay-as-you-go from $5 or plans from $9/month (vendor page, 2026-12-24)
maintenance: "168 stars, last push 2026-12-21 (observed 2026-12-24); 40 skills, per-skill versions in VERSIONS.md"
verification: read-skill-text-partial
unread: "10 skills known by listing only, and the country files"
jobs: [get-found, report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [garrettjsmith--local-seo-audit.md, garrettjsmith--gbp-optimization.md, cluster--gbp-and-local-data-mcp-servers.md, local-falcon--mcp.md, comparison.md, ../ai-search-optimization/, ../reviews-referrals-and-reputation/]
sourcing: web-researched
last_updated: 2026-12-24
---

# The rest of Local SEO Skills

## What it is

`garrettjsmith/localseoskills` holds 40 skills: 26 strategy, 1 market-reference, 12 tool skills and the `brief` meta-skill, plus 15 scheduled-task templates and three background docs. Seven strategy skills have their own files in this folder. This file covers the remainder. The table shows what was read in full; anything marked "listing only" is known from the README and file list. The README, `VERSIONS.md` and `.mcp.json` were also read, and the opening of six of the 15 task files.

## What it does

| Skill | Job | Read? |
|---|---|---|
| `brief` | Creates and maintains one persistent file per location (plus a brand roll-up) with folders for reports, scans, drafts and alerts; runs a first-run set-up before any work | full |
| `dispatch` | Router: maps request patterns to the two to four skills to load | full |
| `geogrid-analysis` | Interprets grid rank scans: average rank, top-rank average, share of local voice; grid size and radius by business type; decision trees for "good profile, weak rankings" | full |
| `local-schema` | LocalBusiness JSON-LD that must match the Google profile; no pet type in its table | full |
| `local-keyword-research` | Service × town keyword maps, implicit versus explicit local intent, conversational AI queries | full |
| `gbp-suspension-recovery` | Soft versus hard suspension, causes, documents to gather, reinstatement, timelines | full |
| `localseodata-tool` | When and how to call the default data server, with a credit price per call | full |
| `apple-business-connect`, `bing-places` | Claim, import and complete the Apple and Bing listings | full |
| `local-competitor-analysis`, `local-link-building` | Rival comparison grid; local link sources and outreach rules | full |
| `local-markets` | Swaps in country facts outside the US | full (country files unread) |
| `local-reporting` | Report templates, benchmarks, health score | all but the closing section |
| `local-falcon-tool`, `brightlocal-tool`, `whitespark-tool` | Vendor tool routing | opening |
| `review-management`, `ai-local-search`, `lsa-ads`, `local-ppc-ads`, `local-search-ads`, `lsa-spy-tool` | Reviews, AI answers and paid | own entries: [reviews](../reviews-referrals-and-reputation/garrettjsmith--review-management.md), [AI](../ai-search-optimization/garrettjsmith--ai-local-search.md), [LSA](../paid-ads/garrettjsmith--lsa-ads.md), [ads](../paid-ads/cluster--garrettjsmith-local-ppc-and-map-ads.md) |
| `local-content-briefs`, `local-content-strategy`, `client-deliverables` | As named | listing only |
| `ahrefs-tool`, `semrush-tool`, `dataforseo-tool`, `serpapi-tool`, `google-search-console-tool`, `google-analytics-tool`, `screaming-frog-tool` | Vendor tool routing | listing only |

## Trigger conditions

`brief` loads whenever a specific business is named, on "resume" or "pick up where we left off", before any tool call for a business, and when a scheduled task returns. `dispatch` loads first when a local request is ambiguous. The rest load on their topic words.

## Inputs and outputs

`brief` asks five set-up questions, runs an initial audit without asking (roughly 230 to 250 credits, over half the free allowance, by the tool skill's own prices; that tool skill says to confirm such calls first) and writes `briefs/{brand}/{location}/location.brief.md`. Persistent briefs need filesystem access (Claude Code or Desktop); in the browser they are session-scoped. Geogrid output is a heat map plus three metrics.

## Tools and connectors required

The plugin wires one server, `https://mcp.localseodata.com/mcp`, which the README describes as 67 read tools. The README states plainly that it cannot publish to a Google profile, post reviews or replies, or message businesses. The `whitespark-tool` skill says Whitespark has no MCP server; `brightlocal-tool` says BrightLocal has an official one (confirmed — see [cluster--gbp-and-local-data-mcp-servers.md](cluster--gbp-and-local-data-mcp-servers.md)).

## Method it encodes

- **State over sessions:** the brief turns one-off advice into an engagement history, so "why did rankings drop in March" has an answer.
- **Approval tiers for scheduled tasks:** autonomous (monitors, reports, audits), queue (post drafts, review-reply drafts, content — held for approval), notify (client emails, live profile pushes — confirmed before and after).
- **Task set:** weekly rank and review-velocity monitors, a daily profile-change monitor, monthly post drafts, weekly review-reply drafts, quarterly citation audits, weekly and monthly reports, a multi-location roll-up.
- **Geogrid guidance:** 5×5 or 7×7 for a neighborhood business such as a salon; 1–3 mile radius in dense cities, 3–7 suburban; share of local voice above 70% is strong, under 40% weak. It counts any appearance in the results, while claude-seo counts only top-three positions, so the two scores are not comparable.
- **Suspension:** find the cause, fix every violation, gather proof (licence, utility bill, van photos), file once and wait; do not edit for two weeks after reinstatement.
- **Country awareness:** market files for Canada, the UK, Ireland, Australia, New Zealand, Brazil, Spain and Mexico swap directories and rules.

## Quality and depth

The pack is the deepest local SEO skill set found, with per-skill versioning, a changelog, and privacy and security documents. Its evals are nine country-market cases only. The Apple and Bing skills are version 1.0.0; claude-seo reports that Apple has since replaced Business Connect with a new platform, so check the sign-in route. The commercial tie is explicit: the default data layer is the author's own paid product, and tool skills steer to it first. Everything is written for agencies and consultants ("client", "QBR", "prospect audit"); a single owner is the client and the consultant at once.

## Maintenance, licence and cost

MIT; pushed 2026-12-21. Data costs are small for one business: the vendor lists a local-pack check at $0.01 and a 5×5 grid or full audit at $0.25.

## Fit for a grooming business

High for the system design, moderate for direct use. The brief-plus-scheduled-task pattern is the closest existing blueprint for a "growth agent for groomers": a file per salon, weekly monitors, monthly post drafts awaiting approval. The Canada market file helps Canadian groomers. A solo groomer will not use reporting, deliverables or prospecting skills.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Start a brief for the salon, tell the agent to quote credits before the first audit, and let the weekly review-velocity and rank monitors run; a drop is caught in a week instead of a quarter.
- Use the monthly post-draft task so posts exist every month with ten minutes of approval.
- Run a 7×7 scan for "dog groomer near me" around the salon once a month (98 credits, about $0.49) to see which neighborhoods you are invisible in, then aim postcards, Nextdoor and town pages there.
- If the profile is suspended, load `gbp-suspension-recovery` before filing a reinstatement request.

Example prompt: "Start a brief for my salon, Happy Tails Grooming in Naperville, IL. Then set up the weekly rankings monitor for 'dog groomer near me' and 'cat grooming Naperville', and the monthly GBP post drafts held for my approval."
