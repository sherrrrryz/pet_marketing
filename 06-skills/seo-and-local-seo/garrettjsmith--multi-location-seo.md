---
title: multi-location-seo and gbp-api-automation (garrettjsmith/localseoskills)
domain: skills
type: seo-and-local-seo
angle: garrettjsmith--multi-location-seo
skill_name: multi-location-seo; gbp-api-automation
publisher: Garrett Smith (garrettjsmith)
source_url: https://github.com/garrettjsmith/localseoskills/tree/main/skills/multi-location-seo
kind: skill-pack
runs_on: [claude-code, claude-ai, cowork, cursor, codex, any-agent-skills-client]
requires: [none for strategy; Local SEO Data or Local Falcon for per-location scans; Google Cloud project and approved Business Profile API quota for automation]
licence: MIT
cost: free skills; data and API usage billed by the vendors
maintenance: "168 stars, last push 2026-12-21 (observed 2026-12-24); versions 1.0.1 and 1.0.0"
verification: read-skill-text
jobs: [get-found, report-results]
grooming_fit: 4
applies_to: [multi-location]
revenue_lever: acquisition
related: [garrettjsmith--gbp-optimization.md, garrettjsmith--local-landing-pages.md, local-falcon--mcp.md, indranilbanerjee--local-seo.md, comparison.md, ../../01-marketing/local-seo-google-business-profile/by-business-type.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# multi-location-seo and gbp-api-automation (garrettjsmith/localseoskills)

## What it is

Two sibling skills from the Local SEO Skills pack, filed together because the second is the execution layer of the first. `multi-location-seo` (6.8 KB, read in full) is the operating model for 10 to 500+ locations. `gbp-api-automation` (8.4 KB, read to the monitoring section) explains Google's Business Profile APIs and safe bulk patterns.

## What it does

Sets a tiered management framework, access structure, bulk operations, location-page rules at scale, per-location and roll-up KPIs, and lists the usual failure modes. The API skill maps the API family, authentication, rate limits, automation loops (bulk updates, posting, review monitoring, performance export, verification), suspension risks, third-party platforms and a master-location data model.

## Trigger conditions

"Multi-location", "franchise SEO", "managing multiple GBPs", "chain store SEO", "bulk GBP management"; and "GBP API", "automate GBP", "programmatic GBP".

## Inputs and outputs

Asks for location count and spread, ownership model (corporate, franchise), who holds profile access, whether a master location sheet exists, and the state of location pages. Output: a tiered plan, an access and SOP structure, KPI definitions; from the API skill, pseudo-code loops and a data schema. No runnable code ships with either.

## Tools and connectors required

Strategy needs nothing. Per-location measurement uses the pack's data tool (`monitor_create` per location). Real automation needs a Google Cloud project, OAuth credentials, Owner or Manager access and approved API quota — the skill warns default quotas are restrictive.

## Method it encodes

- **Three tiers:** foundation for every location (claimed and verified, accurate NAP, consistent categories, core citations, schema, a review-response SOP); optimization for priority locations (custom photos, local posts, review campaigns, links, geogrid monitoring); advanced for competitive markets (per-market competitor analysis, local PR, weekly tracking).
- **Access:** organization-level ownership, not personal Gmail accounts; Owner at corporate, Manager regionally, Communications Manager locally; a master access sheet audited quarterly.
- **Data hygiene:** one master location database; monthly checks for unauthorized profile edits; duplicate detection.
- **Location pages:** hand-written up to about 50, templated with required unique sections up to 200, data-driven beyond; minimum 300 unique words, local staff, map, local reviews, own schema and photos.
- **Reporting:** per-location impressions, actions, review count and rating, share of local voice, page traffic; group locations into performance thirds.
- **Where to start:** the worst-performing locations, because fixing the bottom lifts the portfolio most.
- **API safety:** bulk name, category or address changes and rapid location creation are high suspension risk; stagger changes over days, one major field at a time, test on a small batch, keep an audit log. Hours, photos, posts, review replies, descriptions and services are low risk.
- **Build or buy:** names Yext, Uberall, Rio SEO, Synup, BrightLocal, Whitespark, Local Viking and others; custom builds make sense above roughly 50 locations with developer resources.

## Quality and depth

Medium-deep on operations; the API skill is an overview, not an implementation. The framework targets franchises and agencies managing dozens of locations. The digital-marketing-pro pack's `multi-location.md` reference is longer (24 KB) and covers location hierarchy and state-licensing boundaries; this one is stronger on access control and suspension risk.

## Maintenance, licence and cost

MIT, free, actively maintained.

## Fit for a grooming business

Strong for a chain of three to thirty salons, with scaling down. A regional grooming group needs the foundation tier, the access structure (profiles tied to a departed manager's personal account is a common loss), the master location sheet and the per-location scorecard. The 500-location and API material is overkill; a small chain should use a tool with write access under approval rather than build against Google's API. Irrelevant to solo and mobile operators.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Move every profile into one organization account this week; a location whose profile nobody can log into cannot be fixed.
- Build the master sheet: for each salon the exact name, address, phone, primary category, hours, booking URL.
- Rank salons by review count and profile completeness and fix the bottom third first.
- Report monthly per salon: calls, direction requests, booking clicks, new reviews. Compare against chairs and open slots to see where visibility is the constraint and where capacity is.
- Change hours for holidays everywhere at once, but never bulk-edit names or categories in one go.

Example prompt: "We run 7 grooming salons across the Denver metro under one brand. Three profiles were set up by former managers. Give me a 30-day plan: access recovery, the master location sheet columns, the foundation checklist for all seven, and a one-page monthly scorecard per salon."
