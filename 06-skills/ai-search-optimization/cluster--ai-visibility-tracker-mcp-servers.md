---
title: AI-visibility tracker MCP servers (cluster)
domain: skills
type: ai-search-optimization
angle: cluster--ai-visibility-tracker-mcp-servers
skill_name: Profound MCP; Peec AI MCP Server; OtterlyAI MCP Server; Scrunch MCP; Ahrefs MCP (Brand Radar tool group); Semrush MCP; AthenaHQ MCP
publisher: Profound; Peec AI; OtterlyAI; Scrunch; Ahrefs; Semrush; AthenaHQ
source_url: https://docs.peec.ai/mcp/introduction
kind: mcp-server
runs_on: [claude-ai, claude-code, cowork, chatgpt, cursor, any-mcp-client]
requires: [paid account with the vendor, OAuth sign-in (or API key where offered)]
licence: proprietary
cost: needs paid tracker subscription (examples observed 2026-12-24 — Otterly Lite €29/month, Peec Starter $95/month, Profound MCP on Enterprise plan only)
maintenance: vendor-hosted; docs read 2026-12-24
verification: read-readme
jobs: [get-found, report-results]
grooming_fit: 2
applies_to: [multi-location]
revenue_lever: acquisition
related: [local-falcon--mcp-server.md, incrementors--n8n-ai-brand-visibility-tracker.md, cluster--digital-marketing-pro-aeo-geo.md, cluster--seranking-ai-search-skills.md, comparison.md, ../../04-ai/ai-x-marketing/ai-search-and-aeo/ranking-signals-and-citations.md]
sourcing: mixed
last_updated: 2026-12-24
---

# AI-visibility tracker MCP servers (cluster)

## What it is

Hosted MCP servers from companies that sell AI-visibility tracking: software that sends a fixed list of prompts to assistants on a schedule and records which brands and sources appear. Each server lets an agent query that vendor's data. The task was to verify which trackers really ship one. Result, from each vendor's own documentation:

| Vendor | MCP server confirmed? | Endpoint / access (from vendor docs) | Notes |
|---|---|---|---|
| Profound | Yes ([docs](https://docs.tryprofound.com/mcp/overview)) | `https://mcp.tryprofound.com/mcp`; **Enterprise plan only** | Visibility, sentiment, citation and shopping reports, bot and referral analytics; also runs the vendor's workflows and manages prompts |
| Peec AI | Yes ([docs](https://docs.peec.ai/mcp/introduction)) | `https://api.peec.ai/mcp`; OAuth or key | Visibility, share of voice, sentiment, position, cited sources and their scraped content, bot traffic, ranked actions; write tools confirm before changing anything |
| OtterlyAI | Yes ([docs](https://docs.otterly.ai/mcp-server)) | `https://data.otterly.ai/mcp`; OAuth only | Brand reports, prompts, citations, recommendations, audit checks |
| Scrunch | Yes ([docs](https://developers.scrunch.com/mcp/overview)) | OAuth; any Scrunch plan | Presence, position, sentiment, citations; manage brands, competitors, personas, prompts; import crawler logs |
| Ahrefs | Yes ([docs](https://docs.ahrefs.com/mcp/docs/introduction)) | `https://api.ahrefs.com/mcp/mcp`; Lite plan or higher | General SEO server; Brand Radar is one selectable tool group (`brand-radar-entities`), and calls consume API units |
| Semrush | Server yes; AI-visibility data **not confirmed** ([docs](https://developer.semrush.com/api/basics/semrush-mcp/)) | Streamable HTTP; OAuth; API units | Docs describe access to Semrush's public APIs. I found no statement that AI Visibility Toolkit data is exposed. Semrush's public skills repo ([semrush/skills](https://github.com/semrush/skills)) has eight SEO skills and none for AI visibility |
| AthenaHQ | Listing-only | Not read | The vendor's docs index mentions MCP integration guides; I did not open them |

Local Falcon also ships a server and is the only one built for local businesses; it has [its own file](local-falcon--mcp-server.md). SE Ranking's server is covered through [its skills](cluster--seranking-ai-search-skills.md).

## What it does

Lets an agent answer questions such as how often a brand is named for a prompt set, on which engines, with what sentiment, against which competitors, and which pages the assistants cited. Several also let the agent add or edit tracked prompts and competitors.

## Trigger conditions

Connectors are called when a prompt needs tracked visibility data. `digital-marketing-pro`'s monitoring skill looks for exactly these connectors before falling back to its own API script.

## Inputs and outputs

Inputs: an account in which brands, competitors and prompts are already configured. Outputs: tables of metrics by engine, date, topic or country; lists of cited domains and URLs; in Peec's case the scraped text an engine read; recommended actions.

## Tools and connectors required

A paid subscription in every case. Without the account the connector returns nothing; there is no "paste your data" mode.

## Method it encodes

No optimization method; the shared design choices are:

- **Prompt sets, not keywords.** You choose the questions; the vendor re-asks them repeatedly, which handles run-to-run variation better than a single manual check.
- **Mentions and citations are separate.** Being named versus having your own page linked.
- **Brand versus competitor share** as the headline number.
- **Read-mostly with gated writes.** Otterly is OAuth-only; Peec states that write tools always confirm first; Profound describes its reporting tools as read-only.
- **Geography is coarse.** The docs read expose filters by region or country, not by neighborhood or a grid.

## Quality and depth

Mature, documented, standard OAuth. All five confirmed vendors publish agent-readable docs. I read overview and setup pages only, not full tool references, and connected to none of them. Tool counts quoted by third-party round-ups disagree with each other and are not repeated here.

## Maintenance, licence and cost

Proprietary services. Prices seen on vendor pages on 2026-12-24: [Otterly](https://otterly.ai/pricing) Lite €29/month for 16 prompts, Standard €189; [Peec](https://peec.ai/pricing) Starter $95/month for 50 prompts on three engines, with MCP included on all plans. Profound's MCP requires its Enterprise plan. Ahrefs, Scrunch and Semrush pricing was not checked.

## Fit for a grooming business

**Built for brands, not for local businesses.** None of the docs read mention Google Business Profile, reviews, Yelp, Bing Places or maps. A groomer could track prompts with a city in them ("best dog groomer in Boise"), and the cheapest plan would cover a useful 15–20 prompts. Two things limit the value. First, assistants localize answers by the asker's location; a tracker querying from a data center may not see what a pet owner three miles away sees, and these tools do not scan by location. Second, most of the dashboards assume there is a content and PR team to act on the findings. A single salon gets nearly the same insight from ten prompts tested by hand each month. Sensible buyers in this market: multi-location groups and franchises comparing brand presence across metros, and agencies. If money is going to be spent on measurement, a local grid tool is the better first purchase.

## How a groomer makes money with this

1. Solo and single-salon owners: do not subscribe yet. Run the manual monthly check and spend the difference on review generation.
2. Multi-location: track 3–5 prompts per metro on the cheapest plan that covers Google AI Mode and ChatGPT, connect the MCP server, and have an agent produce a monthly one-page summary of where each location is absent and which sources the assistants cite instead.
3. Use the cited-source list as a to-do list: if assistants cite a local "best groomers" article or a directory you are not in, get listed there.

Example prompt: "From my tracker, list every prompt containing 'groomer' where we were not mentioned in the last 30 days, the competitors named instead, and the five domains cited most often for those prompts. Read-only; do not change any tracked prompts."
