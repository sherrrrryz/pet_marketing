---
title: claude-seo and claude-ads (AgriciDaniel)
domain: skills
type: skill-ecosystems-and-collections
angle: agricidaniel--claude-seo-and-claude-ads
skill_name: claude-seo (v3.0.0); claude-ads / paid-ads (v3.0.0)
publisher: AgriciDaniel
source_url: https://github.com/AgriciDaniel/claude-seo
kind: skill-pack
runs_on: [claude-code, codex, claude-ai]
requires: [Python helpers for full mode; optional DataForSEO, Firecrawl and analytics accounts; ad-account exports or API access for claude-ads]
licence: MIT
cost: free; optional data extensions are paid per use on your own accounts
maintenance: "claude-seo 36.7k stars, last push 2026-12-23; claude-ads 12.0k stars, last push 2026-12-13 (gh api, 2026-12-24)"
verification: read-skill-text-partial
unread: "every skill except seo-local; the ads pack by README only"
jobs: [get-found, run-ads, report-results]
grooming_fit: 3
applies_to: [salon, mobile, multi-location]
revenue_lever: acquisition
related: [garrettjsmith--localseoskills.md, comparison.md, ../seo-and-local-seo/, ../paid-ads/, ../ai-search-optimization/]
sourcing: web-researched
last_updated: 2026-12-24
---

# claude-seo and claude-ads (AgriciDaniel)

## What it is

Two sibling single-discipline packs by one author: [claude-seo](https://github.com/AgriciDaniel/claude-seo) and [claude-ads](https://github.com/AgriciDaniel/claude-ads). Each is one orchestrating skill with many sub-skills and sub-agents. For claude-seo the `seo-local` skill text was read; for claude-ads only the README was read.

## What it does

- **claude-seo:** 30 sub-skills under `skills/` plus 8 extension skills (38 `SKILL.md` in the tree). Covers technical SEO, content, schema, sitemaps, images, hreflang, backlinks, programmatic, e-commerce, GEO, and for local work `seo-local` and `seo-maps`.
- **claude-ads:** 34 skills under one `paid-ads` plugin: per-platform skills for Google, Meta, YouTube, LinkedIn, TikTok, Microsoft, Apple, Amazon, Pinterest, Reddit, Snapchat and X, plus `ads-audit`, `ads-budget`, `ads-plan`, `ads-creative`, `ads-landing`, `ads-attribution`, `ads-math`, `ads-report`, `ads-test`.

## Trigger conditions

`seo-local` triggers on local SEO, a local business, the map pack or a GBP profile, and defers geo-grid tracking to `seo-maps`. Most use is by command (`/seo ...`, `/ads ...`) with a URL argument.

## Inputs and outputs

Input: a URL, or ad-platform exports. Output: scored markdown reports with prioritized actions; the claude-seo README says a report command can also render PDF, interactive HTML or Excel.

## Tools and connectors required

claude-seo's README states it works fully without extensions; optional ones are DataForSEO (paid per use), Firecrawl, Bing Webmaster, Unlighthouse, PostHog, Matomo and Shopify. Both repos ship substantial code: 329 script files in claude-seo, 146 in claude-ads, with install scripts and hash-locked Python requirements. claude-ads describes two tiers: a full CLI-backed mode in Claude Code or Codex, and a reduced ZIP-upload mode for claude.ai.

## Method it encodes

- **Detect, fan out, score.** claude-seo detects business type (SaaS, local, e-commerce, publisher, agency), runs up to 18 specialist agents in parallel, and returns a prioritized plan.
- **Local scoring model.** `seo-local` (20 KB) classifies the business as brick-and-mortar, service-area or hybrid, detects an industry vertical, then weights dimensions: GBP signals 25%, reviews and reputation 20%, local on-page 20%, NAP and citations 15%, local schema 10%, with further dimensions below that. Its vertical table lists restaurant, healthcare, legal, home services, real estate and automotive; anything else, including pet services, falls to a generic `LocalBusiness` path.
- **Honest unknowns in ads.** The claude-ads README says every check ends in pass, fail, unknown or not applicable, and that missing data is never guessed. Adapters are read-only by default; a live change needs explicit IDs, a before and after diff, owner approval and rollback.
- **No shared business-context file.** Context is the URL or account being audited, not a stored profile.

## Quality and depth

Deep in their lanes, engineered like software (tests, changelogs, security and privacy files, evals). That depth cuts both ways for a non-technical user: the full mode means running an installer and Python on your machine. The claude-seo README itself recommends `git clone` and inspection over piping a remote script.

## Maintenance, licence and cost

MIT, free, both pushed in December 2026. Marketplace installs: `/plugin install claude-seo@agricidaniel-claude-seo` and `/plugin install paid-ads --marketplace agricidaniel/claude-ads`.

## Fit for a grooming business

Audit tools, not operating tools. Good for a one-time website and local-presence audit of a salon site, and for checking a Google or Meta ads account before spending more. Overkill for a solo groomer with a five-page site: most sub-skills (hreflang, programmatic, e-commerce) do not apply. No grooming vertical. A multi-location group gets the most from the multi-location structure checks.

## How a groomer makes money with this

1. Do not run install scripts yourself. Have whoever maintains your site read the code and scripts, then install that exact version.
2. One local audit of your site and GBP; fix the top five items; re-run in 60 days.
3. Before raising ad budget, run the ads audit on exports, not live account access, to find wasted spend.

Example prompt: "/seo local https://example-grooming.com and tell me what is hurting my map-pack ranking, in priority order."
