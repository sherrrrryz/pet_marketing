---
title: Membership Pricing Math - Formulas, Break-evens and Worked Tables
domain: pet-marketing
type: memberships-and-subscriptions
angle: pricing-math
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [plan-design.md, revenue-impact.md, prepaid-bundles.md, tools-and-billing.md, ../price-increases-and-communication/_overview.md, ../marketing-metrics-and-benchmarks/_overview.md, ../../02-pet-grooming/_taxonomy.md, ../../01-marketing/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Membership Pricing Math

All dollar examples use an $85 small-dog full groom and a $50 bath (unsourced estimates; for comparison, [Thumbtack](https://thumbtack.com/p/dog-grooming-prices) reports a typical national range of $95 to $160 and a low of $66, October 2026). Replace them with your menu. For how to set the menu itself, see the pricing material in [02-pet-grooming](../../02-pet-grooming/_taxonomy.md).

## 1. Cadence plan formula

**Monthly price = menu price x visits per year x (1 - discount) / 12**

Visits per year: every 4 weeks = 13; every 5 weeks = 10.4; every 6 weeks = 8.67; every 8 weeks = 6.5.

| Cadence | Annual value at $85 | Monthly, no discount | Monthly, 5% off | Monthly, 10% off |
|---|---|---|---|---|
| Every 4 weeks | $1,105.00 | $92.08 | $87.48 | $82.88 |
| Every 6 weeks | $736.67 | $61.39 | $58.32 | $55.25 |
| Every 8 weeks | $552.50 | $46.04 | $43.74 | $41.44 |

Round to a clean number ($58, $87). Note that a "monthly" plan with a groom every 4 weeks is 13 grooms, not 12; pricing it as 12 gives away 7.7% before any stated discount.

## 2. Is the discount worth it? The break-even mix

A discount earns money only from members whose frequency rises. Example with a 10% discount on the 6-week plan, in revenue (the cost of the extra grooms comes next):

- Client who **already came every 6 weeks**: paid $736.67, now pays $663.00. You lose **$73.67 a year**.
- Client who **came every 8 weeks**: paid $552.50, now pays $663.00. You take in **$110.50 more a year**.
- Client who **came every 10 weeks** (5.2 visits, $442.00): you take in **$221.00 more a year**.

Break-even between the first two groups: 110.50 x (1 - x) = 73.67 x, so x = 60%. If more than 60% of joiners were already on a 6-week schedule and the rest were on 8, the 10% discount loses revenue. At a 5% discount (lose $36.83, gain $147.33) the break-even rises to 80%.

**Now take off the cost of the extra grooms.** The client who came every 8 weeks gets 2.17 more grooms a year. With a commissioned groomer paid on the menu price, each costs about $46.75 ($85 less the $38.25 kept in the [client value file](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md)), or $101 a year.

| Discount | Kept from an 8-week client who joins | Lost on a 6-week client who joins | Share of joiners already on 6 weeks at which you break even |
|---|---|---|---|
| 10%, commissioned groomer | $9 | $73.67 | 11% |
| 5%, commissioned groomer | $46 | $36.83 | 56% |
| 10%, owner grooms in an empty slot (about $6.80 a visit) | $96 | $73.67 | 57% |

So a commission salon should treat 5% as the ceiling. If the book is full, the extra visits also push out full-price dogs.

Practical rules:

- Offer the plan first to clients whose booking history shows gaps longer than the plan cadence.
- For clients already on schedule, sell the plan at **no discount** with non-price perks (fixed slot, free nail touch-ups, holiday priority). They still give you prepayment and lower no-show risk.
- Never go past 10% on the plan, or 5% if you pay groomers commission on the menu price. The same limit covers member discounts on add-ons (see [plan-design.md](plan-design.md)).

The discount math above ignores two benefits that are real but harder to measure: lower attrition and no-show protection. They are valued in [revenue-impact.md](revenue-impact.md).

## 3. Maintenance (bath) club math

Plan: one bath, nails and ears a month for $39 (menu $50, a 22% discount).

Cost per bath visit (unsourced estimates): bather 40 minutes at $22 an hour loaded = $14.67, plus $3 shampoo, towels and utilities = about **$18**.

| Line | Per member per month |
|---|---|
| Price | $39.00 |
| Expected service cost at 85% utilization (0.85 x $18) | -$15.30 |
| Card processing at 3.3% + 30 cents (Square's listed subscription rate on legacy plans, [Square Help](https://squareup.com/help/us/en/article/5068-fees-and-pricing); check your own rate) | -$1.59 |
| **Contribution** | **$22.11 (57%)** |

Why a 22% discount can still pay: a typical short-coat owner without a plan might buy 4 baths a year ($200). On the club they pay $468. The discount is steep per visit but the annual spend more than doubles.

Check: if a member uses every visit, contribution is $39 - $18 - $1.59 = $19.41. The plan is profitable at 100% utilization, which is the test every plan must pass. **Do not price a plan that only works if people fail to show up.**

## 4. Unlimited bath math

Unlimited plans are priced on the usage distribution, not the average customer. Illustrative distribution for 100 members at $49 a month (unsourced; car-wash operators, the closest analog, describe two to four uses a month as the healthy range, [DRB](https://drb.com/resources/learning_library/stopping_the_silent_enemy_of_unlimited_car_wash_plans)):

| Baths per month | Members | Baths |
|---|---|---|
| 0 | 15 | 0 |
| 1 | 40 | 40 |
| 2 | 25 | 50 |
| 3 | 12 | 36 |
| 4 or more (avg 4.5) | 8 | 36 |
| **Total** | **100** | **162** |

- Revenue: 100 x $49 = $4,900
- Service cost: 162 x $18 = $2,916
- Processing: 100 x $1.92 = $192
- **Contribution: $1,792 (36.6%)**

Break-even usage per member: ($49 - $1.92) / $18 = **2.6 baths a month**. The 8 heaviest users cost $81 each against $49 paid.

The capacity view is harsher. Those 162 baths use 108 bather-hours, so the plan earns $45 per bather-hour. A menu bath at $50 per 40 minutes earns $75 per bather-hour. **Unlimited only makes sense if the tub would otherwise be empty.** Protect it with:

- size or coat tiers (Splash and Dash advertises its unlimited plan as "starting at" $39.95, [Splash and Dash](https://splashanddashfordogs.com/));
- a fair-use line ("up to one bath per week");
- weekday-only or off-peak tiers;
- exclusions for de-shed and dematting.

## 5. Discount club math

PetSmart's test product charges $59.99 for 20% off salon services for 12 months ([PetSmart terms, 2026](https://www.petsmart.com/help/grooming_value_pass_program_terms_and_conditions)). For an $85 groom the client saves $17 a visit and breaks even at 3.5 visits. For the business, in revenue:

- Client at 6 visits a year, no change in frequency: $510 becomes $408 + $59.99 = $467.99. **Loss of $42.**
- Same client moves to 8 visits: $544 + $59.99 = $603.99. **$94 more.** With a commissioned groomer, the two extra grooms cost about $93.50, so nothing is left.

A discount club needs a lift of about one visit a year per member to pay for an owner who grooms, and at least two for a commission salon. For a small shop, the cadence plan achieves the same goal with more control.

## 6. Annual prepay

Common structure: pay for 10 or 11 months, get 12. Skiptown's plan, from $599 a year against $60 a month, is a 16.8% discount ([Skiptown, 2026](https://www.franchising.com/news/20260922_skiptown_relaunches_membership_program_as_the_skiptown_club_supercharging_i.html)). For a small groomer, one month free (8.3%) is plenty on bath plans, or on groom plans if you groom yourself. **On groom plans with commissioned groomers, 8.3% is already past the 5% ceiling in section 2,** and it stacks on any plan discount: give a free add-on instead. You get the cash up front and no monthly card failures. Treat the cash as deferred revenue and do not spend more than one twelfth a month (see [prepaid-bundles.md](prepaid-bundles.md)).

## 7. Paying groomers on plan revenue

Most commission problems come from paying staff on the discounted or unredeemed amount. Options (commission rates here are unsourced; see staffing material in [02-pet-grooming](../../02-pet-grooming/_taxonomy.md)):

| Method | How it works | Trade-off |
|---|---|---|
| **Commission on menu value at redemption** | Groomer earns their normal rate on the $85 menu price when the dog is groomed | Fair to staff; the business absorbs the plan discount but keeps half the visit for a no-show under the plan terms; unused prepaid bundle value stays on the client's account |
| **Commission on plan-allocated value** | Groomer earns on $58 x 12 / 8.67 = $80.28 per groom | Shares the discount with staff; needs clear explanation |
| **Hourly plus bonus per member signed** | $10 to $20 per signup, hourly or salary for service | Best for bather-delivered maintenance clubs |

Note that Square does not generate staff commission on the initial sale of a package unless you change the setting ([Square Help](https://squareup.com/help/us/en/article/8268-create-and-manage-packages-with-square-appointments)); check how your software handles it before the first payroll.

## 8. Quick calculator

1. Menu price for this dog: ____
2. Visits per year on plan (13 / 10.4 / 8.67 / 6.5): ____
3. Discount (0 to 5% if you pay commission; up to 10% if you groom yourself): ____
4. Monthly price = (1) x (2) x (1 - (3)) / 12 = ____
5. Client's visits last 12 months x menu price = ____ (current annual spend)
6. Monthly price x 12 minus line 5 = annual change in revenue from this member: ____
7. Line 6 minus (extra visits a year x what one more groom costs you in commission, supplies and card fees) = annual gain or loss: ____

If line 7 is negative, sell that client the no-discount version.

## How a groomer makes money with this

- Run lines 5 to 7 of the calculator for your top 50 clients from booking history; target the ones with the biggest positive number first.
- Price cadence plans at 0 to 5% off, and count 13 visits for 4-week plans.
- Test every plan at 100% utilization; if it loses money when everyone shows up, reprice.
- Only offer unlimited baths in off-peak hours or with a fair-use cap, and price by size.
- Decide the commission method and write it down for staff before launch.
