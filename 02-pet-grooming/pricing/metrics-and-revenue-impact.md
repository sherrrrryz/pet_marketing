---
title: Pricing metrics and revenue impact estimate
domain: pet-grooming
type: pricing
angle: metrics-and-revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [./price-per-hour-method.md, ./price-increase-playbook.md, ./surcharges-and-fees.md, ./pricing-mistakes.md, ./us-canada-price-benchmarks.md, ../unit-economics/kpi-dashboard.md, ../unit-economics/levers-ranked-by-profit-impact.md, ../unit-economics/revenue-per-groomer-per-day.md, ../capacity-scheduling/metrics.md, ../recurring-revenue-programs/metrics-ltv-and-rebook-rate.md, ../software-booking-systems/category-overview-and-must-have-features.md, ../../01-marketing/, ../../04-ai/]
sourcing: mixed
last_updated: 2026-12-24
---

# Pricing metrics and revenue impact

Pricing is measurable with five or six numbers that any booking system can export. This file defines them, gives working targets and estimates what the pricing levers in this folder are worth. Targets are working rules of thumb (unsourced estimates) unless a source is linked; no published benchmark set for grooming pricing KPIs was found.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The core metrics

| Metric | Formula | Why it matters | Working target |
|---|---|---|---|
| **Revenue per grooming hour (RPH)** | Grooming service revenue / hands-on grooming hours | The single truest pricing number; compares directly with your required shop rate | At or above the required rate from [price-per-hour-method.md](./price-per-hour-method.md) ($90 storefront and $105 mobile in this folder's examples) |
| **Average ticket** | Service revenue / number of grooms | Easy to track; moves with price and mix | Above your city's reference: Bark's all-size US average is $85 ([via MoeGo](https://www.moego.pet/blog/how-much-is-dog-grooming)). Square's $82 to $120 by market covers listed full grooms only, so compare your *full-groom* average with it ([benchmarks](./us-canada-price-benchmarks.md)) |
| **RPH by cell** | Price / standard minutes x 60, for each size-and-coat cell | Finds the dogs you subsidise | Every cell within 15% of the shop rate |
| **Price realisation** | Revenue collected / (list price x services performed) | Measures discounting and forgotten charges | 97%+ |
| **Discount rate** | Total discounts / gross service revenue | The leak in dollars | Under 2% |
| **Surcharge capture** | Surcharges billed / surcharge-eligible events observed | Whether the fee schedule is real | 80%+ of observed events billed. Count only events where the owner agreed to the charge first; never bill to hit the target |
| **Surcharge share** | Surcharge revenue / service revenue | Size of the line | 3 to 5% (the worked example in [surcharges-and-fees.md](./surcharges-and-fees.md) is 4.8%) |
| **Months since last increase** | Count | Discipline | 12 or fewer; a third of groomers polled in 2026 were over 12 ([The Daily Groomer](https://thedailygroomer.beehiiv.com/p/the-state-of-the-grooming-industry)) |
| **Price index vs local market** | Your price / local median, for five standard dogs | Position | 1.00 to 1.20 for a booked-out independent; method in [us-canada-price-benchmarks.md](./us-canada-price-benchmarks.md) |
| **Lead time for a new client** | Days to first available slot | Demand signal | 1 to 3 weeks. Raise prices once new clients wait four weeks ([trigger](./price-increase-playbook.md)); the source article says six or more ([The Daily Groomer, 2026](https://thedailygroomer.beehiiv.com/p/raising-grooming-prices-in-2026)) |
| **Quote-to-book rate** | Bookings / price enquiries | Price acceptance at the door | 60 to 85%; near 100% suggests prices are low |

### Metrics to watch for 90 days after an increase

| Metric | Formula | Alarm |
|---|---|---|
| Visits lost | 1 - (1 - share of clients lapsed past 1.5x their usual interval) x (1 - drop in visits per remaining client) | At break-even: about 10% for a 10% rise ([formula](./price-increase-playbook.md)) |
| Average visit interval | Mean days between visits per client | Lengthening by a week or more. 44% of US and 42% of Canadian owners said inflation had led them to use grooming less often ([GlobalPETS, 2026](https://globalpetindustry.com/article/brushing-up-on-grooming-data/)) |
| Rebook-at-checkout rate | Clients leaving with a next appointment / clients checked out | Any fall |
| Realised increase | Average ticket after / before - 1 | Below the planned percentage: prices are not being applied |

## How to get the numbers

1. **Hands-on hours.** Use check-in and check-out timestamps if your software records them, or have each groomer log start and finish per dog for two weeks each quarter. Hours at work is not the denominator.
2. **RPH by cell.** Export three months of appointments with service, price, breed and weight. Tag each with size band and coat type. A spreadsheet pivot gives median price and minutes per cell.
3. **Discounts and surcharges.** These only show up if they are line items. Stop editing prices by hand; use named discount and fee codes.
4. **Eligible surcharge events.** Tally by hand for 20 working days (matted, handling, fleas, late) and compare with fees billed.

Software capabilities: [`../software-booking-systems/`](../software-booking-systems/category-overview-and-must-have-features.md). Using AI tools to run this analysis: [`../../04-ai/`](../../04-ai/).

## A one-page monthly pricing dashboard

| Line | This month | Last month | Target |
|---|---|---|---|
| Grooms | | | |
| Service revenue | | | |
| Average ticket | | | |
| Hands-on hours | | | |
| Revenue per grooming hour | | | Shop rate |
| Discount rate | | | < 2% |
| Surcharge share | | | 3-5% (estimate) |
| New-client lead time (days) | | | 7-21 |
| Rebook-at-checkout rate | | | see [`../recurring-revenue-programs/`](../recurring-revenue-programs/metrics-ltv-and-rebook-rate.md) |
| Lowest three cells by RPH | | | within 15% of rate |

Ten minutes a month. The full business dashboard is in [`../unit-economics/kpi-dashboard.md`](../unit-economics/kpi-dashboard.md).

## Revenue impact estimate

Model shop used across this folder: 400 active clients, 7 visits a year, 2,800 grooms, $80 average ticket, **$224,000** service revenue, about 3,500 hands-on hours (RPH $64). All inputs are illustrative (unsourced); the method is what transfers.

### Why price is a strong lever

A 1% price rise with no lost visits adds $2,240 of revenue. How much of it is profit depends on who does the grooming:

| Assumed profit after owner wage (unsourced) | Owner-operated tables, keep 97% | All tables on 50% commission, keep 41% |
|---|---|---|
| 15% ($33,600) | +$2,170, or 6.5% more profit | +$920, or 2.7% |
| 7.5% ($16,800), the margin in the [salon P&L](../unit-economics/salon-pnl-model.md) | +$2,170, or 12.9% | +$920, or 5.5% |

A 1% rise in volume adds less in either case, because extra dogs also need supplies, hours and commission. One more dog per groomer per day (a 17% volume rise) still beats a 10% price rise in the [ranked levers](../unit-economics/levers-ranked-by-profit-impact.md), but only if you have the demand and the hands.

### The levers, sized

Effects are revenue, before commission and card fees.

| Lever | Mechanism | Annual effect | Where |
|---|---|---|---|
| 10% general increase | +$8 a ticket; scenario of 3 to 5% of visits lost | +$10,000 to $15,000 | [price-increase-playbook.md](./price-increase-playbook.md) |
| Correct underpriced large and curly cells | +$20 on 420 grooms, 10% of them lost | +$3,000 to $4,000, and 63 hours freed | [breed-size-coat-price-matrix.md](./breed-size-coat-price-matrix.md) |
| Collect surcharges | $10,640 available; assume 60% captured in year one | +$6,400 | [surcharges-and-fees.md](./surcharges-and-fees.md) |
| Minimum charge | $8 more on 500 small walk-in services | +$4,000 | [pricing-mistakes.md](./pricing-mistakes.md) |
| Cut percentage discounts | Discount rate from 2% to 1% | +$2,200 | [pricing-mistakes.md](./pricing-mistakes.md) |
| Premium tier alongside the increase | A third of clients choosing a +$15 package in one salon example ([Faver, Groomer to Groomer, 2021](https://www.groomertogroomer.com/?p=57589)); assume a quarter here: 700 grooms x $15 | +$10,500 gross, less product and time | [`../add-ons-upsells/`](../add-ons-upsells/package-and-tier-design.md) |

**Pricing-only total (first five rows): about $25,600 to $31,600 of revenue a year**, or 11 to 14%. The rows overlap (a corrected large-dog price is also raised by the general increase), so plan on **about $25,000**. An owner-operator keeps nearly all of that; a shop with every table on 50% commission keeps about $10,000. If 10% of visits disappear instead of 3 to 5%, the first row is zero and the total falls to about $15,000.

### By business type

| Type | Typical biggest pricing win | Rough size |
|---|---|---|
| Storefront salon | Annual increase plus surcharge capture | 8 to 12% of revenue |
| Mobile | First-pet minimum, zone fees, mobile premium of 20 to 40% or more ([mobile file](./mobile-and-house-call-pricing.md)) | In this folder's example, moving from $90 to $105 an hour is about $18,000 a year over 1,214 hours |
| Home-based solo | Pricing with local salons, not below them | About $22,000 a year in the worked example |
| Multi-location | Discount governance and zone pricing | 1 to 3% of revenue per store from discounts alone |

Sizes are derived from this folder's worked examples, not from industry data.

### What this estimate leaves out

- Clients lost may be the ones who cost the most to serve (chronic matting, lateness), which improves the picture.
- Staff on commission earn more from every increase, which helps retention; turnover cost is in [`../hiring-training-retention/turnover-cost-math.md`](../hiring-training-retention/turnover-cost-math.md).
- A higher price position changes who enquires. Acquisition effects belong to [`../../03-pet-marketing/`](../../03-pet-marketing/).
- No measured grooming-specific data on attrition after increases was found. The 3 to 5% loss is a scenario, not a finding. Always run the 10% row of the [playbook table](./price-increase-playbook.md) as well, and measure your own.

## Canada

Same metrics in CAD, calculated on pre-tax revenue (strip GST/HST before computing average ticket). For the price index, start from the [Canadian city tables](../canada-specifics/price-and-wage-benchmarks-cad.md).

## How a groomer makes money with this

1. This month, compute three numbers: average ticket, revenue per grooming hour, months since last increase. Compare RPH with your required rate; the gap times your annual hours is the dollar size of your pricing problem.
2. Turn discounts and surcharges into line items in your software so they can be reported.
3. Fill in the levers table with your own client count, visit frequency and ticket. Pick the two largest rows and schedule them.
4. Start the one-page dashboard and review it on the same day each month.
5. After any increase, track the four 90-day metrics; if visit interval lengthens, respond with standing appointments, not with a discount.
