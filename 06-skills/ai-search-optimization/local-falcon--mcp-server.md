---
title: Local Falcon MCP server (Local Falcon)
domain: skills
type: ai-search-optimization
angle: local-falcon--mcp-server
skill_name: Local Falcon MCP Server (@local-falcon/mcp)
publisher: Local Falcon
source_url: https://github.com/local-falcon/mcp
kind: mcp-server
runs_on: [claude-ai, claude-code, cowork, chatgpt, cursor, any-mcp-client]
requires: [Local Falcon account on any plan with credits; OAuth sign-in or API key; Google Business Profile connected inside Local Falcon for the profile tools]
licence: MIT (server code); the service is proprietary
cost: "needs a Local Falcon subscription; MCP is included on every plan from Starter ($24.99/month, 7,500 credits) to Premium ($199.99); reading is free, scans cost 1 credit per grid point"
maintenance: "27 stars, last push 2026-12-23 (observed 2026-12-24)"
verification: read-readme
jobs: [get-found, reviews-and-referrals, report-results, fill-the-book]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [../seo-and-local-seo/local-falcon--mcp.md, garrettjsmith--ai-local-search.md, cluster--ai-visibility-tracker-mcp-servers.md, comparison.md, ../../01-marketing/local-seo-google-business-profile/local-ranking-factors.md, ../../04-ai/ai-x-marketing/ai-search-and-aeo/aeo-audit-checklist.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Local Falcon MCP server (Local Falcon)

## What it is

The official MCP server for Local Falcon, a local rank-tracking service that scans a grid of map points around a business. The README ([github.com/local-falcon/mcp](https://github.com/local-falcon/mcp)) describes the product as tracking visibility across AI search platforms, Google Maps and Apple Maps. Hosted at `https://mcp.localfalcon.com`; also listed in Claude's connector directory. Among everything checked for this category it is the only connector that measures AI answers *by location*, which is the question a groomer actually has.

## What it does

Gives an agent tools to run and read geo-grid scans, manage recurring campaigns, pull competitor and trend reports, read AI-generated review analysis, monitor a Google Business Profile for changes ("Falcon Guard"), and manage connected Google Business Profiles: publish posts, post or delete review replies (up to 50 at once), and change media, services, links, hours and details. Platforms named in the README: Google Maps, Apple Maps, ChatGPT, Gemini, Google AI Overviews and AI Mode. (The Claude directory listing and the `localseoskills` pack also mention Grok; the README does not.)

## Trigger conditions

It is a connector, so the agent calls it whenever a prompt needs ranking or AI-visibility data for a place: "how do we rank across town", "are we in the AI answer for this keyword", "run a scan". The `localseoskills` pack ships a companion `local-falcon-tool` skill that tells the agent when to use which operation.

## Inputs and outputs

Inputs: the business (a Google listing), a keyword, a center point, grid size and radius, the platform to scan. Outputs: report data (rank at each grid point, average rank metrics, share of local voice, the listings and ratings seen at each point, and for AI scans the scraped answer content). In clients that support MCP Apps the report tool renders an interactive heatmap on a Google map.

## Tools and connectors required

A Local Falcon account. OAuth is the recommended sign-in; an API key as a bearer token is the alternative. The README says the endpoint offers 63 tools (60 in ChatGPT sessions). Every tool carries annotations stating whether it is read-only, whether it spends credits or overwrites state, and whether it touches public systems. Without an account the server does nothing.

## Method it encodes

There is no marketing method in the server itself; the opinion is in the measurement design:

- **Location is the unit.** A result is not "you rank 4th" but a map of where you appear and where you vanish. Applied to AI answers, that means asking the same question from many points and seeing in which neighborhoods the assistant names you.
- **Check before you spend.** The tool list tells the agent to look at existing reports before running a new scan, because scans cost credits.
- **Campaigns over one-offs.** Recurring scheduled scans with the same keyword, grid and radius, so changes are comparable. Campaigns can be set to maps keywords, AI keywords or both.
- **Write actions are flagged.** Tools that publish to or edit a public GBP are marked as open-world and destructive, so a careful client will ask first.

## Quality and depth

A well-documented vendor server: hosted and self-hosted options, a CLI (`npx localfalcon`), explicit tool annotations, sanitized rendering of scraped AI content. The limit is that it is a measurement tool. It will tell a groomer they are missing from Gemini's answer in the north of town; it will not say why. Pair it with a method skill such as [`ai-local-search`](garrettjsmith--ai-local-search.md). I read the README, not the full per-tool documentation, and did not connect to the server.

## Maintenance, licence and cost

MIT-licensed code, pushed 2026-12-23, 27 stars (observed 2026-12-24). The service is paid: the [pricing page](https://www.localfalcon.com/pricing) listed Starter $24.99, Basic $49.99, Pro $99.99 and Premium $199.99 per month with monthly credit allowances (observed 2026-12-24). Both AI visibility tracking and the MCP server are ticked on **every plan from Starter**, and the [MCP page](https://www.localfalcon.com/features/mcp) says the connector costs nothing extra. Reading reports is free. A scan costs one credit per grid point (5×5 is 25, 7×7 is 49).

## Fit for a grooming business

Strong for anyone with a defined trade area. A salon learns how far from the shop it still gets named; a mobile groomer, who has no storefront pin, learns which suburbs in the service area the AI answer covers; a multi-location operator can run one campaign per location. Baggage: it is priced and built for agencies, a single-location owner needs only a handful of scans a month, and credits multiply (grid points × keywords × platforms), though three keywords on two platforms at 5×5 is only 150 of Starter's 7,500. The connected-profile tools are covered in [the local SEO entry](../seo-and-local-seo/local-falcon--mcp.md).

## How a groomer makes money with this

Ask for reports only. This connector can also publish posts, edit your Google profile and delete review replies, so approve each such change yourself.

1. Scan three money keywords ("dog groomer", "mobile dog grooming", "cat groomer") on a 5×5 grid, once for Maps and once for an AI platform. Note the neighborhoods where you disappear.
2. Aim fixes at those areas: a service-area or location page, GBP service-area settings (see [service-area rules](../../01-marketing/local-seo-google-business-profile/service-area-business-rules.md)). Ask every client for reviews in the same neutral words; do not ask them to name a neighborhood.
3. Re-run the identical scan monthly; stop paying for anything that does not move the map.

Example prompt: "List my existing Local Falcon reports first. If there is no AI scan for 'dog groomer near me' in the last 30 days, tell me how many credits a 5×5 ChatGPT scan and a 5×5 AI Overviews scan would cost and wait for my OK before running them."
