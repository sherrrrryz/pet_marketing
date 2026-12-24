---
title: SE Ranking AI-search skills (cluster)
domain: skills
type: ai-search-optimization
angle: cluster--seranking-ai-search-skills
skill_name: seo-geo; seo-ai-search-share-of-voice; ai-search-gaps-to-social-campaign
publisher: SE Ranking (seranking/seo-skills)
source_url: https://github.com/seranking/seo-skills
kind: skill-pack
runs_on: [claude-code, cowork, claude-ai]
requires: [SE Ranking MCP server and paid account, WebFetch, optional Firecrawl MCP, Planable for the social skill]
licence: MIT
cost: free skills; needs paid SE Ranking subscription with API credits
maintenance: "236 stars, last push 2026-11-25 (observed 2026-12-24)"
verification: read-skill-text
jobs: [get-found, report-results]
grooming_fit: 2
applies_to: [multi-location]
revenue_lever: acquisition
related: [cluster--ai-visibility-tracker-mcp-servers.md, agricidaniel--seo-geo.md, local-falcon--mcp-server.md, comparison.md, ../../04-ai/ai-x-marketing/ai-search-and-aeo/ranking-signals-and-citations.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# SE Ranking AI-search skills (cluster)

## What it is

Three skills in the official SE Ranking skill pack ([seranking/seo-skills](https://github.com/seranking/seo-skills)), which is built on the SE Ranking MCP server (`https://api.seranking.com/mcp`, declared in the repo's `.mcp.json`). They are vendor skills: instructions for calling named SE Ranking data tools in a fixed order and writing results to a dated folder. I read `seo-geo` and `seo-ai-search-share-of-voice` in full or nearly so, and only the description of `ai-search-gaps-to-social-campaign`.

## What it does

- **`seo-geo`**: page-level. For one URL it takes the page's top five keywords, checks whether a Google AI Overview appears for each and whether the page is cited, pulls the full list of cited sources, fetches the page and two or three cited competitors, and compares passage shape. Also checks schema and AI-protocol files when Firecrawl is available.
- **`seo-ai-search-share-of-voice`**: domain-level. Compares a brand with named competitors across AI Overview, ChatGPT, Perplexity, Gemini and AI Mode; samples prompts where each brand is cited or mentioned; clusters them by topic; names three to five gaps.
- **`ai-search-gaps-to-social-campaign`**: per its description, turns the prompts where a brand is missing into a social campaign in Planable with before/after tracking.

## Trigger conditions

"GEO for this page", "why isn't this page cited", AI share of voice, LLM visibility tracking, "which brands do LLMs cite in our category", or wanting content for prompts the brand is missing.

## Inputs and outputs

Inputs: a URL (page skill) or a domain, brand name and competitor list (share-of-voice skill), plus country. Outputs: a folder of markdown files, with a main report (`GEO.md` or `REPORT.md`), a heatmap table of share per engine, sampled prompts per domain, and an evidence subfolder of raw step outputs.

## Tools and connectors required

The SE Ranking MCP server is mandatory; these skills do nothing useful without it. `seo-geo` estimates 10–20 SE Ranking credits per run and a few Firecrawl credits. When Firecrawl is absent, the schema and protocol-file steps are written into the report as skipped, with the reason, instead of being guessed.

## Method it encodes

- **Data before opinion.** Start from which queries actually trigger an AI Overview and who is actually cited, then compare your passage to the cited one.
- **Passage citability test:** a complete thought in one to three sentences, answering the question its heading implies, containing a number or named entity, with a freshness signal.
- **No estimating.** If the API returns zero prompts for a domain, report zero. Validate brand-name matches by hand because short names collide with ordinary words.
- **Evidence kept.** Raw outputs are saved next to the synthesis so a human can check it.
- **Monthly re-run** and diff.
- One claim worth flagging: `seo-geo` says a present-and-permissive llms.txt correlates with higher AI Overview citation rates, which sits awkwardly with Google's statement that such files have no effect, and with `claude-seo`, which cites an SE Ranking study as evidence against the file mattering.

## Quality and depth

Tight, procedural, honest about skipped steps and credit cost. Example outputs are linked in the repo. The limits are those of the data: the page skill only investigates Google AI Overviews for keywords the page already ranks for, and the share-of-voice skill depends on SE Ranking having prompt data for the brands named.

## Maintenance, licence and cost

MIT. 236 stars, last push 2026-11-25 (observed 2026-12-24). SE Ranking pricing was not checked in this session.

## Fit for a grooming business

**No local-business content.** Neither skill mentions Google Business Profile, reviews, Yelp, Bing Places or maps. The pack's own local skill says so directly: its `local-gmb-visibility` skill states that AI-search local context is not its job and points back to these two. That leaves a hole exactly where a groomer stands. A single salon's site ranks for few keywords with AI Overviews, and a prompt database built from national brands is unlikely to contain "Paws & Bubbles of Mesa", so both skills would mostly return empty tables. Possible fit: a multi-location or franchise brand with a content site and an SE Ranking subscription already in place, or an agency. For everyone else the subscription cost has no return here.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Independent groomers: skip. Use manual prompt testing or a local grid tool ([Local Falcon](local-falcon--mcp-server.md)) instead.
2. Chains with a blog or breed-care library: run `seo-geo` on the three pages that bring the most organic traffic, and rewrite the opening passage of each section to match the shape of the cited competitor.
3. If an agency already reports from SE Ranking, ask for the share-of-voice heatmap against the two regional competitors, and ask how many prompts the numbers are based on.

Example prompt: "Run seo-geo on our 'how often should you groom a goldendoodle' article. Show which AI Overview queries cite us, which cite someone else, and the exact passage differences. Tell me the credit cost before you start."
