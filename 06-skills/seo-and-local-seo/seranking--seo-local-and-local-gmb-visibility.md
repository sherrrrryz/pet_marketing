---
title: seo-local and local-gmb-visibility (seranking/seo-skills)
domain: skills
type: seo-and-local-seo
angle: seranking--seo-local-and-local-gmb-visibility
skill_name: seo-local; local-gmb-visibility
publisher: SE Ranking (with Planable for the second skill)
source_url: https://github.com/seranking/seo-skills
kind: skill-pack
runs_on: [claude-code, claude-ai, cowork]
requires: [SE Ranking MCP (paid subscription, API credits); optional Firecrawl MCP; optional Google Search Console / GA4; Planable MCP for local-gmb-visibility]
licence: MIT
cost: needs paid SE Ranking subscription; seo-local estimated at 15–25 SE Ranking credits plus 6–9 Firecrawl credits per run (per the skill)
maintenance: "236 stars, last push 2026-11-25 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its one reference file"
jobs: [get-found, report-results]
grooming_fit: 3
applies_to: [salon, multi-location]
revenue_lever: acquisition
related: [agricidaniel--seo-local-and-seo-maps.md, cluster--seo-data-mcp-servers.md, garrettjsmith--gbp-posts.md, comparison.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# seo-local and local-gmb-visibility (seranking/seo-skills)

## What it is

Two vendor-published skills from SE Ranking's official skill repository, built to run on the SE Ranking MCP server (`https://api.seranking.com/mcp`). I read the first 7 KB of `seo-local` (through the local-pack step) and the first 5.5 KB of `local-gmb-visibility` (through the content-plan step).

`seo-local` states that it is adapted from AgriciDaniel/claude-seo's skill of the same name, with the backend rewired to SE Ranking, Firecrawl and Google APIs and the DataForSEO geo-grid and business-listing checks removed.

## What it does

- **`seo-local`** scores a local business website on GBP signals visible on the page, NAP consistency across pages and schema, local-pack rank for the given keywords, tier-1 citation samples and review-platform presence. It writes `LOCAL-SEO-REPORT.md` and `nap-inconsistencies.csv`. The repo includes a worked example run on a restaurant chain's domain.
- **`local-gmb-visibility`** sets up city-level rank tracking in an SE Ranking project and turns the results into a local content plan in Planable, including Google Business Profile posts.

## Trigger conditions

"Local SEO", "GBP", "NAP", "local pack", "citations", "near me", "service area", "multi-location SEO"; for the second, "track our rankings in [city]", "create Google Business Profile posts", "local SEO plus social for our locations".

## Inputs and outputs

`seo-local` needs a domain, at least one local keyword and a target country and city; optionally the profile URL and review-page URLs. `local-gmb-visibility` needs the domain, cities, keywords per city and the Planable workspace.

## Tools and connectors required

Both stop if SE Ranking is not connected. `seo-local` runs a three-stage preflight (credit balance, Firecrawl, Google APIs) and degrades to plain fetching without Firecrawl, marking map-embed, rating-markup and profile-link checks as skipped. `local-gmb-visibility` checks both connectors first and confirms that a Google Business Profile page is connected in Planable before planning posts.

## Method it encodes

- Classify brick-and-mortar, service-area or hybrid, then a vertical, exactly as upstream.
- Extract NAP from rendered text and from every JSON-LD block on the homepage and five sample pages; record any divergence in the CSV.
- Pull live local-pack results for each keyword with country and region filters.
- State costs up front and cap Firecrawl use.
- In the tracking skill: one geo-targeted search engine per city, keywords attached to the right city, a warning that rank tracking consumes plan quota and that results are not instant, then competitor positions and keyword gaps feed the post plan.
- **Honest scope note:** the second skill says SE Ranking's Local Marketing module (listings management, review monitoring, the local rank grid) is not exposed through the MCP, so those are outside the workflow. SE Ranking's own MCP page, read the same day, lists a Local Marketing API group covering locations, local rankings, Google Business Profile, listings and reviews, while adding that not every endpoint is available through MCP. The two statements may reflect different dates; I could not confirm which local tools are live.

## Quality and depth

Deep on procedure — exact tool names, credit estimates, fallbacks, file outputs. Narrow on local substance: like its upstream, `seo-local` audits the **website** and infers the profile; it never opens the Google profile itself. No category, service-list or photo guidance. The second skill is the only one in this folder that chains ranking data to scheduled social and GBP posts through a publishing connector.

## Maintenance, licence and cost

MIT, vendor-maintained, last pushed a month before review. Requires a paid SE Ranking plan (the vendor page advertises a free credit allowance to start; plan prices were not checked) and, for the second skill, a Planable account.

## Fit for a grooming business

Moderate. The right user is a marketing agency or a multi-location grooming group that already pays for SE Ranking. A single salon would be buying an SEO suite to learn what a free profile-first skill tells it. City-level tracking is of limited value for a storefront, whose visibility varies by block, not by city; a grid scan answers that better. The Planable chain is attractive for chains wanting approved, scheduled posts per location.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- If an agency runs your SEO on SE Ranking, ask them to run `seo-local` and send you the NAP CSV and the fix list; hold them to the ten items.
- A multi-location group can track "dog grooming [city]" per salon, find the cities where a competitor outranks it, and schedule location-specific posts there through Planable with an approval step.
- Do not subscribe to an SEO suite for this alone.

Example prompt: "Run seo-local on example-grooming.com for 'dog grooming Charlotte' and 'mobile dog groomer Charlotte', United States, Charlotte NC. Tell me the estimated credit cost first, and list every check you had to skip."
