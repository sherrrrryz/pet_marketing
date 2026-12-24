---
title: localseoskills (Garrett Smith)
domain: skills
type: skill-ecosystems-and-collections
angle: garrettjsmith--localseoskills
skill_name: localseoskills (plugin name local-seo-skills)
publisher: Garrett Smith (garrettjsmith)
source_url: https://github.com/garrettjsmith/localseoskills
kind: skill-pack
runs_on: [claude-code, claude-desktop, claude-ai, cursor, codex, openclaw, any-agent-skills-client]
requires: [Local SEO Data MCP account for live data (free starting credits, then paid); optional Local Falcon, Ahrefs, Semrush, BrightLocal and others]
licence: MIT
cost: free skills; default data source is a paid, credit-based service
maintenance: "168 stars, 34 forks, last push 2026-12-21 (gh api, 2026-12-24)"
verification: read-skill-text-partial
unread: "most individual skills in the pack; this entry judges the pack as a whole"
jobs: [get-found, reviews-and-referrals, run-ads, report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [agricidaniel--claude-seo-and-claude-ads.md, anthropic--small-business-plugin.md, comparison.md, ../seo-and-local-seo/, ../reviews-referrals-and-reputation/, ../../01-marketing/local-seo-google-business-profile/_overview.md, ../../03-pet-marketing/google-business-profile-local-seo/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# localseoskills (Garrett Smith)

## What it is

The only pack in this comparison built entirely for local businesses: [garrettjsmith/localseoskills](https://github.com/garrettjsmith/localseoskills). Small by stars, current by commits.

## What it does

40 skills (repo tree, 2026-12-24) in two groups:

- **Strategy skills:** `local-seo-audit`, `gbp-optimization`, `gbp-posts`, `gbp-suspension-recovery`, `gbp-api-automation`, `review-management`, `local-citations`, `local-keyword-research`, `local-landing-pages`, `local-content-strategy`, `local-link-building`, `local-schema`, `local-competitor-analysis`, `geogrid-analysis`, `service-area-seo`, `multi-location-seo`, `ai-local-search`, `apple-business-connect`, `bing-places`, `local-ppc-ads`, `local-search-ads`, `lsa-ads`, `local-reporting`, `client-deliverables`, `local-markets`.
- **Tool skills:** one per data tool (Local SEO Data, Local Falcon, BrightLocal, Whitespark, Ahrefs, Semrush, DataForSEO, SerpApi, Screaming Frog, Search Console, Google Analytics, an LSA spy tool).

Plus `dispatch` (routing) and `brief` (persistent state).

## Trigger conditions

Keyword-rich descriptions listing the phrases a business owner uses (GBP, Google My Business, map pack, local pack). `dispatch` is meant to load first when a request is ambiguous and names the two or three skills to combine, so the agent does not load all forty.

## Inputs and outputs

Input: a business name and location. Output: audits, GBP post drafts, review-response drafts, reports, all written into a per-location folder.

## Tools and connectors required

The repo's `.mcp.json` points to one remote server, Local SEO Data, which the README describes as 67 tools across SERP, GBP, reviews, citations, geogrid and AI visibility, signed into by browser, with a free starting credit balance. The README discloses that this server is the default and that it adds lines about its own paid service to tool results (for example when credits run low). Without it, skills work from pasted data and screenshots.

## Method it encodes

- **Briefs as memory.** On first mention of a business the agent asks five questions, runs an initial audit and creates `briefs/<brand>/<location>/location.brief.md` with `reports/`, `scans/`, `drafts/` and `alerts/`. Briefs are gitignored.
- **Scheduled tasks with approval tiers.** Fifteen templates. Monitoring and reporting run autonomously; GBP posts and review responses are drafted and queued for approval; client emails and live GBP changes confirm before and after.
- **GBP method.** `gbp-optimization` (13.6 KB, read) moves from assessment through the ranking-signal categories to a priority order: business information, primary and additional categories, the 750-character description, services and products, photos, Q&A, attributes, then a week-by-week map-pack playbook. It also covers moves, rebrands and ownership changes.
- **Country awareness.** Market files swap directories and review sites outside the US.

## Quality and depth

Deep, specific and practitioner-written. Versioned skills, evals, security and privacy files. Only two script files in the tree, so little code to audit. It is written for an agency running many clients ("client deliverables", proposals), which a single salon can ignore. A grep of three core skills found no mention of pets or grooming.

## Maintenance, licence and cost

MIT. Installs: Claude Code plugin (`/plugin install local-seo-skills@garrettjsmith-localseo`), `npx skills add garrettjsmith/localseoskills -g`, an installer script, and a documented path for Claude Desktop.

## Fit for a grooming business

Highest local fit of any pack here. Everything about GBP, reviews, citations, service areas (mobile groomers) and LSAs transfers directly. What a groomer must add: the right primary category, grooming service list, breed and size attributes, photo guidance for before and after shots. Cost caution: live scans draw paid credits.

## How a groomer makes money with this

1. Have someone read the skills and scripts first and install that exact version. Then run `local-seo-audit` and `gbp-optimization` once; fix categories, services and description. Live scans use paid credits, so set a limit.
2. Turn on two schedules, drafts only: weekly review responses and monthly GBP posts. Handle any review about an injury yourself, after calling your insurer.
3. Mobile groomers: `service-area-seo` for area pages; salons with two or more sites: `multi-location-seo`.

Example prompt: "Set up a brief for Wag & Wash Mobile Grooming in Round Rock, TX, audit my Google Business Profile and draft this month's four posts for approval."
