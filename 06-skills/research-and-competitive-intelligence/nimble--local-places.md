---
title: local-places, market-finder and competitor-intel (Nimble agent skills)
domain: skills
type: research-and-competitive-intelligence
angle: nimble--local-places
skill_name: local-places (with market-finder and competitor-intel)
publisher: Nimble (Nimbleway)
source_url: https://github.com/Nimbleway/agent-skills/tree/main/skills/local-places
kind: claude-plugin
runs_on: [claude-code, cowork, claude-ai, codex, cursor, any agent with a shell]
requires: [Nimble plugin or connector with a free browser sign-in, or the Nimble CLI with an API key]
licence: MIT
cost: free sign-in needed for the Maps and Yelp templates; paid in credits beyond that (prices not verified)
maintenance: "84 stars, last push 2026-12-23; skill metadata version 1.11.0; listed in the official Claude plugin marketplace as `nimble` (observed 2026-12-24)"
verification: read-skill-text
jobs: [get-found, reviews-and-referrals]
grooming_fit: 4
applies_to: [salon, mobile, multi-location]
revenue_lever: acquisition
related: [firecrawl--firecrawl-plugin.md, apify--ultimate-scraper-and-mcp.md, alirezarezvani--market-research.md, comparison.md, ../../03-pet-marketing/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# local-places, market-finder and competitor-intel (Nimble agent skills)

## What it is

Skills from Nimble's agent-skills repository ([source](https://github.com/Nimbleway/agent-skills)), published in the official Claude marketplace as the `nimble` plugin. The repository holds several dozen skills, mostly B2B (accounts, due diligence, healthcare providers). All three skills and their reference files were read in full.

## What it does

- **local-places** — discovers every business of a type in a neighbourhood from maps and review sites, enriches with social profiles and reviews, de-duplicates, scores confidence, and returns a ranked table, detail cards and, on request, an interactive map.
- **market-finder** — lists all businesses of a type in a geography ("how many X in Y"), or audits a list you already hold against fresh discovery (matched, discovered-only, reference-only). Presets cover healthcare, SaaS, restaurants, legal and auto/home; any other trade, including grooming, uses a custom preset built on Google Maps and Yelp.
- **competitor-intel** — a recurring briefing on named competitors (news, launches, hiring, funding) that reports only what is new since the last run. Its searches are fixed on software sources.

## Trigger conditions

Requests to find or list every business of a type in an area, or the best ones nearby. Ongoing competitor monitoring goes to `competitor-intel`.

## Inputs and outputs

Place type and location, optional filters and output preference. At most two questions are asked: one to disambiguate the location, one for depth (quick scan of about 20 places, comprehensive at 50 or more, or deep dive with map). Output is a markdown table sorted by confidence then rating, top-pick cards with address, phone, site, rating and counts per source, social handles and hours, a "what's missing" section, and an HTML map built with Leaflet and OpenStreetMap. Checkpoints and reports are stored under `~/.nimble/memory/`.

## Tools and connectors required

Two routes. The simpler one is the plugin or connector in Claude Code, Cowork or claude.ai, with a browser sign-in and no API key. The other is the command-line tool with a key, which may expire after 72 hours.

Signed out, only basic search and page extraction work, up to a daily limit. The Maps and Yelp templates this skill depends on need the free sign-in. The skill's first step says to stop if the command-line tool is missing, which conflicts with its own playbook; if that happens, tell the agent to use the connector.

## Method it encodes

- Resolve the location before spending any calls.
- Phased, resumable pipeline: discovery, social profiles, reviews for the top places.
- De-duplicate by place ID, then domain, then fuzzy name plus city.
- Confidence scoring on eight fields (name, address, phone, website, rating, review count, social, hours): High needs all eight, two or more sources and ten or more reviews. This measures how complete the data is, not how good the business is.
- Every place must carry a clickable source link; gaps are reported, not hidden.
- Run modes by recency: full on first run or after 14 days, quick refresh inside 14 days, and a prompt before repeating the same day.

## Quality and depth

Deep and procedural; the most complete *local discovery* skill read, with honest gap reporting. It stops at a ranked list: no price extraction, no review-theme analysis, no comparison with your own business.

## Maintenance, licence and cost

MIT, pushed the day before this review. A light search costs one credit; the files do not state what a credit costs.

## Fit for a grooming business

`local-places` matches the first step of a local teardown and of route or location planning: an accurate, de-duplicated census of groomers in an area with ratings, review counts, hours and social presence, on a map. The map output is directly useful to a mobile groomer deciding which neighbourhoods are underserved. `market-finder`'s audit mode can check whether your own list of local rivals is complete. `competitor-intel` is of little use to a neighbourhood salon. The connector route puts this within reach of a non-technical owner.

One risk: it extracts data from Google Maps and Yelp. Another skill in this catalog, [reviews](../reviews-referrals-and-reputation/boringmarketer--reviews.md), tells its agent not to use Maps scrapers. If that worries you, a manual map search covers one small town.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Map every groomer in two candidate areas; choose the one with fewer high-rated incumbents per household (combine with the sizing in [alirezarezvani--market-research.md](alirezarezvani--market-research.md)).
- Mobile: find pockets with no groomer within a 10-minute drive and cluster a route day there.
- Judge rivals by rating, review count and how recent the reviews are, not by the confidence label. A low label can simply mean the tool found no website for a busy, well-liked groomer.

Example prompt: *"Use local-places: dog groomers and mobile groomers in [suburb, state], comprehensive mode with the interactive map. Include review count, rating, hours and Instagram/Facebook handles, and list which have no website or fewer than 10 reviews."*
