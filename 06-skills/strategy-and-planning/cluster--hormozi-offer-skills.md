---
title: Hormozi-style offer skills (hundred-million-offers, hormozi-offer)
domain: skills
type: strategy-and-planning
angle: cluster--hormozi-offer-skills
skill_name: hundred-million-offers; hormozi-offer
publisher: Wondel.ai (wondelai); Alex Smedile (alexsmedile)
source_url: https://github.com/wondelai/skills/tree/main/hundred-million-offers
kind: skill-pack
runs_on: [claude-code, codex, cursor, windsurf, other agents supported by npx skills]
requires: [none]
licence: MIT
cost: free
maintenance: "wondelai/skills 3.8k stars, last push 2026-12-24, skill v1.5.1, 8,211 installs on skills.sh; alexsmedile/hormozi-skills 374 stars, last push 2026-10-06, 234 installs (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its ten reference files"
jobs: [fill-the-book, raise-prices-and-upsell]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [comparison.md, coreyhaines31--offers.md, wondelai--one-page-marketing.md, ../../03-pet-marketing/grooming-offers/_overview.md, ../../01-marketing/offers-pricing-psychology/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Hormozi-style offer skills (hundred-million-offers, hormozi-offer)

## What it is

A cluster of community skills that package the "Grand Slam Offer" method from Alex Hormozi's book *$100M Offers*. None is published by Hormozi. Two were opened and read: [wondelai/skills `hundred-million-offers`](https://github.com/wondelai/skills/tree/main/hundred-million-offers) and [alexsmedile/hormozi-skills `hormozi-offer`](https://github.com/alexsmedile/hormozi-skills/tree/main/skills/hormozi-offer). A skills.sh search for "hormozi" and "grand slam offer" also listed at least eight more under other publishers (getagentseal, guia-matthieu, affitor, itsfromgaurav, ivcota, zacker-tech, george-rd, microck, pedronauck); those were seen as listings only and are not described here.

## What it does

Both build or repair an offer: who it is for, the outcome promised, every obstacle turned into a component, a value stack with bonuses, a guarantee, real scarcity or urgency, a name and a price.

## Trigger conditions

wondelai: price objections, bonuses, guarantees, package names, deadlines, or a good product that is not selling; it sends "what price" questions to its sibling `monetizing-innovation`. alexsmedile: starting an offer from scratch or fixing one that does not convert.

## Inputs and outputs

wondelai takes an existing or draft offer and returns advice, with a score out of 10 from a seven-question diagnostic when an audit is requested. alexsmedile accepts messy input, asks clarifying questions, brainstorms several directions, helps choose, then writes a structured `OFFER.md` (snapshot, market, avatar, dream outcome, obstacles, solution map, value stack, pricing hypothesis, guarantee, positioning, hooks, next steps).

## Tools and connectors required

None for either.

## Method it encodes

Shared core: the value equation (raise the dream outcome and belief in achieving it; cut delay and effort) and the ordering "market first, then offer, then persuasion". wondelai adds eight framework sections (value equation, the complete package, finding a starving crowd, value-based pricing, bonuses, guarantees, scarcity and urgency, naming) each with applications, copy patterns and an explicit ethical boundary: back claims with data, price each bonus at what it would really sell for, use only real deadlines. Its diagnostic asks, among other things, whether there are at least three named bonuses, whether a guarantee reverses the buyer's risk, and whether a competitor could match the bundle like for like. alexsmedile is more of a guided interview with decision heuristics (when to narrow the audience, raise specificity, change the delivery vehicle or start simpler).

## Quality and depth

wondelai: about 3,100 words, ten reference files, routing evals; structured and scoreable, with examples from SaaS, agencies, courses and consulting. alexsmedile: about 2,100 words, single file, part of a small set with `hormozi-hooks` and `hormozi-pitch`; better conversation design, fewer guardrails. Compared with coreyhaines31's `offers`, wondelai is longer and more faithful to the book (ten-times-value target, named bonuses with dollar values), while `offers` is shorter, more sceptical and explicitly anti-discount.

## Maintenance, licence and cost

Both MIT and free. wondelai is far more actively maintained.

## Fit for a grooming business

Good for packages and memberships, with one caution. The book's style suits high-ticket, transformation offers; applied literally to a $75 groom it produces inflated "value $497" stacks that read as hype in a neighbourhood business. Used with restraint it works: obstacles (dog anxiety, scheduling, matting between visits, pick-up timing) become components (quiet first-visit slot, standing appointment, between-visit brush-out, text when ready). Neither skill knows grooming capacity or margins, so a guarantee or bonus must be checked against time on the table.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Turn the top five client hassles into named components of a premium package priced above the standard groom.
- Add a re-trim guarantee and a capped number of standing slots as honest urgency.
- Score the current new-client offer with the seven-question diagnostic and fix the lowest row.

Example prompt: "Build an offer for a 'Doodle Maintenance Plan' at my salon. Obstacles owners report: matting between grooms, six-week waits, surprise de-matting fees. Keep every bonus priced at what I would really charge, no fake scarcity, and tell me the minutes of groomer time each component adds."
