---
title: AI pricing and quoting by business type — salon, mobile, home-based, multi-location
domain: ai
type: ai-dynamic-pricing-and-quoting
angle: by-business-type
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [_overview.md, playbook.md, price-increase-modeling.md, peak-and-off-peak-pricing.md, instant-quote-tools.md, ../mobile-route-optimization/_overview.md, ../ai-multi-location-and-franchise-ops/_overview.md, ../../../02-pet-grooming/pricing/pricing-by-business-type.md, ../../../02-pet-grooming/pricing/mobile-and-house-call-pricing.md, ../../../02-pet-grooming/unit-economics/home-based-solo-pnl-model.md, ../../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md, ../../../05-lead-conversion/pet-industry-specifics/mobile-groomer-lead-conversion/, ../../../02-pet-grooming/home-based-grooming/pricing-and-positioning.md, ../../../02-pet-grooming/mobile-grooming-operations/pricing-premium-and-minimums.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# AI pricing and quoting by business type

The same four jobs (analyse, quote, time-based rates, annual increase) matter in different proportions depending on how you operate. Trade-side pricing differences are in [../../../02-pet-grooming/pricing/pricing-by-business-type.md](../../../02-pet-grooming/pricing/pricing-by-business-type.md). All dollar figures below are worked examples on stated assumptions, not benchmarks.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Summary

| | Home-based solo | Solo mobile van | Independent salon (2-5 groomers) | Multi-location / franchise |
|---|---|---|---|---|
| Biggest pricing leak | Legacy prices for long-time clients | Drive time not priced | Doodles and matting underpriced; inconsistent quotes | Price drift between locations; no local adjustment |
| First AI job | Underpriced-dog list | Revenue per hour including drive time | Revenue per groomer-hour by segment | Cross-location price and yield comparison |
| Quote delivery | Saved replies | Saved replies + zone check | Internal quote assistant; calculator form | Software rules + agents |
| Time-based pricing | Usually skip | Zone-day and out-of-zone | Weekday rate | Per-location peaks, centrally approved |
| Tools needed | One LLM subscription | LLM + routing in your software | LLM + software price rules + form | BI or LLM on pooled exports |
| Hours to set up | 3-4 | 5-6 | About 10 | 20-40 plus rollout |
| Example annual owner gain (low end: 3% of grooms lost) | About $4,800-$7,400 | About $14,000-$19,000 | About $15,000-$22,000 | Per location, similar to salon, plus consistency |

## Home-based solo (5 dogs a day, $70 average, about $87,500 a year)

**What matters.** You are the capacity. With 1,250 grooms a year, each $1 of average price is $1,250. Your book is probably full of clients who started years ago at prices you never caught up.

**Do:**

1. Run prompts 1 and 2 in [pricing-analysis-prompts.md](pricing-analysis-prompts.md). With a small book, look at individual dogs more than segments; 15 poodles is too few for an average.
2. Compute break-even loss: for a $5 increase on a $70 ticket with $6 variable cost it is 7% ([price-increase-modeling.md](price-increase-modeling.md)). I found no data on how many grooming clients leave after a $5 step, but with a waitlist you can refill the few who do.
3. Write the quote sheet and three saved replies. Skip the form and the agents.
4. Use the AI to draft the notice and the hard-conversation replies; that is where solo owners stall.

**Skip:** peak pricing, calculator forms, any paid pricing feature.

**Math.** $5 across 1,250 grooms = $6,250 a year gross, about $6,060 after card fees. Correcting 15 legacy dogs by a further $8 at 8 visits a year adds $960. Charging a $15 overdue-coat fee twice a month adds $360. Total about $7,400 for three to four hours of work if nobody leaves, about $4,800 if 3% of grooms are lost and not refilled.

**Watch.** Home-based clients often feel like friends. Give 30 days' notice in writing; do not announce it at pickup.

## Solo mobile van (6 dogs a day, $110 average, about $165,000 a year)

**What matters.** Your scarce resource is the day, and driving consumes it. The right yield figure is revenue per hour of the whole stop: drive time to the house plus setup plus groom.

**Do:**

1. Add a column to the export for drive minutes per stop (from your routing tool or a ZIP-to-ZIP estimate) and ask the AI for revenue per total hour by ZIP code and by day:

```
Add drive_minutes to duration for each appointment. Show revenue per total
hour by ZIP and by day of week, with row counts. Which ZIPs fall more than
20% below my overall figure? For each, what per-stop travel fee would bring
it to the overall figure? Which ZIPs are served on more than two different
weekdays?
```

2. Turn the answer into zone days and a published out-of-zone fee ([peak-and-off-peak-pricing.md](peak-and-off-peak-pricing.md); zone design in [../mobile-route-optimization/_overview.md](../mobile-route-optimization/_overview.md)).
3. Quote with a zone check first. The reply template gains one line: "We are in [your area] on Tuesdays and Thursdays."
4. Model the annual increase. At $110 and about $12 variable cost, a 10% increase breaks even at 9.8% client loss.
5. Price the second dog honestly. A multi-pet discount makes sense in mobile because the second dog has no drive time; ask the AI what discount keeps the second dog at your target hourly figure.

**Math.** 10% increase: about $16,000 a year at no loss, about $11,100 at 3% loss. Zone-day and out-of-zone fees: about $240 a month. Together, $14,000 to $19,000 a year before paying yourself. Dropping the worst ZIP and refilling with a closer client saves roughly 30 minutes a day, which at $1.38 a minute is about $41 of capacity per day if you can use it for a seventh dog on some days.

**Watch.** A fuel fee that every client pays is part of the price; in California it must be inside the listed price ([fairness-and-customer-backlash.md](fairness-and-customer-backlash.md)).

## Independent salon (3 groomers, about $35,000 a month)

**What matters.** Segment mispricing, quote consistency across staff, and commission. With 50% commission, half of every price increase goes to groomers, which helps retention but halves the owner's gain; model the owner's share, not gross.

**Do:** the full [playbook.md](playbook.md). Priorities:

1. Revenue per groomer-hour by segment, and by groomer. A by-groomer view often shows one groomer taking 30% longer on the same breeds; that is a training or scheduling matter, not a price one. Link: [../ai-staff-training-and-sops/_overview.md](../ai-staff-training-and-sops/_overview.md).
2. Targeted increase: about $3,060 a month gross in the worked example, $1,530 to the owner.
3. Surcharge consistency: about $360 a month.
4. Internal quote assistant so the bather answering the phone gives the same range as you would.
5. One time-based rate at most: weekday rate or prebook priority.

**Math.** Owner's share after 50% commission, annual: targeted increase $18,360 if nobody leaves, about $12,000 if 3% of grooms are lost; surcharges $2,160; legacy prices $1,000. Roughly $15,000 to $22,000 on the stated assumptions, less payroll taxes and card fees. A Saturday rate ([peak-and-off-peak-pricing.md](peak-and-off-peak-pricing.md)) is another way of taking part of the same increase, so it is not added. Quote speed is not counted either.

**Watch.** Desk discounting. If the person at checkout can change a price without a reason code, your new matrix will erode within a quarter. Ask the AI each month for discounts and overrides by staff member.

## Multi-location or franchise (4+ locations)

**What matters.** Consistency and local fit at once. Clients compare locations; franchise agreements may fix or cap prices; and a real difference in rent and wages between a downtown and a suburban unit justifies different base prices.

**Do:**

1. Pool exports with a `location` column. Ask for the same segment table per location and a variance report:

```
For each service x size band x coat group, show average price charged and
revenue per groomer-hour by location, the spread between highest and lowest
location, and the share of appointments with a manual price override, by
location and staff member. Rank cells by annual dollars lost if every
location below the median moved to the median.
```

2. Set a brand matrix with a published location tier (for example Tier A +8%, Tier B base). A tier is explainable; ad hoc local prices are not.
3. Lock price entry. Overrides need a reason code. Review override rates monthly.
4. One quoting rule set for every channel: booking flow, chat agent, phone agent, call centre. Version it and date it.
5. Test before rolling out: change one location's prices 60 days before the others and compare lapse against a matched location. With several locations you can run a real test, which single shops cannot.
6. Have counsel review anything that personalises price, particularly with locations in New York.

**Math.** If the lowest-priced of five similar locations is 6% under the median on $420,000 of revenue, moving it to the median is about $25,000 a year gross at that one unit, about half of it kept after commission, if clients stay.

**Watch.** Franchisees who set their own prices and share data or a common pricing tool raise competition-law questions that are beyond this file; ask a lawyer before sharing price recommendations across independently owned units. Multi-location operations: [../ai-multi-location-and-franchise-ops/_overview.md](../ai-multi-location-and-franchise-ops/_overview.md).

## Where AI pricing is not worth it

- A new business under six months old with open capacity. Fill the book first.
- A solo with fewer than about 300 appointments of history. Use the price-per-hour method by hand.
- Any business whose software cannot export appointments with prices. Fix the data first: [../../data-and-integrations/_overview.md](../../data-and-integrations/_overview.md).
- Anyone hoping the AI will tell them "the right price". It will give a number, and the number will be a guess.

Trade detail by model: [home-based pricing and positioning](../../../02-pet-grooming/home-based-grooming/pricing-and-positioning.md) and [mobile premium and minimums](../../../02-pet-grooming/mobile-grooming-operations/pricing-premium-and-minimums.md).

## How a groomer makes money with this

- Home-based: find the 15 legacy-price dogs and take a $5 general step. About $4,800 to $7,400 a year.
- Mobile: price drive time through zone days and an out-of-zone fee, then take the annual increase. About $14,000 to $19,000 a year.
- Salon: reprice by coat type, enforce surcharges, standardise quotes. About $15,000 to $22,000 a year to the owner on the stated assumptions.
- Multi-location: bring low locations to the median and lock overrides before doing anything clever.
- In every case the first analysis takes an afternoon; do it before buying any tool.
