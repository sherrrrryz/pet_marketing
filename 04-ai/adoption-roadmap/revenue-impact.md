---
title: What a 90-day AI roadmap is worth - revenue impact models for home-based, mobile, salon and multi-location groomers
domain: ai
type: adoption-roadmap
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, roadmap-by-business-type.md, roadmap-by-stage.md, numbers-and-benchmarks.md, metrics.md, ../cost-and-roi/_overview.md, ../ai-x-pet-grooming/ai-receptionist-and-phone/missed-call-economics.md, ../../02-pet-grooming/unit-economics/levers-ranked-by-profit-impact.md, ../../02-pet-grooming/unit-economics/salon-pnl-model.md, ../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md, ../../02-pet-grooming/unit-economics/home-based-solo-pnl-model.md, ../../03-pet-marketing/rebooking-and-retention/revenue-impact.md, ../../01-marketing/customer-lifetime-value-unit-economics/]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Revenue impact of the roadmap

This file prices the plans in [roadmap-by-business-type.md](roadmap-by-business-type.md). Every figure is a model built from stated assumptions, not a measured result, and is an unsourced estimate unless linked. Use the structure, then replace my inputs with your baseline numbers. The per-use-case formulas (payback, break-even volume) are in [../cost-and-roi/_overview.md](../cost-and-roi/_overview.md); this file only adds them up in roadmap order.

Three cautions before the numbers:

1. **Extra grooms need open slots.** If you are over 85% utilized, most "recovered appointment" lines are worth little and the price line is worth a lot. See [roadmap-by-stage.md](roadmap-by-stage.md).
2. **Revenue is not profit.** A recovered $85 groom in a commission salon leaves the owner roughly $38 after 50% commission and product. A solo owner keeps most of it.
3. **AI gets credit only for the difference.** A reminder you could have switched on in 2019 is not an AI gain. The honest claim is that the roadmap gets these things done, in the right order, in the hours you have.

## Model 1: 3-groomer salon

Inputs: 410 grooms a month, $85 average ticket, $35,000 a month, about 590 possible grooms (70% utilized), groomers on 50% commission, 8% no-show and late-cancel rate, 50% of clients rebook before leaving, 300 clients lapsed 10+ weeks, 12 missed calls a week of which about 5 are new inquiries.

| Step (when it starts) | Assumption | Grooms gained in 90 days | 90-day revenue | Monthly run-rate at day 90 |
|---|---|---|---|---|
| Win-back (week 1, then monthly) | 5% of 300 book; then 5 a month from newly lapsed | 25 | $2,125 | $425 |
| Missed-call text-back (week 1) | Recovers 5 new clients a month; they return every 6-8 weeks | 22 | $1,870 | $1,100 |
| Reminders with confirm, deposits for new clients (week 1-3) | No-shows 8% to 6% in month 1, 5% after | 32 | $2,720 | $1,020 |
| Rebooking cadence and nudges (day 31) | Pre-book rate 50% to 62%; about 10 extra visits a month from shorter gaps | 20 | $1,700 | $850 |
| AI receptionist for overflow and after-hours (day 20, only if 10+ missed a week) | 3 more new clients a month beyond text-back | 9 | $765 | $600 |
| Add-on prompts (day 61) | Attach rate up 5 points at $15 | - | $310 | $310 |
| **Total** | | **108** | **about $9,500** | **about $4,300 (12% of revenue)** |

Costs in the same 90 days: assistant $60, text-back and SMS fees $120, receptionist $300 (two months at about $150), software add-ons $150, staff training time $240. Total about $870, plus 35-45 owner hours.

Owner's view: $9,500 of revenue at roughly 45% contribution after commission and product is about $4,275, less $870 of cost, so about **$3,400 net in the first 90 days** and about $1,700 a month after that for roughly $250 a month in tools.

Half-case (every assumption halved): $4,750 revenue, about $2,140 contribution, about $1,270 net. Still positive, because the tool bill is small. The plan fails financially only if nothing is actually switched on, which is the real risk.

Not counted: review volume and local search gains (real but slow and hard to attribute), owner hours saved on replies and notes (about 2-3 a week by day 90), and lifetime value of the new clients beyond the 90-day window, which is the largest number of all. A new grooming client on a 6-8 week cycle at $85 is worth $550-$740 a year in revenue.

## Model 2: mobile groomer, one van

Inputs: 130 grooms a month, $110 average, $14,300 a month, solo owner-operator, 6% no-show or lock-out rate, about 70 minutes of driving a day, 120 lapsed clients, waitlist of 1-2 weeks.

| Step (when it starts) | Assumption | 90-day revenue | Monthly run-rate at day 90 |
|---|---|---|---|
| Win-back into existing gaps (week 1) | 5% of 120 book | $660 | $110 |
| Reminders, confirm-or-release, card on file (week 1-3) | No-shows 6% to 3%: about 4 saved stops a month | $1,100 | $440 |
| Zone days and route tightening (day 8 onward) | Drive time down 30 minutes a day by month 3; 4 extra grooms in month 2, 7 in month 3 | $1,210 | $770 |
| Text-back and text intake (week 1) | Supplies the clients who fill the new slots; no separate revenue counted | - | - |
| Add-ons offered at booking or drop-off (day 61) | 8 a month at $20 | $160 | $160 |
| Price review (analysis day 61-90, effective about day 100) | $9 average increase, clients lost are replaced from the waitlist | $0 in window | $1,170 |
| **Total** | | **about $3,100** | **about $2,650 (18% of revenue)** |

Costs: assistant $60, text-back $90, route tool about $80 for two months. About $230, plus 25-30 hours.

The owner keeps nearly all of it less fuel and product, so roughly **$2,500 net in 90 days** ($3,130 less about $16 a stop on 27 extra stops and $230 of tools, before paying yourself). Note where the run-rate comes from: 44% of it is the price change and 29% is drive time. For a mobile groomer the phone tools matter mainly as the supply of clients for tightened zones, not as a revenue line of their own.

If the waitlist is over four weeks, drop the win-back and treat every line except price and no-shows as zero.

## Model 3: home-based solo

Inputs: 108 grooms a month, $70 average, $7,560 a month, booked 2-3 weeks out, 7% no-show rate, 80 lapsed clients, a local cap on dogs per day (check your zoning or home-occupation permit).

| Step (when it starts) | Assumption | 90-day revenue | Monthly run-rate at day 90 |
|---|---|---|---|
| Win-back (week 1) | 5% of 80 book | $280 | $70 |
| Reminders and deposit for new clients (week 1-3) | No-shows 7% to 4%: 3 saved a month | $525 | $210 |
| Text-back (week 1) | 2 new clients a month replace natural attrition | $630 | $280 |
| Price review (day 31-45, 30 days notice, effective day 75) | $7 average increase on 108 grooms | $378 | $756 |
| Add-on prompts (day 61) | 6 a month at $12 | $72 | $72 |
| **Total** | | **about $1,900** | **about $1,390 (18% of revenue)** |

Costs: $60-$120 for the whole 90 days, plus 20-25 hours.

**Net about $1,700 in 90 days** ($1,885 less about $100 of supplies and card fees and $90 of tools, before paying yourself). More than half the run-rate is the price review. A home-based groomer who does nothing else in this folder except the win-back text (to opted-in clients), the reminder fix and an AI-assisted price review captures most of the value for $20 a month.

## Model 4: four-location group

Inputs: 4 sites at $45,000 a month each ($180,000 total), about 2,120 grooms a month at $85, a general manager, shared software. Rollout is staggered (pilot days 15-45, other sites days 46-75), so the first 90 days capture only part of the gain.

| Lever | Assumption | Group monthly run-rate once all sites are live |
|---|---|---|
| No-shows down 2 points group-wide | 42 grooms a month | $3,570 |
| Phone overflow and after-hours coverage | 8 extra new clients per site a month, first visits only | $2,720 |
| Repeat visits from those new clients | Builds over 6 months to about 0.7 visits a month per retained client | $1,900 by month 3, rising |
| Worst site's rebook rate raised to the group median | 25 extra visits a month at that site | $2,125 |
| Add-on attach up 3 points | 64 add-ons at $15 | $960 |
| **Total** | | **about $11,300 a month (6% of revenue)** |

90-day revenue with the staggered rollout: roughly $13,000-$17,000. Costs in the window: $1,200-$3,200 a month in tools once all sites are live (about $5,000 over the 90 days), champion stipends of about $1,200, and 100-150 management hours. At 45% contribution the first 90 days roughly break even; payback arrives in months 4-6.

The percentage gain is smaller than for a single salon because a group usually has the basics (reminders, a front desk) in place already. The value at this size is in consistency: the benchmark report that shows one site rebooking at 48% while another does 64% is worth more than any single tool. See [../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/_overview.md](../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/_overview.md).

## Side by side

| | Home-based | Mobile | Salon | 4 locations |
|---|---|---|---|---|
| Monthly revenue before | $7,560 | $14,300 | $35,000 | $180,000 |
| 90-day revenue gain (model) | $1,900 | $3,100 | $9,500 | $13,000-$17,000 |
| 90-day tool and training cost | $60-$120 | $230 | $870 | about $6,200 |
| 90-day gain kept after groomer pay, product, fuel and those costs | $1,700 | $2,500 | $3,400 | about zero |
| Run-rate gain at day 90, per month | $1,390 | $2,650 | $4,300 | $11,300 once all sites live |
| Largest single line | Price review | Price review, then drive time | No-shows, then text-back | No-shows, then phone coverage |
| Owner hours in 90 days | 20-25 | 25-30 | 35-45 | 100-150 (team) |

## Build your own model in 15 minutes

```
Act as a careful analyst for my grooming business. Here are my numbers:
grooms per month [ ], average ticket [ ], possible grooms at full capacity [ ],
no-show + late-cancel rate [ ]%, share of clients who rebook before leaving [ ]%,
clients not seen in 10+ weeks [ ], missed calls per week [ ] of which new
inquiries [ ], commission rate paid to groomers [ ]%, waitlist length [ ] weeks.
Build a 90-day table with one row per step: win-back, missed-call text-back,
reminders/deposits, rebooking nudges, add-on prompts, price review.
For each row state the assumption, grooms gained, revenue, and my contribution
after commission. Give a conservative case (half) and an expected case.
If my utilization is over 85%, zero out the rows that need open slots and say so.
Show all arithmetic. Do not invent benchmarks; ask me if a number is missing.
```

Check the arithmetic by hand on two rows. Then copy the "expected" targets into the scorecard in [metrics.md](metrics.md).

## How a groomer makes money with this

1. Put your own five baseline numbers into the prompt above and get a table for your shop. The model is only as good as those inputs.
2. Find your largest line. For solo and mobile owners it is usually price; for salons, no-shows and missed calls. Do that step first even if it is not the most interesting.
3. Use the half-case as your promise to yourself. Buy only if the expected case covers the tool cost three times over and the half-case still covers it once.
4. Do not count the same groom twice. A client recovered by text-back who then rebooks is one gain, not two.
5. Re-run the model at day 90 with measured numbers and decide what to keep, what to cut and what to start next.
