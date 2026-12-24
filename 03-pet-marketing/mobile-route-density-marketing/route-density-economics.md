---
title: Route-Density Economics — What a Drive Minute and a Neighbor Client Are Worth
domain: pet-marketing
type: mobile-route-density-marketing
angle: route-density-economics
applies_to: [mobile, multi-location]
revenue_lever: capacity
related: [fundamentals.md, neighbor-and-street-offers.md, metrics.md, revenue-impact.md, ../marketing-budget-and-channel-mix/_overview.md, ../../02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md, ../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md, ../../01-marketing/customer-lifetime-value-unit-economics/allowable-acquisition-cost.md, ../../01-marketing/customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Route-Density Economics

This file prices density so marketing decisions can be made with numbers: what a discount may cost, how much to pay to acquire a neighbor, what an out-of-zone client must be charged. The stops-per-day capacity model itself is in [`../../02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md`](../../02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md); the full van P&L is in [`../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md`](../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md).

## Reference assumptions

| Input | Value | Basis |
|---|---|---|
| Average ticket | $125 | Planning assumption, the same as the [LTV reference](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md) and inside the $89 to $130+ mobile range in [MoeGo's 2026 guide](https://www.moego.pet/blog/how-much-is-dog-grooming). It is not a survey average: mobile groomers reported **$107** a pet in a 2023 survey ([survey card](../../08-industry-data/trade-surveys/wagntails-mobile-economic-impact-survey-2023.md)) |
| Time on site per stop | 75 min | A small-dog example in [MoeGo / Paragon's](https://www.moego.pet/blog/paragon-guide) sample day, not a standard; time your own |
| Route minutes per day | 510 | 10-hour day less lunch and load/dump (my assumption, same as the operations file) |
| Working days | 240 | My assumption |

Change the inputs to your own; the method holds. You will often see $130 quoted as the average mobile groom. It is a van maker's upward adjustment of its own survey's $107, with no derivation shown ([details](../../08-industry-data/trade-surveys/wagntails-mobile-economic-impact-survey-2023.md)). Results at $107 are at the end of this file's client section.

## The value of a route minute

Revenue per route hour = ticket / (stop minutes + drive minutes) x 60.

| Avg drive per leg | Minutes per stop | Revenue per route hour | Stops in 510 min |
|---|---|---|---|
| 30 min | 105 | $71.43 | 4.9 |
| 25 min | 100 | $75.00 | 5.1 |
| 20 min | 95 | $78.95 | 5.4 |
| 15 min | 90 | $83.33 | 5.7 |
| 12 min | 87 | $86.21 | 5.9 |
| 8 min | 83 | $90.36 | 6.1 |
| 3 min (neighbors) | 78 | $96.15 | 6.5 |

At a 12-minute average a route minute is worth $125 / 87 = **$1.44**. That is the number to price discounts and fees against. One bookkeeping guide for mobile groomers flags anything under $80 per chargeable hour as a sign the route is too spread, the price too low or add-ons too thin ([Beancount, 2026](https://beancount.io/blog/2026/06/01/mobile-pet-grooming-business-bookkeeping-van-route-per-stop-revenue-section-179-care-custody-control-bite-liability-add-on-services-pet-per-day-kpi-guide)); in the table that line is crossed at just under 19 minutes of drive per leg. The same guide's example of a $150 groom with 90 minutes on site and 35 minutes of driving works out to about $72 an hour, lower than a cheaper groom next door to the previous stop.

## Saved minutes only pay when they become a stop

Saving 13 minutes on one leg does not earn anything by itself. Saved minutes turn into money in three ways:

1. **An extra stop.** You need about 87 free minutes. Six legs each 15 minutes shorter gives 90. So a day must be clustered as a whole before it yields another dog. This is why zone days beat one-off neighbor pairs.
2. **A shorter day at the same revenue.** Worth what you value your time at; it also lowers burnout and overtime in a fleet.
3. **A buffer that protects on-time arrival.** The Upper case reported late-arrival complaints stopping and Google rating moving from 4.2 to 4.8 after drive time halved ([Upper](https://www.upperinc.com/success-stories/paws-and-suds/), vendor story, self-reported). Reviews are a marketing asset; see [`../reviews-and-reputation/_overview.md`](../reviews-and-reputation/_overview.md).

Set the most dogs you can groom safely in a day first; if you are already there, take the shorter day. Under that limit, an extra dog a day is $125 x 240 = **$30,000 a year** in sales at the reference inputs. The one published before/after I found showed +0.8 appointments per groomer per day from a 25-to-12-minute change ([Upper](https://www.upperinc.com/success-stories/paws-and-suds/)), which the table above roughly reproduces (5.1 to 5.9).

## What each kind of client is worth

Assume 8 visits a year (about a 6.5-week cycle).

| Client | Drive vs your 12-min average | Route minutes vs average, per year | Value difference per year at $1.44/min |
|---|---|---|---|
| Next-door neighbor of an existing same-day stop | 3 min, saves 9 per visit | -72 | **+$103** |
| Typical in-zone client | 12 min | 0 | $0 |
| Edge-of-zone client | 20 min | +64 | -$92 |
| Out-of-zone client, 25 min each way off the route | about 26 extra min per visit | +208 | **-$299** |

So against a neighbor, an out-of-zone client costs roughly $402 a year of van time for the same ticket. These are opportunity costs: they are real only when the van is full enough that the minutes could be sold. During launch, with empty slots, an out-of-zone client is still positive revenue. The risk is that they occupy a prime slot for years.

## How much you can pay to acquire a neighbor

Use first-year contribution, not ticket. For an owner-operator the variable cost of one more groom is small: grooming products run about 4% to 8% of service revenue ([Beancount](https://beancount.io/blog/2026/06/01/mobile-pet-grooming-business-bookkeeping-van-route-per-stop-revenue-section-179-care-custody-control-bite-liability-add-on-services-pet-per-day-kpi-guide)), plus card fees and a little fuel; call it 10% (my estimate).

| | In-zone client | Next-door neighbor |
|---|---|---|
| First-year revenue (8 x $125) | $1,000 | $1,000 |
| Contribution at 90% | $900 | $900 |
| Density value | $0 | +$103 |
| Total first-year value | $900 | $1,003 |
| Spend at a 5:1 return target | $180 | $201 |

A $50 neighbor offer ($25 credit to each household) is therefore cheap, and so is $150 of door hangers if it produces one client who stays (see the $90 cap below for an untested channel). What is not cheap is an ongoing discount: $10 off every visit for both neighbors is $160 a year, more than the $103 density value, for as long as they stay. Give one-time credits; keep the density. Offer design is in [neighbor-and-street-offers.md](neighbor-and-street-offers.md); the general method for allowable acquisition cost is in [`../../01-marketing/customer-lifetime-value-unit-economics/allowable-acquisition-cost.md`](../../01-marketing/customer-lifetime-value-unit-economics/allowable-acquisition-cost.md).

Two limits on this table. It describes a client who **stays**: 8 visits and a 90% margin for an owner-operator. The [LTV reference](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md) uses 7 visits, 85% and a 65% second-visit rate, which gives an average new mobile client $521 of first-year contribution, because about a third never return. Until your own second-visit rate is known, cap spend on an untested channel at about $90, the reference's mobile ceiling.

**The same van at $107 a stop** (the price groomers reported in 2023): a route minute is worth $107 / 87 = $1.23, an extra dog a day $25,680 a year, a neighbor's saved minutes $89 a year, and an out-of-zone client costs $256 a year.

For an employed groomer on commission the contribution is roughly half as much (unsourced estimate; see [`../../02-pet-grooming/staffing-compensation/`](../../02-pet-grooming/staffing-compensation/_overview.md)), so halve the allowable spend.

## Fuel is the small part

The IRS business rate rose to 76 cents a mile from July 1, 2026; 72.5 cents applied only to January through June ([Journal of Accountancy, July 2026](https://www.journalofaccountancy.com/news/2026/jul/irs-raises-standard-mileage-rates-for-remainder-of-2026/)). At 76 cents, cutting 15 miles a day saves $11.40 a day, $2,736 a year. The 2027 rate was not found when this was checked on December 24, 2026. MoeGo's own blog claims route optimisation can lift revenue per van by 15% to 20% ([MoeGo](https://www.moego.pet/blog/mobile-pet-grooming-growth)), a vendor claim with no method shown. Either way the time is worth roughly ten times the fuel.

**Canada:** the comparable figure is per kilometre: 73 cents for the first 5,000 km in 2026 and 77 cents in 2027 in the provinces ([Finance Canada](https://www.canada.ca/en/department-finance/news/2026/12/government-announces-the-2027-automobile-deduction-limits-and-expense-benefit-rates-for-businesses.html)).

## What the franchise data suggests

Zoomin Groomin's 2025 per-van gross by third ([1851 Franchise, 2026 FDD](https://1851franchise.com/zoomin-groomin-franchise-costs-fees-profit-data-2732889)):

| Third | Average gross per van | At $125 a stop, 250 days, implies stops/day |
|---|---|---|
| Top (49 vans) | $232,998 | 7.5 |
| Middle (48) | $171,729 | 5.5 |
| Bottom (48) | $109,364 | 3.5 |

The implied stops are my arithmetic and assume one ticket and one schedule for all vans, which is not true: top vans may run longer days, six days, multi-dog stops or higher tickets. The point is the spread. A van is a fixed cost that earns between $109,000 and $233,000 depending on how full and how tight it runs.

## How a groomer makes money with this

1. Compute your own route-minute value: average ticket divided by (average stop + average leg). Write it on the dashboard.
2. Price every density decision against it: travel fee = extra minutes x that number; a neighbor credit can be up to a year of saved minutes.
3. Replace any standing per-visit neighbor discount with a one-time credit.
4. When the van is full, review the five clients with the longest legs. Each one costs about $300 a year in van time; offer them, with 30 to 60 days' notice, a zone-day move, the travel fee (if they agree in writing), or a referral to a groomer nearer them.
