---
title: aeo-geo-optimizer (Rebecca Rae Barton / claude-marketing)
domain: skills
type: ai-search-optimization
angle: thatrebeccarae--aeo-geo-optimizer
skill_name: aeo-geo-optimizer
publisher: Rebecca Rae Barton (thatrebeccarae/claude-marketing; install instructions point to dgtldept/claude-marketing)
source_url: https://github.com/thatrebeccarae/claude-marketing/blob/main/skills/aeo-geo-optimizer/SKILL.md
kind: claude-skill
runs_on: [claude-code, cursor, gemini-cli]
requires: [none]
licence: MIT
cost: free
maintenance: "274 stars, last push 2026-12-15 (observed 2026-12-24); skill metadata updated 2026-03-18"
verification: read-skill-text-partial
unread: "no record of reading its two reference files"
jobs: [get-found]
grooming_fit: 2
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [calm-north--optimize-for-ai.md, cluster--llms-txt-generators.md, coreyhaines31--ai-seo.md, comparison.md, ../../04-ai/ai-x-marketing/ai-search-and-aeo/content-and-schema-for-llms.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# aeo-geo-optimizer (Rebecca Rae Barton / claude-marketing)

## What it is

A skill in `claude-marketing`, a pack of 57 marketing skills best known for scored audits of ad and email platforms ([repo](https://github.com/thatrebeccarae/claude-marketing)). It ships in the pack's `seo-ai-search` plugin alongside five other skills, including the `llms-txt` skill covered in [the llms.txt cluster](cluster--llms-txt-generators.md). The folder holds a 242-line `SKILL.md`, a `REFERENCE.md` and an `EXAMPLES.md`. I read about the first 60% of the skill text (concepts, audit workflow, scorecard, the content patterns) and not the reference or examples files.

## What it does

Audits content for AI-answer readiness with a simple scorecard and supplies fill-in patterns for rewriting sections so an assistant can quote them.

## Trigger conditions

Questions about AI search optimization, AEO, GEO, AI Overviews, appearing in AI answers, or LLM citations.

## Inputs and outputs

Input: the site or pages to assess and the questions they should answer. Output: a per-page scorecard and rewritten sections following the patterns. No file convention is specified in the part read.

## Tools and connectors required

None. The first audit step is manual: ask ChatGPT, Perplexity and Google the questions the content should answer and note who is cited. Schema is checked with public validators.

## Method it encodes

- **AEO and GEO treated as two things:** AEO as being the single answer in snippets, AI Overviews and voice; GEO as being cited by chat assistants. Most other skills treat the terms as synonyms.
- **A citation hierarchy:** authority, structure, freshness, specificity, uniqueness.
- **A three-step workflow:** assess current visibility, score content, optimize.
- **An eight-dimension scorecard,** each rated 1–5: direct answers, data density, source attribution, structure, schema markup, freshness signals, author authority, quotability. Totals of 32–40 count as ready, 24–31 as needing work, below 24 as needing a rebuild.
- **Four copy patterns:** direct answer (question heading, one-sentence answer, supporting details), definition, comparison table with a one-line verdict, and a dated statistics list with sources.
- **Writing rules** that start with putting the answer first and using specific numbers.

## Quality and depth

Compact and easy to follow; the scorecard is the most usable hand-scoring tool in the category because it needs no script and has clear cut-offs. It is also a March 2026 snapshot that has not been revised with the pack: no discussion of AI Mode, crawler types or measurement noise in the part read, and it still lists FAQ and HowTo among schema types to add. No evidence is cited for the hierarchy.

## Maintenance, licence and cost

MIT, free. Pack pushed 2026-12-15 with 274 stars (observed 2026-12-24); this skill's own metadata says it was last updated and tested in March 2026.

## Fit for a grooming business

**Local coverage: none found.** A keyword search of the whole skill file for local, Google Business Profile, Yelp, Bing Places, Apple Maps and "near me" returned no matches. It assumes a content-publishing brand. The scorecard still works on the handful of pages a groomer has, provided two dimensions are reinterpreted: "author authority" becomes the groomer's certifications, years of experience and insurance, stated on the page; "data density" becomes prices, durations, weight limits, vaccination requirements and service-area boundaries. The comparison pattern suits "full groom vs bath and tidy" or "mobile vs salon" explainer sections, which are the kind of thing an assistant quotes when a pet owner asks which they need. The statistics pattern is of little use to a salon.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Score the homepage, services page and FAQ by hand. Anything under 24 gets rewritten first.
2. Add one comparison table that answers a real pre-booking question, with prices and durations.
3. Put the direct-answer pattern on the five questions the front desk hears most (matting policy, puppy first groom, how often, cancellation fee, vaccinations).
4. Treat this as page clean-up, then do the listing and review work covered in [`01-marketing` local SEO](../../01-marketing/local-seo-google-business-profile/_overview.md).

Example prompt: "Score my FAQ page on the eight-dimension AEO scorecard. For 'author authority' use my certifications and years in business; for 'data density' use prices, durations and policies. Then rewrite the three lowest-scoring answers in the direct-answer pattern without inventing any numbers."
