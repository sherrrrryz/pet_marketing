---
title: ai-local-search (Garrett Smith / localseoskills)
domain: skills
type: ai-search-optimization
angle: garrettjsmith--ai-local-search
skill_name: ai-local-search
publisher: Garrett Smith (garrettjsmith/localseoskills)
source_url: https://github.com/garrettjsmith/localseoskills/blob/main/skills/ai-local-search/SKILL.md
kind: claude-skill
runs_on: [claude-code, cowork, claude-ai, codex, cursor, gemini-cli]
requires: [none for advice; Local Falcon MCP for AI scans; Local SEO Data MCP bundled with the plugin]
licence: MIT
cost: free (skill); AI scans need a paid Local Falcon account
maintenance: "168 stars, last push 2026-12-21 (observed 2026-12-24); skill metadata version 1.0.0"
verification: read-skill-text
jobs: [get-found, reviews-and-referrals]
grooming_fit: 5
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [local-falcon--mcp-server.md, comparison.md, ../../04-ai/ai-x-marketing/ai-search-and-aeo/how-each-engine-sources-local-answers.md, ../../01-marketing/local-seo-google-business-profile/_overview.md, ../../03-pet-marketing/google-business-profile-local-seo/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# ai-local-search (Garrett Smith / localseoskills)

## What it is

One of 40 skills in `garrettjsmith/localseoskills`, an MIT-licensed local-SEO skill pack ([repo](https://github.com/garrettjsmith/localseoskills)). It is the only skill found in this category that is written from the start for *local* businesses in AI answers rather than for SaaS or publisher brands. It installs as a Claude Code / Cowork plugin (`local-seo-skills`), or through `npx skills add` for other agents.

## What it does

Advises on how a local business gets recommended in Google AI Overviews, AI Mode, Gemini, ChatGPT, Perplexity, Grok and Apple Intelligence; explains which data each one draws on; gives a five-part optimization plan; lists what to measure; and routes to sibling skills (`gbp-optimization`, `local-schema`, `local-landing-pages`, `review-management`, `geogrid-analysis`, `local-competitor-analysis`, and `bing-places` in the text). It does not route to the pack's `apple-business-connect`.

## Trigger conditions

Loads when the user asks about showing up in AI answers for local queries, or uses terms such as AI Overviews, AI Mode, "ChatGPT local", GEO, LLMO or generative search. The description sends traditional map-pack questions to `gbp-optimization` instead.

## Inputs and outputs

Asks five things: which AI platforms matter, the target customer queries, the current state of GBP / reviews / citations, any existing AI scan data, and whether competitors already appear. Output is advice in chat plus a "what you found → next action → which skill" routing table. There is no fixed report template and no score.

## Tools and connectors required

None to get the advice. For measurement it points to Local Falcon (described as the only option for AI results scanned across a geographic grid) and to live SERP tools for detecting whether an AI Overview appears. Without those, it falls back to manual prompt testing in ChatGPT, Gemini and Perplexity.

## Method it encodes

- **Sources first.** It lists seven inputs AI systems use for local answers: Google Business Profile data (for Google's AI surfaces), website content, reviews, citations and directories, unstructured brand mentions, schema, and third-party review sites such as Yelp.
- **Platform split.** Google AI Overviews, AI Mode and Gemini lean on GBP, the website and reviews; ChatGPT relies on web search results and cited pages and is less dependent on GBP; Bing Places matters because ChatGPT draws on Bing's index.
- **Five workstreams:** complete LocalBusiness / Service / FAQ / aggregateRating schema with `areaServed`; a review profile with volume, recency, multi-platform spread and reviews that name specific services and areas; factual website copy (service lists with descriptions, explicit coverage areas, prices where possible, credentials); brand mentions on local blogs, news and "best of" lists; and a fully completed GBP (services, products, posts, Q&A).
- **Measurement:** yes/no presence per platform per target query, sentiment of the mention, which sources the AI cites, competitor mentions, change over time; a "share of AI voice" metric from Local Falcon.
- **Honesty clause.** It tells the agent to say plainly that AI local ranking factors are unsettled, tools are immature and ROI attribution is hard, and that the safe plan is classic local SEO first with AI-specific tactics layered on.
- It quotes some data points (for example that only about a quarter of top-3 map-pack businesses appeared in Gemini answers in a restaurant-query analysis) without links to the underlying studies; treat those as the author's claims.

## Quality and depth

Short (about 190 lines), a single file with no references, scripts or evals of its own; the pack has tool-routing docs, and evals that test country handling only. Its strength is framing and routing: the depth lives in the sibling skills. Weaknesses: statistics are unsourced inside the skill, FAQ and aggregateRating schema are recommended without the caveats other packs give (FAQ rich results are retired; self-hosted reviews do not earn stars), populating profile Q&A conflicts with the sibling `gbp-optimization` skill's note that users can no longer ask, and there is no worked audit procedure or output template.

## Maintenance, licence and cost

MIT. Repo pushed 2026-12-21, 168 stars (observed 2026-12-24). The skill itself is still version 1.0.0 and describes the landscape "as of early 2026", so parts may lag the pack. Free; Local Falcon scans cost credits.

## Fit for a grooming business

The best direct fit in this category. Every example is a local service business, and the levers it names are ones a groomer controls: GBP services, reviews that mention "poodle", "nail trim" or "mobile grooming in [suburb]", a services page with prices, Bing Places, Yelp. Nothing is SaaS-specific. A groomer still has to supply the query list (see the engine-by-engine notes in [`04-ai`](../../04-ai/ai-x-marketing/ai-search-and-aeo/how-each-engine-sources-local-answers.md)) and do the GBP work (see [`01-marketing` local SEO](../../01-marketing/local-seo-google-business-profile/_overview.md)). Suits all four business types; mobile and home-based groomers should pair it with the pack's `service-area-seo` skill.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Ask the agent for the ten questions a local pet owner would type into ChatGPT or Gemini, then test them by hand and record who is recommended.
2. Fix the cheapest gaps first: claim Bing Places (and the Apple listing, which is our addition), complete every GBP service with a description and price, add a prices-and-services page with plain facts.
3. Ask every client for an honest review in the same neutral words. Do not suggest what to write or offer a reward. Put breeds, services and neighborhoods on your own pages instead.
4. Re-test monthly and keep the log.

Example prompt: "Using ai-local-search, tell me why ChatGPT and Gemini recommend two other groomers for 'best dog groomer in Plano for doodles' and not us. Here is our GBP link, website and Yelp page. Give me the five fixes in order of effort."
