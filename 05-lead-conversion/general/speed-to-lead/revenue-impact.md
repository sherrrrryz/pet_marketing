---
title: Speed to lead — revenue impact
domain: lead-conversion
layer: general
type: speed-to-lead
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [response-time-data.md, measuring-response-time.md, ../missed-calls-and-after-hours/revenue-impact.md, ../funnel-metrics-and-benchmarks/revenue-impact.md, ../../pet-industry-specifics/groomer-dollar-math/value-of-a-lead.md, ../../pet-industry-specifics/groomer-dollar-math/sensitivity-table.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Speed to lead — revenue impact

The published studies give multiples of contact and qualification odds, not booking rates ([response-time data](response-time-data.md)), so they cannot be plugged into a revenue calculation. This file builds the estimate from the ground up with stated assumptions, and shows how sensitive the result is to each one. Every business figure here is an **unsourced estimate** for illustration; replace them with your own. Detailed grooming models (salon, mobile, home-based, multi-location) are owned by the Layer 2 type [groomer dollar math](../../pet-industry-specifics/groomer-dollar-math/_overview.md).

This file covers leads that arrive by message (text, form, DM, booking request) and the speed of the reply. Unanswered phone calls are costed separately in [missed calls: revenue impact](../missed-calls-and-after-hours/revenue-impact.md); do not add the two together without checking for overlap.

## The model

```
Extra bookings per week = message leads per week × (booking rate fast − booking rate slow)
Extra first-year revenue = extra bookings × expected first-year value of a booked new client
```

### Expected first-year value of a booked new client

| Assumption | Value |
|---|---|
| Ticket, every visit | $85 |
| First-visit show rate | 88% |
| Chance a kept new client becomes a regular | 55% |
| Regular's visits in the first year | 7, including the first |

These are the [standard assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md). Expected value = 0.88 × $85 × (1 + 0.55 × 6) = **$322** in first-year revenue per booked client, of which about $135 is margin. A mobile operator gets $701 on the [mobile model's](../../pet-industry-specifics/groomer-dollar-math/model-mobile.md) inputs ($125 ticket, 95% show, 70% regulars, 8 visits).

### What speed changes

A slow reply loses leads in two ways: the lead never answers you (already booked elsewhere, or the moment passed), and of those who do answer, fewer are still undecided. Working assumptions:

| | Slow (median reply 3+ hours) | Fast (median reply under 15 minutes) |
|---|---|---|
| Lead replies / conversation happens | 60% | 85% |
| Books, once in conversation | 55% | 60% |
| **Booking rate** | **33%** | **51%** |

There is no public study giving these rates for appointment businesses. The gap of 18 points is deliberately far smaller than the multiples quoted from the 2007 and 2011 studies. Test it in your own data with the fast/slow comparison in [measuring response time](measuring-response-time.md).

## Worked example: two-groomer salon

- Message leads from new clients: 8 per week (forms, texts, DMs, booking requests).
- Slow: 8 × 33% = 2.6 bookings. Fast: 8 × 51% = 4.1 bookings.
- Extra: **1.5 first appointments per week**, about 75 a year.
- First-visit revenue: 75 × 88% × $85 = **$5,610**.
- Expected first-year revenue, first visits included: 75 × $322 = **$24,150**. Margin: 75 × $135 = $10,125.

### Cost side

| Item | Cost |
|---|---|
| Phone/text app with auto-replies | about $19–$47 per user per month at one provider ([Quo pricing](https://www.quo.com/pricing)); often already included in booking software |
| Setup (auto-replies, saved replies, alerts) | 2–3 hours, once |
| Daily reply time | No more than before; the same messages get answered, earlier |

Roughly $250–$600 a year in software against about $10,100 in expected first-year margin under these assumptions. Even a quarter of the assumed lift would bring about $2,500 in margin.

### Capacity check

Extra bookings are only worth something if there is room for them. Seventy-five bookings a year is 66 kept visits and about 36 new regulars, who fill about 5 appointments a week by year end. If the book is already full, faster replies should be used to pick better-fit clients and fill cancellations, and the right move may be a price increase ([capacity signals to raise price](../waitlists-and-full-book/capacity-signals-to-raise-price.md)).

## Sensitivity table

Expected first-year revenue gained per year, by message-lead volume and by the size of the booking-rate lift (value per booked client fixed at $322):

| Message leads / week | +5 pts | +10 pts | +18 pts (base case) | +25 pts |
|---|---|---|---|---|
| 3 | $2,500 | $5,000 | $9,000 | $12,600 |
| 8 | $6,700 | $13,400 | $24,100 | $33,500 |
| 15 | $12,600 | $25,100 | $45,200 | $62,800 |
| 30 | $25,100 | $50,200 | $90,400 | $125,600 |

Formula: leads × 52 × lift × $322. To use your own value per client, multiply the cell by (your value ÷ 322).

And by value of a booked client, at 8 leads a week and an 18-point lift (about 75 extra bookings a year):

| Expected first-year value per booked new client | Revenue gained per year |
|---|---|
| $75 (first visit only after no-shows, nobody returns) | $5,600 |
| $250 | $18,700 |
| $322 (base case) | $24,100 |
| $701 (mobile) | $52,500 |

## What the estimate leaves out

- **Paid lead waste.** If the leads were bought (ads, Local Services Ads, marketplaces), a lost lead also wastes its cost. For Local Services Ads, slow or missing responses can also lower ad ranking ([Google](https://support.google.com/localservices/answer/7527305?hl=en)).
- **Second-year value and referrals** from the extra regulars. Left out to stay conservative.
- **Margin.** These are revenue figures. Multiply by your contribution margin for profit; see the [`02-pet-grooming` taxonomy](../../../02-pet-grooming/_taxonomy.md) for unit economics.
- **Selection effects.** Leads that arrive when you happen to be free may be better leads anyway, which would overstate the lift.

## Do your own version in ten minutes

1. Count new message leads for the last four weeks: ____ per week.
2. From the one-week audit, booking rate of leads answered within 15 minutes: ____%; answered later: ____%.
3. Share of leads currently answered later than 15 minutes: ____%.
4. Extra bookings per week = (1) × (3) × [(2 fast) − (2 slow)].
5. Multiply by 52 and by your expected first-year value per booked new client.

Example: 10 leads × 60% answered late × (60% − 30%) = 1.8 a week → 94 a year → about $30,100 at $322.

## How a groomer makes money with this

- Run the ten-minute version with real numbers before deciding how much to spend on tools or staff.
- The result is revenue. Multiply by 0.42 for margin before you compare it with any cost.
- If the result is under about $3,000 a year (very few message leads), free automation and reply windows are enough; do not buy more.
- If it is over about $15,000 (about $6,300 in margin), a shared inbox and a named lead owner per hour pay for themselves ([by business type](by-business-type.md)). Paid desk hours may not: at $20 an hour with payroll costs, six hours a week uses it all. Hire only if the margin clearly beats the wage.
- Recheck capacity before pushing harder: if new clients cannot be seated within about two weeks, fix that first ([waitlists and full book](../waitlists-and-full-book/_overview.md)).
