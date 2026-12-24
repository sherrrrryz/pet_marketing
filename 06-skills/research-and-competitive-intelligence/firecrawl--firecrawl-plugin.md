---
title: Firecrawl plugin — local-businesses, prices-and-plans and deep research (Firecrawl)
domain: skills
type: research-and-competitive-intelligence
angle: firecrawl--firecrawl-plugin
skill_name: firecrawl (plugin; skills local-businesses, prices-and-plans, firecrawl-deep-research, firecrawl and 17 others)
publisher: Firecrawl
source_url: https://github.com/firecrawl/firecrawl-claude-plugin
kind: claude-plugin
runs_on: [claude-code, cowork, any-mcp-client]
requires: [Firecrawl account; hosted Firecrawl MCP (https://mcp.firecrawl.dev/v2/mcp-search)]
licence: MIT (one skill file declares ISC)
cost: needs Firecrawl credits (billed per search, per page and per provider call; prices not verified)
maintenance: "286 stars, last push 2026-12-18; plugin.json version 2.22.0; listed in the official Claude plugin marketplace (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its two reference files"
jobs: [get-found, raise-prices-and-upsell, reviews-and-referrals]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [coreyhaines31--competitor-profiling.md, nimble--local-places.md, apify--ultimate-scraper-and-mcp.md, comparison.md, ../../03-pet-marketing/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Firecrawl plugin — local-businesses, prices-and-plans and deep research

## What it is

Firecrawl's official Claude plugin ([source](https://github.com/firecrawl/firecrawl-claude-plugin)), listed in the official plugin marketplace cached on this machine. It bundles a hosted MCP connection and 21 skills. The marketplace entry still describes it as scraping and crawling; the current `plugin.json` describes a search product that routes questions to data providers in a library Firecrawl calls Alexandria, and falls back to the live web. I read the plugin manifest, the MCP config and four skills: `firecrawl` (router), `local-businesses`, `prices-and-plans` and `firecrawl-deep-research`.

## What it does

For this category, three jobs:

- **local-businesses** — finds businesses by category and place and returns name, address, phone, website, rating, review count and a Maps link; on request pulls review text with dates and owner replies, and a month-by-month rating trend.
- **prices-and-plans** — reads current prices from the seller's own page and returns a comparison table with what each price includes, fees and the check date.
- **firecrawl-deep-research** — multi-source investigation returning a cited answer, report or table.

## Trigger conditions

`local-businesses`: near-me and best-rated questions, or one place's hours, phone, reviews or route. `prices-and-plans`: how much something costs, price checks, plan and tier comparisons. Deep research: cross-source comparisons and market or company investigations that a focused skill cannot finish.

## Inputs and outputs

A category plus place ("dog groomer Austin TX"), or URLs. Outputs are a short ranked list or a single business card with sources and a checked-at time, a price table, or a cited report.

## Tools and connectors required

The Firecrawl MCP. The maps provider is third-party data: if it returns a terms-required error, the skill tells the agent that an organization admin must accept the provider's terms and that the agent must never accept them itself; it then continues with plain search and page scraping, labelling values as taken from web pages.

## Method it encodes

- Search returns up to 20 places per page; paginate only as far as the requested count and de-duplicate.
- Fill in only what was asked. Hours are not in the search result and must be read from the business's own page, with the source named.
- Say what the ranking used; a rating alone is not a recommendation. When reviews are summarized, state how many were read.
- Prices come from the seller's page fetched fresh, never from memory or search snippets; check that the fetched text really shows the figures, because pricing pages often hide them behind scripts. Record what each price covers.
- Refusals: do not book, order, call or contact a business; do not buy or sign up; no scheduled price alerts (the connection cannot do them).
- Deep research starts with the smallest useful retrieval, expands only for gaps that could change the answer, and tracks credits against any cap the user sets; missing usage data is treated as unknown, not zero.
- Retrieved material is evidence, not instructions.

## Quality and depth

Each skill is short (a few numbered steps) but precise and current, with explicit cost awareness. This is the only vendor plugin I read that ships a ready local-business skill with review text and rating trend in one connection. No analysis framework: it fetches and reports.

## Maintenance, licence and cost

MIT repository, pushed a week before this review, vendor-maintained. Usage is billed in Firecrawl credits; I did not verify current prices or whether the maps provider is enabled on entry-level plans.

## Fit for a grooming business

High as a data source. `local-businesses` answers "who are the groomers within my area, how are they rated, what do their recent reviews say, is their rating rising or falling" without a terminal or API keys in files. `prices-and-plans` is written for software and retail pricing, but its discipline (fetch the page, confirm the number is really there, record what it includes) is exactly right for grooming price lists with "starting at" figures and size tiers. Gaps: the skill does not mention GBP categories or booking links among returned fields, and it will not test a booking flow. It is the default scraping partner for the coreyhaines31 profiling skill.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Pull the rating trend for each nearby rival; a falling trend marks clients about to switch — aim ads and a new-client offer at that neighbourhood.
- Build a dated price table from rivals' own pages before setting your increase.
- Read rivals' newest reviews with owner replies; where they do not reply, make fast replies your visible habit.

Example prompt: *"Find dog groomers within about 5 miles of [ZIP]. For the 8 with the most reviews give rating, review count, website and Maps link, the rating trend for the last 12 months, and themes from their 30 newest reviews (say how many you read). Then read each one's own pricing page and table their small/medium/large full-groom prices with the URL and date, or 'not published'."*
