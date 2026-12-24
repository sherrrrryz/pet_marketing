---
title: SEO data MCP servers — Ahrefs, Semrush, SE Ranking, DataForSEO, Google Search Console
domain: skills
type: seo-and-local-seo
angle: cluster--seo-data-mcp-servers
skill_name: Ahrefs MCP; Semrush MCP; SE Ranking MCP; DataForSEO MCP server; mcp-gsc (Google Search Console)
publisher: Ahrefs; Semrush; SE Ranking; DataForSEO; Amin Foroutan (community)
source_url: https://developer.semrush.com/api/basics/semrush-mcp/
kind: mcp-server
runs_on: [claude-ai, claude-code, chatgpt, cursor, any-mcp-client]
requires: [paid vendor subscription or API credits for the four vendor servers; a Google account with a verified Search Console property for mcp-gsc]
licence: proprietary services (DataForSEO server Apache-2.0; mcp-gsc MIT)
cost: Ahrefs and Semrush need paid plans with API units; SE Ranking and DataForSEO usage-based; Search Console free
maintenance: "dataforseo/mcp-server-typescript 273 stars, pushed 2026-12-09; AminForou/mcp-gsc 2,487 stars, pushed 2026-12-09; ahrefs/ahrefs-mcp-server archived (replaced by a remote server) — observed 2026-12-24"
verification: read-readme
jobs: [get-found, report-results]
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: acquisition
related: [cluster--gbp-and-local-data-mcp-servers.md, anthropic-marketing--seo-audit.md, agricidaniel--seo-local-and-seo-maps.md, seranking--seo-local-and-local-gmb-visibility.md, comparison.md, ../analytics-and-reporting/]
sourcing: web-researched
last_updated: 2026-12-24
---

# SEO data MCP servers

## What it is

The connectors that feed keyword, ranking, backlink and search-performance data to the audit skills in this folder. Four are official vendor servers; the Search Console one is community-built because no Google-run server was found.

| Server | Endpoint / source | Verified from |
|---|---|---|
| Ahrefs (official, remote) | pre-wired in Anthropic's marketing plugin as `https://api.ahrefs.com/mcp/mcp`; product page `ahrefs.com/mcp` | product page; the archived local-server repo's notice pointing to the remote server; the installed `.mcp.json`. The docs URL the repo links returned 404 / empty |
| Semrush (official) | `https://mcp.semrush.com/v2/mcp` | vendor developer docs (first 100k characters) |
| SE Ranking (official) | `https://api.seranking.com/mcp` | vendor MCP page |
| DataForSEO (official) | `https://mcp.dataforseo.com/v3/mcp`; `github.com/dataforseo/mcp-server-typescript` | repo README |
| Google Search Console (community) | `github.com/AminForou/mcp-gsc`; alternative `github.com/ahonn/mcp-server-gsc` (297 stars, MIT, metadata only) | repo README |

## What it does

- **Ahrefs:** keyword metrics, competitor organic traffic, backlink profiles, content-gap and on-page suggestions; the product page also mentions social-post scheduling. The page lists no local SEO or Google Business Profile data in the MCP.
- **Semrush:** all SEO API and Trends API endpoints plus read-only Projects data. Listing-management and map-rank data were not listed in the MCP scope in the part of the page read.
- **SE Ranking:** Data API (keywords, backlinks, domains, SERP), Project API (rank tracking, audits, competitors), SE Visible (AI visibility) and a Local Marketing API group (locations, local rankings, Google Business Profile, listings, reviews), with the caveat that not every endpoint is available through MCP.
- **DataForSEO:** a v3 server that lets the agent browse the API documentation and make authenticated requests, which is how the Agrici `seo-maps` skill reaches Maps results, business listings and reviews.
- **mcp-gsc:** search analytics by query and page, period comparison, URL inspection and indexing status, sitemap management, and (from version 0.6.0, December 2026) clicks and impressions from Google's AI features.

## Trigger conditions

None of their own; a skill or the user invokes them. Anthropic's `seo-audit` checks whether an "SEO" connector is present and switches from web search to live data.

## Inputs and outputs

A domain, keyword, location or property URL in; rows of metrics out.

## Tools and connectors required

- Ahrefs: Lite, Standard, Advanced or Enterprise plan; monthly API units by plan (200,000 on Lite per the product page).
- Semrush: OAuth 2.1 or API key; the docs name specific plans that include 50,000 API units and say higher tiers need a purchased units package.
- SE Ranking: OAuth or API key; the page advertises starting free credits.
- DataForSEO: OAuth on the hosted server, or login and password for the local one; pay per request.
- mcp-gsc: self-hosted with Google credentials; the README promotes a separate hosted paid version.

## Method it encodes

Servers carry little method, but three design points matter to an agent builder:

- Semrush's Projects data is read-only by design; SE Ranking's keys currently carry full account access (no read-only keys yet, per its page).
- DataForSEO moved from many fixed tools to "read the docs, then call the API", which is flexible and puts cost control on the calling skill — the reason `seo-maps` forces a cost confirmation before grid scans.
- mcp-gsc returns `null` instead of zero for positions Google does not report, avoiding a classic misreading.

## Quality and depth

All five are real and current. For local work they are the wrong layer: national keyword volume and backlink counts say little about a three-mile map pack. Only DataForSEO (Maps and business data) and possibly SE Ranking's local group reach local surfaces, and I could not confirm which SE Ranking local tools are live over MCP.

## Maintenance, licence and cost

See frontmatter. Ahrefs's open-source local server is archived and explicitly unsupported; use the remote one.

## Fit for a grooming business

Low for Ahrefs and Semrush (2): priced and designed for marketers running content sites. A single salon should not subscribe for this. **Search Console is the exception (4 as a data source)**: it is free, it is the groomer's own first-party data, and it shows exactly which searches lead to the site. The catch is that the community server needs technical set-up. A multi-location group or its agency may already hold an Ahrefs or Semrush seat, in which case connecting it costs nothing extra.

## How a groomer makes money with this

- Verify the website in Google Search Console (free) today, even without any connector; data only accumulates from the day it is verified.
- The connector is community code. Before installing, have someone technical read its instructions and code, keep to that version, and give it view-only access to Search Console if they can.
- With the connector, ask monthly which queries bring impressions but few clicks, and rewrite those page titles to include the service, the town and a reason to click (price from, same-week openings).
- Ask which service pages get zero impressions; those services either need a real page or a different name (owners say "de-shed", searchers type "dog shedding treatment").
- Skip paid SEO suites unless an agency is already paying.

Example prompt: "Using Search Console for example-grooming.com, compare the last 28 days with the previous 28. Show queries containing 'groom', 'nail', 'bath', 'cat' or 'mobile' with impressions over 50 and click-through under 2%, and suggest a new title and meta description for the page each one lands on."
