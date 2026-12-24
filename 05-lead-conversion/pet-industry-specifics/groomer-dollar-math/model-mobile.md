---
title: Worked model — mobile groomer, one van
domain: lead-conversion
layer: pet-industry-specifics
type: groomer-dollar-math
angle: model-mobile
applies_to: [mobile]
revenue_lever: acquisition
related: [fundamentals.md, sensitivity-table.md, cost-of-a-missed-call.md, ../mobile-groomer-lead-conversion/_overview.md, ../mobile-groomer-lead-conversion/benchmarks-and-math.md, ../../../02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md]
builds_on: [../../general/funnel-metrics-and-benchmarks/revenue-impact.md, ../../general/speed-to-lead/revenue-impact.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Worked model: mobile groomer, one van

An owner-operator with one van. Method is in [fundamentals.md](fundamentals.md), building on Layer 1 [funnel revenue impact](../../general/funnel-metrics-and-benchmarks/revenue-impact.md) and [speed-to-lead revenue impact](../../general/speed-to-lead/revenue-impact.md). **Every input is an `(unsourced estimate)`.** Mobile-specific conversion tactics are in [mobile groomer lead conversion](../mobile-groomer-lead-conversion/_overview.md); this file is only the arithmetic.

## Inputs

| Input | Value | Comment |
|---|---|---|
| New-client leads per month | 40 | 20 calls, 20 text or online |
| Calls answered live | 40% | Driving or grooming most of the day |
| Missed new-client calls later reached | 35% | Callbacks between stops |
| Digital leads reached | 85% | |
| Book rate of reached leads | 50% | Includes leads outside the zone or put off by price |
| Show rate, first visit | 95% | At the owner's home, card on file |
| Average ticket | $125 | Above the $107 per pet groomers [reported in 2023](../../../08-industry-data/trade-surveys/wagntails-mobile-economic-impact-survey-2023.md); allows for price rises and some two-pet stops. At $107, year one is $631 |
| First-timers who become regulars | 70% | Convenience keeps them |
| Visits per year, regular | 8 | About every 6–7 weeks |
| Annual retention of regulars | 80% | |
| Contribution margin | 60% | Fuel, supplies, card fees, van wear; owner's time not deducted |
| Share of all calls that are new clients | 30% | |

## The funnel, one month

| Step | Arithmetic | Result |
|---|---|---|
| Calls answered live | 20 × 0.40 | 8.0 |
| Missed, later reached | 12 × 0.35 | 4.2 |
| Missed, never reached | 12 − 4.2 | **7.8** |
| Digital reached | 20 × 0.85 | 17.0 |
| Total reached | 8 + 4.2 + 17 | 29.2 |
| Booked | 29.2 × 0.50 | 14.6 |
| Kept | 14.6 × 0.95 | **13.9** |
| Lead-to-kept | 13.9 ÷ 40 | **34.7%** |
| Become regulars | 13.9 × 0.70 | 9.7 |

If about 30% of reached leads are outside the zone or otherwise not a fit, the book rate on *qualified* leads is 50% ÷ 70% = 71%. That is the number to judge selling skill by.

## Value of a new client

| Horizon | Arithmetic | Result |
|---|---|---|
| First visit | | $125 |
| Year one | $125 × (1 + 0.70 × 7) | $737.50 |
| Years two and three | 0.70 × $125 × 8 × (0.80 + 0.64) | $1,008 |
| **Three years** | | **$1,746** |
| Three-year margin | × 0.60 | $1,047 |

## The headline numbers

| Number | Arithmetic | Result |
|---|---|---|
| Value of a lead, three-year revenue | 0.347 × $1,746 | **$605** |
| Value of a lead, year-one revenue | 0.347 × $737.50 | $256 |
| Value of a lead, three-year margin | $605 × 0.60 | $363 |
| Cost of a missed new-client call | 0.65 × 0.50 × 0.95 × $1,746 | **$539** |
| Cost of any missed call | $539 × 0.30 | $162 |
| Three-year revenue lost to unreached calls, per month | 7.8 × 0.50 × 0.95 × $1,746 | $6,467 |
| Year-one revenue created by one month of leads | 13.9 × $737.50 | $10,229 |

One van loses about as much three-year revenue to unreached calls ($6,467 a month) as the three-groomer salon model does ($6,171), on a third of the call volume.

## What +10 points of lead-to-kept is worth

From 34.7% to 44.7% is 4 more kept new clients a month.

| | Arithmetic | Result |
|---|---|---|
| Year-one revenue, twelve months of leads | 4 × $737.50 × 12 | **$35,400** |
| Three-year revenue, twelve months of leads | 4 × $1,746 × 12 | $83,784 |
| Year-one margin, twelve months of leads | $35,400 × 0.60 | $21,240 |

## Where the ten points could come from

| Change | New lead-to-kept | Points gained |
|---|---|---|
| Missed-call recovery 35% → 70% (reply text, callbacks at each stop) | 39.7% | +5.0 |
| Live answer 40% → 60% (someone else answers; never you while driving or with a dog on the table) | 37.8% | +3.1 |
| Book rate 50% → 60% (zone days and waitlist offered instead of "we don't come there") | 41.6% | +6.9 |
| Recovery 70%, digital reach 95%, book 58% together | 48.8% | +14.1 |

## Capacity check: the number that matters most for a van

Five dogs a day, five days a week, is about 108 grooms a month. A regular at 8 visits a year uses 0.67 grooms a month, so one van is full at about **160 regular dogs**. At 80% retention a full van loses about 32 regulars a year, **2.7 a month**. The model wins 9.7 new regulars a month.

So a new van fills in roughly a year and a half, and after that it needs fewer than 3 new regulars a month. For a full van, the ten points above are not worth $35,400 in added revenue. They are worth:

- **A price rise.** With three times more demand than slots, a $10 rise across 1,300 grooms a year is $13,000, mostly margin.
- **Route density.** Choosing the lead two streets from an existing stop over the one 25 minutes away; see [02 route planning for mobile](../../../02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md).
- **Client mix.** Replacing low-ticket, long-drive or difficult clients as they churn.
- **The case for a second van**, which starts empty and gets the full model value from every lead. Get your insurer's written yes before it takes a pet.

That is why a full mobile groomer should still answer every lead: the lead is the raw material for trading up. The detailed version is in [mobile benchmarks and math](../mobile-groomer-lead-conversion/benchmarks-and-math.md).

## How a groomer makes money with this

- Put a missed-call reply text on the van's number, including "If your pet is hurt or unwell, call your vet or [emergency clinic] now." Return unknown callers at every stop, parked and between dogs; this is the largest lever at +5 points.
- Never end a call with "we don't go there". Offer the zone day or the zone waitlist, which keeps the lead alive for route-building.
- If the van is full, use the lead flow to raise prices for new clients first, then move existing clients to the new rate with 30 to 60 days' notice.
- If you are filling a new van, every lead is worth about $153 in first-year margin; a $17 Local Services lead is cheap at that value, provided you answer it and have open slots ([cost of a missed call](cost-of-a-missed-call.md)). Set a monthly cap, and pause it when the van fills or the leads stop booking.
