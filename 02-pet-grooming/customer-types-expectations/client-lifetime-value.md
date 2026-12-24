---
title: Client lifetime value by segment — a worked model with dollar math
domain: pet-grooming
type: customer-types-expectations
angle: client-lifetime-value
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [./client-segments.md, ./spend-and-frequency-data.md, ./high-value-vs-problem-clients.md, ./metrics-and-revenue-impact.md, ../recurring-revenue-programs/metrics-ltv-and-rebook-rate.md, ../recurring-revenue-programs/revenue-impact-estimate.md, ../unit-economics/fundamentals-and-key-ratios.md, ../unit-economics/break-even-and-contribution-margin.md, ../staffing-compensation/commission-rates-and-math.md, ../pricing/us-canada-price-benchmarks.md, ../no-shows-deposits/cost-of-no-shows-math.md, ../../01-marketing/, ../../03-pet-marketing/]
sourcing: mixed
last_updated: 2026-12-24
---

# Client lifetime value (LTV) by segment

The formulas and shop-wide KPIs for LTV are in [`../recurring-revenue-programs/metrics-ltv-and-rebook-rate.md`](../recurring-revenue-programs/metrics-ltv-and-rebook-rate.md). This file applies them **segment by segment**, so you can see which clients to chase, which to keep at any cost and which to stop subsidising.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The model

```
Annual revenue per client = visits per year x (base ticket + add-ons and retail per visit)
Expected years            = 1 / (1 - annual retention), capped by the pet's remaining life
Lifetime revenue          = annual revenue x expected years
Lifetime contribution     = lifetime revenue x contribution margin
```

**Inputs and where they come from**

| Input | Value used | Basis |
|---|---|---|
| Base tickets | by segment, below | Planning figures (unsourced estimates) set inside the sourced ranges in [us-canada-price-benchmarks](../pricing/us-canada-price-benchmarks.md) |
| Visits per year | by segment | Coat interval ([maintenance-schedule-by-coat](../recurring-revenue-programs/maintenance-schedule-by-coat.md)) less skipped visits; the US norm is about 4 professional visits a year, 3.2 to 4.6 by income ([APPA 2020 data in Frontiers, 2022](https://www.frontiersin.org/articles/10.3389/fvets.2022.827348/full)) |
| Retention | by segment | Unsourced estimates. No measured retention rate for grooming was found. One business blog says 60-70% of clients come back for a second visit within 12 months, but the same page also says 30-40% of new clients book a second visit, and names no source ([Dojo Business](https://dojobusiness.com/blogs/news/pet-grooming-salon-customer-retention)) |
| Life cap | 8 years (3 for seniors) | Median lifespan about 13-14 years for small dogs, 9-10 for giant ([dvm360 on a 2026 Dog Aging Project analysis](https://www.dvm360.com/view/dog-aging-project-analysis-finds-where-people-live-longer-pets-do-a-well)); a client rarely arrives as a puppy, and people move |
| Contribution margin | **39%** salon on commission; **35%** mobile with an employee | What is left of each dollar after 50% commission, payroll tax and card fees (43.5%), less about 4.5% for supplies; vans also lose about 4% to fuel (unsourced estimates; see [commission-rates-and-math](../staffing-compensation/commission-rates-and-math.md)). Rent and other fixed costs come out of this. An owner who grooms the dog herself keeps the commission share too, roughly 90% of the ticket |

No discounting is applied; with horizons this short it changes the ranking of nothing. Tips are excluded.

## LTV by segment (USD)

| Segment | Ticket + add-ons | Visits / yr | Annual revenue | Retention | Expected years | Lifetime revenue | Lifetime contribution |
|---|---|---|---|---|---|---|---|
| Mobile / convenience regular, per stop | $135 + $5 | 8 | $1,120 | 88% | 8.0 (capped; formula gives 8.3) | **$8,960** | $3,136 (35%) |
| Doodle on a 6-week schedule | $110 + $8 | 8 | $944 | 85% | 6.7 | **$6,293** | $2,454 |
| Hand-strip / show client | $160 + $0 | 4 | $640 | 90% | 8.0 (capped; formula gives 10) | **$5,120** | $1,997 |
| Small maintenance regular | $75 + $6 | 9 | $729 | 85% | 6.7 | **$4,860** | $1,895 |
| Puppy (expected value, see below) | — | — | — | — | — | **$3,911** | $1,525 |
| Cat, long-hair, on schedule | $110 + $0 | 5 | $550 | 80% | 5.0 | **$2,750** | $1,073 |
| Senior pet | $90 + $0 | 7 | $630 | 80% | 3 years (life cap) | **$1,537** | $599 |
| Double-coat seasonal | $105 + $10 | 3 | $345 | 65% | 2.9 | **$986** | $385 |
| Short-coat bath-and-nails | $50 + $4 | 5 | $270 | 70% | 3.3 | **$900** | $351 |
| Price shopper | $65 + $0 | 2 | $130 | 35% | 1.5 | **$200** | $78 |

**Checks on the arithmetic**

- Doodle: 8 x $118 = $944. $944 / (1 - 0.85) = $6,293. x 39% = $2,454.
- Small regular: 9 x $81 = $729. $729 / 0.15 = $4,860.
- Senior pet, year by year: $630 x (1 + 0.80 + 0.64) = $630 x 2.44 = $1,537.
- Puppy: three intro visits at $45 = $135 in the first months. If 60% convert to a doodle-type schedule (unsourced estimate): $135 + 0.60 x $6,293 = $3,911.
- Price shopper: $130 / 0.65 = $200.
- Mobile: $140 is a stop, not a dog. Mobile grooms averaged [$107 per pet](../../08-industry-data/trade-surveys/wagntails-mobile-economic-impact-survey-2023.md) in 2023, and [ten franchise vans](../../08-industry-data/franchises-and-chains/groombar-earthwise-pet.md) averaged about 1.3 pets a client. If all your stops are one dog, use $107: $856 a year.

## What the table says

1. **A scheduled doodle is worth about 31 price shoppers** ($6,293 / $200) and about 6 to 7 seasonal double-coat clients.
2. **Frequency and retention drive value far more than ticket size.** The $75 small regular out-earns the $105 double-coat dog five to one.
3. **A puppy is worth nearly $4,000 on the day it walks in,** even after allowing for 40% never converting. It is worth that only if your own conversion is near 60%, so track it. That is the case for a cheap, excellent intro series ([puppy-intro-program](../service-menu/puppy-intro-program.md)).
4. **Senior pets are worth serving well but not worth discounting to win;** the horizon is short.
5. **The price shopper's $78 contribution is before trouble.** One no-show that leaves a $110 slot empty costs a commission shop about $43 (unsourced estimate; method in [cost-of-no-shows-math](../no-shows-deposits/cost-of-no-shows-math.md)), more than half of it.

## Value per table hour

Lifetime dollars can mislead when a segment eats time. Divide annual revenue by annual table hours (hours are unsourced estimates):

| Segment | Hours per visit | Revenue per table hour |
|---|---|---|
| Small maintenance regular | 1.25 | $65 |
| Short-coat bath-and-nails (bather) | 0.75 | $72 |
| Mobile regular (incl. drive time) | 2.0 | $70 |
| Doodle, scheduled | 2.5 | $47 |
| Double-coat de-shed | 2.25 | $51 |
| Hand-strip | 3.0 | $53 |
| Senior pet | 1.75 | $51 |

Two lessons. Small maintenance regulars are the most efficient revenue in a salon; doodles are valuable because of loyalty and frequency, not hourly yield, so price them up until they reach at least your shop's target rate ([price-per-hour-method](../pricing/price-per-hour-method.md)). Short-coat baths look good per hour only when a bather does them in gap slots.

## Three sensitivity tests

**1. Retention.** The doodle client at different retention rates:

| Annual retention | Expected years | Lifetime revenue |
|---|---|---|
| 70% | 3.3 | $3,147 |
| 80% | 5.0 | $4,720 |
| 85% | 6.7 | $6,293 |
| 90% | 8.0 (capped) | $7,552 |

Five points of retention from 80% to 85% add $1,573 per client. On 150 such clients that is about $236,000 of lifetime revenue.

**2. Frequency.** Move a doodle from 5 visits to 8 at $118: annual revenue goes from $590 to $944, plus $354 a year, and lifetime revenue from $3,933 to $6,293 at the same retention. Frequent clients may also stay longer, which would add to this (unsourced estimate).

**3. Price.** A $7 increase on 8 visits adds $56 a year, $373 over the life. It needs no table time, so a shop on commission keeps about 43.5% ($162), and an owner-groomer nearly all.

All three tests show **revenue**. The frequency test adds $2,360 of lifetime revenue, of which a commission shop keeps about $920, and it needs three more slots a year per dog.

## What you can afford to spend to win or keep a client

Rule of thumb (unsourced estimate): spend up to 10-15% of lifetime contribution to acquire, and more to save one about to leave. The limits below rest on guessed retention, so do not spend up to them yet. Start with a small test budget you can afford to lose, and stop if your own records do not show new clients coming back.

| Segment | Lifetime contribution | Acquire up to | Worth doing to keep them |
|---|---|---|---|
| Scheduled doodle | $2,454 | $245-$370 | A free re-do, a courtesy call, a priority holiday slot |
| Small regular | $1,895 | $190-$285 | Same |
| Puppy | $1,525 | $150-$230 | A near-cost intro series |
| Seasonal double coat | $385 | $40-$60 | A prepaid de-shed series to lift frequency |
| Price shopper | $78 | $0-$10 | Nothing; no first-visit discount |

How to spend acquisition money is a marketing question: [`../../03-pet-marketing/`](../../03-pet-marketing/).

## Valuing your whole book

Illustrative salon with 300 active clients and 1,715 visits a year. That is more than one groomer can do at 1,440 a year, so it needs a second groomer at least part-time:

| Segment | Clients | Annual revenue each | Annual revenue | Share |
|---|---|---|---|---|
| Small regulars | 90 | $729 | $65,610 | 43% |
| Doodles on schedule | 45 | $944 | $42,480 | 28% |
| Senior pets | 20 | $630 | $12,600 | 8% |
| Double-coat seasonal | 50 | $345 | $17,250 | 11% |
| Short-coat | 40 | $270 | $10,800 | 7% |
| Price shoppers / one-offs | 55 | $65 (one visit) | $3,575 | 2% |
| **Total** | **300** | | **$152,315** | |

45% of the clients (the first two rows) produce 71% of revenue. The 55 one-off clients produce 2% and take 55 prime slots a year. A repeating client list is also part of what a buyer looks at ([`../buying-selling-valuation/`](../buying-selling-valuation/client-list-and-goodwill.md)).

## How a groomer makes money with this

1. **Build this table with your numbers.** Export 12 months of appointments, tag by segment ([client-segments](./client-segments.md)), and compute visits, revenue and retention for each. Two hours of work.
2. **Rank your save list by lifetime contribution.** When a scheduled regular misses a cycle, call that day: $1,900 to $2,500 of lifetime contribution is at stake.
3. **Move frequency before price.** Pick the 30 coat-need clients furthest below their interval and offer a standing slot, with the frequency price only if you have empty slots (5% off at most if groomers are paid commission; up to 10% only if you groom the dogs yourself and have empty slots; [pricing-the-frequency-discount](../recurring-revenue-programs/pricing-the-frequency-discount.md)).
4. **Fund the puppy intro series as acquisition,** not as a profit line. Book a puppy only after its vet gives the go-ahead.
5. **Stop discounting first visits.** A discount is most likely to attract the segment with the lowest value in the table (unsourced estimate).
6. **Raise doodle and large-dog prices in small steps** toward the revenue per table hour of your small-dog regulars. Closing the whole gap in the table ($47 to $65) is a rise of about 38%, too much at once. Give 30 to 60 days' notice each time and count who leaves before the next step.
