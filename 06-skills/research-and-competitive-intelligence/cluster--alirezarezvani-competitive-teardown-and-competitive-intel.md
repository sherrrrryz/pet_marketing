---
title: competitive-teardown and competitive-intel (alirezarezvani/claude-skills)
domain: skills
type: research-and-competitive-intelligence
angle: cluster--alirezarezvani-competitive-teardown-and-competitive-intel
skill_name: competitive-teardown; competitive-intel
publisher: Alireza Rezvani (alirezarezvani/claude-skills)
source_url: https://github.com/alirezarezvani/claude-skills/tree/main/product-team/skills/competitive-teardown
kind: skill-pack
runs_on: [claude-code, codex, cursor, gemini-cli]
requires: [web access; Python for the optional matrix script]
licence: MIT
cost: free
maintenance: "31.6k stars, last push 2026-12-05; competitive-intel frontmatter dated 2026-03-05, v1.0.0 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "the text after line 120 of each skill, plus reference files"
jobs: [raise-prices-and-upsell, get-found]
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: pricing
related: [anthropic-product-management--competitive-brief.md, coreyhaines31--competitor-profiling.md, alirezarezvani--market-research.md, comparison.md, ../../03-pet-marketing/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# competitive-teardown and competitive-intel (alirezarezvani/claude-skills)

## What it is

Two competitor skills from different folders of the same MIT-licensed collection, grouped because they cover the same ground from two seats:

- `product-team/skills/competitive-teardown` — 8 KB `SKILL.md`, four reference files (data collection, templates, frameworks, scoring rubric) and a Python matrix builder. [Source](https://github.com/alirezarezvani/claude-skills/tree/main/product-team/skills/competitive-teardown).
- `c-level-advisor/skills/competitive-intel` — 8 KB `SKILL.md`, a playbook reference and a battlecard template. [Source](https://github.com/alirezarezvani/claude-skills/tree/main/c-level-advisor/skills/competitive-intel).

I read the first 120 lines of each `SKILL.md` (most of each file) and the file trees. A third sibling, `marketing-skill/skills/competitor-alternatives`, writes comparison pages and belongs to content/SEO.

## What it does

`competitive-teardown` scores two to four rivals and your own offer on a 12-dimension, 1–5 rubric and fills a feature matrix, pricing analysis, SWOT, positioning map, UX audit, action plan and stakeholder presentation. `competitive-intel` sets up an ongoing tracking system and produces battlecards, positioning updates, feature-gap summaries and a monthly one-page summary.

## Trigger conditions

Teardown: when the user asks how they compare with a rival or how to respond to a rival's move; before strategy sessions, quarterly, or when entering a segment. Intel: competitor analysis, battlecards, win/loss review, positioning against alternatives.

## Inputs and outputs

Teardown takes a competitor list and a primary focus; it outputs a scorecard with an evidence note per score and the template set. Intel takes natural-language requests ("map our landscape", "build a battlecard for X") and outputs the artifacts above.

## Tools and connectors required

Web access for collection. The teardown's reference guide contains query examples for app-store reviews and social APIs; no connector is mandated.

## Method it encodes

**Teardown**

- Six steps with two validation checkpoints: before scoring, confirm pricing data, at least 20 reviews and job-posting counts per rival; after scoring, every dimension needs a score and an evidence note.
- At least three sources per competitor (site, reviews, job posts, SEO, social).
- Reviews sorted into praise, feature requests, bugs and UX complaints, each mapped to a response.
- The 12 dimensions: features, pricing, UX, performance, docs, support, integrations, security, scalability, brand, community, innovation.

**Intel**

- Five layers: identify (direct, indirect, future; a same-problem by same-customer threat matrix), track eight dimensions each with sources and cadence, analyze (SWOT, two-axis map, feature gaps), output by audience, and a cadence of monthly, triggered and quarterly reviews with response deadlines (for example, respond to a rival's pricing change within a week).
- Win/loss interviews treated as the highest-signal source.

## Quality and depth

Medium. Clear structure and a numeric rubric, which makes comparisons repeatable. Less careful than the coreyhaines31 profiling skill about separating observation from inference, and the "20 reviews" checkpoint is a count, not a sampling rule. Both overlap heavily with each other and with the Anthropic product-management brief; the intel skill is essentially that brief plus a schedule.

## Maintenance, licence and cost

MIT, free. The intel skill's own metadata shows its last content update as March 2026.

## Fit for a grooming business

Low as written. Half of the 12 dimensions (docs, integrations, security, scalability, community, innovation) have no meaning for a salon, and the intel skill's tracked dimensions include funding, partnerships and customer logos. What survives:

- the idea of scoring yourself and rivals on a fixed rubric with an evidence note per score;
- the evidence checkpoint before any conclusion;
- the review sort (praise to defend, requests to add, complaints to beat);
- the triggered-response habit for price changes.

A groomer would need to write a replacement rubric — price transparency, booking friction, review rating and volume, response to reviews, service range, handling of anxious or senior dogs, hours, wait for first appointment, photo quality, policies — at which point most of the skill has been rewritten. Use the structure as a pattern; for an out-of-the-box brief the Anthropic product-management skill needs less surgery.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Score five local rivals and yourself 1–5 on ten grooming dimensions with a link per score; fix your lowest score that customers mention most.
- Adopt the triggered rule: when a rival changes prices or adds a membership, decide your response within a week.
- Keep a one-page battlecard per rival at the front desk for "why are you more expensive than X?" calls.

Example prompt: *"Use competitive-teardown but replace the 12 SaaS dimensions with these 10 grooming dimensions: [list]. Competitors: [A], [B], [C]. Enforce the checkpoint: no score without a published price or 'not published', 20+ recent Google reviews read, and an evidence note. Output the scorecard, SWOT and three quick wins."*
