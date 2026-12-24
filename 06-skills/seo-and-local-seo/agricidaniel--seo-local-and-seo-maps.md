---
title: seo-local and seo-maps (AgriciDaniel/claude-seo)
domain: skills
type: seo-and-local-seo
angle: agricidaniel--seo-local-and-seo-maps
skill_name: seo-local; seo-maps (inside the seo orchestrator)
publisher: Daniel Agrici (AgriciDaniel)
source_url: https://github.com/AgriciDaniel/claude-seo
kind: claude-plugin
runs_on: [claude-code]
requires: [none for seo-local; DataForSEO MCP (paid) for geo-grid, live GBP and reviews in seo-maps; optional Google Maps API key]
licence: MIT
cost: free plugin; DataForSEO usage billed per call
maintenance: "36,731 stars, last push 2026-12-23 (observed 2026-12-24); skill version 3.0.0"
verification: read-skill-text
jobs: [get-found, report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [seranking--seo-local-and-local-gmb-visibility.md, garrettjsmith--local-seo-audit.md, cluster--seo-data-mcp-servers.md, comparison.md, ../ai-search-optimization/]
sourcing: web-researched
last_updated: 2026-12-24
---

# seo-local and seo-maps (AgriciDaniel/claude-seo)

## What it is

Two local sub-skills of `claude-seo`, the most-starred SEO-only skill project found in this review (36.7k stars). The plugin has 30 skills and 20 sub-agents under one `/seo` command, with bundled Python scripts and optional extensions.

## What it does

- `/seo local <url>` scores a business **website** for local signals out of 100.
- `/seo maps ...` analyses the business on **map platforms**: rank grid, 25-field Google profile audit, reviews, nearby competitors, listing consistency and schema.
- `/seo audit <url>` runs a full site audit, including the local checks when it detects a local business.

## Trigger conditions

Local SEO, the map pack or a Google profile for `seo-local`; maps, grid scans or profile audits for `seo-maps`.

## Inputs and outputs

Input is a URL, or a business name, keyword and location for maps commands. Output: a scored report with a profile checklist, schema fix, top ten actions, and a list of what could not be assessed. Grid results are a text heat map and a saved file. Finished reports end with an advert for the author's community.

## Tools and connectors required

`seo-local` needs only page fetches and search. `seo-maps` has three tiers and must say which it is using:

- **Free:** OpenStreetMap data and a static checklist. No ratings or reviews, uneven accuracy outside Europe, and no pet category in its lookup table, so expect missing competitors.
- **DataForSEO:** grid scans, live profile and reviews. The reference estimates $0.10 for a 7×7 grid on one keyword and $0.13 for a full one-keyword audit, with a $1 trial credit and a $50 minimum deposit.
- **DataForSEO plus a Google Maps key:** adds place details.

It must show the cost and get your yes before any grid scan.

## Method it encodes

- **Detect first:** storefront, service-area or hybrid; then an industry (none for pets, so groomers get the generic path).
- **Weights:** Google profile signals 25%, reviews 20%, local page content 20%, listings 15%, schema 10%, local links 10%.
- **Cited numbers, not verified here:** primary category as the top factor, a jump at 10 reviews, recency over count, and a typical search radius of one to two miles in cities and five to ten or more in rural areas.
- **Opinions:** posts and schema have no direct ranking effect; screening out unhappy reviewers is prohibited; Q&A is being phased out, so answer questions on the site; claim Apple and Bing listings; no star-rating markup about yourself.
- **Grid discipline:** count points where the business was not found, so a weak grid does not look strong.
- **Doorway control:** the "swap test" flags town pages that still read true with another town's name; hard stop at 50+ location pages.

Two references say service-area settings do not affect ranking, against the garrettjsmith `service-area-seo` hypothesis.

## Quality and depth

I read both local skills, the `seo` hub and all the local and maps references. Deep, heavily sourced and candid: without DataForSEO it cannot see your actual Google profile, categories or review replies, and says so.

Watch the headline AI figures. The skill leads with 45% of people using AI for local recommendations, while its own reference puts ChatGPT traffic at about 2% of Google's for local. The schema reference dates from March 2026 and lists no pet-grooming type; the nearest are pet store and veterinary care, so generic LocalBusiness fits better. Its directory lists skip pets too. `seo-maps` mentions pet care once, in Google's announced agent booking.

## Maintenance, licence and cost

MIT, 36.7k stars, pushed the day before review. DataForSEO is billed per call.

## Fit for a grooming business

Strong for a groomer comfortable in Claude Code, or a consultant auditing many salons. Slash commands and a Python runtime are a real barrier for most owners. It makes a good second opinion alongside a profile-first skill. The score stays at 4: grid scans turn out cheap, but the free maps tier is weak for pet businesses.

## How a groomer makes money with this

- The plugin ships scripts. Before installing, have someone technical read its instructions and scripts, and keep to the version they read.
- Run `/seo local` on your site and the top-ranked competitor's; the gap list is the work plan.
- Fix what it marks critical: missing address or phone in the footer, no click-to-call, no page per service.
- Use the $1 trial credit for one 7×7 grid on your main keyword (needs an account and connector set-up). Aim neighborhood posts and door hangers where you do not appear.
- Set a steady review habit, with no gap longer than two to three weeks.

Example prompt: "/seo local https://example-groomer.com — we are a dog grooming salon in Raleigh, NC with one storefront. Then tell me which of your findings you could not verify without live Google Business Profile data, so I can check those by hand."
