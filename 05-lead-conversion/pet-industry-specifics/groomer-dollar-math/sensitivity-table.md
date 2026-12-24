---
title: Sensitivity table — which input moves a groomer's lead economics most
domain: lead-conversion
layer: pet-industry-specifics
type: groomer-dollar-math
angle: sensitivity-table
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, model-salon.md, model-mobile.md, model-home-based.md, model-multi-location.md, ../grooming-funnel-benchmarks/scorecard.md, ../first-visit-to-standing-appointment/revenue-math.md, ../../../03-pet-marketing/rebooking-and-retention/_overview.md]
builds_on: [../../general/funnel-metrics-and-benchmarks/revenue-impact.md, ../../general/funnel-leak-diagnosis/prioritizing-fixes.md, ../../general/speed-to-lead/revenue-impact.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Sensitivity table

Layer 1 explains how to rank fixes in general ([prioritizing fixes](../../general/funnel-leak-diagnosis/prioritizing-fixes.md), [funnel revenue impact](../../general/funnel-metrics-and-benchmarks/revenue-impact.md), [speed-to-lead revenue impact](../../general/speed-to-lead/revenue-impact.md)). This file runs the grooming models forward and back: change one input, see the dollars. Base inputs are the `(unsourced estimate)` values in each model file; formulas are in [fundamentals.md](fundamentals.md). Use the tables as lookup grids for your own numbers.

## Table 1: one lever at a time, salon model

Base: 90 leads a month, lead-to-kept 40.7%, 36.6 kept new clients a month, three-year value $795 each. "Year-one" is the first twelve months of revenue from a year's worth of new clients; "three-year" is their revenue over three years.

| Lever | Change | Kept clients per month | Added year-one revenue, per year of leads | Added three-year revenue, per year of leads | Rank |
|---|---|---|---|---|---|
| Book rate | 60% → 70% | 42.7 | $26,748 | $58,180 | 1 |
| Regular rate (first-timers who stay) | 55% → 65% | 36.6 | $22,393 | $56,683 | 2 |
| Visits per year | 7 → 8 | 36.6 | $20,527 | $47,469 | 3 |
| Ticket | $85 → $95 | 36.6 | $18,881 | $41,068 | 4 |
| Live answer rate | 65% → 75% | 38.8 | $9,726 | $21,156 | 5 |
| Show rate | 88% → 93% | 38.7 | $9,118 | $19,834 | 6 |
| Annual retention | 75% → 80% | 36.6 | $0 | $18,321 | 7 |
| Digital reach | 80% → 90% | 38.2 | $6,947 | $15,112 | 8 |
| Missed-call recovery | 30% → 40% | 37.7 | $4,863 | $10,578 | 9 |

How to read it:

- **Book rate ranks first** because it applies to every reached lead. Ten points of book rate come from offering a price range and, once bites, health, age and vaccines are asked, a specific slot instead of "it depends" and "we're booked"; see [price ranges that convert](../grooming-price-ranges-that-convert/_overview.md) and [next-opening problem](../lead-times-and-next-opening-problem/_overview.md).
- **Regular rate ranks second and needs no new leads.** It is decided in the ten minutes at pick-up on visit one; see [first-visit revenue math](../first-visit-to-standing-appointment/revenue-math.md).
- **Answer rate and recovery rank lower per ten points, but they are the cheapest to move and can move 30 points**, not 10. Taking recovery from 30% to 60% is three rows' worth: about $31,700 of three-year revenue.
- **Ticket and visits per year** are pricing and frequency decisions that apply to the whole book, not just new clients, so their true value is much larger than shown here. They belong to other domains ([03 rebooking and retention](../../../03-pet-marketing/rebooking-and-retention/_overview.md)).
- **The levers multiply.** Book 65%, show 93%, regular rate 65% and recovery 60% together are worth more than the sum of the rows.

## Table 2: +10 points of lead-to-kept, all four models

| | Home-based solo | Mobile, one van | Salon | 4-location chain |
|---|---|---|---|---|
| Leads per month | 20 | 40 | 90 | 440 |
| Extra kept clients per month | 2 | 4 | 9 | 44 |
| Added year-one revenue per year | $8,232 | $35,400 | $39,474 | $162,360 |
| Added three-year revenue per year | $19,239 | $83,784 | $85,862 | $329,807 |
| Added year-one margin per year | $6,586 | $21,240 | $16,579 | $64,944 |

These assume open capacity. For a full book, read the capacity check in the relevant model.

## Table 3: three-year revenue per new client, by ticket and regular rate

Assumes 7 visits a year and 75% annual retention. Formula: T × (1 + 6r) + r × T × 7 × 1.3125.

| Ticket | Regular rate 40% | 55% | 70% | 85% |
|---|---|---|---|---|
| $65 | $460 | $608 | $756 | $904 |
| $85 | $601 | $795 | $989 | $1,182 |
| $105 | $743 | $982 | $1,221 | $1,460 |
| $125 | $884 | $1,169 | $1,454 | $1,739 |
| $145 | $1,026 | $1,356 | $1,687 | $2,017 |

Each 15 points of regular rate is worth about as much as a $20 higher ticket. Different visit frequency: multiply roughly by (your visits ÷ 7).

## Table 4: value of a lead, by lead-to-kept rate and client value

Value of a lead = lead-to-kept × three-year revenue per new client.

| Lead-to-kept | Client value $600 | $900 | $1,200 | $1,500 | $2,000 |
|---|---|---|---|---|---|
| 20% | $120 | $180 | $240 | $300 | $400 |
| 30% | $180 | $270 | $360 | $450 | $600 |
| 40% | $240 | $360 | $480 | $600 | $800 |
| 50% | $300 | $450 | $600 | $750 | $1,000 |
| 60% | $360 | $540 | $720 | $900 | $1,200 |

Multiply by your contribution margin for the profit figure. For missed calls use the next table.

## Table 5: cost of one missed new-client call

Cost = (1 − recovery) × book × show × client value. Using book × show = 53% (60% × 88%):

| Recovery of missed callers | Client value $600 | $900 | $1,200 | $1,750 |
|---|---|---|---|---|
| 20% | $253 | $380 | $507 | $739 |
| 40% | $190 | $285 | $380 | $554 |
| 60% | $127 | $190 | $253 | $370 |
| 80% | $63 | $95 | $127 | $185 |

Going from 20% to 60% recovery halves the cost of every missed call.

## Table 6: break-even on something you might buy

How many extra kept new clients a year does a purchase need? Divide annual cost by margin per client.

| Annual cost of the thing | Salon, year-one margin $154 | Salon, three-year margin $334 | Mobile, year-one margin $443 | Mobile, three-year margin $1,047 |
|---|---|---|---|---|
| $600 (text-back tool at $50 a month) | 3.9 | 1.8 | 1.4 | 0.6 |
| $1,200 (software tier upgrade at $100 a month) | 7.8 | 3.6 | 2.7 | 1.1 |
| $6,000 (ads at $500 a month) | 39 | 18 | 13.5 | 5.7 |
| $17,640 (part-time receptionist) | 115 | 53 | — | — |

Mobile year-one margin is $737.50 × 0.60 = $443.

## What the tables do not capture

- **Interaction with capacity.** Past a full book, conversion gains turn into pricing power, not volume ([fundamentals](fundamentals.md)).
- **Uncertainty in the inputs.** Regular rate and retention are the least well measured and among the most powerful. Halve them and every figure in this folder roughly halves; measure them before betting on a three-year number ([measuring](../grooming-funnel-benchmarks/measuring-in-grooming-software.md)).
- **Effort.** A reply text takes an hour to set up; ten points of book rate takes weeks of practice. Rank by dollars per hour of effort, not by dollars alone.

## A sensible order of work

1. Missed-call recovery and digital reach: low rank per ten points, but cheap and able to move 30 points. Every automatic reply needs "If your pet is hurt or unwell, call your vet or [emergency clinic] now."
2. Show rate: card on file for new clients, one setting, with the fee terms accepted in writing.
3. Regular rate: the pick-up rebooking habit.
4. Book rate: scripts, price ranges, slot offers; the largest prize and the most practice.
5. Ticket and frequency: once the book is filling.

## How a groomer makes money with this

- Find your business in Table 2 and write down the year-one **margin** row, not the revenue. It is a best case and needs open slots, so spend no more than a third of it, and stop anything that has not added clients in 60 days.
- Use Table 3 with your own ticket and second-visit rate to get your client value, then Table 4 for your lead value. Two lookups, no spreadsheet.
- Before buying anything, find its row in Table 6 and ask whether it will realistically add that many clients.
- Review against the [scorecard](../grooming-funnel-benchmarks/scorecard.md) every month and move to the next lever only when the current one has held for 60 days.
