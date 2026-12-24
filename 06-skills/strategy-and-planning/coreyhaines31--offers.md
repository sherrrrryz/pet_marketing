---
title: offers (coreyhaines31/marketingskills)
domain: skills
type: strategy-and-planning
angle: coreyhaines31--offers
skill_name: offers
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/offers
kind: skill-pack
runs_on: [claude-code, codex, cursor, any agent supported by npx skills]
requires: [none]
licence: MIT
cost: free
maintenance: "68.2k stars, last push 2026-12-22, skill v1.0.6 (observed 2026-12-24)"
verification: read-skill-text
jobs: [fill-the-book, raise-prices-and-upsell, rebook-and-retain]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [comparison.md, cluster--hormozi-offer-skills.md, coreyhaines31--pricing.md, ../../03-pet-marketing/grooming-offers/_overview.md, ../../01-marketing/offers-pricing-psychology/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# offers (coreyhaines31/marketingskills)

## What it is

An offer-design skill in Corey Haines's pack, read at [github.com/coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/offers). It is aimed at services, courses and coaching rather than self-serve software, which is why it scores higher for groomers than its siblings. I read the main file (about 1,400 words) and all eight reference files; its test cases were not read.

## What it does

Diagnoses and rebuilds the offer itself: what the customer gets, bonuses, guarantee, reason to act now, name, and price with payment structure. It also says when not to use offer tactics.

## Trigger conditions

The user wants to design or improve an offer, asks why something is not selling, or asks how to add urgency honestly. Self-serve software users are sent to `pricing` first.

## Inputs and outputs

Reads the shared context file (`.agents/product-marketing.md`) if present, then asks for the current offer in plain language. Output is a diagnosis (scores on four value levers, a six-part audit), one redrafted component, and an honest projected lift to confirm by test.

## Tools and connectors required

None.

## Method it encodes

A stronger offer beats better copy on a weak one. It uses Alex Hormozi's value equation: raise the result the buyer wants and their belief they will get it; cut the wait and the effort. Score those four levers 1–10, audit the six parts, change only the weakest, and expect a 10–40% relative lift per change. It bars invented scarcity, guarantees you cannot honour, inflated bonus values, and discounts to win new customers. It says discount-seekers leave at about twice the normal rate, but gives no source.

## Which references help a groomer

- **Most useful:** `scarcity-urgency`. Its honest formats fit grooming: limited weekly slots, holiday and shedding-season demand, a price rise on a stated date, and a founding price for the first members of a plan. Each must be real and enforced. It adds that some offers need no scarcity at all.
- **Useful:** `bonus-stacking` (tie each bonus to a specific worry, such as a nervous dog or a first haircut; total bonus value under twice the price), `guarantee-design`, `offer-anatomy`, `value-equation`.
- **Skim:** in `offer-formats`, only the service section (fixed scope, fixed price, a name).
- **Skip:** `saas-offers`, apart from its case against discounting. `examples` covers consultants, courses and software; none is a local, appointment-based business.

## Advice to override

- The examples claim two to four times the sales from restructured offers, with no evidence shown. That conflicts with the skill's own 10–40% guidance; use the lower figure.
- The section on selling from paid ads recommends five to seven bonuses and double-your-money-back promises. Neither suits a groomer.
- It allows a "no refunds" stance for premium sellers. That is a poor fit for a local business that lives on reviews, and consumer rules vary by state and province.
- Never guarantee a dog's behaviour, a health result, or that a matted coat can be saved. Guarantee what you control: a free re-trim within a set number of days. The skill treats a plain satisfaction promise as meaningless and advises two conditions at most.
- Only state a bonus's dollar value if it is a price on your menu.

## Quality and depth

Compact, opinionated and ethically bounded. Missing for grooming: repeat-visit economics, how many dogs fit in a day, and breed or coat-based pricing.

## Maintenance, licence and cost

MIT, free, actively maintained (v1.0.6).

## Fit for a grooming business

High. Grooming maps cleanly onto the six parts: core service, bonuses (nail grind, teeth brushing, a photo), guarantee (re-trim), a real reason to act now, a name ("Puppy's First Year"), and a payment structure (prepaid bundle or membership). Prepaid plans carry their own rules; see [gift card and auto-renewal law](../../01-marketing/legal-compliance/gift-card-and-membership-auto-renewal-law.md).

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Replace "20% off first groom" with a value-added first visit and a true cap on weekly new-client slots.
- Add one specific guarantee, for example a free re-trim if the client calls within five days.
- Build a named puppy package or prepaid bundle and test it on the next 20 enquiries.
- Announce a real price rise date and let clients book ahead at today's price.

Example prompt: "Audit my new-client offer: '$10 off your first full groom'. Average ticket $85, I can take four new dogs a week, coupon clients rarely rebook. Score the four value levers, tell me the weakest of the six offer parts, and redraft only that part with no discount and no invented scarcity."
