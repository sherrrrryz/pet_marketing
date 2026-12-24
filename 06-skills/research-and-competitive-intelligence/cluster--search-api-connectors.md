---
title: Search-API connectors — Exa, Tavily, You.com and Zyte plugins
domain: skills
type: research-and-competitive-intelligence
angle: cluster--search-api-connectors
skill_name: exa; tavily; youdotcom-agent-skills; zyte-web-data
publisher: Exa; Tavily; You.com; Zyte
source_url: https://github.com/exa-labs/exa-mcp-server
kind: claude-plugin
runs_on: [claude-code, codex, cursor, any-mcp-client]
requires: [vendor account or API key (You.com also has a keyless free endpoint)]
licence: MIT (Exa, Tavily, You.com); Zyte not stated
cost: usage-based vendor pricing (not verified)
maintenance: "Exa 5.4k stars, pushed 2026-12-19; Tavily 504 stars, pushed 2026-12-14; You.com 115 stars, pushed 2026-12-18; Zyte 34 stars, pushed 2026-10-26; all four listed in the official Claude plugin marketplace (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of whether every skill and reference file in the package was read"
jobs: [report-results]
grooming_fit: 2
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [anthropic--deep-research.md, firecrawl--firecrawl-plugin.md, brightdata--brightdata-plugin.md, similarweb--mcp.md, comparison.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Search-API connectors — Exa, Tavily, You.com and Zyte plugins

## What it is

Four vendor plugins from the official Claude marketplace that give an agent a search-and-read layer. They are clustered because, for a groomer, they do the same job: a better or cheaper general web search than the built-in one. None has a local-business skill. I read each repository's file tree and the skill frontmatter or opening sections named below.

| Plugin | Repo | Skills I read |
|---|---|---|
| `exa` | [exa-labs/exa-mcp-server](https://github.com/exa-labs/exa-mcp-server) | `search` (in full, it is four lines), `exa-agent` (opening) |
| `tavily` | [tavily-ai/skills](https://github.com/tavily-ai/skills) | `tavily-research` (most), descriptions of `tavily-entity`, `tavily-list`, `tavily-monitor` |
| `youdotcom-agent-skills` | [youdotcom-oss/agent-skills](https://github.com/youdotcom-oss/agent-skills) | descriptions of `you-research`, `you-web`, `you-discover` |
| `zyte-web-data` | [zytedata/claude-skills](https://github.com/zytedata/claude-skills) | `zyte` (opening); file list of the scrape skills |

## What it does

- **Exa** — web search and page reading through its MCP (`mcp.exa.ai`), plus an agent tool for multi-step research, list building and enrichment. The agent skill says it can add partner data sources, including Similarweb traffic estimates and a US business-verification source.
- **Tavily** — search, extract and crawl through a CLI; task skills for deep research, enriching an entity or spreadsheet, building a de-duplicated list, and a monitor that re-runs a search or page extraction on a cadence against a saved baseline.
- **You.com** — live web search with citations and a research tool; the web skill states it works keyless through a free endpoint.
- **Zyte** — a scraping toolkit for developers: plan a scrape, analyze a page, generate and run Scrapy spiders, deploy to its cloud.

## Trigger conditions

Exa's search skill asks to be used before answering anything that may have changed since training. Tavily's research skill is for questions that need many sources weighed together. You.com splits single lookups (`you-web`) from multi-source reports (`you-research`). Zyte's skills fire on scraping and Zyte account work.

## Inputs and outputs

A question or URL in; ranked results, page text, a cited report or a table out.

## Tools and connectors required

Each needs its vendor's MCP or CLI. Tavily's skills are limited to its own `tvly` command. Zyte requires API keys and a Python scraping setup.

## Method it encodes

Mostly thin routing. Two points are worth noting:

- **Tavily's research skill** mirrors the Anthropic deep-research pattern closely: split into non-overlapping subtopics (three by default, four for a comparison, five for separate entities), run one subagent per subtopic with a notes file, fill thin sections, then write. Its list skill states that a table shows what search returned, not everything that exists — an honest limit that matters when counting local competitors.
- **You.com's research skill** routes between a cost-conscious search loop and a one-shot research tool.

## Quality and depth

Shallow by design; these are connectors with usage notes. Tavily's task skills are the most developed. Zyte's are developer tooling and not comparable to the others.

## Maintenance, licence and cost

All four are vendor-maintained; Zyte's repository is the least recently pushed and has no detectable licence. Pricing not verified.

## Fit for a grooming business

Marginal. A groomer already has web search inside Claude or ChatGPT; swapping the search engine does not produce local competitor prices, review text or GBP categories. They become useful in three narrow cases: as the retrieval layer under a method skill when the built-in search is unavailable (an agent builder's concern); Tavily's monitor for a monthly check of a rival's pricing page; and You.com's keyless endpoint for a zero-cost prototype. Zyte only makes sense for someone writing custom scrapers. For local work choose a connector with a maps provider instead ([firecrawl--firecrawl-plugin.md](firecrawl--firecrawl-plugin.md), [nimble--local-places.md](nimble--local-places.md), [apify--ultimate-scraper-and-mcp.md](apify--ultimate-scraper-and-mcp.md)).

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Do not pay for one of these on its own. If an agent you use already includes one, point its monitor at two rivals' price pages and your state's grooming licensing page.
- Use a research skill for industry-level questions (regional price ranges, franchise membership models) and check each citation.

Example prompt: *"Use tavily-monitor: once a month, extract the prices from [competitor pricing URL] and [second URL], compare with the saved baseline, and tell me only what changed."*
