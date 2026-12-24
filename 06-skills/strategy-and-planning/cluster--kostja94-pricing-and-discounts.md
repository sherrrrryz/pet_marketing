---
title: pricing-strategy, discount-marketing-strategy and integrated-marketing (kostja94/marketing-skills)
domain: skills
type: strategy-and-planning
angle: cluster--kostja94-pricing-and-discounts
skill_name: pricing-strategy; discount-marketing-strategy; integrated-marketing
publisher: kostja94
source_url: https://github.com/kostja94/marketing-skills/tree/main/skills/strategies
kind: skill-pack
runs_on: [claude-code, cursor, other agents supported by npx skills]
requires: [none]
licence: MIT
cost: free
maintenance: "1.2k stars, last push 2026-12-12 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "the text after line 30 of each skill"
jobs: [fill-the-book, raise-prices-and-upsell]
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: pricing
related: [comparison.md, coreyhaines31--pricing.md, coreyhaines31--offers.md, ../../01-marketing/offers-pricing-psychology/_overview.md, ../../03-pet-marketing/grooming-offers/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# pricing-strategy, discount-marketing-strategy and integrated-marketing (kostja94/marketing-skills)

## What it is

Three short strategy skills from the `strategies/` folder of kostja94's MIT pack, read at [github.com/kostja94/marketing-skills](https://github.com/kostja94/marketing-skills/tree/main/skills/strategies) (first 30 lines and outline of each). The pack is organized as pages, components, channels, SEO and strategies; its strategy folder also holds launch skills (go-to-market, cold start, indie hacker, product-market fit, product launch, retention), seen in the file list only.

## What it does

- **pricing-strategy**: pricing models, tier design, anchoring and when discounts apply.
- **discount-marketing-strategy**: discount structures, lifetime deals, coupon and redeem codes, Black Friday campaigns and promotional materials.
- **integrated-marketing**: how programs, channels and campaigns relate; the paid / earned / shared / owned model; channel evaluation.

## Trigger conditions

Keyword-style triggers: pricing model, tiers, freemium, anchoring; discount strategy, promo code, coupon, lifetime deal, Black Friday, seasonal sale; integrated marketing, channel mix, omnichannel.

## Inputs and outputs

Each reads a project context file if one exists and otherwise asks for product type, goal and constraints. Each ends with a fixed output format section. Output is a short structured recommendation.

## Tools and connectors required

None.

## Method it encodes

Mostly tables of options with typical ranges. The discount skill is the most specific: it gives ranges for annual-commitment, volume and first-time discounts, and states that a new-customer discount below about 15% rarely changes behaviour while one above about 30% attracts price-sensitive buyers who churn more. It asks for the goal (acquisition, retention, cash flow) and constraints (margin, support capacity) before recommending. The integrated-marketing skill insists on vocabulary: a program contains campaigns, campaigns use channels. It also quotes uplift percentages for integrated approaches without a source in the lines read.

## Quality and depth

Short: about 480, 1,100 and 850 words, no reference files seen. Reference cards rather than methods. Examples are software companies (annual plans, seat volume, AppSumo).

## Maintenance, licence and cost

MIT, free, updated within two weeks of observation.

## Fit for a grooming business

Low, with one useful exception. This is the only pack found with a skill devoted to discount and promotion design, and promotions are a constant question for groomers. The transferable parts: decide the goal of a discount first; know the margin and capacity limits; treat prepaid bundles like the annual-commitment discount (cash up front, lower churn); expect deep first-visit discounts to bring clients who do not return. Lifetime deals, redeem codes and Black Friday software sales do not apply. Compared with coreyhaines31's `offers`, which argues against acquisition discounts outright, this skill is neutral and descriptive, so the two give different advice on the same question. For a groomer the `offers` position is closer to grooming-industry experience; see `../../03-pet-marketing/grooming-offers/`.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Set a rule from the discount ranges: no first-visit discount deeper than a fixed dollar amount, and prefer a free add-on.
- Offer a prepaid six-groom bundle at a modest discount to pull cash forward into slow months. Check local prepaid and gift-card rules first, put refund and expiry terms in writing, and set the money aside: it is owed as grooms until used.
- Name the goal of every promotion (fill Tuesdays, reactivate lapsed clients) and stop it when the goal is met.

Example prompt: "Design a discount policy for my grooming salon. Goals: fill weekday mornings and pre-sell January. Constraints: 55% gross margin, two groomers, no discounts on Saturdays. Compare a prepaid bundle, a weekday rate and a new-client offer, and tell me which one attracts clients least likely to rebook."
