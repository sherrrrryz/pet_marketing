---
title: local-ppc-ads, local-search-ads and lsa-spy-tool (garrettjsmith/localseoskills)
domain: skills
type: paid-ads
angle: cluster--garrettjsmith-local-ppc-and-map-ads
skill_name: local-ppc-ads; local-search-ads; lsa-spy-tool
publisher: Garrett Smith (garrettjsmith)
source_url: https://github.com/garrettjsmith/localseoskills/tree/main/skills
kind: skill-pack
runs_on: [claude-code, claude-ai, codex, cursor]
requires: [none for the two advisory skills; lsa-spy-tool needs the LSA Spy MCP connector]
licence: MIT
cost: free (LSA Spy pricing not checked)
maintenance: "168 stars, last push 2026-12-21 (observed 2026-12-24)"
verification: read-skill-text
jobs: [run-ads, get-found]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [garrettjsmith--lsa-ads.md, coreyhaines31--ads.md, coreyhaines31--conversion-tracking.md, comparison.md, ../../01-marketing/paid-search/_overview.md, ../../01-marketing/local-seo-google-business-profile/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# local-ppc-ads, local-search-ads and lsa-spy-tool (garrettjsmith)

## What it is

Three sibling skills from Garrett Smith's `localseoskills` pack at [github.com/garrettjsmith/localseoskills](https://github.com/garrettjsmith/localseoskills/tree/main/skills). `local-ppc-ads` (10 KB, v1.0.0) covers geo-targeted Google Ads for a local business. `local-search-ads` (8 KB, v1.0.1) covers ads inside the map pack and on Google Maps. `lsa-spy-tool` (6 KB, v1.0.1) is a wrapper telling the agent how to use a third-party Local Services Ads ranking tracker. They are grouped because they share an author, format and audience.

## What it does

- `local-ppc-ads`: targeting method, campaign structure, keywords, ad copy, assets, landing pages, bidding, conversion tracking and a weekly routine.
- `local-search-ads`: requirements for map-pack ads, which campaign types can serve them, and how Business Profile quality affects them.
- `lsa-spy-tool`: who ranks in Local Services Ads in a market, how rankings move, and what the movement means.

## Trigger conditions

"Local PPC", radius targeting, Google Ads for a local business (first skill); map pack ads, Google Maps ads, promoted pins (second); LSA rankings or competitors (third). Each description routes the other two cases to its siblings.

## Inputs and outputs

Advice in Markdown after a short set of questions (services, markets, monthly budget, current tracking). The spy tool returns ranking tables from its connector.

## Tools and connectors required

None for the two advisory skills. The third is useless without the LSA Spy connector; I did not check that vendor's price or coverage.

## Method it encodes

`local-ppc-ads` starts with the setting that costs local advertisers most: switch location targeting from "presence or interest" to presence only, and exclude areas you do not serve. For one location it recommends a small account: core services, an urgent-need campaign, brand, and optionally competitors. Keywords are service plus city, "near me", service-only with geo targeting, and problem phrases. Copy rules: city in a headline, a trust signal, a call to action with a phone number. It tells the agent to use a tracking number on the call asset, link the Business Profile as a location asset, send clicks to a service page and never the homepage, and track calls with dynamic number insertion (CallRail and CallTrackingMetrics are named). Bidding starts on Maximize Clicks and moves to conversion bidding after 30 or more conversions. Listed mistakes include having no call tracking.

`local-search-ads` explains that map-pack ads come from Search campaigns with location assets, or from Performance Max with linked locations and local goals, and that star rating, review count, hours and categories shape results even though the placement is paid. It notes that store-visit reporting needs volume only large advertisers have.

`lsa-spy-tool` maps questions to tool calls and reads patterns such as a stable top three or a business that vanished.

## Quality and depth

Medium. Clear checklists, light on numbers. The Performance Max passage is short and describes local campaigns as legacy being folded in; it does not walk through setting up a store-goal campaign. Benchmarks are broad ranges. There is no guidance tied to a budget size.

## Maintenance, licence and cost

MIT, free, pushed 2026-12-21.

## Fit for a grooming business

These are the only generic ads skills I found that are written for a local service business from the first line, so the framing needs no translation: service area, phone calls, Business Profile, reviews. The examples are plumbers and dentists; swap in grooming services. `local-ppc-ads` is the best single starting point for a groomer building a first Search campaign. Add budget math and grooming keywords from [paid search for groomers](../../01-marketing/paid-search/_overview.md), and deeper tracking from [conversion-tracking](coreyhaines31--conversion-tracking.md).

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Before launch, set a total you can afford to lose, a stop date and call and booking tracking. Pause if the total is spent without enough booked clients, or when your book is full.
- Build the single-location structure with presence-only targeting on your real service radius.
- Link the Business Profile so your ads can show in the map pack, and fix rating and hours first, since they show in the ad.
- If you run LSA, check monthly who holds the top three and compare review counts.

Example prompt: "Using local-ppc-ads, design a Google Search account for my grooming salon in Tacoma WA: 8-mile radius, $25 a day, services are full groom, bath and brush, nail trim and cat grooming. Give me the campaign structure, keywords by match type, a negative list to review, one ad per ad group, the assets to add and what to track. Include a stop rule: total test budget $400, and what result means pause. I will launch it myself."
