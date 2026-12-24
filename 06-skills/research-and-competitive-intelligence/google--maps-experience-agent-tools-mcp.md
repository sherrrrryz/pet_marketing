---
title: Maps Experience agent tools MCP, formerly Maps Grounding Lite (Google)
domain: skills
type: research-and-competitive-intelligence
angle: google--maps-experience-agent-tools-mcp
skill_name: Maps Experience agent tools (MCP server `mapstools.googleapis.com`)
publisher: Google (Google Maps Platform)
source_url: https://developers.google.com/maps/ai/grounding-lite
kind: mcp-server
runs_on: [gemini-cli, claude-code, any-mcp-client]
requires: [Google Cloud project with billing and the API enabled; API key or OAuth client]
licence: proprietary (Google Maps Platform Terms of Service)
cost: "Essentials $7 per 1,000 requests after 10,000 free per month; Pro $14 per 1,000 after 5,000 free (as listed 2026-12-24)"
maintenance: "official Google documentation; launch stage not stated on the page (observed 2026-12-24)"
verification: read-readme
jobs: [get-found]
grooming_fit: 3
applies_to: [mobile, salon, multi-location]
revenue_lever: capacity
related: [nimble--local-places.md, apify--ultimate-scraper-and-mcp.md, outscraper--mcp.md, alirezarezvani--market-research.md, comparison.md, ../../01-marketing/local-seo-google-business-profile/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Maps Experience agent tools MCP, formerly Maps Grounding Lite

## What it is

Google's own hosted MCP server for Maps data, at `https://mapstools.googleapis.com/mcp` ([documentation](https://developers.google.com/maps/ai/grounding-lite)). The page now calls the product Maps Experience agent tools and notes the earlier name Maps Grounding Lite; it comes in Essentials and Pro tiers. This is the verified answer to "is there an official Google Places MCP server". I read the documentation page; I did not connect to the server.

## What it does

Tools listed on the page:

- `search_places` — returns an AI-generated summary with place IDs, coordinates and Google Maps links; up to five places per search on Essentials.
- `compute_routes` — distance and duration between points; live traffic needs Pro; no turn-by-turn directions.
- `search_along_route` — places along a route with detour time (Pro).
- `lookup_weather` — current, hourly and daily forecasts.
- `resolve_names` and `resolve_maps_urls` — turn names, addresses or Maps URLs into place IDs (free).

Pro adds extended place details described as review insights, atmosphere, busyness and visitor tips.

## Trigger conditions

No skill text; tools are available once the server is connected.

## Inputs and outputs

A text query with a location, or origin and destination. Outputs are summaries, IDs, links, distances and durations. The page does not list rating, review text, price level, opening hours or business categories as structured fields of `search_places`.

## Tools and connectors required

A Google Cloud project with billing and the API enabled, then an API key sent in a header or an OAuth client with the Maps tools scope. The page mentions a demo key for prototyping without billing. Quotas listed: 300 queries per minute per project for the search, route and weather tools.

## Method it encodes

None; the page encodes obligations instead:

- **Attribution:** Google Maps sources must directly follow the content they support, and each place must link to its Maps URL.
- **No caching or training:** the developer must use a model that does not cache, store or learn from Google Maps content.
- The wider Maps Platform terms forbid exporting or scraping Maps content for use outside the service, including saving business names, addresses or reviews ([section 3.2.3](https://cloud.google.com/maps-platform/terms)).

## Quality and depth

Authoritative data and a generous free tier, but narrow: it is built to ground an assistant's answer about places and routes, not to export a dataset. Five places per search and no documented review text make it unsuitable as the data layer for a review-mining teardown.

## Maintenance, licence and cost

Google-maintained, proprietary terms, pricing as in the frontmatter. Third-party community "Google Maps MCP" servers that wrap the Places API exist in directories; I did not open any, so none is cataloged here.

## Fit for a grooming business

Two honest uses.

**Mobile route planning.** `compute_routes` gives drive times between client addresses or neighbourhoods, which is the core input for clustering a mobile groomer's days and deciding how far a service area should stretch. It returns point-to-point results; it is not a multi-stop route optimizer, so the agent has to compare candidate orders itself.

**Terms-compliant place lookups.** For an agent product that must stay inside Google's terms, this is the sanctioned way to answer "which groomers are near this address" with links. The storage restriction means the answers should be used in the conversation, not saved into a competitor database.

It will not deliver the things a teardown needs most (review text, price, categories). Setting up a cloud project and key is beyond most owners; this is infrastructure for whoever builds the groomer agent.

## How a groomer makes money with this

Start with read-only access where it is offered, and keep approval on for every change, send or post.

- Mobile groomers: compute drive times between your regular clients' ZIP codes and regroup appointment days so each day stays inside one cluster; each 20 minutes of driving saved per day is roughly one extra small-dog groom a week (unsourced estimate).
- Salons: check drive time from the neighbourhoods you advertise in; beyond about 15 minutes, expect weaker response (unsourced estimate) and narrow ad radius accordingly.
- Use place lookups to keep a current list of rival names and Maps links, then read their profiles yourself.

Example prompt: *"Using the Google Maps tools: here are 14 client ZIP codes and my base address. Compute driving time between each pair, group them into three geographic clusters, and propose which weekday each cluster should get. Show the Maps links you relied on."*
