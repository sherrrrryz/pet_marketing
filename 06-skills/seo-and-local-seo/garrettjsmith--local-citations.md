---
title: local-citations (garrettjsmith/localseoskills)
domain: skills
type: seo-and-local-seo
angle: garrettjsmith--local-citations
skill_name: local-citations
publisher: Garrett Smith (garrettjsmith)
source_url: https://github.com/garrettjsmith/localseoskills/tree/main/skills/local-citations
kind: skill-pack
runs_on: [claude-code, claude-ai, cowork, cursor, codex, any-agent-skills-client]
requires: [none for manual audit; Local SEO Data MCP for automated citation_audit; Whitespark or BrightLocal for submission]
licence: MIT
cost: free skill; automated audit 45–58 Local SEO Data credits per run (per the skill)
maintenance: "168 stars, last push 2026-12-21 (observed 2026-12-24); skill version 1.1.1"
verification: read-skill-text
jobs: [get-found]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [garrettjsmith--gbp-optimization.md, cluster--gbp-and-local-data-mcp-servers.md, comparison.md, ../../03-pet-marketing/google-business-profile-local-seo/citations-and-directories.md, ../../01-marketing/local-seo-google-business-profile/citations-and-nap.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# local-citations (garrettjsmith/localseoskills)

## What it is

A 6.2 KB skill from the Local SEO Skills pack covering business-directory listings and name-address-phone (NAP) consistency. Read in full.

## What it does

Defines citations, sets consistency rules, ranks directories into five tiers, and gives an audit process, a cleanup order, a multi-location tracking scheme and a report format.

## Trigger conditions

"Citations", "NAP consistency", "business directories", "listing management", "data aggregators", "citation cleanup".

## Inputs and outputs

Asks for the exact canonical NAP, whether the business has moved or changed name or phone, single or multi-location, industry, and any earlier citation work. Output: a citation audit report — total found, accuracy rate, coverage by tier, listings to correct, missing directories, prioritized actions.

## Tools and connectors required

Works manually with search operators (`"business name" "phone"`). With the pack's Local SEO Data connector, one `citation_audit` call checks 18 core directories plus an industry set. It says to use Whitespark or BrightLocal for actual submission; the pack's `whitespark-tool` skill states Whitespark has no MCP server and its citation products have no API, so that step is guided, not automated.

## Method it encodes

- **Consistency:** character-for-character name, identical address formatting, one primary phone; a call-tracking number must also appear on the website.
- **US tiers:** (1) Google, Apple, Bing, Facebook, Yelp; (2) aggregators Data Axle, Neustar/Localeze, Foursquare; (3) BBB, Yellow Pages, Angi, Thumbtack, MapQuest, Superpages, Manta, Citysearch; (4) industry-specific, with examples for healthcare, legal, home services, restaurants, real estate, auto; (5) chamber, local associations, city directories.
- **Other countries:** load the pack's `local-markets` file (Canada is covered) and use that market's lists.
- **Cleanup order:** tier 1, aggregators, high-authority wrong listings, duplicates, industry, then the rest. Fix at the aggregator so corrections cascade.
- **Timing:** wait four to eight weeks, then re-audit.
- **Honesty about limits:** its next-step table says clean citations alone will not fix ranking and sends the user to a geogrid scan.

## Quality and depth

Medium. Clear and correct as a process, but it is the strictest skill here on formatting ("Ste" versus "Suite" counted as an inconsistency), where the coreyhaines31 reference says to compare meaning, not punctuation, and the mangollc skill allows normal formatting differences. For a time-poor owner the looser view saves hours. It has **no pet or grooming directory tier** and no handling of hidden-address businesses beyond what `service-area-seo` says. Some tier-3 names are legacy sites of doubtful current value.

## Maintenance, licence and cost

MIT, free, actively maintained.

## Fit for a grooming business

Strong with light adaptation. The process is right; the groomer must supply the industry tier (Nextdoor, pet directories, booking-software marketplaces, local pet-business lists — see [citations-and-directories](../../03-pet-marketing/google-business-profile-local-seo/citations-and-directories.md)). Home-based and mobile groomers need the extra rule from other skills: skip any directory that forces a public home address. Multi-location chains benefit most from the per-location tracking sheet.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

Citations rarely add customers on their own; wrong ones lose them.

- Search your old phone number and old address in quotes. Every hit is a caller who cannot reach you; fix those first.
- Claim and correct the five tier-1 listings in one afternoon: Google, Apple Business Connect, Bing Places, Facebook, Yelp.
- Add Nextdoor and two or three pet-specific or community directories your customers actually use; stop there.
- If you use a tracking number for ads, put it on the site too or keep the real number on listings.
- Do not buy a "300 citations" package; the skill's own next-step table says this will not move rankings.

Example prompt: "Audit my citations. Canonical details: Wag & Wash Grooming, 214 Elm St Ste B, Franklin, TN 37064, (615) 555-0142, example.com. We moved from 88 Main St in 2024 and changed phone numbers. Find listings that still show the old address or phone, tell me the fix for each, and list the five most valuable directories I'm missing as a pet groomer."
