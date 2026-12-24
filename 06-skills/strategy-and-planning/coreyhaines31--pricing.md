---
title: pricing (coreyhaines31/marketingskills)
domain: skills
type: strategy-and-planning
angle: coreyhaines31--pricing
skill_name: pricing
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/pricing
kind: skill-pack
runs_on: [claude-code, codex, cursor, any agent supported by npx skills]
requires: [none]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22, skill v2.1.8; 119,276 installs shown by skills.sh search (observed 2026-12-24)"
verification: read-skill-text
jobs: [raise-prices-and-upsell]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [comparison.md, coreyhaines31--offers.md, wondelai--monetizing-innovation.md, cluster--alirezarezvani-pricing-skills.md, ../../03-pet-marketing/price-increases-and-communication/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# pricing (coreyhaines31/marketingskills)

## What it is

The pricing and packaging skill in Corey Haines's pack, read at [github.com/coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/pricing). By install count on skills.sh it was the most-installed pricing skill found. It is explicitly for software subscriptions, and its own description sends services to the pack's `offers` skill. I read the main file (about 2,000 words) and all four reference files; its test cases were not read.

## What it does

Helps set a first price, choose what to charge for, design good / better / best tiers, research willingness to pay, decide when and how to raise prices, lay out a pricing page, and audit that page for people and for AI assistants.

## Trigger conditions

Questions about what to charge, whether to raise prices, how to move existing customers, tiers, trials, and pricing pages.

## Inputs and outputs

Asks for business type, current pricing, market, competitors' prices, conversion, revenue per customer, churn and goals. Output is advice and a structure (tiers, price points, rollout plan); a page audit yields a scored report with ranked fixes.

## Tools and connectors required

None. The page audit suggests asking a web-browsing assistant to read your prices back as a quick test.

## Method it encodes

Price on value: between the next-best alternative and what the customer feels it is worth, with cost as a floor and competitor prices as information only. Very low prices attract the least loyal customers and are hard to raise later. Signs it is time to raise: nobody flinches, more than 40% of prospects buy, few customers leave. The rollout has four steps: new customers first; treat an old rate as a grace period, not a permanent right; move 5–10% of existing customers, then widen; explain why, well ahead. Expect to lose a few of the most price-sensitive.

## Which references help a groomer

- **Useful:** `pricing-page-teardown`, a ten-point check of a price page. The points that matter locally: real prices as text rather than inside a picture of your menu, what each package includes in words, an FAQ, and at least a starting price instead of "call us". Pet owners and AI assistants can then both quote you.
- **Partly useful:** `tier-structure`, for three packages with a recommended middle one; `pricing-models`, for flat price, packages or prepaid credits, and the case against underpricing.
- **Skip:** `research-methods`. Its survey needs 100 to 300 respondents, and the skill admits it does not predict sales at a new price. Also skip per-seat, usage, free-tier, trial and enterprise material.

## Advice to override

- Three to six months' notice of an increase is a software habit. Our [price increase guide](../../03-pet-marketing/price-increases-and-communication/_overview.md) recommends four to six weeks, so nearly every regular hears it at a visit.
- Moving 5–10% of regulars first means neighbours may compare different prices. If you stagger, use a rule you can explain, such as next visit after a date.
- A starting price must say what raises it: size, coat condition, matting, handling time.
- The skill's claims that low prices and discounts increase customer loss name practitioners but link no data.

## Quality and depth

Clear and current, but almost every example is software: seats, usage, monthly plans. Nothing covers size, coat and temperament surcharges, local price checks, or how much a fully booked groomer should raise.

## Maintenance, licence and cost

MIT, free, actively maintained (v2.1.8).

## Fit for a grooming business

The price-increase section is the most valuable part and transfers with a shorter notice period. The page audit is the second: it is quick and applies to any groomer with a website. The tier logic helps with bath / groom / spa packages or membership levels. Most of the rest does not apply.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Quote the new price to every new client starting today; watch whether bookings drop before touching regulars.
- Give regulars a dated grace period rather than a permanent old rate.
- Present three packages with the middle one as the intended choice.
- Put starting prices by dog size on your website as text, then ask an AI assistant what you charge and fix whatever it gets wrong.

Example prompt: "I am a mobile groomer, fully booked five weeks out, average $95 per dog, last increase two years ago. Treat this as a local service business, not software. Should I raise, by how much to test on new clients first, and give me a rollout for my 140 regulars with five weeks' notice and a one-visit grace period."
