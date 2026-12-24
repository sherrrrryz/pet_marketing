---
title: Worked model — independent grooming salon
domain: lead-conversion
layer: pet-industry-specifics
type: groomer-dollar-math
angle: model-salon
applies_to: [salon]
revenue_lever: acquisition
related: [fundamentals.md, sensitivity-table.md, cost-of-a-missed-call.md, ../grooming-funnel-benchmarks/scorecard.md, ../first-visit-to-standing-appointment/_overview.md, ../../../02-pet-grooming/capacity-scheduling/capacity-math-dogs-per-day.md]
builds_on: [../../general/funnel-metrics-and-benchmarks/revenue-impact.md, ../../general/speed-to-lead/revenue-impact.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Worked model: independent salon

A three-groomer storefront with a bather and no full-time receptionist. Method and formulas are in [fundamentals.md](fundamentals.md), which builds on Layer 1 [funnel revenue impact](../../general/funnel-metrics-and-benchmarks/revenue-impact.md) and [speed-to-lead revenue impact](../../general/speed-to-lead/revenue-impact.md). **Every input is an `(unsourced estimate)`** from the working ranges in the [benchmark table](../grooming-funnel-benchmarks/benchmark-table.md). Replace them with yours.

## Inputs

| Input | Value | Comment |
|---|---|---|
| New-client leads per month | 90 | 60 by phone, 30 by text, DM, form or online booking |
| Calls answered live | 65% | Whoever is free picks up |
| Missed new-client calls later reached | 30% | Some call back; some get a callback |
| Digital leads reached | 80% | A few DMs and forms go stale |
| Book rate of reached leads | 60% | |
| Show rate, first visit | 88% | Reminders, no deposit |
| Average ticket | $85 | Full groom with occasional add-on |
| First-timers who become regulars | 55% | |
| Visits per year, regular | 7 | Roughly every 7–8 weeks |
| Annual retention of regulars | 75% | |
| Contribution margin | 42% | After groomer pay, supplies, card fees |
| Share of all calls that are new clients | 25% | |

## The funnel, one month

| Step | Arithmetic | Result |
|---|---|---|
| Calls answered live | 60 × 0.65 | 39.0 |
| Calls missed | 60 − 39 | 21.0 |
| Missed, later reached | 21 × 0.30 | 6.3 |
| Missed, never reached | 21 − 6.3 | **14.7** |
| Digital reached | 30 × 0.80 | 24.0 |
| Total reached | 39 + 6.3 + 24 | 69.3 |
| Booked | 69.3 × 0.60 | 41.6 |
| Kept | 41.6 × 0.88 | **36.6** |
| Lead-to-kept | 36.6 ÷ 90 | **40.7%** |
| Become regulars | 36.6 × 0.55 | 20.1 |

Of 90 leads, 53 do not become clients: 14.7 never reached by phone, 6 digital never reached, 27.7 reached but not booked, 5 booked but did not show.

## Value of a new client

| Horizon | Arithmetic | Result |
|---|---|---|
| First visit | | $85 |
| Year one | $85 × (1 + 0.55 × 6) | $365.50 |
| Years two and three | 0.55 × $85 × 7 × (0.75 + 0.5625) | $429.52 |
| **Three years** | | **$795** |
| Three-year margin | $795 × 0.42 | $334 |

## The headline numbers

| Number | Arithmetic | Result |
|---|---|---|
| Value of a lead, three-year revenue | 0.407 × $795 | **$323** |
| Value of a lead, year-one revenue | 0.407 × $365.50 | $149 |
| Value of a lead, three-year margin | $323 × 0.42 | $136 |
| Cost of a missed new-client call | 0.70 × 0.60 × 0.88 × $795 | **$294** |
| Cost of any missed call | $294 × 0.25 | $73 |
| Three-year revenue lost to unreached calls, per month | 14.7 × 0.60 × 0.88 × $795 | $6,171 |
| Three-year revenue created by one month of leads | 36.6 × $795 | $29,090 |
| Year-one revenue created by one month of leads | 36.6 × $365.50 | $13,374 |

## What +10 points of lead-to-kept is worth

From 40.7% to 50.7% is 9 more kept new clients a month.

| | Arithmetic | Result |
|---|---|---|
| Year-one revenue per month of leads | 9 × $365.50 | $3,290 |
| Year-one revenue, twelve months of leads | × 12 | **$39,474** |
| Three-year revenue, twelve months of leads | 9 × $795 × 12 | $85,862 |
| Year-one margin, twelve months of leads | $39,474 × 0.42 | $16,579 |

Cash timing: the gain builds through the year as each month's new clients start cycling. Extra revenue collected inside the first calendar year is roughly half the $39,474.

## Where the ten points could come from

| Change | New lead-to-kept | Points gained |
|---|---|---|
| Live answer 65% → 85% | 45.6% | +4.9 |
| Missed-call recovery 30% → 60% | 44.4% | +3.7 |
| Book rate 60% → 70% | 47.4% | +6.8 |
| Show rate 88% → 95% (card on file) | 43.9% | +3.2 |
| Answer 75%, recovery 50%, book 65%, show 93% together | 51.4% | +10.7 |

No single lever delivers ten points. A moderate improvement at each of four stages does. The value of each lever is ranked in the [sensitivity table](sensitivity-table.md).

## Capacity check

Three groomers at 6 dogs a day, 5 days a week, is about 387 grooms a month. A regular at 7 visits a year uses 0.58 grooms a month, so the salon is full at roughly 660 regular dogs (fewer once one-off clients are counted). At 75% retention a full book loses about 165 regulars a year, 14 a month. The model produces 20 new regulars a month, so:

- **Below about 550 regulars:** every converted lead fills an empty slot. Full value applies.
- **Near 660:** only about 14 new regulars a month are needed to stand still. The other 6, and anything gained from better conversion, should be turned into a price rise, a fourth groomer or a pickier intake, not squeezed into overbooked days. See [02 capacity math](../../../02-pet-grooming/capacity-scheduling/capacity-math-dogs-per-day.md).

## How a groomer makes money with this

- Start with the 14.7: a missed-call reply text that includes "If your pet is hurt or unwell, call your vet or [emergency clinic] now.", and one person who calls back within 15 minutes ([cost of a missed call](cost-of-a-missed-call.md)).
- Add card on file for new clients, with the fee terms accepted in writing (no fixed or percentage fee in Quebec), to move show rate toward 93–95%.
- Have every groomer recommend a next date at pick-up; each ten points of regular rate is worth about $56,700 of three-year revenue on a year of leads ([sensitivity table](sensitivity-table.md), [first visit to standing appointment](../first-visit-to-standing-appointment/_overview.md)).
- Track the result on the [scorecard](../grooming-funnel-benchmarks/scorecard.md); its filled example uses these numbers.
