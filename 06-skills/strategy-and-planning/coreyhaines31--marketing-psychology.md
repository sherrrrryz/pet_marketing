---
title: marketing-psychology (coreyhaines31/marketingskills)
domain: skills
type: strategy-and-planning
angle: coreyhaines31--marketing-psychology
skill_name: marketing-psychology
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/marketing-psychology
kind: skill-pack
runs_on: [claude-code, codex, cursor, any agent supported by npx skills]
requires: [none]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22, skill v2.0.3 (observed 2026-12-24)"
verification: read-skill-text
jobs: [raise-prices-and-upsell, rebook-and-retain, convert-leads]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [comparison.md, coreyhaines31--offers.md, coreyhaines31--pricing.md, ../../01-marketing/offers-pricing-psychology/_overview.md, ../../03-pet-marketing/price-increases-and-communication/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# marketing-psychology (coreyhaines31/marketingskills)

## What it is

A reference skill of mental models and behavioural principles in Corey Haines's pack, read at [github.com/coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/marketing-psychology) (opening sections in full, the remainder by heading list).

## What it does

Gives the agent a catalogue of named models, each with a one-paragraph explanation and a marketing application, so it can explain buyer behaviour, suggest tactics and judge whether a persuasion tactic is honest.

## Trigger conditions

The user wants to apply psychology to marketing, asks why buyers behave or value things as they do, or asks whether a tactic is ethical. Page work goes to `cro`, pricing tactics to `pricing`, copy to `copywriting`.

## Inputs and outputs

Input is a situation or a draft. The agent identifies which models apply, explains them, proposes specific applications and says how to use them ethically. Output is prose advice.

## Tools and connectors required

None.

## Method it encodes

The models are grouped. Thinking tools for strategy: first principles, jobs to be done, inversion, the 80/20 rule, theory of constraints, opportunity cost, second-order thinking. Buyer psychology: mere exposure, endowment and IKEA effects, status-quo and default effects, paradox of choice, goal gradient, peak-end rule, mental accounting, regret aversion, social proof. Persuasion: reciprocity, commitment and consistency, authority, scarcity, foot-in-the-door, loss aversion, anchoring, decoy, framing, contrast. Pricing psychology: charm versus round prices, the "rule of 100" for expressing discounts, good / better / best, mental accounting. Each entry pairs the principle with a concrete application, and the skill frames influence as something to do ethically.

## Quality and depth

About 3,000 words in one file with evals; no reference files. It is a glossary with applications, not a procedure: breadth is the strength, and nothing is prioritized. An agent with this skill names the right bias; it still needs a task skill (offers, pricing, copy) to do something with it. The models are general rather than SaaS-bound, so less re-framing is needed than for its siblings.

## Maintenance, licence and cost

MIT, free, actively maintained. alirezarezvani/claude-skills ships a skill of the same name.

## Fit for a grooming business

Moderate and practical. Several entries map directly onto front-desk and menu decisions: the default effect (pre-book the next visit at checkout unless the client opts out), goal gradient (a punch card that starts with two stamps), peak-end rule (the handover moment and the bandana), anchoring and decoy (three packages with a deliberate middle), loss aversion ("keep your standing slot"), the rule of 100 as commonly stated (under $100, a percentage off looks bigger; over $100, dollars off does; so a $90 groom is advertised with a percentage and a $140 package with dollars). A groomer has to choose which of dozens of models to use; the skill will not.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Make rebooking the default at checkout and measure the change in rebooking rate.
- Redesign the menu as three packages so the add-on-rich middle option looks like the sensible pick.
- Rewrite the price-increase note with reason-giving and loss framing around keeping a preferred slot.

Example prompt: "Using only the five most relevant principles, review my checkout routine and service menu (pasted). I want more clients to pre-book their next groom and more to choose the mid package. Give exact wording for the front desk and flag anything manipulative."
