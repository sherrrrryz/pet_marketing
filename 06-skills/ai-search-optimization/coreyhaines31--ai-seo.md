---
title: ai-seo (Corey Haines / marketingskills)
domain: skills
type: ai-search-optimization
angle: coreyhaines31--ai-seo
skill_name: ai-seo
publisher: Corey Haines (coreyhaines31/marketingskills)
source_url: https://github.com/coreyhaines31/marketingskills/blob/main/skills/ai-seo/SKILL.md
kind: claude-skill
runs_on: [claude-code, cowork, claude-ai, codex, cursor, gemini-cli]
requires: [none; optional Node.js for the crawler-check script; optional Semrush / Ahrefs / GSC / GA4]
licence: MIT
cost: free
maintenance: "68,194 stars, last push 2026-12-22 (observed 2026-12-24); skill version 2.14.2"
verification: read-skill-text-partial
unread: "no record of reading its 17 reference files"
jobs: [get-found]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [garrettjsmith--ai-local-search.md, agricidaniel--seo-geo.md, comparison.md, ../../04-ai/ai-x-marketing/ai-search-and-aeo/ranking-signals-and-citations.md, ../../04-ai/ai-x-marketing/ai-search-and-aeo/llms-txt-and-crawler-access.md, ../../01-marketing/local-seo-google-business-profile/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# ai-seo (Corey Haines / marketingskills)

## What it is

The AI-search skill in the most-starred marketing skill pack on GitHub ([coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)). A 442-line `SKILL.md` with 16 reference files, an eval set and one script. Works in any agent that reads `SKILL.md` folders.

## What it does

Audits whether a brand is cited in AI answers, explains why competitors are cited instead, restructures content so passages can be lifted, plans third-party presence, checks AI crawler access, and sets up monitoring. References cover agent readiness, attribution of AI-driven visits, fixing wrong answers about the brand, citations versus recommendations, prompt portfolios, per-platform factors, and LinkedIn and YouTube as cited surfaces.

## Trigger conditions

Fires when the user wants to be cited or recommended in ChatGPT, Perplexity or AI Overviews, asks why AI cites a competitor, or asks whether llms.txt or a page format is worth doing. Hands classic technical SEO to `seo-audit` and structured data to `schema`.

## Inputs and outputs

Reads a product-marketing context file if one exists, then asks about current AI visibility, content and domain strength, goals and competitors. Produces a query-by-platform audit table, a pass/fail extractability checklist per page, a crawler-access finding, and recommendations. No fixed report file.

## Tools and connectors required

None required. A bundled Node script inspects `robots.txt` per AI user agent and can probe a URL for CDN blocks; the skill tells the agent to treat a block as a finding and not to bypass it. Semrush, Ahrefs, Search Console and GA4 are optional. Without tools the monitoring step is a manual spreadsheet routine.

## Method it encodes

- **Index before content.** Each engine cites from a search index (Google's for AI Overviews and Gemini, Bing-based for ChatGPT and Copilot, Brave's for Claude), so confirm the pages are indexed there first.
- **Three pillars:** structure (answer-first sections, tables, self-contained passages), authority (statistics with sources, named experts, real freshness), presence (the third-party places AI consults).
- **Cited is not recommended.** It separates being retrieved, cited, mentioned and recommended, and says shortlist recommendations follow web-wide consensus (reviews, forums, press) more than the brand's own pages.
- **Measure rates, not single runs.** Run each prompt three to five times per platform and record "cited 3 of 5", because answers vary run to run. Keep the prompt list to questions that would change revenue.
- **Google's stance stated straight.** No special markup or AI files are needed for AI Overviews or AI Mode; llms.txt and a `/pricing.md` file are offered for non-Google engines and buying agents, labeled as such.
- **Refusals.** No separate "for AI" content, no fragmenting pages into bait, no fabricated mentions or self-owned "independent" review sites (it flags the FTC reviews rule), no cosmetic date changes.
- **Evidence ranking.** Official platform documentation first, then controlled experiments, then vendor datasets, then case studies; never convert a study percentage into a forecast for the client.

## Quality and depth

The deepest and most current general skill in the category: dated claims, sources linked inline, explicit uncertainty, evals. Weak points for this audience: the worked examples are SaaS (G2, Capterra, pricing tiers, "does it integrate with"), and it discloses that one recommended monitoring tool is built by the maintainer and another is a partner.

## Maintenance, licence and cost

MIT, free. Pushed 2026-12-22; version 2.14.2 (observed 2026-12-24). Very actively revised.

## Fit for a grooming business

**Local coverage is thin but present.** The main file has two lines pointing local and e-commerce businesses to Google Business Profile and Merchant Center, and the `content-types` reference has a five-bullet local block: complete GBP (hours, services, photos, posts, Q&A), recent reviews with replies, service-area schema, and Google's Business Agent where available. Yelp, Bing Places, Apple Maps and citations are not covered. What transfers well is the discipline: revenue-relevant prompts, rate-based measurement, fixing the page that should state a fact when an assistant gets it wrong (prices, hours, breeds accepted), and the refusal list. What does not: Wikipedia, LinkedIn, podcasts, comparison pages. Use it for method and honesty; use [`ai-local-search`](garrettjsmith--ai-local-search.md) for the local levers.

## How a groomer makes money with this

1. Have the agent build a 10-prompt list a pet owner would really ask, and test each prompt five times in ChatGPT and Gemini. Log the rate.
2. Where an assistant states something wrong (closed Mondays, no cats), correct the source: the website page, the GBP field, the Yelp listing.
3. Have someone technical read the bundled script first (it was not opened here), then run the crawler check so the site is not accidentally blocking search bots at the host or CDN.
4. Put prices, service list, breeds, service area and credentials on the site as selectable text, not inside images.

Example prompt: "Use ai-seo. My business is a two-groomer salon in Tempe. Build a prompt portfolio of 10 questions that would bring me a booking, tell me how to test them properly, and audit my services page for extractability."
