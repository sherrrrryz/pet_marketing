---
title: marketing-council (coreyhaines31/marketingskills)
domain: skills
type: strategy-and-planning
angle: coreyhaines31--marketing-council
skill_name: marketing-council
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/marketing-council
kind: skill-pack
runs_on: [claude-code, codex, cursor, any agent supported by npx skills]
requires: [none; optional web search for the live research pass]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22, skill v1.0.3 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its 13 reference files"
jobs: [raise-prices-and-upsell, fill-the-book]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [comparison.md, anthropic-product-management--product-brainstorming.md, cluster--alirezarezvani-c-level-advisors.md, cluster--hormozi-offer-skills.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# marketing-council (coreyhaines31/marketingskills)

## What it is

A decision-review skill in Corey Haines's pack, read at [github.com/coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/marketing-council). It simulates a board of twelve well-known marketers, each grounded in a dossier of their published frameworks, and is explicit that this is persona simulation and must be labelled as such.

## What it does

Takes one decision or work product (a strategy, a price change, an offer, a launch plan, a page) and returns several conflicting expert readings, a summary of where they disagree, and a recommendation.

## Trigger conditions

The user wants several expert takes on a marketing decision or asks what a named marketer would say. Execution is handed to the relevant task skill.

## Inputs and outputs

Asks for the question, the stakes and what has been tried, and a mode: quick take (one advisor), council session (three to five, the default) or full council (all twelve, long). Output follows a fixed format: the question, who is seated, each advisor's take under their lens, a "where the council disagrees" section and a chair's synthesis.

## Tools and connectors required

None. An optional live research pass uses web search when the question is specific or citations are wanted.

## Method it encodes

The value is designed disagreement. The bench: Seth Godin, David Ogilvy, Eugene Schwartz, Claude Hopkins, Gary Halbert, Russell Brunson, Alex Hormozi, April Dunford, Rory Sutherland, Byron Sharp, Ann Handley and Gary Vaynerchuk. A seating table maps question types to strong fits and natural dissenters; for offer and pricing questions it seats Hormozi, Halbert and Brunson and uses Sutherland or Godin as the dissent. Every session must include at least one dissenter; in the skill's words, "A council that agrees is a mirror, not a board." Grounding rules (listed as non-negotiable) tie each take to what the person actually wrote or said. Users can add a custom advisor from a template.

## Quality and depth

About 1,750 words, twelve advisor dossiers, an advisor template and evals. Only the seated advisors' files load, which keeps context small. The risk is the usual one for persona skills: fluent ventriloquism that sounds authoritative. The grounding rules and the simulation label reduce it but do not remove it.

## Maintenance, licence and cost

MIT, free, actively maintained. alirezarezvani/claude-skills has a parallel idea for executives (`boardroom` and per-role review skills in its `c-level-agents` folder, seen in the file list but not opened), not marketers.

## Fit for a grooming business

Moderate. A solo groomer has nobody to argue with about a price rise or a membership, and this fills that gap cheaply. None of the twelve is a local-service or pet-industry voice, so the debate stays at the level of principle: Sharp will argue for reach among all local dog owners over loyalty schemes, Hormozi for a stronger offer, Godin for a narrow niche. That tension is useful for one-off decisions and useless for weekly execution. The custom-advisor template could hold a grooming-industry coach's published positions.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Put a planned price increase or membership design in front of three advisors plus a dissenter before announcing it.
- Use it to choose between a niche (doodles, cats, seniors) and serving everyone.
- Take the synthesis to the `offers` or `pricing` skill for the actual build.

Example prompt: "Council session: Hormozi, Sutherland, Sharp, with Godin dissenting. I own a salon charging $75 for a small-dog full groom; the chain nearby charges $60. I want to go to $89 and add a $20 monthly 'priority booking' membership. Where do you disagree, and what would you each change?"
