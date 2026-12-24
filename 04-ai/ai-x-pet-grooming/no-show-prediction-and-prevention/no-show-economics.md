---
title: No-show and late-cancel economics — dollar math per chair and per van
domain: ai
type: no-show-prediction-and-prevention
angle: no-show-economics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./_overview.md, ./numbers-and-benchmarks.md, ./backfill-workflow.md, ./deposit-and-policy-automation.md, ./metrics-and-mistakes.md, ../ai-booking-and-scheduling/, ../../cost-and-roi/, ../../../02-pet-grooming/no-shows-deposits/, ../../../01-marketing/customer-lifetime-value-unit-economics/]
sourcing: mixed
last_updated: 2026-12-24
---

# No-show and late-cancel economics

This file is the revenue-impact angle for the type: what an empty slot costs, how to compute your own number, and what the fixes are worth. All dollar examples state their assumptions; swap in your own figures.

## Definitions that change the math

- **No-show**: booked, never arrived, no notice.
- **Late cancel**: cancelled inside your policy window (commonly 24 or 48 hours). For revenue purposes it behaves like a no-show unless you refill the slot.
- **Failed-slot rate**: (no-shows + late cancels that were not refilled) / booked appointments. This is the number that matters. A shop that counts only pure no-shows will understate its loss, often by half (unsourced estimate; check your own split).
- **Backfill rate**: share of opened slots that were refilled and completed.

## Why an empty slot costs almost the whole ticket

When a dog does not show, the only costs that disappear are the shampoo, the blade wear and the card fee: a few dollars (unsourced estimate). Rent, insurance, software, the van loan and any hourly or guaranteed wage are already spent. So for an owner-operator or an hourly shop the lost contribution is close to the full ticket. On commission, the groomer's share goes unpaid too, so the shop loses a bit under half.

How the loss is split depends on pay structure:

| Pay structure | Who absorbs an empty $80 slot |
|---|---|
| Owner-operator (home-based, solo mobile) | Owner loses about $77 |
| Hourly staff | Owner loses about $77 and still pays the hour |
| 50% commission | Owner loses about $38; the groomer loses $40 of pay. Repeated, this becomes a staff-retention problem |

A no-show fee that goes entirely to the house while the groomer eats the empty hour is a common source of friction. Decide up front how collected fees are shared. (MoeGo's help centre notes no-show fees are not included in groomer commission by default and describes a workaround using a "No-Show Fee" service item: [MoeGo help, appointment cancel and no-show](https://www.moego.pet/help/en/articles/13928127-appointment-cancel-no-show).)

## The formula

```
Monthly net loss =
    booked appointments
  x failed-slot rate (before backfill)
  x (1 - backfill rate)
  x average ticket
  - fees actually collected
  + wasted travel cost (mobile only)
```

## Per-chair math (salon)

Assumptions: one groomer, 6 dogs a day, 22 working days a month = 132 booked appointments; $80 average ticket.

| No-show + late-cancel rate | Slots lost / month | Revenue lost / month | Per year |
|---|---|---|---|
| 4% | 5.3 | $422 | $5,069 |
| 8% | 10.6 | $845 | $10,138 |
| 10% | 13.2 | $1,056 | $12,672 |
| 15% | 19.8 | $1,584 | $19,008 |

Rule of thumb from this table: **each percentage point is worth about $106 a month, or about $1,270 a year, per chair** at these assumptions.

## Per-van math (mobile)

Assumptions: one van, 5 stops a day, 22 days = 110 appointments; $115 average ticket. A no-show at the door also burns the drive there and the wait. The lost ticket already pays for that time, so the only extra cost is fuel and wear: 20 minutes at 25 mph is about 8 miles x $0.44 = about $4 a miss (unsourced estimate; replace with your own drive times).

| Rate | Stops lost / month | Ticket revenue lost | Plus fuel and wear (if all were at-the-door) | Per year, ticket only |
|---|---|---|---|---|
| 3% | 3.3 | $380 | $13 | $4,554 |
| 6% | 6.6 | $759 | $26 | $9,108 |
| 10% | 11.0 | $1,265 | $44 | $15,180 |

Each percentage point is worth about $127 a month per van before fuel. Mobile no-shows are also harder to backfill, because the replacement has to be near the route (see [backfill-workflow.md](./backfill-workflow.md)).

For comparison, MoeGo's own illustrative figures: a 3-groomer salon at a $93 ticket loses about 18 appointments, or $1,600-$1,700, a month; a 4-van mobile business at a $159 ticket loses about 22 appointments, or $3,400-$3,500 a month ([MoeGo, Apr 2026](https://www.moego.pet/blog/reduce-no-shows-pet-grooming)). Those imply failed-slot rates of roughly 3.5-5% (my calculation from their figures, assuming 26 working days), so they are conservative next to the table above.

## The second-order costs

- **Broken cadence.** A client on a 6-week cycle who no-shows and rebooks three weeks later has dropped roughly half a visit from the year. At 8.7 visits a year (52/6) and $80, each skipped cycle is $80, and the dog arrives more matted, which costs groom time.
- **Displaced demand.** If you run a waitlist or turn people away, the no-show took a slot from a paying client who may have gone elsewhere for good.
- **Staff pay volatility** on commission, as above.
- **Retail and add-ons** that ride on the visit. If add-ons and retail average $8 a visit (unsourced estimate), add 10% to every number above.

## What the fixes are worth: a worked before/after

Shop: 3 groomers, 396 booked appointments a month, $80 ticket.

**Before.** 10% failed-slot rate, no backfill, no fees.
- 39.6 slots lost x $80 = **$3,168 a month lost**.

**After.** Reminders with confirmation and a card-on-file policy bring the rate to 4% (inside the "under 5% with systems" band in MoeGo's estimate, which shows no data). Both rates are assumptions. A short-notice list refills 35% of what still opens. A 50% late fee ($40) is successfully collected on half of the slots that stay empty.
- Slots opened: 396 x 4% = 15.8
- Refilled: 35% = 5.5; still empty: 10.3
- Revenue lost: 10.3 x $80 = $824
- Fees collected: 5.15 x $40 = $206
- **Net loss: $618 a month**

**Gain: about $2,550 a month, or $30,600 a year**, for the three-chair shop — about $850 a month per chair. That is revenue: with 50% commission groomers, payroll taxes on that pay, and fees split with the groomer, the shop keeps about $1,100 a month ($13,300 a year), and the groomers most of the rest. It also assumes the client would not simply have rebooked into another open slot; if your book has gaps, part of this gain is a visit moved, not a visit saved.

**What to subtract.**
- Software: usually nothing extra; reminders and card capture are in the plans most groomers already pay for ([tools-and-vendors.md](./tools-and-vendors.md)).
- Booking friction: a card or deposit step will lose some first-time bookers. If it costs two new-client bookings a month at $80, that is $160 of first-visit revenue, more if you count lifetime value. Track online-booking completion before and after ([metrics-and-mistakes.md](./metrics-and-mistakes.md)). The people who abandon at a $20 deposit include a disproportionate share of the people who would not have shown (unsourced estimate).
- Card processing on deposits and fees, about 3% (unsourced estimate; check your processor).
- Owner time: about 30 minutes a week for the Friday risk review and calls.

**Sensitivity.** If your starting rate is 6% and you only get to 4% with 25% backfill and no fees collected, the gain for the same shop is (23.8 - 11.9) x $80 = about $950 a month of revenue, about $410 kept on commission. Still worth an afternoon of setup, but a different size of prize. Measure your own starting point first.

## Break-even on a deposit policy

You can check whether a deposit is worth its friction with one inequality:

```
Deposit policy pays if:
  (no-shows avoided x ticket) + (deposits forfeited)
      >  (bookings lost to friction x ticket)
```

Example for new clients only: 30 new-client bookings a month, 20% no-show without a deposit and 5% with one (both unsourced estimates for illustration; first-time clients usually run above the shop average, so measure your own split as described in [risk-scoring-methods.md](./risk-scoring-methods.md)). Avoided: 4.5 x $80 = $360. Forfeited deposits: 1.5 x $25 = $38. The policy pays as long as it scares off fewer than five would-be bookers a month, and some of those five were future no-shows anyway.

## How a groomer makes money with this

1. Export 6-12 months of appointments. Count: booked, no-show, cancelled inside the window, and how many of those slots were refilled. Compute your failed-slot rate.
2. Multiply: monthly appointments x rate x ticket. Write the annual number on the wall. That is the budget of attention this problem deserves.
3. Compute the value of one percentage point for your shop (appointments x 1% x ticket). Use it to judge every fix: a tool or habit that moves the rate one point is worth that much a month.
4. Decide how collected fees are split with commission groomers before you charge the first one.
5. Set a target (for example: under 5% failed slots, 30% backfill) and re-run the math monthly using [metrics-and-mistakes.md](./metrics-and-mistakes.md).
