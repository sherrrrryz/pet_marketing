---
title: AI search optimization skills — overview
domain: skills
type: ai-search-optimization
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, ../_taxonomy.md, ../../04-ai/_taxonomy.md, ../../04-ai/ai-x-marketing/ai-search-and-aeo/how-each-engine-sources-local-answers.md, ../../01-marketing/local-seo-google-business-profile/_overview.md, ../../03-pet-marketing/google-business-profile-local-seo/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# AI search optimization skills — overview

## What this category covers

Installable skills and connectors whose job is to get a business cited or recommended in AI answers: ChatGPT, Perplexity, Google AI Overviews and AI Mode, Gemini, Copilot, Claude. The field calls this GEO, AEO, "AI SEO" or LLM SEO. Also here: llms.txt generators and the MCP servers of AI-visibility trackers. Classic SEO, Google Business Profile optimization and SEO-tool connectors belong to `seo-and-local-seo/`; review generation belongs to `reviews-referrals-and-reputation/`.

## Why it matters for grooming revenue

A pet owner who asks an assistant "who is a good groomer near me for a nervous doodle?" gets two or three names, not ten links. Being one of them is a new-client channel that costs nothing per click. The lens for every file in this folder is therefore **local AI answers**: does the skill say anything about the inputs that feed them (Google Business Profile, reviews, citations, Yelp, Bing Places, Apple Maps), or does it only know about SaaS and content brands? The short answer is that almost all of them are the second kind. The knowledge they should be applying is in [`04-ai/ai-x-marketing/ai-search-and-aeo/`](../../04-ai/ai-x-marketing/ai-search-and-aeo/how-each-engine-sources-local-answers.md) and [`01-marketing/local-seo-google-business-profile/`](../../01-marketing/local-seo-google-business-profile/_overview.md).

## Files in this folder

| File | One line |
|---|---|
| [comparison.md](comparison.md) | Side-by-side table, how the skills differ, which to pick for which job, gaps |
| [garrettjsmith--ai-local-search.md](garrettjsmith--ai-local-search.md) | The only skill written for local businesses in AI answers; fit 5 |
| [local-falcon--mcp-server.md](local-falcon--mcp-server.md) | Official connector that scans AI answers and map rankings across a geographic grid; fit 4 |
| [coreyhaines31--ai-seo.md](coreyhaines31--ai-seo.md) | Deepest and most current general method; a small local section; fit 3 |
| [agricidaniel--seo-geo.md](agricidaniel--seo-geo.md) | Audit with strict honesty rules and crawler precision; local content sits in a sibling skill; fit 3 |
| [zubair-trabzada--geo-seo-claude.md](zubair-trabzada--geo-seo-claude.md) | Agency-oriented `/geo` audit pack with a composite score and PDF; fit 3 |
| [cluster--digital-marketing-pro-aeo-geo.md](cluster--digital-marketing-pro-aeo-geo.md) | Four skills with a shared scoring rubric and accountable recommendations; fit 3 |
| [incrementors--n8n-ai-brand-visibility-tracker.md](incrementors--n8n-ai-brand-visibility-tracker.md) | Non-Claude equivalent: a free n8n workflow that logs mentions weekly; fit 3 |
| [cluster--ai-visibility-tracker-mcp-servers.md](cluster--ai-visibility-tracker-mcp-servers.md) | Which trackers really ship an MCP server (Profound, Peec, Otterly, Scrunch, Ahrefs; Semrush and AthenaHQ partly verified); fit 2 |
| [cluster--seranking-ai-search-skills.md](cluster--seranking-ai-search-skills.md) | SE Ranking's page-level GEO and share-of-voice skills; fit 2 |
| [cluster--llms-txt-generators.md](cluster--llms-txt-generators.md) | Four llms.txt skills and why the file is low priority for a groomer; fit 2 |
| [alirezarezvani--aeo.md](alirezarezvani--aeo.md) | Script-driven E-E-A-T scoring, rewriting and a citation ledger; fit 2 |
| [calm-north--optimize-for-ai.md](calm-north--optimize-for-ai.md) | Content-rewrite skill with a five-dimension score; fit 2 |
| [kostja94--generative-engine-optimization.md](kostja94--generative-engine-optimization.md) | Strategy primer built on how each engine retrieves content; fit 2 |
| [thatrebeccarae--aeo-geo-optimizer.md](thatrebeccarae--aeo-geo-optimizer.md) | Hand-scored eight-dimension content scorecard; fit 2 |

## The landscape

Fourteen files cover roughly 30 individual skills and seven vendor connectors that were opened and read on 2026-12-24. Publishers fall into four groups. **General marketing or SEO packs with one AI-search skill:** Corey Haines's `marketingskills`, AgriciDaniel's `claude-seo`, `alirezarezvani/claude-skills`, `kostja94/marketing-skills`, SEOJuice, `thatrebeccarae/claude-marketing`, `digital-marketing-pro`. **GEO-first packs:** `zubair-trabzada/geo-seo-claude`, aimed at people selling audits. **Vendor skills and connectors:** SE Ranking's skills on its own MCP server, and hosted MCP servers from Profound, Peec AI, OtterlyAI, Scrunch and Ahrefs. **Local specialists:** Garrett Smith's `localseoskills` and Local Falcon's MCP server. Nothing relevant is installed on this machine: the Anthropic `marketing` plugin's `seo-audit` skill contains no AI-search content, and the cached official Claude Code marketplace has no AI-visibility plugin.

The general skills agree on most of the method (answer-first passages, facts and sources, crawler access, entity consistency, measure repeatedly) and disagree on llms.txt, on which crawlers matter, and on how much the numbers can be trusted. They differ far more in honesty and currency than in substance; see [comparison.md](comparison.md).

## Checked and dropped

- **`alirezarezvani/claude-skills` `ai-seo`**: no longer exists; merged into the pack's `aeo` skill, which is cataloged.
- **`kostja94/marketing-skills` `ai-traffic-tracking`**: now only a pointer to another repo (`kostja94/open-analytics`), not opened.
- **`seojuice-skills` `rank-local` and `kostja94` local skill**: classic local SEO with no AI-answer content on a keyword search; belong to category 3.
- **`seranking` `local-gmb-visibility`**: states that AI local visibility is not its job; category 3.
- **`claude-seo` `seo-local` and `seo-maps`**: `seo-local` has real local-AI content (described inside the `seo-geo` file) but is owned by category 3. `seo-agentic` (agent readiness) was seen in the tree and not cataloged.
- **`localseoskills` `bing-places`, `apple-business-connect`, `geogrid-analysis`, `local-falcon-tool`**: read briefly; relevant inputs to AI answers but owned by category 3.
- **Semrush `semrush/skills`**: eight SEO skills, none for AI visibility. Semrush's MCP server exists, but I could not confirm it exposes AI Visibility Toolkit data.
- **AthenaHQ MCP**: mentioned in the vendor's docs index only; not read, so listed as listing-only inside the tracker cluster.
- **DataForSEO "AI Optimization" tools**: referenced by `claude-seo` and `digital-marketing-pro`; the DataForSEO MCP README did not confirm the module in what I read, so not cataloged.
- **Custom GPTs for AEO**: one search of GPT Store-style listings found none I could open and verify; none cataloged.
- **`kubical-ai/aeo-geo-optimization` and `marcelo-earth/llms-txt-generator`**: tiny, inactive repos; mentioned as listing-only in the llms.txt cluster.
- **Magister, Omnia, ZipTie, LLMrefs, Trakkr, cloro**: trackers named inside other skills or in search results; not opened.

## Choices made

Skill clusters were used where one publisher ships several skills on one scoring model (digital-marketing-pro, SE Ranking) and for vendor connectors that do the same job. `ai-local-search` was filed here, not in `seo-and-local-seo/`, because its primary job is AI answers.

## Related knowledge in other domains

- How each engine sources local answers, the audit checklist, llms.txt and crawler access, ranking signals: [`04-ai/ai-x-marketing/ai-search-and-aeo/`](../../04-ai/ai-x-marketing/ai-search-and-aeo/aeo-audit-checklist.md) and the [`04-ai` taxonomy](../../04-ai/_taxonomy.md)
- GBP, citations and NAP, service-area rules: [`01-marketing/local-seo-google-business-profile/`](../../01-marketing/local-seo-google-business-profile/_overview.md)
- Reviews as an AI input: [`01-marketing/reviews-reputation/`](../../01-marketing/reviews-reputation/_overview.md)
- Grooming-specific GBP set-up: [`03-pet-marketing/google-business-profile-local-seo/`](../../03-pet-marketing/google-business-profile-local-seo/_overview.md)
- Rules on reviews and endorsements: [`04-ai/risks-and-compliance/ftc-reviews-and-endorsements.md`](../../04-ai/risks-and-compliance/ftc-reviews-and-endorsements.md)

## How a groomer makes money with this

Before installing any community skill, have someone read its instructions and every script, and install from that exact source.

1. Install nothing at first. Write ten questions a local pet owner would ask an assistant, test them monthly in ChatGPT, Gemini and Google AI Mode, and log who is named and which sources are cited.
2. Fix the inputs those answers draw on, in this order: Google Business Profile completeness, reviews (ask every client the same open question, never for particular words), Bing Places and Apple listing, Yelp, a plain services-and-prices page.
3. If an agent is doing the work, give it [`ai-local-search`](garrettjsmith--ai-local-search.md) for the plan and [`ai-seo`](coreyhaines31--ai-seo.md) for measurement discipline.
4. Pay for measurement ([Local Falcon](local-falcon--mcp-server.md)) only once there is a trade area worth mapping, and for a brand tracker only with several locations.
