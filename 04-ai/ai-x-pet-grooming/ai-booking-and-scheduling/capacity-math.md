---
title: Capacity math — dogs per groomer per day, bookable minutes and revenue per hour
domain: ai
type: ai-booking-and-scheduling
angle: capacity-math
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, appointment-duration-estimation.md, overbooking-and-buffers.md, revenue-impact.md, metrics.md, by-business-type.md, ../ai-dynamic-pricing-and-quoting/pricing-analysis-prompts.md, ../ai-business-planning-and-finance/break-even-and-capacity-models.md, ../mobile-route-optimization/drive-time-economics.md, ../../cost-and-roi/roi-formulas.md, ../../../02-pet-grooming/capacity-scheduling/capacity-math-dogs-per-day.md, ../../../02-pet-grooming/unit-economics/revenue-per-groomer-per-day.md, ../../../02-pet-grooming/pricing/price-per-hour-method.md, ../../../02-pet-grooming/capacity-scheduling/assistant-bather-leverage.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Capacity math

Every scheduling decision is a capacity decision. This file gives the formulas, a worked day for each business type, and a prompt that turns your export into a capacity model. The dollar figures use stated assumptions; replace them with your own. Benchmarks for the trade as a whole are thin: no public survey with a credible sample reporting dogs groomed per groomer per day was found (Dec 2026). Consumer guides commonly quote 6-8 dogs a day for a salon groomer and 1.5-4 hours per dog, without stating whether a bather is involved; treat those as folklore, and measure your own.

## The five formulas

The trade-side version of this math, with the sourced benchmarks that exist, is in [capacity math: dogs per day](../../../02-pet-grooming/capacity-scheduling/capacity-math-dogs-per-day.md) and [revenue per groomer per day](../../../02-pet-grooming/unit-economics/revenue-per-groomer-per-day.md). This file adds the AI-assisted model.

1. **Bookable minutes** = paid shift minutes − setup − cleanup − admin − paid breaks
2. **Capacity in dogs** = bookable minutes x target utilization / average hands-on minutes per dog
3. **Utilization** = hands-on minutes worked on paying dogs / bookable minutes
4. **Revenue per groomer hour** = service revenue / paid hours
5. **Revenue per booked minute** (per service) = price / hands-on minutes

Target utilization is not 100%. With normal variability a day planned at 100% runs late most days. Plan at **85-90%** of bookable minutes (unsourced rule of thumb, consistent with the buffer sizing in [overbooking-and-buffers.md](overbooking-and-buffers.md)).

## Worked day 1 — salon groomer with a bather

Assumptions: 8 paid hours (480 min). Setup 20, cleanup 25, notes and client handoffs 15. Bookable = **420 minutes**. Groomer minutes per dog are finishing time only; the bather does bath and dry.

| Dog | Groomer min | Price |
|---|---|---|
| Shih Tzu full groom (S drop) | 60 | $70 |
| Yorkie full groom (S drop) | 60 | $70 |
| Bichon full groom (S curly) | 75 | $80 |
| Mini doodle full groom (M curly) | 105 | $105 |
| Beagle bath & tidy (S smooth) | 30 | $50 |
| **Total: 5 dogs** | **330** | **$375** |

Utilization 330/420 = 79%. There are 90 minutes left; at an 88% target you can sell about 40 more: one more small bath ($50, 30 min) takes the day to 6 dogs, 360 minutes, 86%, **$425**, or **$53 per paid hour**.

Compare the same groomer on flat 90-minute slots: 420/90 = 4 dogs (the fifth would overrun), about $285-$300 at the same average ticket. On this day the duration table is worth roughly **$100 or more in revenue**, of which the shop keeps about $43 after 50% commission and 7% supplies and card fees. If every day looked like this one, that would be $25,000 a year in revenue and about $10,750 kept. Few shops gain that much on every day, so [revenue-impact.md](revenue-impact.md) plans on half a dog. The gain comes from a spreadsheet, not from software, and only if clients are waiting for the slot.

## Worked day 2 — solo home-based groomer, no bather

Assumptions: 7 paid hours (420 min), one dog at a time, groomer does bath, dry and finish. Setup and cleanup 45, admin 15. Bookable = **360 minutes**.

| Dog | Hands-on min | Price |
|---|---|---|
| Shih Tzu full groom | 90 | $75 |
| Cockapoo full groom | 135 | $105 |
| Lab bath & deshed | 75 | $70 |
| **Total: 3 dogs** | **300** | **$250** |

Utilization 83%. A fourth dog should be under 30 minutes (nail trim, $20) to keep the day near 90%, with some slack for overruns. Revenue per paid hour: $36-$39. The solo groomer's levers are different: straight-through dogs cannot be parallelized, so the gains come from (a) pricing per minute, (b) overlapping drying time — starting dog two's bath while dog one air-dries, only if you can watch both dogs and neither is left alone on a table, in a tub or with a heated dryer — and (c) refusing dogs that earn too little per minute.

## Worked day 3 — mobile groomer

Assumptions: 9 paid hours (540 min). Morning load and evening dump/clean 50. Bookable = 490 minutes. Average stop: 75 minutes hands-on + 10 minutes setup/handoff + 22 minutes drive = 107 minutes.

- 490 / 107 = 4.6 → **4 stops** with slack, **5** only on a tight route.
- At a $115 average ticket (within the $90-$140 mobile range): 4 stops = $460, 5 stops = $575.
- Cutting average drive from 22 to 12 minutes makes the stop 97 minutes: 490/97 = 5.05 → 5 stops just fit, with 5 minutes to spare. **Ten minutes of drive per stop is worth a fifth dog on days that run to time: $115 a day, or about $17,250 a year in revenue if it holds on 150 of 250 days** (about $15,200 after fuel, supplies and card fees, before paying yourself). That is why zone days matter more than anything else in mobile scheduling; see [mobile-route-optimization](../mobile-route-optimization/_overview.md).

## Revenue per booked minute: the table that changes prices

Take the price list and the duration table side by side (salon with bather, groomer minutes; illustrative):

| Service | Price | Groomer min | $ per groomer minute |
|---|---|---|---|
| S smooth bath & tidy | $50 | 30 | $1.67 |
| S drop full groom | $70 | 60 | $1.17 |
| S curly full groom | $80 | 75 | $1.07 |
| L double deshed | $95 | 90 | $1.06 |
| M curly (mini doodle) | $105 | 105 | $1.00 |
| L curly (standard doodle) | $135 | 135 | $1.00 |
| XL double | $150 | 150 | $1.00 |
| Matted L curly, no matting fee | $135 | 180 | $0.75 |

Two things usually jump out: big curly dogs earn the least per minute, and unpriced matting is a 25% discount. Include bather minutes and product cost for a fuller picture (a bath is not as profitable as $1.67 suggests once the bather's 40 minutes are counted). What to do about it — re-pricing, matting fees, size surcharges — is in [ai-dynamic-pricing-and-quoting](../ai-dynamic-pricing-and-quoting/_overview.md). The scheduling consequence: when two dogs compete for a slot, the higher dollars-per-minute dog should get it, and low-yield services should be offered only at off-peak times.

## The binding constraint is not always the groomer

Capacity is set by the scarcest resource. Check each:

| Resource | Sign it is the constraint | Fix |
|---|---|---|
| Groomer minutes | Tables always full, dogs waiting dry | Durations, matching, hire |
| Bather / tub | Groomers waiting for dogs | Add bather hours, stagger drop-offs, second tub |
| Dryers / kennels | Dogs queue wet; kennels full at 10:30 | Drop-off waves, pickup windows, text-when-ready |
| Front desk | Calls unanswered, drop-off queue | Online booking, pre-filled intake, AI phone cover |
| Demand | Open slots a week out | Marketing, rebooking — not scheduling |

If demand is the constraint, optimization will not help; go to [ai-rebooking-and-winback](../../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md) and the marketing types. If you are booked three weeks out, scheduling precision and price are your levers.

## A bather pays for themselves when...

Formula: a bather is worth adding if (extra dogs per day x average ticket x your margin after groomer commission) exceeds the bather's daily cost.

Example: a bather at $17/hour x 7 hours = $119 plus about 10% payroll cost = $131 a day. If the bather lets two groomers each finish 1.5 more dogs (3 dogs x $80 = $240) and groomers earn 50% commission, the shop keeps $120, or about $103 after supplies and card fees at 7%. That is short of $131 — it does not pay. At 2 more dogs per groomer (4 x $80 = $320, shop keeps about $138) it just does. The break-even is about 3.8 extra dogs a day across the shop. Run it with your numbers before hiring; staffing models are in [ai-business-planning-and-finance](../ai-business-planning-and-finance/break-even-and-capacity-models.md).

## Build your capacity model with an assistant

```
Build a capacity model for my grooming business in a spreadsheet I can
edit. Use code and show formulas.
Inputs:
- Staff: [NAME, ROLE, PAID HOURS/DAY, DAYS/WEEK, PAY TYPE AND RATE]
- Non-bookable minutes per day: setup [X], cleanup [X], admin [X]
- My duration table (attached) and price list (attached)
- Last 12 weeks of appointments (attached; client details removed)
Produce:
1. Bookable minutes per person per day and per week.
2. Actual utilization per person per week for the last 12 weeks.
3. Revenue per paid hour per person, and revenue per booked minute per
   service (groomer minutes and total minutes separately).
4. Capacity in dogs per day at 85% and 90% utilization for my actual
   service mix.
5. The three services with the lowest revenue per minute and the price
   each would need to match the shop average.
6. A what-if tab: change durations, prices, staff hours or mix and see
   weekly revenue.
List assumptions and anything in the data that looks wrong.
```

## How a groomer makes money with this

- **Calculate bookable minutes and utilization for last month.** Under 75% with a waiting list means the schedule, not demand, is losing money. Over 92% means you are running late and should raise prices.
- **Move from flat slots to the duration table.** In the salon example that is one or two more dogs on the day. Plan on half a dog: about $10,000 a year in revenue per groomer, $4,300 of it kept by the shop.
- **Rank services by dollars per minute** and fix the bottom three with price or time changes.
- **Find your true constraint** before buying software or hiring; a second tub or a part-time bather can be worth more than any app.
- **For mobile, measure minutes per stop including drive.** Ten minutes saved per stop is a fifth dog on days that run to time.
- **Re-run the model quarterly** and before every price change, hire or new service.
