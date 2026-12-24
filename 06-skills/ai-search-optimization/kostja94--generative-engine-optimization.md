---
title: generative-engine-optimization (kostja94 / marketing-skills)
domain: skills
type: ai-search-optimization
angle: kostja94--generative-engine-optimization
skill_name: generative-engine-optimization
publisher: kostja94 (marketing-skills)
source_url: https://github.com/kostja94/marketing-skills/blob/main/skills/strategies/commercial/geo/SKILL.md
kind: claude-skill
runs_on: [cursor, claude-code, openclaw]
requires: [none]
licence: MIT
cost: free
maintenance: "1,208 stars, last push 2026-12-12 (observed 2026-12-24); skill version 1.4.0"
verification: read-skill-text
jobs: [get-found]
grooming_fit: 2
applies_to: [multi-location]
revenue_lever: acquisition
related: [coreyhaines31--ai-seo.md, agricidaniel--seo-geo.md, garrettjsmith--ai-local-search.md, comparison.md, ../../04-ai/ai-x-marketing/ai-search-and-aeo/how-each-engine-sources-local-answers.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# generative-engine-optimization (kostja94 / marketing-skills)

## What it is

The GEO strategy skill in `kostja94/marketing-skills`, a pack of 160+ small, cross-linked skills ([repo](https://github.com/kostja94/marketing-skills)). It lives under `skills/strategies/commercial/geo/` and is a 150-line strategy primer that hands most execution to neighbors: `entity-seo`, `serp-features`, `featured-snippet`, `robots-txt`, `site-crawlability`, `rendering-strategies`, `parasite-seo`, `github`, `youtube-seo` and `grokipedia-recommendations`. The pack's former `ai-traffic-tracking` skill is now only a pointer to another repo (`kostja94/open-analytics`), which I did not open.

## What it does

Explains how AI answer engines retrieve content, compares the platforms, sets content rules for being cited, and recommends where to distribute content. Output is a strategy outline, not an audit.

## Trigger conditions

Mentions of GEO, AEO, LLM optimization, AI Overviews, Bing Copilot, Yandex AI, Perplexity optimization, "optimize for ChatGPT", and also "GitHub GEO" and "Grokipedia". The description routes third-party publishing, GitHub and Medium work to other skills.

## Inputs and outputs

Reads a project context file at the repo root if present. Produces four things: a content structure for citation, entity recommendations, a distribution plan and a measurement approach. No template beyond that list.

## Tools and connectors required

None. The tools section says only that GEO tracking tools exist, without naming any.

## Method it encodes

- **Retrieval first.** It frames GEO as optimizing for retrieval-augmented generation and classifies each platform by where its search supply comes from: own index (Perplexity, ChatGPT's search bot), bound search engine (Copilot on Bing, Google's AI surfaces on Google Search with query fan-out), third-party search APIs, or hybrid. The strategic implication per platform follows from that.
- **Crawler taxonomy:** training crawlers, index crawlers and on-demand fetchers, with the point that blocking training bots does not block retrieval. It also notes that only Bing's IndexNow offers a general "push" submission route; the AI companies have no submission portals.
- **Content rules:** answer in the first 40–60 words after each heading; question → answer → evidence; answer blocks of 100–200 words; a TL;DR or key-takeaways block; lists and tables.
- **Distribution on high-authority platforms** ("parasite SEO"): YouTube, Reddit and forums, GitHub, and xAI's Grokipedia, with a caution against manipulative placement.
- **Effort proportional to traffic share** across assistants.
- Several numeric claims (domain-age preferences, overlap percentages, conversion uplifts) are linked to vendor blog posts; treat them as weak evidence.

## Quality and depth

A good mental model of *why* each engine sees different content, which most skills in this category lack. Thin on procedure: no audit steps, no scoring, no monitoring routine, and it depends on a dozen sibling skills to do anything. International in outlook (Yandex) and developer-flavored (GitHub, awesome lists).

## Maintenance, licence and cost

MIT, free. 1,208 stars, last push 2026-12-12 (observed 2026-12-24).

## Fit for a grooming business

**Local coverage: none.** A search of the skill text for local, Google Business Profile, Yelp, Bing Places, Apple Maps and "near me" returned nothing. The pack has a separate local SEO skill and its `entity-seo` skill hands physical and service-area business profiles to it, but a keyword search of that local skill found no AI-answer content either. The distribution advice is the wrong shape for a groomer: nobody books a nail trim from a GitHub README or a Grokipedia entry. Two ideas do transfer. First, the supply model explains why Bing matters for ChatGPT and why Google's own index and Business Profile data matter for Gemini and AI Mode (compare [`04-ai` engine notes](../../04-ai/ai-x-marketing/ai-search-and-aeo/how-each-engine-sources-local-answers.md)). Second, "thoughtful participation where people already ask" maps onto local Facebook groups, Nextdoor and city subreddits, where "who's a good groomer around here?" threads live. A multi-location brand with a content program could use the article-level rules; a solo groomer should not install a 160-skill pack for this.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Take the one transferable action: submit the site to Bing Webmaster Tools and turn on IndexNow if the site platform supports it, so Bing-fed assistants can see new pages quickly.
2. Answer local "recommend a groomer" threads honestly under the business's own name where the platform's rules allow it; do not seed fake recommendations.
3. Use the question → answer → evidence pattern for the three FAQ answers customers ask most.

Example prompt: "Using the GEO strategy skill, explain which search index each AI assistant would use to answer 'mobile dog groomer in Chandler AZ' and what that means for where my business information needs to be correct. Skip GitHub, Grokipedia and Yandex."
