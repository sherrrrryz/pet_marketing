---
title: optimize-for-ai (SEOJuice / calm-north)
domain: skills
type: ai-search-optimization
angle: calm-north--optimize-for-ai
skill_name: optimize-for-ai
publisher: SEOJuice (calm-north/seojuice-skills)
source_url: https://github.com/calm-north/seojuice-skills/blob/main/skills/optimize-for-ai/SKILL.md
kind: claude-skill
runs_on: [claude-code, codex, cursor, gemini-cli]
requires: [none]
licence: MIT
cost: free
maintenance: "23 stars, last push 2026-02-27 (observed 2026-12-24); skill version 1.0.0"
verification: read-skill-text
jobs: [get-found]
grooming_fit: 2
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--ai-seo.md, thatrebeccarae--aeo-geo-optimizer.md, garrettjsmith--ai-local-search.md, comparison.md, ../../04-ai/ai-x-marketing/ai-search-and-aeo/content-and-schema-for-llms.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# optimize-for-ai (SEOJuice / calm-north)

## What it is

One of 14 skills in `calm-north/seojuice-skills`, published by the SEO platform SEOJuice and installed with `npx skills add calm-north/seojuice-skills` ([repo](https://github.com/calm-north/seojuice-skills)). A single 365-line `SKILL.md` with no reference files, scripts or connector. I read roughly the first half in full (through the scoring rubric and the start of the before/after examples).

## What it does

Teaches an agent to score a page for how likely an AI system is to quote it, and to rewrite weak passages into quotable ones. It is a content-editing skill: no crawling, no prompt testing, no tracking.

## Trigger conditions

AI SEO, getting cited by AI, AEO, GEO, LLMO, AI Overviews, zero-click search, or how to appear in ChatGPT or Perplexity results. Traditional SEO goes to the pack's `diagnose-seo`.

## Inputs and outputs

Input: a page or draft. Output: a five-row score table (each dimension out of 10 and an average "AI Citation Score"), plus rewritten passages. A separate ten-question "quotability test" scores individual sections.

## Tools and connectors required

None. It works on pasted text.

## Method it encodes

- **Ranked versus cited** as the framing.
- **Five dimensions, pass / partial / fail per item:** extractability (answer within the first 150 words, self-contained statements, tables and lists, a summary box), quotability (numbers with units, named and dated sources, "X is Y" definitions), authority (named author with credentials, at least one named expert quote, primary sources), freshness (visible date within 18 months, current data), entity clarity (full entity name in the opening, Organization schema with `sameAs`, the same brand name across platforms).
- **A veto:** if AI crawlers are blocked in `robots.txt`, the score is zero whatever the content. The bots it names for this are GPTBot, ClaudeBot and PerplexityBot. Other packs (`claude-seo`, `marketingskills`) classify GPTBot and ClaudeBot as training crawlers and point to separate search bots as the ones that decide citability, so this veto is less precise than it looks.
- **Per-content-type recipes** for comparison, research, how-to and definition pieces.
- **Before / after rewrites** showing vague sentences turned into sourced, numeric ones.
- One of its how-to examples still recommends a keyword density range, which is dated advice and at odds with research other skills cite on keyword stuffing.

## Quality and depth

Clear and easy to apply, with useful worked rewrites. It is also the least current skill in the category: no mention of query fan-out, AI Mode as a separate surface, or the difference between citation and recommendation, and no pushes since February 2026. No evidence is linked for the format rankings it gives.

## Maintenance, licence and cost

MIT, free. 23 stars, last push 2026-02-27 (observed 2026-12-24).

## Fit for a grooming business

**Local coverage: effectively none.** GBP appears once, as a place where the brand name should match. No reviews, listings, maps or city-level queries. The pack's `rank-local` skill (category 3) covers GBP, citations and reviews but, in a keyword search of its text, makes no reference to AI Overviews, ChatGPT, Gemini or Perplexity, so the pack never joins the two topics. What transfers: the rewrite discipline. A grooming site's service and FAQ pages are usually vague ("we offer a full range of services at great prices"); turning them into plain statements with numbers ("A full groom for a dog under 25 lb starts at $65 and takes about two hours") is exactly what an assistant can lift, and it helps human readers too. The authority items (expert quotes, primary research) are baggage for a salon; substitute certifications, years in business and count of dogs groomed.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Paste the services page and the FAQ into the agent and ask for the five-dimension score.
2. Rewrite each service as a definition block: what it includes, which dogs it suits, starting price, duration, how to book.
3. Add a dated "last updated" line when prices change.
4. Then go and do the local work this skill omits.

Example prompt: "Score my 'Services and Prices' page with optimize-for-ai and rewrite every vague sentence into a self-contained statement with a price, a duration or a number. Do not invent figures; ask me for any you need."
