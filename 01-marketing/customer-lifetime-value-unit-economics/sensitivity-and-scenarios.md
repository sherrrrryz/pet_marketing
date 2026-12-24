---
title: Sensitivity and Scenarios: Which Number Matters Most
domain: marketing
type: customer-lifetime-value-unit-economics
angle: sensitivity-and-scenarios
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [standard-assumptions.md, worked-models.md, revenue-impact.md, clv-calculation.md, ../../02-pet-grooming/unit-economics/levers-ranked-by-profit-impact.md, ../../05-lead-conversion/pet-industry-specifics/groomer-dollar-math/sensitivity-table.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Sensitivity and scenarios

Every model rests on guesses. This page shows which guesses change the answer, so you know what to measure first. It uses the [example salon](standard-assumptions.md). The ranges are the author's judgment, not published ranges.

**Short answer.** For the value of a *client*, how many regulars stay each year matters most. For this year's *profit*, ticket, groomer pay and how full you are matter most. Supplies and ad cost come last.

## What moves the value of a new client

Base case: $537 of lifetime contribution. One input changes at a time.

| Input | Low | Middle | High | Client value, low to high | Spread |
|---|---|---|---|---|---|
| Regulars who stay each year | 65% | 75% | 85% | $388 to $885 | **$497** |
| New clients who become regulars | 40% | 55% | 70% | $400 to $674 | $274 |
| Visits a year | 5 | 7 | 8.5 | $388 to $649 | $261 |
| Ticket, small-dog to large-dog price | $65 | $85 | $95 | $399 to $606 | $207 |
| Groomer commission | 55% | 50% | 45% | $465 to $610 | $145 |
| Supplies per groom | $4 | $3 | $2 | $521 to $553 | $32 |

The visits range matters. The best survey figure is about **four** professional grooms a year per dog ([APPA, 2020](../../08-industry-data/pet-owner-demographics/grooming-usage-rates.md)), counting occasional users. At four visits a year for your regulars, the client is worth $313, not $537. Seven is what a dog on a cycle of about 7½ weeks does. Check yours before trusting the base case.

Published research points the same way. A study of five public companies found that a 1% better retention rate raised customer value by 2.45% to 6.75%. A 1% better margin raised it by about 1%, and a 1% lower acquisition cost by 0.02% to 0.32% ([Gupta, Lehmann and Stuart](https://business.columbia.edu/sites/default/files-efs/pubfiles/534/Valuing_Customers--JMR_2003.pdf)). None was a grooming business. In this salon model, 1% better retention (75% to 75.75%) adds 3.0% and a 1% higher ticket adds 1.1%.

## What moves this year's profit

Base case: $20,000 after all grooming, the owner's included, is paid at commission. Volume stays at 3,600 grooms unless the row says otherwise.

| Input | Low case | High case | Yearly profit, low to high | Spread |
|---|---|---|---|---|
| Ticket | $65 | $95 | −$11,400 to $35,700 | **$47,100** |
| Groomer commission | 55% | 45% | $3,500 to $36,500 | $33,000 |
| Slots filled | 70% | 90% | $4,700 to $35,200 | $30,500 |
| Fixed costs | +10% | −10% | $9,800 to $30,200 | $20,400 |
| Supplies per groom | $4 | $2 | $16,400 to $23,600 | $7,200 |

Two warnings. Cutting commission from 50% to 45% looks like $16,500, but losing one groomer can cost more ([02's ranking of levers](../../02-pet-grooming/unit-economics/levers-ranked-by-profit-impact.md)). And the ticket row assumes nobody leaves.

02's salon model, built separately with an $80 ticket and 45% commission, also puts dogs per day and price ahead of purchasing.

## Three scenarios

Weak numbers tend to come together, so changing one at a time understates the risk.

| | Low | Middle | High |
|---|---|---|---|
| **Inputs** | | | |
| Ticket | $65 | $85 | $95 |
| Become regulars | 40% | 55% | 70% |
| Visits a year | 5 | 7 | 8.5 |
| Stay each year | 65% | 75% | 85% |
| **Results** | | | |
| Contribution per visit | $25.17 | $33.89 | $38.25 |
| First-year revenue, kept client | $169 | $365.50 | $594 |
| First-year contribution, kept client | $65 | $146 | $239 |
| Lifetime contribution, new client | **$159** | **$537** | **$1,529** |
| Most to pay for a client | $45 | $90 | $145 |
| Payback on a $63 client | 5th visit | 3rd visit | 2nd visit |
| New clients a year to hold 3,600 grooms | 630 | 234 | 91 |

**How to read it**

- Client value runs from $159 to $1,529, nearly ten to one. A lifetime value built on guesses is a range, not a number.
- At a $63 cost per client, the low salon should not buy search ads: its limit is $45. The other two can. Same ads, different shop.
- The low salon needs 630 new clients a year to stand still, 12 a week. It has a retention problem that marketing cannot outrun.
- The high case is a ceiling to test yourself against. It caps nothing for dogs that die or families that move, so use a [five-year cap](clv-calculation.md) before borrowing against it.

## Decisions that survive all three

| Decision | Low | Middle | High | Verdict |
|---|---|---|---|---|
| Offer the next appointment at checkout | Yes | Yes | Yes | Do it now |
| Text lapsed clients who agreed to texts, when slots are open | Yes | Yes | Yes | Do it now |
| Search ads at $63 per client, slots open | No | Yes | Yes | Measure your regular rate first |
| $128 postcards ([channel table](cac-and-payback.md)) | No | No | Yes | Only with proven retention |
| Any paid ads with a full book | No | No | No | Raise price instead |

If a decision changes with the scenario, measure the input behind it before you spend.

## What to measure first

1. **Visits a year and contribution per visit.** You already have the data. One hour.
2. **Share of new clients who reach a third visit.** One export.
3. **Yearly retention.** It moves client value most and needs two years of history. Until then use 65%, 75% and 85% side by side.
4. **Supplies.** Last. A 33% mistake moves client value by 3%.

For owner-operators the order changes. Retention hardly affects a full book, while price and hours do ([by business type](by-business-type.md)). For lead handling, use [05's sensitivity table](../../05-lead-conversion/pet-industry-specifics/groomer-dollar-math/sensitivity-table.md).

## How a groomer makes money with this

- Find which column you are closest to. If it is the low one, stop buying clients and fix rebooking first.
- Before any spend over $500, work it in the low and middle columns. Go ahead only if you can live with the low one.
- Test one input for 90 days, then move that input in [the spreadsheet](model-spreadsheet.csv.md) and see what it was worth.
