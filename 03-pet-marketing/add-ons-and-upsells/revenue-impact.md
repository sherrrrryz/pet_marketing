---
title: Revenue impact of add-ons and upsells (worked dollar model)
domain: pet-marketing
type: add-ons-and-upsells
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: upsell
related: [benchmarks.md, staff-incentives.md, by-business-type.md, fundamentals.md, ../price-increases-and-communication/_overview.md, ../rebooking-and-retention/_overview.md, ../marketing-metrics-and-benchmarks/_overview.md, ../../02-pet-grooming/_taxonomy.md, ../../01-marketing/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Revenue impact: worked dollar model

This file turns the type into dollars for four business types under conservative, base and strong cases. Every assumption is stated so you can replace it with your own number.

## The model

```
Gross add-on revenue = visits per year x attach rate x average add-on value
Owner's take         = gross x (1 - commission cost - product cost)
```

### Case assumptions

| Case | Attach rate | Average add-on value (salon / home) | Average add-on value (mobile) | What it represents |
|---|---|---|---|---|
| Conservative | 15% | $12 | $15 | Asking at check-in most of the time; quick add-ons only |
| Base | 30% | $15 | $20 | One recommendation every visit, add-ons on in online booking, some standing add-ons |
| Strong | 50% | $18 | $25 | Standing add-ons on most suitable dogs, bath tiers, incentives |

Where these come from:
- Attach rates are our working targets (unsourced estimates), bracketed by published adjacent data: human salons report [about 30% of guests adding an add-on](https://www.zenoti.com/blog/edgeless-beauty-group-drives-add-ons-with-zenoti) (one operator, 2025), and in a 2026 boarding/daycare survey [22% of operators said 6 or more in 10 customers buy add-ons while 29% said 1 in 10](https://globalpetindustry.com/news/survey-pet-boarding-drives-revenue-for-global-pet-care-operators/). Details and caveats in [benchmarks.md](benchmarks.md).
- Add-on values sit inside published prices: [$10 for teeth and $20 to $30 for de-shed at one Florida mobile groomer](https://sites.google.com/view/wagmoreway/mobile-grooming), [$12 for teeth and $30 to $40 for de-shed at Petco](https://www.thepricer.org/petco-grooming-cost/), [$15 to $20 for masks](https://digital.groomertogroomer.com/?p=222745). Mobile values are set higher by assumption (unsourced).
- Product cost: 10% of add-on price (unsourced estimate; a few cents of toothpaste to a few dollars of de-shed product).
- Commission: 50% to the groomer plus 7.65% employer payroll tax on that, the structure and rates in [Franpos's 2026 guide](https://franpos.com/grooming-salon-commission). Commission cost = 0.50 x 1.0765 = 53.8% of add-on revenue.
- Owner's take in an employee salon = 1 - 0.538 - 0.10 = **36.2%**. Solo operators keep 1 - 0.10 = **90%**.

### Per-visit effect

| Case | Salon / home: per visit | Mobile: per visit |
|---|---|---|
| Conservative | 0.15 x $12 = $1.80 | 0.15 x $15 = $2.25 |
| Base | 0.30 x $15 = $4.50 | 0.30 x $20 = $6.00 |
| Strong | 0.50 x $18 = $9.00 | 0.50 x $25 = $12.50 |

Against a $77 average medium groom ([Bark 2025 via MoeGo](https://www.moego.pet/blog/how-much-is-dog-grooming)), the base case is a 5.8% lift in average ticket and the strong case 11.7%.

## 1. Home-based solo groomer

Assumptions: 5 dogs a day, 5 days a week, 48 weeks = **1,200 visits a year** (unsourced; adjust). No commission.

| Case | Gross add-on revenue | Product (10%) | Owner keeps |
|---|---|---|---|
| Conservative | 1,200 x $1.80 = $2,160 | $216 | **$1,944** |
| Base | 1,200 x $4.50 = $5,400 | $540 | **$4,860** |
| Strong | 1,200 x $9.00 = $10,800 | $1,080 | **$9,720** |

Time check (base case): 30% of 5 dogs = 1.5 add-ons a day. At about 8 minutes each on average (unsourced), that is 12 minutes a day. The base case earns $4.50 x 5 = $22.50 a day for 12 minutes, or $112 an hour, against roughly $50 to $60 an hour from grooming itself ($77 over about 90 minutes; time unsourced).

## 2. Independent salon, three groomers

Assumptions: 3 groomers x 6 dogs x 5 days x 50 weeks = **4,500 visits a year**. Six dogs a day is the middle of [Franpos's 5 to 8 planning range](https://franpos.com/grooming-salon-commission). Groomers on 50% commission, add-ons at the same rate.

| Case | Gross | To groomers (50%) | Payroll tax (7.65% of commission) | Product (10%) | Owner keeps (36.2%) |
|---|---|---|---|---|---|
| Conservative | 4,500 x $1.80 = $8,100 | $4,050 | $310 | $810 | **$2,930** |
| Base | 4,500 x $4.50 = $20,250 | $10,125 | $775 | $2,025 | **$7,325** |
| Strong | 4,500 x $9.00 = $40,500 | $20,250 | $1,549 | $4,050 | **$14,651** |

Two things to notice:
- **Each groomer's pay rises too.** Base case: $10,125 / 3 = $3,375 a year per groomer in commission, plus tips. At a tip rate around 10.8% ([MoeGo, 2025](https://www.moego.pet/blog/the-state-of-tipping-in-pet-care)), $20,250 of add-ons could carry about $2,190 more in tips across the team (our arithmetic; assumes tips scale with ticket). That is a retention tool for staff.
- **The owner's share is thin**, so incentives must not double-pay. A $2 bather spiff on the base case (1,350 add-ons) costs $2,700 and cuts the owner's $7,325 to $4,625. See [staff-incentives.md](staff-incentives.md).

Cross-check against the educator's figure: Zuccarello's [$10 add-on at 50% uptake giving $30,000+ a year](https://thedailygroomer.beehiiv.com/p/boost-your-sales-in-2025-workshop-highlights) is $5 per visit, which implies about 6,000 visits a year (our arithmetic), a four-groomer salon. Our base case ($4.50 per visit) is slightly more cautious.

## 3. Mobile groomer, one van

Assumptions: 5 stops a day, 5 days, 48 weeks = **1,200 visits a year** (unsourced). Owner-operator, no commission. Higher add-on values.

| Case | Gross | Product (10%) | Owner keeps |
|---|---|---|---|
| Conservative | 1,200 x $2.25 = $2,700 | $270 | **$2,430** |
| Base | 1,200 x $6.00 = $7,200 | $720 | **$6,480** |
| Strong | 1,200 x $12.50 = $15,000 | $1,500 | **$13,500** |

Route check (strong case): 50% of 5 stops = 2.5 add-ons a day. If one is a 15-minute de-shed and the rest quick adds, the day grows by about 25 minutes. If that pushes you from 5 stops to 4 on some days, the add-ons lose money: one lost $110 stop costs more than a whole day of strong-case add-ons ($62.50). **Rule for mobile: add-ons must fit inside existing slack, or be sold in advance and scheduled.**

## 4. Multi-location group, four salons

Assumptions: 4 locations x 4,500 visits = **18,000 visits a year**. Same pay structure as the salon.

| Case | Gross | Owner keeps (36.2%) |
|---|---|---|
| Conservative | 18,000 x $1.80 = $32,400 | **$11,721** |
| Base | 18,000 x $4.50 = $81,000 | **$29,302** |
| Strong | 18,000 x $9.00 = $162,000 | **$58,604** |

The realistic gain for a group is closing the gap between sites. Example: one site at 35% attach and three at 12%, average add-on $15. Lifting the three to 25%:
3 x 4,500 visits x (25% - 12%) x $15 = **$26,325 gross**, about $9,523 to the owner, from copying a routine that already exists in the company.

## Standing add-ons: the compounding piece

One accepted standing add-on is worth its price times visits per year:

| Cycle | Visits a year | $12 add-on | $18 add-on | $35 add-on |
|---|---|---|---|---|
| 4 weeks | 13 | $156 | $234 | $455 |
| 6 weeks | 8.7 | $104 | $156 | $305 |
| 8 weeks | 6.5 | $78 | $117 | $228 |

Fifty clients with a standing $18 add-on on a 6-week cycle: 50 x $156 = $7,800 a year. This is why the pickup question in [check-out-scripts.md](check-out-scripts.md) matters more than any single pitch.

## How add-ons compare with the other levers

For the three-groomer salon (4,500 visits, $77 average ticket = $346,500 revenue):

| Lever | Change | Gross revenue effect |
|---|---|---|
| Add-ons, base case | +$4.50 per visit | +$20,250 |
| Price increase | +5% on base grooms | +$17,325 |
| Rebooking | 10% of clients move from 6 to 8 visits a year | Depends on client count; often larger (see rebooking type) |

A 5% price rise is roughly equal to the base add-on case and needs no extra minutes, but carries some churn risk; add-ons need minutes but are chosen by the client. Do both: [`../price-increases-and-communication/_overview.md`](../price-increases-and-communication/_overview.md) and [`../rebooking-and-retention/_overview.md`](../rebooking-and-retention/_overview.md). Lever theory: `growth-strategy-frameworks` in [`../../01-marketing/_taxonomy.md`](../../01-marketing/_taxonomy.md).

## What the model leaves out

- **Capacity cost.** If add-on minutes displace a dog, subtract that dog's revenue. The model assumes they fit in existing slack.
- **Churn from bad selling.** One lost regular (8 visits x $85 = $680) erases about 150 base-case visits of add-on gain. See [mistakes.md](mistakes.md).
- **Retail and package sales** triggered by add-on conversations (upside, not counted).
- **Sales tax** where add-ons are taxable (pass-through; check your state).
- **Canada:** add-ons carry GST/HST, plus QST or PST in some provinces; none of it is revenue ([rates by province](../../02-pet-grooming/canada-specifics/taxes-and-registration.md)).
- **Demand softness.** APPA reports [professional grooming spend fell in 2025](https://americanpetproducts.org/news/americas-dog-owners-are-becoming-smarter-spenders); if your clients are trading down, plan on the conservative case.
- **Canada.** Use the same structure in CAD with local prices; payroll costs differ (CPP, EI) so recompute the owner's share.

## Your own numbers (fill in)

```
Visits per year:            ______  (dogs/day x days/week x weeks)
Current attach rate:        ______%
Current avg add-on value:   $______
Current add-on $/visit:     $______  (attach x value)

Target attach rate:         ______%
Target avg add-on value:    $______
Target add-on $/visit:      $______

Annual gross gain = visits x (target $/visit - current $/visit) = $______
Owner's share (0.90 solo / about 0.36 at 50% commission)       = $______
```

## How a groomer makes money with this

- Fill in the worksheet with last month's real numbers today.
- Solo and mobile: if you sell almost no add-ons now, the base case is worth roughly $4,900 to $6,500 a year to you before tax, and the conservative case $1,900 to $2,400. That pays for the hour of menu work many times over.
- Salon owners: from the same start, the base case is about $7,300 to you and about $3,400 to each groomer; the conservative case is $2,900 and $1,350. Show the team both, as a possible result and not a promised raise.
- Groups: rank locations by attach rate and close the gap before inventing anything new.
- Recheck capacity monthly. If add-ons start pushing dogs out of the day, raise add-on prices or move to inclusive pricing.
