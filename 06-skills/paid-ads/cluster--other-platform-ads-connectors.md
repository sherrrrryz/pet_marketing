---
title: Other platform ads connectors (Microsoft Advertising, TikTok, Spotify; Nextdoor and Yelp checked)
domain: skills
type: paid-ads
angle: cluster--other-platform-ads-connectors
skill_name: Microsoft Advertising MCP server; TikTok for Business MCP server; spotify-ads-api plugin
publisher: Microsoft; TikTok; Spotify
source_url: https://about.ads.microsoft.com/en/solutions/technology/mcp-server
kind: mcp-server
runs_on: [claude-ai, claude-code, chatgpt, codex, any-mcp-client]
requires: [an ad account on the platform; Spotify also needs a developer app and Python]
licence: proprietary (Microsoft, TikTok); Spotify repository licence not identified by GitHub
cost: Microsoft states free to connect; TikTok and Spotify not stated
maintenance: "Microsoft page links a June 2026 announcement; TikTok help page updated December 2026; Spotify plugin 23 stars, pushed 2026-12-18 (observed 2026-12-24)"
verification: listing-only
jobs: [run-ads]
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: acquisition
related: [google--ads-mcp.md, meta--ads-mcp.md, insightfulpipe--local-lead-ads-planner.md, comparison.md, ../../01-marketing/paid-search/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Other platform ads connectors

## What it is

A record of what exists beyond Google and Meta, checked on each vendor's own page where one could be opened. For Microsoft and TikTok I read a marketing or help page, not tool definitions, so verification is listing-only. For Spotify I read the plugin README.

| Platform | Exists? | Source opened | Read or write | Notes |
|---|---|---|---|---|
| **Microsoft Advertising** | Yes, official | [Microsoft Advertising MCP page](https://about.ads.microsoft.com/en/solutions/technology/mcp-server) | Read-oriented on the page: explore campaigns, ad groups, ads and keywords, view metrics, audit set-up. No write features mentioned | Page says it is free to connect. Clients named: Copilot Studio, Claude desktop, ChatGPT desktop. Endpoint and sign-in not on the page; the Microsoft Learn URL I tried returned 404 |
| **TikTok** | Yes, official | [TikTok help article](https://ads.tiktok.com/resources/help/article/about-tiktok-for-business-mcp-server?lang=en) | Read and write: the article gives create campaign, update targeting, pause ad group and budget changes as example tools, and cites about 400 tools | Article names no approval gates or spend limits and describes agents working without a human at every step. Cost and regions not stated |
| **Spotify** | Yes, official plugin | [spotify/ads-claude-plugin README](https://github.com/spotify/ads-claude-plugin); listed as `spotify-ads-api` in the official Claude plugin marketplace cached on this machine | Read and write: create campaigns, ad sets and ads, pull reports | Needs a Spotify developer account with an ads-enabled app. A hook refreshes sign-in tokens and blocks calls without attribution headers; requests are checked against the API specification when Python is present |
| **Nextdoor Ads** | No official server found | Web search only | — | Search results showed third-party wrappers (an automation platform and two hosted vendors). None opened; not catalogued |
| **Yelp Ads** | None found | Web search only | — | No official or third-party Yelp Ads MCP server appeared in search |
| **Amazon Ads** | Reported, not verified by me | — | — | Two skill packs reviewed cite an Amazon Ads MCP open beta for API partners. Not relevant to groomers; not opened |

## What it does

Lets an agent report on, and for TikTok and Spotify create and change, campaigns on those platforms.

## Trigger conditions

None for the two MCP servers. The Spotify plugin's skills activate on natural-language requests about Spotify campaigns and it has a configure command for first-time set-up.

## Inputs and outputs

Signed-in ad account in; tables and created or edited campaigns out.

## Tools and connectors required

An active advertiser account on each platform. Spotify's is the most technical to set up.

## Method it encodes

None of these carries strategy. The only design opinions visible are safety choices: Microsoft's page presents a read-first, audit-oriented tool; Spotify validates each request against the published API specification; TikTok's article emphasises autonomy.

## Quality and depth

Thin public documentation for Microsoft and TikTok. I could not confirm tool lists, permission scopes or write safeguards for either.

## Maintenance, licence and cost

All first-party. Costs beyond Microsoft's "free to connect" statement were not found.

## Fit for a grooming business

Low overall, and uneven.

- **Microsoft Advertising** is the one with a case. Bing search for "dog groomer near me" tends to have fewer advertisers (unsourced estimate), and the usual approach is to import the Google account. A read-only connector fits that: check monthly that the imported campaigns are not wasting money. See [paid search for groomers](../../01-marketing/paid-search/_overview.md).
- **TikTok** ads are a poor match for a business that serves a five-to-ten-mile radius (unsourced estimate), and a write-capable connector with no stated guardrails is not something to hand a small budget.
- **Spotify** audio ads are a brand channel with no place in a $300 to $1,500 budget. Recorded because it is in the official marketplace.
- **Nextdoor and Yelp** are the two platforms in this group that groomers actually buy, and they are the two with no official connector. The only packaged help found is the paste-based [local-lead-ads-planner](insightfulpipe--local-lead-ads-planner.md).

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

- If you copy your Google campaigns to Microsoft Advertising, connect the Microsoft server read-only and review it monthly.
- Skip TikTok and Spotify connectors.
- For Yelp and Nextdoor, export your leads and invoices and use a paste-based skill to judge cost per booked client.

Example prompt: "Using the Microsoft Advertising connector, show last month's spend, clicks and conversions for each imported campaign, and flag any keyword that spent over $15 with no conversions. Report only; I will make changes myself."
