---
title: Outscraper MCP server (Outscraper)
domain: skills
type: research-and-competitive-intelligence
angle: outscraper--mcp
skill_name: Outscraper MCP (hosted) and legacy `outscraper-mcp-server`
publisher: Outscraper
source_url: https://mcp.outscraper.com
kind: mcp-server
runs_on: [claude-ai, claude-code, chatgpt, cursor, codex, any-mcp-client]
requires: [Outscraper account; OAuth or an API-key URL]
licence: MIT (legacy Python server); hosted service proprietary
cost: "previews free; Google Maps businesses and Google reviews: first 500 of each free every 30 days, then $3 per 1,000 (vendor pricing page, 2026-12-24)"
maintenance: "hosted server live; legacy repo outscraper/outscraper-mcp 6 stars, last push 2026-11-27, marked legacy (observed 2026-12-24)"
verification: read-readme
jobs: [reviews-and-referrals, get-found]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [apify--ultimate-scraper-and-mcp.md, firecrawl--firecrawl-plugin.md, anthropic-product-management--synthesize-research.md, comparison.md, ../../01-marketing/reviews-reputation/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Outscraper MCP server

## What it is

Outscraper is a scraping service best known for Google Maps data. It has two MCP packagings, both verified:

- a **hosted server** described at [mcp.outscraper.com](https://mcp.outscraper.com), endpoint `https://api.outscraper.com/mcp`, plus a public no-account endpoint for counts and samples;
- a **legacy Python server**, [outscraper/outscraper-mcp](https://github.com/outscraper/outscraper-mcp) (PyPI `outscraper-mcp-server`), whose README now tells new users to use the hosted one.

A separate community wrapper (`jayozer/outscraper-mcp`, 3 stars, last push October 2025) offers two tools only; I saw its repository metadata but did not read it further. I read the hosted setup page and the legacy README; I did not connect.

## What it does

The legacy README lists 25+ tools; those relevant here are Google Maps search (businesses with details), Google Maps reviews for any place, and review extraction from Yelp, Tripadvisor and Trustpilot, with sorting, a date cutoff, language and region filters, and pagination. It also lists contact enrichment and geocoding. The hosted page describes a different shape: a business-catalog search with masked previews, a directory of 103 services whose schemas the agent reads before running jobs, account-aware price estimates and balance, and request-status tools. Its [agent guide](https://outscraper.com/agents.md) names them: free ones such as `search_businesses`, `estimate_businesses`, `pricing_get`, `balance_get`, `get_service_schema` and `requests_get`, and two that cost money, `search_businesses_full` and `run_service`. It only collects public data; it cannot reply to reviews or message anyone.

## Trigger conditions

No skill text. Tools are available once connected.

## Inputs and outputs

A search phrase with a location, a place ID or a business name; a review limit and sort order. Output is structured records. Large requests run asynchronously.

## Tools and connectors required

An Outscraper account. The hosted page recommends OAuth and notes limitations in some clients (Claude Code, Cursor desktop, Codex), for which an API-key URL is the workaround. It advises keeping keys and keyed URLs out of chat.

## Method it encodes

None for research. Two stated operating rules are useful to an agent builder:

- connecting is not purchase approval;
- price estimates do not enforce a spending cap.

So the agent, or the person, must set the limit.

## Quality and depth

A focused connector. Compared with Apify it is one vendor's own scrapers rather than a marketplace, which means fewer choices to make. The review tools' date cutoff is the notable feature: it allows "only reviews since the last pull", which is what a monthly competitor review check needs. No analysis guidance at all.

## Maintenance, licence and cost

Vendor-maintained; the open-source server is MIT but deprecated in favour of the hosted one. Pay-per-use. The [pricing page](https://outscraper.com/pricing/) gives 500 businesses and 500 reviews free every 30 days, then $3 per 1,000. A monthly pull of new reviews for five salons normally fits inside the free tier. Yelp rates were not on that page.

## Fit for a grooming business

High as a review and listing source. A groomer's review-mining job needs three jobs: list groomers near a place, pull recent Google reviews for each, pull Yelp reviews for the same names. Because it connects as a remote MCP in consumer clients (the page lists Claude's web connector and ChatGPT), a non-technical owner could plausibly use it without a terminal, which is not true of the CLI-based options. It does not read price lists from websites or test booking flows, so it covers the review and listing half of a teardown only.

The same terms caution applies as for any Google Maps scraping: Google's Maps Platform terms prohibit scraping and saving reviews for its API customers ([section 3.2.3](https://cloud.google.com/maps-platform/terms)), and I did not verify how Google's and Yelp's general site terms treat third-party collection. Keep volumes small, strip reviewer names, use the text for your own analysis and never republish it.

## How a groomer makes money with this

Start with read-only access where it is offered, and keep approval on for every change, send or post.

- Monthly: pull only reviews newer than last month's date for your salon and four rivals; a rival's run of complaints about wait times or rough handling is your cue for a targeted new-client offer.
- Count review velocity (new reviews per month) per rival; if they gain eight a month and you gain two, fix your review-request routine before buying ads.
- Feed the full set to a synthesis skill once a quarter to refresh the words you use in ads and on your profile.

Example prompt: *"With Outscraper: search Google Maps for 'dog groomer' near [ZIP], limit 20. For my salon and the four with the most reviews, get reviews since 2026-09-01 sorted newest first, max 100 each, without reviewer names. Estimate the cost first and stop if it exceeds $5. Then count reviews per month per business."*
