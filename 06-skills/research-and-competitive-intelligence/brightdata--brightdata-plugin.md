---
title: Bright Data plugin — scrape, search, fetch and MCP (Bright Data)
domain: skills
type: research-and-competitive-intelligence
angle: brightdata--brightdata-plugin
skill_name: brightdata-plugin (skills scrape, search, fetch, browser, proxies, billing, brightdata-mcp, brightdata-cli, brightdata-sdk, agent-onboarding)
publisher: Bright Data
source_url: https://github.com/brightdata/skills
kind: claude-plugin
runs_on: [claude-code, codex, cursor, any agent that reads SKILL.md, any-mcp-client]
requires: [Bright Data account; `bdata` CLI (Node.js 20+) or the Bright Data MCP (https://mcp.brightdata.com/mcp)]
licence: MIT
cost: needs paid Bright Data usage (prices not verified)
maintenance: "275 stars, last push 2026-12-22; plugin.json version 2.0.0; listed in the official Claude plugin marketplace (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its 22 reference files"
jobs: [get-found, reviews-and-referrals]
grooming_fit: 3
applies_to: [multi-location, salon]
revenue_lever: acquisition
related: [apify--ultimate-scraper-and-mcp.md, firecrawl--firecrawl-plugin.md, cluster--search-api-connectors.md, comparison.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Bright Data plugin — scrape, search, fetch and MCP

## What it is

Bright Data's official skill set ([source](https://github.com/brightdata/skills)), in the official Claude marketplace as `brightdata-plugin`. The marketplace entry on this machine says seven skills; the current repository and `plugin.json` (v2.0.0) list ten. I read the manifest, the README overview and three skills: `scrape`, `search` and `brightdata-mcp`.

## What it does

Gives an agent live web data through one vendor: structured records from ready-made scrapers, single pages fetched past bot protection, search-engine results as JSON (including Google's vertical result pages and what AI answer engines say about a query), a cloud browser, proxies, and a billing check.

## Trigger conditions

- `scrape`: structured data from a site — profiles, posts, products, reviews, prices, listings — or anything described as data fields or recurring.
- `search`: any task that starts from a query instead of a known URL, including rank tracking and answer-engine checks.
- `brightdata-mcp`: connecting the MCP server or choosing among its tools.

## Inputs and outputs

URLs, keywords, locations or usernames in; JSON records or parsed search results out. Scraper jobs are asynchronous (trigger, poll, download), and the skill warns against promising an instant answer.

## Tools and connectors required

A Bright Data account. The onboarding skill installs the CLI and logs in through a browser so the key never appears in chat; the MCP skill tells the agent never to print the key or ask the user to paste it.

## Method it encodes

The skills are decision procedures, not research methods.

- **Scrape gates, in order:** if the request is a huge generic corpus needed once, point the user to the vendor's ready datasets (a person buys, never the agent); if a ready scraper returns the fields, use it; if none exists and the job repeats or spans many same-layout pages, build one in the vendor's studio; otherwise fall back to fetching pages and parsing yourself.
- **The agent picks the product and says so in one line;** the user can override with a word ("fields", "recurring").
- **Search fork:** a default synchronous call returning about ten parsed results, or a dataset job for the top 100; "daily" only changes the schedule, not the product. Parsed results exist for Google and Bing only.
- **Boundary:** a results list is `search`; records from a known place, with Google Maps reviews given as the example, are `scrape`.
- **Red-flag lists** at the end of each skill (for example, guessing a dataset ID instead of looking it up).
- After results return, check they describe the entity the user meant.

## Quality and depth

Well-engineered routing with unusually good cost and credential hygiene. Nothing about what to do with the data. The skill text I read names a Google scrapers reference covering Maps among other verticals, but I did not open that reference, so the exact Maps fields are unverified.

## Maintenance, licence and cost

MIT, vendor-maintained, pushed two days before this review. Enterprise-grade service with usage pricing I did not verify.

## Fit for a grooming business

Capable but heavier than a single salon needs. It does the same local jobs as Apify, Outscraper or Firecrawl (business lists, review records, local search results) and adds two things relevant to groomers: local search-result pages on demand ("dog groomer near [city]" from a set country and location, useful for seeing who occupies the map pack and ads) and answer-engine results for a query, which feeds the AI-search category in [the taxonomy](../_taxonomy.md). The CLI-first setup, zones and asynchronous jobs suit an agent developer or a multi-location marketing lead. The same terms-of-service caution applies as for any Maps scraping; see [apify--ultimate-scraper-and-mcp.md](apify--ultimate-scraper-and-mcp.md).

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Check weekly which businesses appear for your five money searches in each service area; if a rival enters the map pack, respond with reviews and GBP posts.
- Ask what ChatGPT and Gemini answer for "best dog groomer in [city]" and work on the sources they cite.
- For a chain: schedule a monthly pull of every location's and every rival's review counts.

Example prompt: *"Using Bright Data search: show Google results in the US for 'dog groomer [city]' and 'mobile dog grooming [city]' — list the map-pack businesses, ads and top 10 organic results. Then say what ChatGPT answers for 'best dog groomer in [city]'. Tell me the cost before running anything that is a dataset job."*
