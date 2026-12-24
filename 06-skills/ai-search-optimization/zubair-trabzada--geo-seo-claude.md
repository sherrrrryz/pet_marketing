---
title: geo-seo-claude (zubair-trabzada)
domain: skills
type: ai-search-optimization
angle: zubair-trabzada--geo-seo-claude
skill_name: geo (orchestrator) plus geo-audit, geo-citability, geo-crawlers, geo-llmstxt, geo-brand-mentions, geo-platform-optimizer, geo-schema, geo-technical, geo-content, geo-report, geo-report-pdf, geo-prospect, geo-proposal, geo-compare, geo-update
publisher: zubair-trabzada
source_url: https://github.com/zubair-trabzada/geo-seo-claude
kind: skill-pack
runs_on: [claude-code]
requires: [Python 3.10+, Git, shell installer; optional Playwright]
licence: MIT
cost: free
maintenance: "12,456 stars, last push 2026-12-24 (observed 2026-12-24)"
verification: read-skill-text
jobs: [get-found, report-results]
grooming_fit: 3
applies_to: [salon, multi-location]
revenue_lever: acquisition
related: [agricidaniel--seo-geo.md, cluster--llms-txt-generators.md, garrettjsmith--ai-local-search.md, comparison.md, ../../04-ai/ai-x-marketing/ai-search-and-aeo/aeo-audit-checklist.md, ../../01-marketing/local-seo-google-business-profile/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# geo-seo-claude (zubair-trabzada)

## What it is

A Claude Code skill pack built around one `/geo` command: an orchestrator skill, about 14 sub-skills, five parallel sub-agents, Python scripts and JSON-LD templates ([repo](https://github.com/zubair-trabzada/geo-seo-claude)). The repo description and several sub-skills (`geo-prospect`, `geo-proposal`, `geo-compare`, a white-label folder) show who it is for: people selling GEO audits to businesses. I read the README, the orchestrator and the first part of `geo-llmstxt`, `geo-brand-mentions` and `geo-platform-optimizer`; the other sub-skills were seen in the file tree only.

## What it does

`/geo audit <url>` fetches the homepage, classifies the business type, pulls up to 50 pages, runs five sub-agents in parallel (AI visibility, platform analysis, technical, content, schema), then produces a composite 0–100 GEO score, a prioritized plan and a client-ready report (markdown or PDF with charts). Individual commands score citability, check AI crawler access, analyze or generate llms.txt, scan brand mentions, and score readiness per platform.

## Trigger conditions

Broad. The orchestrator's description says to use it for "geo", "seo", "audit", "AI search", "optimize", schema, llms.txt, or any URL given for analysis, so it will tend to claim general SEO requests too.

## Inputs and outputs

Input: a URL. Outputs: markdown reports (for example a per-platform optimization file), a PDF report, generated JSON-LD and llms.txt, and for the sales skills a prospect pipeline stored under `~/.geo-prospects/`.

## Tools and connectors required

No paid connectors. It needs a local Python environment that its installer creates in a dedicated virtualenv, plus web fetch. The README's default install pipes a remote script into the shell; read the script before running anything like that. It does not query assistants through an API: platform scores are checklist-based.

## Method it encodes

- **Composite score:** AI citability and visibility 25%, brand authority 20%, content and E-E-A-T 20%, technical 15%, structured data 10%, platform optimization 10%.
- **Business-type detection.** A "Local Service" type is recognized from a phone number, address, map embed and service-area language, and switches recommendations toward LocalBusiness schema and Google Business Profile.
- **Brand mentions over backlinks.** `geo-brand-mentions` scores presence on YouTube, Reddit, Wikipedia and LinkedIn with fixed rubrics (for example, a top YouTube score needs a channel with 10,000+ subscribers and 20+ third-party video mentions).
- **Per-platform rubrics** for Google AI Overviews, ChatGPT, Perplexity, Gemini and Bing Copilot, each with points for specific items.
- **llms.txt as an early-adopter edge** (see [the llms.txt cluster](cluster--llms-txt-generators.md) for how that compares with other packs).
- Market-size and growth statistics open the skill, in keeping with its sales purpose; several are attributed only to "industry data".

## Quality and depth

Broad and productized: one command, one score, a PDF. The scripts make scoring repeatable. But the numbers are rubric points, not measurements of what assistants actually say, and the skill does not carry the caveats that `claude-seo` and `marketingskills` attach to the same third-party statistics. Its llms.txt claims are more optimistic than Google's stated position. The orchestrator is dated February 2026 internally even though the repo is pushed daily.

## Maintenance, licence and cost

MIT, free, 12,456 stars, pushed 2026-12-24 (observed 2026-12-24). The README promotes a paid community for selling these audits; that is separate from the code.

## Fit for a grooming business

**Local coverage: some, at checklist level.** The Gemini rubric gives points for a complete Google Business Profile and says Gemini reads GBP directly for local queries; the Copilot rubric gives points for Bing Places "if local"; there is a LocalBusiness JSON-LD template. Reviews, Yelp, Apple Maps and citations are not treated as AI inputs in what I read. The brand-authority rubric is the main mismatch: a neighborhood groomer will score near zero on YouTube subscribers, Reddit threads and Wikipedia however good the business is, so the composite score will look alarming without meaning much. Realistically this is a tool for an agency or freelancer serving groomers, or for a multi-location brand with a marketing person. A solo groomer gets the same useful checks (crawler access, schema, GBP completeness) from lighter skills.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. If someone sells you a "GEO audit" with a 0–100 score and a PDF, it may be this tool. Ask what was actually measured versus scored from a checklist, and ignore the YouTube / Reddit / Wikipedia lines.
2. If you run it yourself (we did not read most of its sub-skills, so that check matters), use only the single commands: `/geo crawlers`, `/geo schema` (take the LocalBusiness template), and the Gemini and Copilot sections of `/geo platforms`.
3. Multi-location operators can use `/geo compare` monthly to track the same checklist per location site.

Example prompt: "/geo platforms https://mygroomingsalon.example — I am a local dog groomer. Only report the Gemini and Bing Copilot sections and the LocalBusiness schema gaps; skip brand-authority scoring."
