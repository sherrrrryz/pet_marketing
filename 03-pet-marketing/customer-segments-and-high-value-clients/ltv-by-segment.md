---
title: Value by Segment - Three-Year Value, Revenue per Hour and What You Can Pay to Acquire
domain: pet-marketing
type: customer-segments-and-high-value-clients
angle: ltv-by-segment
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, segment-profiles.md, ideal-client-profile.md, revenue-impact.md, ../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md, ../paid-ads-for-groomers/_overview.md, ../../02-pet-grooming/customer-types-expectations/client-lifetime-value.md, ../../02-pet-grooming/recurring-revenue-programs/metrics-ltv-and-rebook-rate.md, ../../01-marketing/customer-lifetime-value-unit-economics/clv-calculation.md, ../../01-marketing/customer-lifetime-value-unit-economics/allowable-acquisition-cost.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Value by Segment

Lifetime value formulas are in [01-marketing clv-calculation](../../01-marketing/customer-lifetime-value-unit-economics/clv-calculation.md). A per-pet lifetime table for ten grooming segments, with sensitivity tests, is in [02-pet-grooming client-lifetime-value](../../02-pet-grooming/customer-types-expectations/client-lifetime-value.md). This file does not repeat that table. It answers three marketing questions the lifetime table does not:

1. What is a new client in each segment worth over a planning horizon a small business can trust (three years)?
2. Which segments are worth more **per hour**, which is what matters once the book is full?
3. How much can you spend to acquire one?

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Method

```
Revenue per visit     = base ticket + average add-ons
Annual revenue        = revenue per visit x visits per year
Three-year revenue    = annual revenue x (1 + r + r^2)      r = annual retention
Revenue per hour      = revenue per visit / hours occupied (mobile: include drive time)
Contribution          = revenue x 45% (salon with employed groomers) or 40% (mobile)
Acquisition ceiling   = one third of first-year contribution
```

Three years, not lifetime, because retention guesses compound: at 85% retention the lifetime formula counts revenue more than a decade out. The acquisition ceiling of one third of first-year contribution means a new client pays back the marketing in about four months of visits and leaves two thirds of year one, plus all later years, as margin (unsourced working rule; the general method is in [01-marketing allowable-acquisition-cost](../../01-marketing/customer-lifetime-value-unit-economics/allowable-acquisition-cost.md)).

**Every input below is an unsourced planning estimate** unless linked. Anchors: median advertised full-groom prices of $65.50 small and $95 large ([Groomer Locator, December 2026](https://groomerlocator.com/prices/)); $77 medium and $120 giant (Bark, 2025, method not stated, via [MoeGo](https://www.moego.pet/blog/how-much-is-dog-grooming)); mobile grooming from about $89 to $130 and up (same MoeGo page); cat grooming $97 to $165 ([Thumbtack, October 2026](https://www.thumbtack.com/p/cat-grooming-prices)); an average dog owner making about four professional visits a year ([Frontiers, 2022, on APPA data](https://www.frontiersin.org/articles/10.3389/fvets.2022.827348/full)). No vendor or trade body publishes retention by segment; the retention column is judgment. Replace every figure with your own.

## Inputs

| Segment | Revenue per visit | Visits / yr | Hours / visit | Retention |
|---|---|---|---|---|
| A. Small haircut regular | $70 + $6 = $76 | 9 | 1.25 | 85% |
| B. Doodle, scheduled (6-week) | $125 + $8 = $133 | 8 | 2.5 | 85% |
| C. Doodle, reactive | $125 + $20 matting = $145 | 3 | 3.0 | 55% |
| D. Double-coat de-shed | $95 + $10 = $105 | 4 | 2.0 | 65% |
| E. Short-coat bath and nails | $50 + $5 = $55 | 5 | 0.75 | 70% |
| F. Senior small dog, comfort groom | $85 | 8 | 1.5 | 75% |
| G. Two-dog household (two small regulars, same visit) | $152 | 9 | 2.5 | 88% |
| H. Long-hair cat, scheduled | $110 | 5 | 1.25 | 80% |
| I. Giant coated dog | $140 + $10 = $150 | 5 | 3.0 | 75% |
| J. Price shopper | $65 | 2 | 1.5 | 35% |
| K. Mobile regular | $140 + $5 = $145 | 8 | 2.0 incl. 0.5 drive | 88% |

## Results

| Segment | Annual revenue | Three-year revenue | Revenue / hour | Three-year contribution | Acquisition ceiling |
|---|---|---|---|---|---|
| G. Two-dog household | $1,368 | $3,631 | $61 | $1,634 | $205 |
| K. Mobile regular | $1,160 | $3,079 | $73 | $1,232 (40%) | $155 |
| B. Doodle, scheduled | $1,064 | $2,737 | $53 | $1,232 | $160 |
| A. Small haircut regular | $684 | $1,760 | $61 | $792 | $103 |
| I. Giant coated dog | $750 | $1,734 | $50 | $780 | $113 |
| F. Senior small dog | $680 | $1,573 | $57 | $708 | $102 |
| H. Long-hair cat | $550 | $1,342 | $88 | $604 | $83 |
| D. Double-coat de-shed | $420 | $870 | $53 | $392 | $63 |
| C. Doodle, reactive | $435 | $806 | $48 | $363 | $65 |
| E. Short-coat bath and nails | $275 | $602 | $73 | $271 | $41 |
| J. Price shopper | $130 | $191 | $43 | $86 | $20 |

**Arithmetic checks**

- A: 9 x $76 = $684. Factor at 85% = 1 + 0.85 + 0.7225 = 2.5725. $684 x 2.5725 = $1,760. x 45% = $792. Ceiling: $684 x 45% / 3 = $103.
- B: 8 x $133 = $1,064. x 2.5725 = $2,737. $133 / 2.5 h = $53.
- C: 3 x $145 = $435. Factor at 55% = 1 + 0.55 + 0.3025 = 1.8525. $435 x 1.8525 = $806.
- G: 9 x $152 = $1,368. Factor at 88% = 1 + 0.88 + 0.7744 = 2.6544. $1,368 x 2.6544 = $3,631.
- H: 5 x $110 = $550. Factor at 80% = 2.44. $550 x 2.44 = $1,342. $110 / 1.25 h = $88.
- J: 2 x $65 = $130. Factor at 35% = 1.4725. $130 x 1.4725 = $191.
- K: 8 x $145 = $1,160. x 2.6544 = $3,079. x 40% = $1,232.

A solo owner-operator keeps the labor share as well, so contribution is nearer 85 to 90% of revenue and the ceilings roughly double. Use the lower figures anyway; your time has a price.

### These values are for clients who stay

The table follows a client who becomes a regular. The shared [LTV reference](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md) values a brand-new client, and assumes only 55% of new salon clients return for a second visit. It also uses 75% yearly retention for the average salon client, and an 85% margin for a mobile owner-operator against the 40% used here for a paid groomer.

So for cold leads, use a lower ceiling. First-year visits become 1 + 0.55 x (visits - 1):

| Segment | Ceiling if they stay | Ceiling for a new lead at 55% |
|---|---|---|
| Two-dog household | $205 | $123 |
| Doodle, scheduled | $160 | $97 |
| Small haircut regular | $103 | $62 |
| Long-hair cat | $83 | $53 |
| Price shopper | $20 | $15 |

The $62 for a small regular sits inside the reference file's $50 to $75 salon ceiling. Use the higher column only for referrals and second pets, who are more likely to return.

## What the table says for marketing

**1. One scheduled doodle is worth about fourteen price shoppers** over three years ($2,737 / $191), and one reactive doodle is worth under a third of a scheduled one. The breed is not the segment. The schedule is.

**2. The household is the unit.** The two-dog household tops the table without any change in price or skill. Its acquisition ceiling ($205) is double a single small dog's, so a referral reward or ad spend that looks expensive for one dog is cheap for a household ([multi-pet-and-cat-households.md](multi-pet-and-cat-households.md)).

**3. Two rankings, two situations.**

| If your book is... | Rank segments by | Top of the list |
|---|---|---|
| Not full (open slots most weeks) | Annual revenue per client | Two-dog households, mobile regulars, scheduled doodles |
| Full (waitlist, booked 3+ weeks out) | Revenue per hour | Cats, short-coat baths (bather), mobile regulars, small regulars, two-dog households |

A groomer with empty slots should chase doodles. A groomer with a waitlist should raise doodle prices until they reach $61 an hour ($152 for a 2.5-hour groom) or replace doodle hours with small dogs.

**4. Cats and short-coat baths top the hourly ranking for different reasons.** Cats do so on price and need a trained groomer and a quiet block. Baths do so on speed and only when a bather, not your senior stylist, does them. Neither fills a book alone: at 3.75 hours a year, it takes five bath clients to fill the time of one scheduled doodle.

**5. Giant dogs and reactive doodles are priced wrong almost everywhere.** Both sit at or under $50 an hour. To reach $61, the giant dog needs to be $183 per visit and the reactive doodle reset $183. If that feels unchargeable, that is the market telling you to limit the segment ([pruning-the-book.md](pruning-the-book.md)).

**6. Price shoppers cannot bear any acquisition cost.** A $20 ceiling is below the cost of a single click-to-call in many markets (cost-per-lead benchmarks are in [paid-ads-for-groomers](../paid-ads-for-groomers/_overview.md)), and below the value of the usual "$15 off your first groom" coupon once redeemed by someone who never returns. Do not run offers that select for them ([grooming-offers discount-discipline](../grooming-offers/discount-discipline.md)).

## Matching acquisition spend to segment

| Channel or tactic | Typical cost per new client (unsourced estimate) | Fits segments with ceiling above |
|---|---|---|
| Referral reward ($20 credit to each side) | $40 | All except E and J |
| Breeder or vet partnership (printed sheets, vouchers for their clients; nothing for vets or their staff) | $15 to $40 | All; best for B and puppies |
| Google Business Profile, organic | Near zero cash, time only | All |
| Google or Meta ads (cold leads, so use the lower ceilings) | $40 to $120 | G ($123), B ($97) and K (about $94); A, F and I only if a new client costs you under about $60 |
| Deep first-visit discount (40 to 50% off) | $30 to $60 of margin plus a poor-fit client | None reliably |

Measured costs per channel are in [marketing-metrics-and-benchmarks](../marketing-metrics-and-benchmarks/benchmarks.md). The practical rule: paid advertising only makes sense when the ad, the landing page and the phone script are aimed at segments B, G or K, or at A, F or I when leads are cheap. An ad that says "dog grooming, 20% off" buys segment J at segment B prices.

## Build your own table in an hour

1. Export 12 months of appointments: client, pet, breed, date, service, price, duration.
2. Tag each pet with a segment (the tags in [fundamentals.md](fundamentals.md)).
3. Per segment compute: average revenue per visit, average visits per pet, average duration. Annual revenue and revenue per hour follow.
4. Retention: of pets with a visit 13 to 24 months ago, what share had a visit in the last 12 months? Compute per segment if you have at least 30 pets in it; otherwise use the shop-wide figure.
5. Rank by revenue per hour and by annual revenue. Circle any segment more than 20% below the shop average on revenue per hour: that is a pricing task. Circle the top two on the ranking that fits your situation: that is the marketing target.

Any spreadsheet can do this; an AI assistant can do steps 2 to 4 from the export once you have removed names, phone numbers and addresses ([04-ai ai-pet-owner-behavior-data](../../04-ai/ai-x-pet-marketing/ai-pet-owner-behavior-data/_overview.md)).

## How a groomer makes money with this

1. Build the table from your own data and post the revenue-per-hour ranking where you take bookings.
2. Set a price floor: no recurring service under your target revenue per hour. Reprice giant dogs and reset grooms to that floor first, with 30 to 60 days' notice.
3. Set a per-segment acquisition ceiling and check every offer and ad against it. Stop any promotion whose cost per new client exceeds the ceiling of the segment it attracts.
4. If the book has open slots, aim referral rewards and partnerships at two-dog households and doodle puppies.
5. If the book is full, fill each cancellation from the waitlist with the highest revenue-per-hour segment, not the first caller ([inquiry-and-phone-conversion waitlist-management](../inquiry-and-phone-conversion/waitlist-management.md)).
