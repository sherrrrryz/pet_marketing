---
title: Pricing and strategy skills in alirezarezvani/claude-skills (pricing-strategist, pricing-strategy, marketing-strategy-pmm)
domain: skills
type: strategy-and-planning
angle: cluster--alirezarezvani-pricing-skills
skill_name: pricing-strategist; pricing-strategy; marketing-strategy-pmm (also marketing-ideas, launch-strategy)
publisher: Alireza Rezvani (alirezarezvani)
source_url: https://github.com/alirezarezvani/claude-skills/tree/main/commercial/skills/pricing-strategist
kind: skill-pack
runs_on: [claude-code, codex, cursor, gemini-cli, opencode, antigravity]
requires: [Python 3 for scripts; optional willingness-to-pay survey data]
licence: MIT
cost: free
maintenance: "31.6k stars, last push 2026-12-05; pricing-strategist v2.8.0, pricing-strategy v1.0.0 dated 2026-03-06 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its four reference files or three scripts"
jobs: [raise-prices-and-upsell]
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: pricing
related: [comparison.md, coreyhaines31--pricing.md, wondelai--monetizing-innovation.md, cluster--alirezarezvani-c-level-advisors.md, cluster--digital-marketing-pro-campaign-and-pricing.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Pricing and strategy skills in alirezarezvani/claude-skills

## What it is

The strategy-side skills in Alireza Rezvani's collection outside the C-level folder, read at [github.com/alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) (frontmatter, opening and outline of each): `commercial/skills/pricing-strategist`, and in `marketing-skill/skills/` the skills `pricing-strategy`, `marketing-strategy-pmm`, `marketing-ideas` and `launch-strategy`.

## What it does

- **pricing-strategist** answers three questions with scripts: which pricing model fits, what price range customers accept (Van Westendorp analysis of survey answers), and how to package tiers.
- **pricing-strategy** is a prose SaaS pricing guide with a revenue modelling script.
- **marketing-strategy-pmm** covers ideal-customer definition, positioning by April Dunford's method, competitive battlecards and launch planning.
- **marketing-ideas** and **launch-strategy** mirror the coreyhaines31 skills of nearly the same name.

## Trigger conditions

Choosing or revisiting a pricing model, having willingness-to-pay survey data, designing tiers; SaaS tiers, value metric, pricing page or price increase; positioning, go-to-market or battlecards before drafting.

## Inputs and outputs

pricing-strategist: a filled brief template, optional survey file and a feature list in JSON; output is a ranked fit score for five models, four price-acceptance intersection points with a range, and a three-tier assignment with anti-pattern flags. The others take conversational input and return frameworks and documents.

## Tools and connectors required

Python for the scripts (described as standard-library only). No connectors.

## Method it encodes

pricing-strategist is deliberately modest: it recommends a model and a range and states that the human picks the number. Its model picker is deterministic scoring; its packaging designer flags patterns such as a decoy tier, a feature dump, or no upgrade trigger; it lists what it is not for (deal discounts, positioning). pricing-strategy teaches the same three axes as coreyhaines31's `pricing` (packaging, metric, price point), value-based pricing, good / better / best, research methods and price-increase strategies, opening with the claim that most SaaS products are underpriced.

## Quality and depth

pricing-strategist: about 1,260 words plus assets, references and three scripts; the only pricing skill found that computes a price range from survey data instead of describing how. pricing-strategy: about 2,160 words. Overlap with coreyhaines31 is heavy: `marketing-ideas` uses the identical "139 proven marketing ideas" framing and title, `launch-strategy` opens with the same role sentence and a "Core Philosophy" section, and several files look for `.claude/product-marketing-context.md`, the legacy filename coreyhaines31's skills also check. They read as adaptations of that pack with added "proactive triggers" and "output artifacts" sections; the direction of derivation was not verified.

## Maintenance, licence and cost

MIT, free. Active repo; the marketing-skill files carry March 2026 dates and v1.0.0.

## Fit for a grooming business

Low. The scripts use a SaaS profile (seats, usage, freemium) and a groomer will not run a formal survey analysis. Two pieces could be adapted by a builder: the Van Westendorp script, if a chain surveys a few hundred clients about a membership price, and the packaging anti-pattern checks applied to a bath / groom / spa menu. For an individual groomer the coreyhaines31 `pricing` rollout and wondelai's willingness-to-pay conversation give more for less effort. Choose this cluster only if the same repo is already installed for other reasons.

## How a groomer makes money with this

The scripts were not read. Before installing, have someone who reads code check the instructions and scripts, and keep that exact version.

- A chain with an email list can send clients who agreed to email the four price-perception questions about a proposed membership and get an acceptable range before printing anything.
- Run the tier check on the service menu to catch a package nobody has a reason to upgrade to.
- Skip the model picker; grooming is priced per visit or by membership and the choice is not hard.

Example prompt: "I surveyed 180 clients with the four Van Westendorp questions about a monthly 'unlimited nail trims plus 10% off grooms' membership. Here is the CSV, with names and contact details removed. Give me the acceptable price range and tell me which answers suggest two tiers instead of one."
