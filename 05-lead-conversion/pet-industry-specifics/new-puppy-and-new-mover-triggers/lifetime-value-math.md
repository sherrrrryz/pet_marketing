---
title: Lifetime value math for puppy, mover and other trigger leads
domain: lead-conversion
layer: pet-industry-specifics
type: new-puppy-and-new-mover-triggers
angle: lifetime-value-math
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, scripts-and-offers.md, ../first-visit-to-standing-appointment/revenue-math.md, ../groomer-dollar-math/value-of-a-lead.md, ../../../03-pet-marketing/rebooking-and-retention/_overview.md, ../../../01-marketing/_taxonomy.md]
builds_on: [../../general/first-time-offers-and-risk-reversal/offer-math.md, ../../general/lead-sources-and-intent/benchmarks.md, ../../general/funnel-metrics-and-benchmarks/cost-per-booked-appointment.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Lifetime value math for trigger leads

How much is a puppy lead worth compared with an ordinary inquiry, and how much can you give away to win one? This file shows the arithmetic. The general offer math is in [first-time-offers-and-risk-reversal/offer-math.md](../../general/first-time-offers-and-risk-reversal/offer-math.md); the full unit economics of a grooming lead are in [groomer-dollar-math/value-of-a-lead.md](../groomer-dollar-math/value-of-a-lead.md). Every input below is marked; replace them with your own.

## The formula

```
Annual revenue per dog   = ticket × (52 ÷ weeks between visits)
Expected years as client = 1 ÷ (1 − annual retention rate), capped at the dog's remaining life
Lifetime revenue         = annual revenue × expected years
Lifetime contribution    = lifetime revenue × contribution margin
```

**Assumptions used here (all unsourced estimates unless linked):**

- Salon full-groom ticket: $85. Mobile: $125. (For reference, Thumbtack reports a national typical range of $95 to $160 for dog grooming, low $66, high $236: [Thumbtack, updated October 2026](https://thumbtack.com/p/dog-grooming-prices).)
- Contribution margin: 42% of ticket after groomer pay at 50% commission and about 8% supplies and card fees, as in the [canonical salon model](../groomer-dollar-math/fundamentals.md). A solo owner-groomer who does the work keeps more; use your own figure.
- No price increases, no tips, no retail, no add-ons, no referrals. All of these raise the true number.

## Three lead types compared

| | Puppy (curly or doodle coat) | New mover (adult dog, existing habit) | Ordinary one-off inquiry |
|---|---|---|---|
| Cycle | 6 weeks | 8 weeks | 10 weeks |
| Visits per year | 52 ÷ 6 = 8.67 | 52 ÷ 8 = 6.5 | 52 ÷ 10 = 5.2 |
| Annual revenue at $85 | $737 | $553 | $442 |
| Annual retention (assumed) | 80% | 65% | 60% |
| Expected years | 1 ÷ 0.20 = 5.0 | 1 ÷ 0.35 = 2.86 | 1 ÷ 0.40 = 2.5 |
| **Lifetime revenue** | **$3,683** | **$1,579** | **$1,105** |
| Lifetime contribution at 42% | $1,547 | $663 | $464 |

These columns value a dog that **settles into that cycle**, not the average first-timer. The average kept salon client, including those who never return, is worth $366 in year one and $795 over three years ([value of a lead](../groomer-dollar-math/value-of-a-lead.md)).

Why the retention assumptions differ:

- **Puppy:** the owner formed the habit with you, the dog knows your table, and there is no previous groomer to go back to. A puppy can physically remain a client for 10 years or more, so 5 expected years is conservative.
- **Mover:** good habits, but renters make up 61% of all moves ([HousingWire, citing Point2Homes' analysis of Census data](https://www.housingwire.com/articles/american-mobility-decline/)), and a household that moved once is more likely to move again.
- **One-off inquiry:** no trigger, weaker commitment, longer cycle.

The puppy is worth about **3.3 times** the ordinary inquiry ($3,683 ÷ $1,105) before counting referrals. For a mobile groomer at $125 the same puppy is $1,083 a year and $5,417 over five years.

## Sensitivity: the two inputs that matter

Lifetime revenue of one salon dog at $85, by cycle and retention:

| Annual retention | 4-week cycle ($1,105/yr) | 6-week ($737/yr) | 8-week ($553/yr) | 10-week ($442/yr) |
|---|---|---|---|---|
| 50% (2.0 yrs) | $2,210 | $1,473 | $1,105 | $884 |
| 65% (2.86 yrs) | $3,157 | $2,105 | $1,579 | $1,263 |
| 80% (5.0 yrs) | $5,525 | $3,683 | $2,763 | $2,210 |
| 90% (10 yrs) | $11,050 | $7,367 | $5,525 | $4,420 |

Two readings:

1. Moving a dog from a 10-week to a 6-week cycle is worth the same as raising retention from 65% to 80%. The cycle is set on visit one; see [first-visit-to-standing-appointment/revenue-math.md](../first-visit-to-standing-appointment/revenue-math.md).
2. Retention above 80% is where grooming businesses become valuable. That is the subject of [rebooking-and-retention](../../../03-pet-marketing/rebooking-and-retention/_overview.md), not this domain.

## What a puppy intro costs you

A 45-minute puppy intro at $45:

- Groomer pay at 50%: $22.50. Supplies: about $3. Contribution: about $19.50.
- If the same 45 minutes could have held part of an $85 full groom, the opportunity cost is roughly half a groom's contribution: 0.5 × $85 × 42% = about $18. So the intro is close to break-even on a full book and a small profit on a soft day.

What it buys: if 70% of puppies who do an intro go on to become full-groom clients (unsourced estimate), each intro is worth 0.70 × $1,547 = **$1,083** in expected lifetime contribution. Even a **free** intro (cost about $25 in pay and supplies, up to about $45 with opportunity cost) pays back more than 20 times over, if that 70% holds and those puppies would not have come to you anyway. Charging $45 is still the better choice: owners turn up for visits they have paid for, and you are not training the client to expect free work.

## What you can spend to win a mover

Test: 200 new-mover postcards a month.

| Step | Assumption | Result |
|---|---|---|
| Cards mailed | 200 at about $1.00 printed, addressed and posted (unsourced estimate) | $200 |
| Households with a dog | 38% ([Census housing survey, 2021](../../../08-industry-data/pet-population-and-breeds/census-american-housing-survey-pets.md)) | 76 |
| Of those, use a professional groomer | 36% of dog owners use one regularly ([Consumer Reports and NORC, 2022](../../../08-industry-data/pet-owner-demographics/consumer-reports-norc-2022-grooming.md)) | about 27 |
| Become clients | 7% of those 27 (unsourced estimate) | about 1.9 |
| Offer cost | $15 off second groom × 1.9 | $29 |
| **Cost per new client** | ($200 + $29) ÷ 1.9 | **about $120** |
| Year-one contribution per client | $553 × 42% | $232 |
| Lifetime contribution per client | from the table above | $663 |

Return: 1.9 × $663 = about $1,260 lifetime contribution on $229, about 5.5 to 1. Year one alone returns 1.9 × $232 = $441, about 1.9 to 1. This assumes everyone stays; if only 55% do, halve it, and year one only about covers the cards. The $120 is also above the $77 ceiling below, so treat mail as a test, not a staple. The $663 counts only clients who settle into the cycle. An average kept client brings about $153 of margin in year one ([standard assumptions](../../general/funnel-metrics-and-benchmarks/standard-assumptions.md)), so stop if you need more than about 140 cards per client ($153, less the $15 offer, at $1 a card). The 7% figure is the weakest input; mail only while you have open slots, cap the test at three months, and replace it with your count. Mail mechanics are under `direct-mail-and-print` in the [03 taxonomy](../../../03-pet-marketing/_taxonomy.md).

## A ceiling for any trigger offer

A workable rule (unsourced estimate): spend no more than **one third of year-one contribution** to acquire a client, counting both marketing cost and the offer. This is a cautious target. The break-even ceiling is the full year-one margin ([value of a lead](../groomer-dollar-math/value-of-a-lead.md)).

| Lead type | Year-one contribution | Ceiling |
|---|---|---|
| Puppy on 6-week cycle | $737 × 42% = $310 | about $103 |
| Mover on 8-week cycle | $232 | about $77 |
| Ordinary inquiry on 10-week cycle | $442 × 42% = $186 | about $62 |

This is why a free nail grind on two visits (a few dollars each) is easy to justify for a mover, and why 50% off a first groom ($42.50 given away, plus the marketing that produced the lead) is near the ceiling for an ordinary inquiry.

## What the math leaves out

- **Multi-dog households.** A second dog doubles everything at no extra acquisition cost.
- **Referrals.** New puppy owners talk to other new puppy owners at class and the park.
- **Capacity.** If your book is full, a new client displaces another; the gain is the difference in value between them. On a full book, prefer puppies and short-cycle coats and raise prices ([waitlists-and-full-book/capacity-signals-to-raise-price.md](../../general/waitlists-and-full-book/capacity-signals-to-raise-price.md)).
- **Effort.** Puppies take patience in the first three visits. Price the intro so it covers its time.

## How a groomer makes money with this

- Put your own ticket, cycle and retention into the formula and write the lifetime value of a puppy, a mover and an ordinary inquiry on a card by the phone. It changes how a missed puppy call feels.
- Set an acquisition ceiling per trigger (one third of year-one contribution) and check every offer against it.
- Charge for puppy intros; the math works even when they are free, but paid intros show up.
- If you test mover mail, count clients gained, not calls, and stop if you are above about 140 cards per client after three months.
- When the book is full, give the scarce new-client slots to the highest-value triggers first.
