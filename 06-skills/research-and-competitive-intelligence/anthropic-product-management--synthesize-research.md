---
title: synthesize-research (Anthropic product-management plugin)
domain: skills
type: research-and-competitive-intelligence
angle: anthropic-product-management--synthesize-research
skill_name: synthesize-research
publisher: Anthropic (knowledge-work-plugins, `product-management` plugin)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/product-management/skills/synthesize-research
kind: claude-skill
runs_on: [claude-code, cowork, claude-ai]
requires: [none; optional knowledge-base, user-feedback, analytics and meeting-transcription connectors]
licence: Apache-2.0
cost: free
maintenance: "installed v1.2.0; repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [reviews-and-referrals, rebook-and-retain, raise-prices-and-upsell]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [cluster--anthropic-design-user-research-and-research-synthesis.md, coreyhaines31--customer-research.md, comparison.md, ../../03-pet-marketing/_taxonomy.md, ../../01-marketing/reviews-reputation/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# synthesize-research (Anthropic product-management plugin)

## What it is

A 16 KB single-file skill in Anthropic's `product-management` plugin, installed here at v1.2.0 ([source](https://github.com/anthropics/knowledge-work-plugins/tree/main/product-management/skills/synthesize-research)). It is the most detailed of the installed synthesis skills and needs no connector: it works on text the user pastes or uploads.

## What it does

Takes a pile of raw feedback — interview notes, survey exports, support messages, reviews — and returns a structured synthesis: research overview, five to eight ranked findings with evidence, frequency, impact and a confidence level, user segments, opportunity areas, recommendations and open questions. It can then produce personas, an opportunity map or a follow-up research plan.

## Trigger conditions

When the user has a stack of interview notes, survey responses or tickets to make sense of, wants themes ranked by frequency and impact, or wants feedback turned into recommendations.

## Inputs and outputs

Inputs: pasted text, uploaded files, or pulls from connected tools. It asks what type of research, how many sources, the question being investigated and the decision it will inform. Output: a markdown report in the structure above, findings ordered by frequency times impact.

## Tools and connectors required

None required. Optional connector slots (knowledge base, user feedback, product analytics, meeting transcription) are aimed at software teams. For a groomer the input is a copy-paste or CSV.

## Method it encodes

- **Per-source extraction:** observations, verbatim quotes, behaviours (what people did, as distinct from what they said), pain points, positive signals, context.
- **Thematic analysis in six steps:** familiarize, code generously, group codes into themes, check themes against the data, name them, report.
- **Affinity mapping rules:** one observation per note, let categories emerge, split clusters that grow too big, keep outliers.
- **Priority matrix:** frequency against impact, four quadrants.
- **Triangulation** across methods, sources and time; disagreement between sources is treated as information about segments, not as error.
- **Interview reading:** separate behaviour from stated preference, flag workarounds as unmet needs, read intensity from emotional language and effort, attribute quotes to a participant type and not a name.
- **Survey reading:** check response rate and distribution, segment before averaging, and a list of mistakes (averages without distributions, non-response bias, over-reading tiny differences).
- **Qualitative then quantitative loop**, and evidence-based personas built from behavioural clusters (the part of the file I read stops at the start of the persona section).

## Quality and depth

Deep for a single file, and the content is method, not template filler. Its weakness for this category is that it does not collect anything: no guidance on where to find reviews or how to sample them, and no public-review bias warning of the kind the coreyhaines31 skill carries.

## Maintenance, licence and cost

Apache-2.0, Anthropic-maintained, free.

## Fit for a grooming business

High. The method is industry-neutral and a groomer has exactly the raw material it wants: their own Google and Yelp reviews, competitors' reviews, a client survey export, front-desk notes, cancellation reasons from the booking system. "Segments" become owner types (doodle owners on a six-week cycle, senior-dog owners, first-time puppy owners, price-shoppers). Ignore the roadmap vocabulary and read "what to build" as "what to offer, fix or say". The owner has to supply the data; pair this skill with a review connector ([apify--ultimate-scraper-and-mcp.md](apify--ultimate-scraper-and-mcp.md), [firecrawl--firecrawl-plugin.md](firecrawl--firecrawl-plugin.md)) or a manual export.

## How a groomer makes money with this

- Feed it your last 100 reviews plus 100 from the two nearest competitors. High-frequency praise becomes headline copy; high-frequency competitor complaints (long waits, rushed handoffs, surprise matting fees) become your differentiators.
- Feed it "why did you leave" replies from lapsed clients before spending on win-back offers, so the offer fixes the real reason.
- Use the confidence levels to avoid rebuilding the menu on one loud review.

Example prompt: *"/synthesize-research Attached are 120 Google reviews of my salon and 180 from three competitors, each labelled by business. Question: what do local dog owners value and complain about most in a groomer? Give me 6 findings with counts, 2 quotes each, a confidence level, the owner segments you see, and three changes I could make this month."*
