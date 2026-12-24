---
title: Peak and off-peak pricing for groomers — Saturday, holiday, midweek and last-minute rates
domain: ai
type: ai-dynamic-pricing-and-quoting
angle: peak-and-off-peak-pricing
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, fairness-and-customer-backlash.md, pricing-analysis-prompts.md, metrics-and-revenue-impact.md, ../ai-booking-and-scheduling/_overview.md, ../mobile-route-optimization/_overview.md, ../no-show-prediction-and-prevention/backfill-workflow.md, ../../../02-pet-grooming/capacity-scheduling/waitlists-and-fill-the-gaps.md, ../../../02-pet-grooming/pricing/mobile-and-house-call-pricing.md, ../../../01-marketing/offers-pricing-psychology/discounting-rules.md, ../../../05-lead-conversion/general/waitlists-and-full-book/, ../../../01-marketing/capacity-yield-management/peak-and-off-peak-pricing.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Peak and off-peak pricing

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What is realistic

Demand-based pricing in appointment businesses exists. Zenoti, a salon and spa platform, sells a dynamic pricing module that adjusts prices by demand rules ([Zenoti product page](https://www.zenoti.com/platform/dynamic-pricing)) and its own guide recommends a 10-15% reduction in consistently slow periods ([Zenoti revenue guide](https://www.zenoti.com/thecheckin/salon-revenue-management-guide)). Zenoti says its customers booked about 45,000 demand-priced appointments in December 2022 for about $1 million in extra charges ([Zenoti blog](https://www.zenoti.com/thecheckin/dynamic-pricing-how-this-popular-pricing-model-works-for-salons-and-spas)), which is about $22 per appointment by my arithmetic. All of that is vendor material aimed at larger hair salons and spas.

I found no grooming-specific platform in Dec 2026 that changes prices automatically by demand. A Boulevard user request for the feature says that platform has no native version either ([Boulevard ideas forum](https://boulevard.uservoice.com/forums/949798-ideas-hub/suggestions/50855483-automated-dynamic-pricing-rules-for-peak-off-pea)). So for a groomer, peak pricing means **a small number of fixed, published time-based rates** that you set once and review quarterly. AI's role is to find which slots are truly scarce and to model the outcome.

## Step 1: find out whether you have a peak

Run prompt 4 in [pricing-analysis-prompts.md](pricing-analysis-prompts.md). A slot qualifies as peak only if both hold:

- It runs above 95% of capacity in most weeks, and
- There is unmet demand: a waitlist, or a lead time more than a week longer than other days.

A slot qualifies as off-peak if it runs under 80% most weeks. Everything else is left alone.

Typical pattern (unsourced estimate): Saturdays and the two weeks before Thanksgiving, Christmas and Easter are peak; Tuesday and Wednesday mid-mornings and all of January-February are soft.

## Step 2: choose the mildest tool that works

| Tool | What it is | Client reaction risk | Use when |
|---|---|---|---|
| Prebook priority | Saturday and holiday slots go first to clients on a 6-week-or-shorter standing schedule | Very low | Always try first; it raises visit frequency |
| Weekday rate | Menu price is the Saturday price; Tue-Thu is $5-$10 less | Low | Saturday full, midweek soft |
| Holiday rate or holiday deposit | Stated price for named weeks, or a deposit kept only for a late cancel or no-show (not in Quebec) | Medium | Holiday weeks sell out and no-shows hurt most |
| Last-minute opening offer | Same-day or next-day cancelled slot offered at the menu price to a waitlist | Low | You have gaps from cancellations |
| New-client peak rule | New clients book weekdays for the first visit | Low | Saturdays full of regulars |
| Saturday surcharge stated as a surcharge | "+$10 Saturdays" on top of the menu | Higher | Avoid the wording; use the weekday-rate framing |
| Real-time surge by algorithm | Price moves with remaining capacity | High | Do not use |

The weekday-rate framing matters. Decades of fairness research finds people judge a price against a reference point and resent increases driven by demand, while a discount from the reference feels like a gain ([Kahneman, Knetsch and Thaler 1986](https://eml.berkeley.edu/~saez/course131/Kahneman-FairnessConstraintProfit-1986.pdf)). Wendy's learned this in 2024: after a backlash over "dynamic pricing", it said it would not raise prices at busy times and would only use digital menus to discount slower periods ([Axios](https://www.axios.com/2024/02/28/wendys-pricing-plans-digital-boards), site refused our check). More in [fairness-and-customer-backlash.md](fairness-and-customer-backlash.md).

## Worked example: 3-groomer salon

Assumptions (mine): open Tuesday to Saturday, capacity 24 dogs a day, Saturdays full at 24 with a waitlist, Tuesday and Wednesday at 18, average ticket $78, 4.3 weeks a month. 50% commission, so the owner keeps about half of any gain.

**Move: raise the menu $8 across the board on Saturdays by making the current price the "weekday rate" at the next annual increase.** Saturday grooms a month: 24 x 4.3 = 103.

| Scenario | What happens | Gross change per month |
|---|---|---|
| A. Nobody moves | 103 x $8 | +$826 |
| B. 15% shift to Tue/Wed, Saturday slots refill from the waitlist | 103 x $8, plus 15 added midweek grooms x $78 | +$1,996 |
| C. 15% shift, Saturday slots stay empty | 88 x $8; shifted grooms keep their revenue | +$704 |
| D. Nobody shifts, 5 Saturday grooms a month leave for a competitor | 98 x $8 minus 5 x $78 | +$394 |
| E. 12 Saturday grooms a month leave, not replaced | 91 x $8 minus 12 x $78 | -$208 |

Break-even is between 9 and 10 lost Saturday grooms a month out of 103 (about 9%), if none are replaced. Scenario B is the goal: the price difference moves flexible clients (retirees, work-from-home owners) into empty midweek chairs and opens Saturdays for people who can only come then.

**Last-minute openings.** If the salon has 6 unfilled cancellation slots a week and fills 4 of them at the menu price through a waitlist text: 4 x $78 x 4.3 = $1,342 a month gross that would otherwise be zero. The mechanics of the waitlist text are in [../no-show-prediction-and-prevention/backfill-workflow.md](../no-show-prediction-and-prevention/backfill-workflow.md). Do not discount it: regulars learn to wait for cancellations, and $10 off is more than the 5% a commission salon can afford.

**Holiday weeks.** Two weeks before Christmas at 24 dogs a day, 10 working days = 240 grooms. Options: a $10 holiday rate adds $2,400 gross; a prebook-priority rule adds nothing directly but converts occasional clients into 6-week clients. One client moving from 4 to 8 visits a year is worth 4 x $78 = $312, so converting just 8 clients beats the holiday rate. I would use the prebook rule first and a holiday deposit second.

## Mobile groomers: the peak is geography

For a van doing 6 dogs a day at $110, the scarce resource is drive time more than the day of the week.

| Rate | Example | Math |
|---|---|---|
| Zone-day rate | Menu price applies on the day you serve that zone; a different day is +$15 | 8 off-day stops a month x $15 = $120, and most clients simply pick the zone day |
| Out-of-zone fee | +$20 beyond your service radius, stated up front | 6 a month = $120; each also costs you 30-40 minutes |
| Saturday rate | +$15 | 6 dogs x 4.3 Saturdays x $15 = $387 a month |
| Neighbour rate | $10 off each when two households on one street book back to back | Costs $20 and saves about 20 minutes of driving. At 6 dogs in an 8-hour day the van earns $110 x 6 / 480 minutes = $1.38 a minute, so 20 minutes is about $27 of capacity, but only if the saved time lets you fit in more paid work |

All mandatory travel fees must appear in the quoted price where state law requires it (California; see [fairness-and-customer-backlash.md](fairness-and-customer-backlash.md)). Zone design is in [../mobile-route-optimization/_overview.md](../mobile-route-optimization/_overview.md) and trade-side mobile pricing in [../../../02-pet-grooming/pricing/mobile-and-house-call-pricing.md](../../../02-pet-grooming/pricing/mobile-and-house-call-pricing.md).

## Home-based solo

At 5 dogs a day and usually a full book, time-based pricing is rarely worth the explanation. Two exceptions: a stated rate for evenings or Sundays if you choose to open them (+$15 to $20, unsourced estimate), and prebook priority for December.

## Modeling prompt

```
Using the appointment file and these capacities [X per day per groomer]:
1. Confirm which day-of-week and week-of-year slots were above 95% and
   below 80% of capacity in at least 70% of weeks.
2. Model a weekday rate $[8] below the Saturday price. Show monthly gross
   change if 0, 10, 15, 25% of Saturday appointments shift to the two
   emptiest weekdays, crossed with 0, 5, 10% of Saturday appointments lost
   entirely, with and without refilling vacated Saturday slots.
3. Show the break-even number of lost Saturday appointments.
4. List Saturday clients who have also booked weekdays in the past 12
   months (pet_id only). They are the likely shifters.
Compute with code and show row counts.
```

## Wording that works

Menu line:

```
Prices shown are for Friday and Saturday. Tuesday to Thursday appointments
are $8 less on any full groom.
```

Holiday line:

```
Dec 10-24 appointments open first to clients on a standing schedule. From
Nov 1 any remaining spots open to everyone with a $25 deposit that comes
off your bill. We refund it if you cancel at least 48 hours ahead,
or at any time if your pet is ill or has died.
```

Collect a deposit only with the cancellation terms shown before the client pays; see [chargebacks and no-show fees](../../risks-and-compliance/chargebacks-and-no-show-fees.md).

Waitlist text for a last-minute opening (it carries an offer, so send only to people on the list who agreed to marketing texts, and check opt-outs just before sending; consent rules in [../../risks-and-compliance/tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md)):

```
[Salon]: a spot opened tomorrow at 1:30.
Reply YES for [Bella], and any health change or bite since
last time. First clear YES gets it.
Reply STOP to opt out.
```

Send it 10 am to 7 pm, Monday to Saturday, not on legal holidays. For an opening earlier than that allows, phone the two or three best matches. Before you confirm, ask "any change in health, or any bite, since last time?"

## Rules

1. Publish every rate. Nothing a client can discover only at checkout.
2. At most two time-based rates at once. More and staff cannot explain them.
3. Same rule for every client. No per-person prices.
4. Change rates at most once a year for peak, once a quarter for off-peak offers.
5. Review after 90 days: Saturday fill, midweek fill, complaints, lost Saturday regulars.

Slot design and client wording are in [peak and off-peak pricing](../../../01-marketing/capacity-yield-management/peak-and-off-peak-pricing.md).

## How a groomer makes money with this

- Confirm you have a real peak with data. Without a waitlist, a Saturday premium only pushes clients away.
- Start with prebook priority for Saturdays and December. It costs nothing and lifts visit frequency.
- At your next annual increase, raise Friday-Saturday by the full amount and midweek by less. In the salon example that is worth about $700 to $2,000 a month gross, about half of it kept on 50% commission. It is part of the annual increase, not extra to it.
- Fill cancellation gaps from a waitlist at the menu price (by text only to those who agreed to marketing texts): about $1,342 a month gross in the example, about $620 kept after commission and supplies.
- Mobile: price by zone day before pricing by weekday.
- Do not automate price changes. Set rates by hand, publish them, review quarterly.
