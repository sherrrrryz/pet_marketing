---
title: Worked P&L model for a single mobile grooming van
domain: pet-grooming
type: unit-economics
angle: mobile-van-pnl-model
applies_to: [mobile, multi-location]
revenue_lever: other
related: [./cost-structure-benchmarks.md, ./franchise-item-19-benchmarks.md, ./break-even-and-contribution-margin.md, ./levers-ranked-by-profit-impact.md, ./pnl-worksheet-template.md, ../mobile-grooming-operations/operating-costs-per-day.md, ../mobile-grooming-operations/territory-and-route-density.md, ../mobile-grooming-operations/scaling-a-fleet.md, ../pricing/mobile-and-house-call-pricing.md, ../insurance-liability/mobile-van-insurance.md, ../startup-cost-financing/startup-cost-mobile.md, ../../08-industry-data/small-business-benchmarks/irs-mileage-aaa-vehicle-costs.md, ../../08-industry-data/trade-surveys/lucky-dog-mobile-data-2026.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Worked P&L: a single mobile grooming van

Two versions: the **owner-operator** van (the owner is the groomer) and the **employed-groomer** van (the unit a fleet or franchise is built from). They look nothing alike.

**Read this first.** Inputs are my modelling assumptions (unsourced estimates) unless a source is linked. Swap in your own in the [P&L worksheet](./pnl-worksheet-template.md).

## Assumptions (owner-operator)

| Input | Value | Basis |
|---|---|---|
| Dogs per day | 5 | A 10-van fleet averaged 5.2 appointments per groomer, 6.0 after re-routing ([Upper](https://www.upperinc.com/success-stories/paws-and-suds/), a routing vendor's case study) |
| Average ticket before tips | $125 | Mobile grooming starts about $89 to $130+ ([MoeGo, 2026](https://www.moego.pet/blog/how-much-is-dog-grooming)); the 354 mobile groomers in a 2023 [Wag'n Tails survey](https://wagntails.com/breaking-down-mobile-dog-grooming-prices/) reported $107 per pet. $125 assumes a well-priced van in 2026. **At $107 the same van nets about $76,350, not $97,420** |
| Working days | 240 (5 days × 48 weeks) | Assumption |
| Van | $110,000 new conversion, 20% down, $88,000 financed at 9% over 7 years | Low for a new van today: Wag'n Tails lists its Ultra Groom at $120,965 after a $4,000 rebate ([Wag'n Tails](https://wagntails.com/all-vehicles/ultra-groom-van/)). See the sensitivity table. Loan terms are mine |
| Driving | 60 miles a day, 14 mpg | Assumption |
| Generator | 6 hours a day at 1 gallon an hour | Assumption, on the high side: [operating costs](../mobile-grooming-operations/operating-costs-per-day.md) uses 0.75, which would save $1,188 a year |
| Fuel price | $3.30 a gallon | Assumption; close to the US average of $3.32 on 21 December 2026 recorded in [operating costs](../mobile-grooming-operations/operating-costs-per-day.md) |
| Maintenance | $0.20 a mile plus $2,000 for generator, water heater, pumps, dryer | Unsourced estimate, the same figure as [operating costs](../mobile-grooming-operations/operating-costs-per-day.md) |
| Insurance | $4,500 | Insureon medians: general liability $780 for mobile groomers, commercial auto $2,942 for small businesses generally ([Insureon](https://www.insureon.com/pet-care-business-insurance/mobile-pet-groomers/cost)); remainder for bailee and equipment cover is mine |
| Card processing | 2.6% + $0.15 on 95% of sales | [Square](https://squareup.com/help/us/en/article/5068) |
| Software | $99 a month | MoeGo Growth list price per van ([MoeGo](https://www.moego.pet/pricing)) |

## Revenue

5 dogs × $125 × 240 days = **1,200 grooms, $150,000**. That is $625 a day.

Check against disclosed per-van figures: Zoomin Groomin's 145 full-year vans averaged $171,789 in 2025, with the bottom third at $109,364 ([1851 Franchise, 2026 FDD](https://1851franchise.com/zoomin-groomin-franchise-costs-fees-profit-data-2732889)). Bark & Mane, called Aussie Pet Mobile until June 2026, works out to roughly $150,100 per van across 367 vans in fiscal 2025 ([1851 Franchise, 2026 FDD](https://1851franchise.com/aussie-pet-mobile-franchise-cost-fees-profit-2730450)), up from $128,500 across 378 vans in 2024 ([2025 FDD Item 19](https://pub-22da695f2b6542a48e234bc59bc67d23.r2.dev/item19/cmfed99jk02cb1vbt8789m073.pdf)). Both per-van figures are my division. These franchises are built around hired groomers, so $150,000 is a plausible middle for an owner-operator, not a guarantee.

## Owner-operator P&L

| Line | Math | Annual | % of revenue |
|---|---|---|---|
| **Revenue** | | **$150,000** | **100.0%** |
| Van loan payments | $1,416 × 12 | $16,990 | 11.3% |
| Fuel (driving 1,029 gal + generator 1,440 gal) | 2,469 gal × $3.30 | $8,146 | 5.4% |
| Maintenance and repairs | 14,400 mi × $0.20 + $2,000 | $4,880 | 3.3% |
| Insurance | | $4,500 | 3.0% |
| Grooming supplies | 3% of revenue | $4,500 | 3.0% |
| Card fees | | $3,876 | 2.6% |
| Software | | $1,188 | 0.8% |
| Phone and data | | $1,200 | 0.8% |
| Water, dump, parking | | $600 | 0.4% |
| Marketing | 2% | $3,000 | 2.0% |
| Tools and sharpening | | $1,200 | 0.8% |
| Accounting, licences, misc | | $2,500 | 1.7% |
| **Total costs** | | **$52,580** | **35.1%** |
| **Net to owner before tax** | | **$97,420** | **64.9%** |

Notes that change the picture:

- **Loan payments are cash, not an expense.** For tax the van is depreciated and only the interest is deducted; I use the payment because it is what leaves the bank. Once the loan is paid (year 8) the owner keeps $16,990 more, but should be banking it for the next van.
- **Self-employment tax.** A US sole proprietor pays 15.3% self-employment tax ([IRS](https://www.irs.gov/businesses/small-businesses-self-employed/self-employment-tax-social-security-and-medicare-taxes)), roughly $13,800 on this net (my calculation), before income tax. An employee would have half of that paid by the employer.
- **Hours.** About 9 hours a day on the road plus 4 hours a week of admin is roughly 2,360 hours: **$41 an hour**.
- **Owner's market wage.** A hired mobile groomer on 45% commission would cost $67,500 plus payroll burden. After that, true operating profit is about $21,800 (14.5%).
- **Mileage cross-check.** At the 2026 IRS business rates of 72.5 cents a mile to June 30 and 76 cents from July 1 ([IRS](https://www.irs.gov/tax-professionals/standard-mileage-rates)), 14,400 miles split evenly across the year is $10,692. The standard rate and the actual-cost method are alternatives; ask your accountant which suits a specialised vehicle.

## Economics of one stop

| Per dog | Amount |
|---|---|
| Ticket | $125.00 |
| Supplies | −$3.75 |
| Card fee (blended) | −$3.23 |
| Fuel (drive + generator) | −$6.79 |
| Mileage wear (12 miles × $0.20) | −$2.40 |
| **Contribution per stop** | **$108.83** |

Fixed costs (loan, insurance, software, phone, marketing, and the rest) are about $33,200 a year. Break-even is 305 dogs a year: **1.3 dogs a day**. To also pay yourself $60,000, you need **3.6 dogs a day**. Dog number five is where the business becomes good.

## Which input matters most

One input at a time, owner-operator, base net **$97,420**.

| Input (base) | Low case: net | High case: net | Swing | Where the range comes from |
|---|---|---|---|---|
| Dogs per day (5) | 4: $71,300 | 6: $123,540 | **$52,200** | 5.2 to 6.0 in the [Upper](https://www.upperinc.com/success-stories/paws-and-suds/) fleet; the Ottawa model plans on 4 ([worked CAD models](../canada-specifics/worked-models-cad.md)) |
| Average ticket ($125) | $110: $79,864 | $140: $114,975 | **$35,100** | The tickets tested in [pricing premium](../mobile-grooming-operations/pricing-premium-and-minimums.md); $110 is 38% over the $80 salon model, near the top of the 20% to 40% premium quoted there |
| Days worked (240) | 200: $75,653 | 240: $97,420 | $21,800 | 200 is the Ottawa model after snow and repair days |
| Van financed ($88,000) | $102,392: $94,641 | $44,000: $105,915 | $11,300 | 80% of a new $127,990 Dyna Groom and of a $55,000 used van ([van prices](../mobile-grooming-operations/converters-and-van-prices.md)); extra repairs on the used van are not included |
| Miles per day (60) | 100: $93,237 | 40: $99,511 | $6,300 | Fuel and wear only; the lost grooming time matters more |
| Supplies per dog ($3.75) | $5: $95,920 | $2: $99,520 | $3,600 | [Consumables](../equipment-tools-products/shampoo-and-consumables-cost-per-dog.md) |

One more or one fewer dog a day is worth about $26,100 a year, more than twice the whole range in van price. Spend effort on the route and the price list before you haggle over the vehicle.

If your ticket is only 20% above a local $80 salon, that is $96, and the net falls to about $63,500. The premium has to be on the whole price list, not just the doodles.

## The employed-groomer van

Now put a hired groomer in the van and, in the second column, a franchise fee on top. Revenue is set at the Zoomin Groomin 2025 average of $171,789; royalty of 8% and marketing fund of 2% are from that brand's FDD as summarised by [Franchise Chatter](https://www.franchisechatter.com/2024/07/20/fdd-talk-zoomin-groomin-franchise-costs-fees-average-revenues-and-or-profits-2024-review/). Other lines are my estimates.

**The 10% fee is too low for some franchises.** Zoomin Groomin also charges technology and booking-system fees, about $2,700 a year for one van, only partly offset by the software line below. Bark & Mane adds flat monthly fees: a one-van owner pays about 18% to 19% of sales in all, roughly $11,000 to $13,000 a year more than 10% ([fee table](../franchise-ownership/franchise-cost-comparison.md), my arithmetic). Put the real fee list into this table before you sign.

| Line | Independent fleet van | Franchised van |
|---|---|---|
| Revenue | $171,789 | $171,789 |
| Groomer pay, 45% commission | $77,305 | $77,305 |
| Payroll taxes and workers' comp, 12% | $9,277 | $9,277 |
| Royalty and brand fund, 10% | none | $17,179 |
| Van loan | $16,990 | $16,990 |
| Fuel | $8,961 | $8,961 |
| Maintenance | $4,880 | $4,880 |
| Insurance incl. workers' comp | $5,660 | $5,660 |
| Supplies, 3% | $5,154 | $5,154 |
| Card fees, 2.6% | $4,467 | $4,467 |
| Software | $1,188 | $1,188 |
| Marketing, 3% | $5,154 | $5,154 |
| Admin, dispatch share, misc | $4,000 | $4,000 |
| **Profit per van** | **$28,754 (16.7%)** | **$11,576 (6.7%)** |

**Overtime is not in this table.** If the hired groomer works five 9-hour days and no exemption applies, the extra half-time pay is about $4,300 a year, or $4,800 with payroll costs (my arithmetic). Profit falls to about $23,900 independent and $6,800 franchised, and the cases below fall by a similar amount. Check your state or province before you buy a second van.

A hired-groomer van earns the owner roughly $7,000 to $24,000 a year in this model after overtime on 45-hour weeks (at 45% commission; at 50%, about $13,800 at best), against about $97,000 when the owner drives it. That is why fleets need several vans to replace one owner-operator income, and why large fleets exist at all: Bark & Mane franchisees with 1 to 3 vans averaged $314,387 in fiscal 2025 sales, those with more than 10 averaged $2,089,878 ([1851 Franchise](https://1851franchise.com/aussie-pet-mobile-franchise-cost-fees-profit-2730450)). Those are sales, not profit. The second van is a different business from the first.

Pay and revenue swing this column hard. All figures are profit per van before any manager **and before overtime** (take off about $4,000 to $5,300 more):

| Case | Independent | Franchised (10% fees) |
|---|---|---|
| $171,789 revenue, 40% commission | $38,375 | $21,196 |
| $171,789 revenue, 45% (table above) | $28,754 | $11,576 |
| $171,789 revenue, 50% | $19,134 | $1,955 |
| $150,056 revenue (Bark & Mane fiscal 2025 per van), 45% | about $19,800 | about $4,800 at 10% fees; **a loss of about $7,000 to $8,000 on Bark & Mane's one-van fees** |
| $150,056 revenue, 50% | about $11,400 | about −$3,600 |

At 50% commission and average revenue, a franchised van roughly breaks even before overtime and loses about $3,400 after it.

## What breaks the model

| Risk | Cost in this model |
|---|---|
| Van in the shop for a day | 5 stops × $108.83 = $544 of lost contribution, while the loan still runs |
| Ten down days a year | $5,440 |
| Route spread from 60 to 100 miles a day | About $4,200 more fuel and wear, plus roughly one lost dog every other day ($13,000 a year) |
| Ticket of $95 instead of $125 | Net falls by about $35,000 |
| 4 dogs a day instead of 5 | Net falls by about $26,000 |

## How a groomer makes money with this

1. Price for a van: if your average ticket is under $110, you are carrying van costs on salon prices. See [mobile pricing](../pricing/mobile-and-house-call-pricing.md).
2. Fight for the fifth and sixth dog through route density, not longer days. One more dog a day adds about $26,000 a year here.
3. Set a daily minimum (for example $550) and a stop minimum (for example $95) and decline bookings that break them.
4. Bank the equivalent of a van payment every month after the loan ends; a replacement van is a certainty.
5. Before hiring a groomer for a second van, run the employed-groomer column with your numbers. If the van clears less than $20,000 after overtime and all franchise fees, raise prices, with 30 to 60 days' notice, before you expand.
