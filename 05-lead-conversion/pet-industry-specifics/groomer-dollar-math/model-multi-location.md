---
title: Worked model — four-location grooming chain
domain: lead-conversion
layer: pet-industry-specifics
type: groomer-dollar-math
angle: model-multi-location
applies_to: [multi-location]
revenue_lever: acquisition
related: [fundamentals.md, sensitivity-table.md, cost-of-a-missed-call.md, ../multi-location-grooming-lead-handling/_overview.md, ../multi-location-grooming-lead-handling/central-vs-local-booking.md, ../multi-location-grooming-lead-handling/scorecards-by-location.md, ../grooming-funnel-benchmarks/by-business-type.md]
builds_on: [../../general/funnel-metrics-and-benchmarks/revenue-impact.md, ../../general/speed-to-lead/revenue-impact.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Worked model: four-location chain

Four storefront salons under one brand, about four groomers each, a front desk at each site for part of the day and no central call handling. Method is in [fundamentals.md](fundamentals.md), building on Layer 1 [funnel revenue impact](../../general/funnel-metrics-and-benchmarks/revenue-impact.md) and [speed-to-lead revenue impact](../../general/speed-to-lead/revenue-impact.md). **Every input is an `(unsourced estimate)`.** How to organise call routing and central booking is in [multi-location lead handling](../multi-location-grooming-lead-handling/_overview.md); this file is the arithmetic.

## Inputs (whole chain)

| Input | Value | Comment |
|---|---|---|
| New-client leads per month | 440 | 110 per location; 300 calls, 140 digital |
| Calls answered live | 75% | Front desk most hours |
| Missed new-client calls later reached | 25% | Callbacks are nobody's job |
| Digital leads reached | 75% | Web forms and DMs go to a shared inbox |
| Book rate of reached leads | 55% | Staff vary; more ad-driven leads |
| Show rate, first visit | 85% | Deposit policy unevenly applied |
| Average ticket | $82 | |
| First-timers who become regulars | 50% | Less personal than an owner-run shop |
| Visits per year, regular | 6.5 | |
| Annual retention of regulars | 70% | |
| Contribution margin | 40% | |
| Share of all calls that are new clients | 25% | |

## The funnel, one month

| Step | Arithmetic | Result |
|---|---|---|
| Calls answered live | 300 × 0.75 | 225 |
| Missed, later reached | 75 × 0.25 | 18.8 |
| Missed, never reached | 75 − 18.8 | **56.3** |
| Digital reached | 140 × 0.75 | 105 |
| Digital never reached | 140 − 105 | 35 |
| Total reached | 225 + 18.8 + 105 | 348.8 |
| Booked | 348.8 × 0.55 | 191.8 |
| Kept | 191.8 × 0.85 | **163.0** |
| Lead-to-kept | 163 ÷ 440 | **37.1%** |
| Become regulars | 163 × 0.50 | 81.5 |

Ninety-one leads a month (56 calls and 35 messages) never get a conversation. That is nearly a whole location's lead flow.

## Value of a new client

| Horizon | Arithmetic | Result |
|---|---|---|
| First visit | | $82 |
| Year one | $82 × (1 + 0.50 × 5.5) | $307.50 |
| Years two and three | 0.50 × $82 × 6.5 × (0.70 + 0.49) | $317.14 |
| **Three years** | | **$625** |
| Three-year margin | × 0.40 | $250 |

## The headline numbers

| Number | Arithmetic | Result |
|---|---|---|
| Value of a lead, three-year revenue | 0.371 × $625 | **$231** |
| Value of a lead, year-one revenue | 0.371 × $307.50 | $114 |
| Value of a lead, three-year margin | $231 × 0.40 | $93 |
| Cost of a missed new-client call | 0.75 × 0.55 × 0.85 × $625 | **$219** |
| Cost of any missed call | $219 × 0.25 | $55 |
| Three-year revenue lost to unreached calls, per month | 56.3 × 0.55 × 0.85 × $625 | $16,426 |
| Year-one revenue created by one month of leads | 163 × $307.50 | $50,135 |
| Three-year revenue created by one month of leads | 163 × $625 | $101,840 |

## What +10 points of lead-to-kept is worth

From 37.1% to 47.1% is 44 more kept new clients a month across the chain.

| | Arithmetic | Result |
|---|---|---|
| Year-one revenue, twelve months of leads | 44 × $307.50 × 12 | **$162,360** |
| Three-year revenue, twelve months of leads | 44 × $625 × 12 | $329,807 |
| Year-one margin, twelve months of leads | $162,360 × 0.40 | $64,944 |

Each single point of lead-to-kept is 4.4 clients a month: about $16,200 of year-one revenue and $33,000 of three-year revenue per year.

## Where the ten points could come from

| Change | New lead-to-kept | Points gained |
|---|---|---|
| Live answer 75% → 85% (overflow to another site or a central line) | 39.4% | +2.4 |
| Digital reach 75% → 90% (one owner for the web and DM inbox) | 39.3% | +2.2 |
| Show rate 85% → 92% (card on file for new clients, enforced everywhere) | 40.1% | +3.1 |
| Book rate 55% → 62% (shared script that asks bites, health, age and vaccines before a time; call review, with callers told they are recorded) | 41.8% | +4.7 |
| Answer 85%, recovery 40%, digital 90%, book 62%, show 92% together | 51.7% | +14.7 |

## The spread between locations is the real opportunity

Chain averages hide the gap. A plausible spread, same 110 leads each:

| | Best location | Chain average | Worst location |
|---|---|---|---|
| Live answer | 85% | 75% | 60% |
| Missed-call recovery | 35% | 25% | 20% |
| Digital reach | 85% | 75% | 65% |
| Book rate | 62% | 55% | 48% |
| Show rate | 90% | 85% | 82% |
| **Lead-to-kept** | **49.4%** | **37.1%** | **26.4%** |
| Kept new clients per month | 54 | 41 | 29 |

The best location wins almost twice as many clients from the same leads. Bringing the worst location up to the chain average is worth 11.7 more clients a month there: about **$43,300 a year in year-one revenue** and $87,900 in three-year revenue (11.7 × 12 × $307.50; 11.7 × 12 × $625). No new marketing is needed, and the method already exists inside the company at the best site. The management routine is in [scorecards by location](../multi-location-grooming-lead-handling/scorecards-by-location.md).

## Does a central booking desk pay?

Assume two central agents cost $6,600 a month fully loaded `(unsourced estimate)` and lift live answer to 90%, missed-call recovery to 40% and digital reach to 90%, with book and show rates unchanged.

- New lead-to-kept: 43.4%; kept clients 190.7 a month, up 27.7.
- Year-one revenue per month of leads: 27.7 × $307.50 = $8,518; margin at 40% = $3,407.
- Three-year margin per month of leads: 27.7 × $250 = $6,921.

On reach alone, the desk covers about half its cost in year-one margin and roughly breaks even on three-year margin. It pays clearly only if the central agents also convert better than store staff (each point of book rate is worth about 3 more clients a month) or take over reminder, rebooking and no-show calls. The trade-offs are in [central versus local booking](../multi-location-grooming-lead-handling/central-vs-local-booking.md). A cheaper first step is overflow: unanswered calls at one site ring another site or a shared mobile after four rings.

## Capacity check

Sixteen groomers at 6 dogs a day, 5 days a week, is about 2,080 grooms a month. Regulars at 6.5 visits a year use 0.54 a month each, so the chain is full near 3,800 regular dogs. At 70% retention a full chain would need about **96 new regulars a month** just to stand still; the model produces 81.5. A chain with these rates cannot stay full: it is conversion-constrained and retention-constrained, not lead-constrained. Every point of lead-to-kept and every point of regular rate goes straight into filled tables.

## How a groomer makes money with this

- Publish lead-to-kept by location monthly and make the bottom site copy the top site's phone handling.
- Give the web-form and DM inbox one named owner with a 15-minute reply standard; 35 unreached digital leads a month is the cheapest fix on the page.
- Set up overflow ringing before paying for a central desk. Whoever answers sends a hurt or ill pet to a vet now.
- Enforce one new-client card-on-file rule at every site, with the fee terms accepted in writing. Quebec sites charge no fixed or percentage fee.
- Work on regular rate as hard as on booking: moving it from 50% to 60% lifts three-year value per client from $625 to $733, about $17,700 more three-year revenue from each month's 163 new clients.
