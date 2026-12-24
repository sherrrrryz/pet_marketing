---
title: People metrics and revenue impact estimate
domain: pet-grooming
type: hiring-training-retention
angle: hiring-metrics-and-revenue-impact
applies_to: [salon, mobile, multi-location]
revenue_lever: capacity
related: [./_overview.md, ./turnover-cost-math.md, ./performance-management.md, ./bather-to-groomer-apprenticeship.md, ./retention-and-culture.md, ./recruiting-channels-and-job-ads.md, ../unit-economics/kpi-dashboard.md, ../unit-economics/levers-ranked-by-profit-impact.md, ../capacity-scheduling/metrics.md, ../staffing-compensation/wage-benchmarks-us-canada.md]
sourcing: mixed
last_updated: 2026-12-24
---

# People metrics and revenue impact estimate

Individual production numbers (dogs per day, rebook rate, redo rate) are in [performance management](./performance-management.md). This file covers the shop-level people metrics: is the pipeline full, are people staying, and what is it worth in dollars.

## The eight metrics

| Metric | Formula | Benchmark or target | Frequency |
|---|---|---|---|
| Annual turnover rate | Departures in 12 months / average headcount | Economy-wide reference: about 40% total separations and 24% quits a year, from BLS's 2025 monthly averages of [3.3% and 2.0%](https://www.bls.gov/news.release/archives/jolts_03132026.htm) (unverified: official page not read). Target for groomers: under 20% (unsourced) | Quarterly, rolling 12 months |
| 90-day survival | New hires still employed at day 90 / new hires | 80%+ (unsourced) | Per hire |
| Time to fill | Days from vacancy (or notice) to first productive day | Bather under 21 days; groomer under 60 (unsourced) | Per opening |
| Table utilisation | Groomer-days worked / (tables x days open) | 85%+ (unsourced) | Monthly |
| Vacancy cost | Empty table-days x revenue per groomer-day x contribution % | As low as possible; see below | Monthly |
| Cost per hire | Ads + bonuses + paid tests + owner hours x rate | Groomer $1,500-$3,000; bather $400-$700 (unsourced). SHRM's all-industry average for non-executive hires was [$4,683 in 2024](https://www.surveymonkey.com/learn/employee-feedback/cost-of-employee-turnover/) (secondhand) | Per hire |
| Apprentice pipeline | Bathers at gate, apprentices by phase, expected graduation dates | At least one person in training per 3 tables (unsourced) | Monthly |
| Source quality | Hires and 90-day survivors by channel | Know your top two channels | Twice a year |

Also record, for each departure: tenure, role, stated reason, real reason if different, where they went, share of their clients retained at 90 days, and estimated cost using the [turnover calculator](./turnover-cost-math.md).

## A one-page tracker

Keep it in the same spreadsheet as the [KPI dashboard](../unit-economics/kpi-dashboard.md).

```
PEOPLE DASHBOARD — month: ______

Headcount: groomers __  apprentices __  bathers __  front desk __
Tables: __   Days open: __   Groomer-days worked: __   Utilisation: __%
Empty table-days this month: __  x $____/day x 0.__ = vacancy cost $____

Rolling 12 months: hires __  departures __  turnover __%
90-day survival (last 6 hires): __ of 6
Open roles: ______  days open: __
Candidates on bench (texted in last 6 months): __

Apprentice 1: phase __  dogs signed off __/240  expected graduation ______
Apprentice 2: ...

Stay interviews done this half-year: __ of __
Actions promised / completed: __ / __
```

## Reading the numbers

| Pattern | Likely cause | Go to |
|---|---|---|
| Low 90-day survival | Oversold job ad, chaotic first weeks, wrong hires | [job ads](./recruiting-channels-and-job-ads.md), [onboarding](./onboarding-and-sops.md) |
| Groomers leave at 12-24 months | No ladder, pay flat, going solo | [retention](./retention-and-culture.md) |
| Bathers leave at 3-5 months | No path to grooming, pay at retail level | [apprenticeship](./bather-to-groomer-apprenticeship.md) |
| Long time to fill | No bench, slow replies, pay below market | [recruiting](./recruiting-channels-and-job-ads.md), [wage benchmarks](../staffing-compensation/wage-benchmarks-us-canada.md) |
| One location or one manager with double the turnover | Management | [performance management](./performance-management.md) |
| High utilisation, long client waitlist, no apprentice | Growth capped by labour | Start an apprentice now |
| Client loss over 30% after departures | Clients belong to the groomer, not the shop | [client ownership](./non-competes-and-client-ownership.md) |

## Market reference points

For context when judging your own figures:

- US animal caretakers, the class that includes groomers: [365,300 jobs in 2025, 12% projected growth to 2035, about 62,800 openings a year](../../08-industry-data/wages-and-labor/bls-occupational-outlook.md).
- Hiring ranked as the number one problem and 41% booked three or more weeks out in a [2026 poll of 1,000+ groomers](https://thedailygroomer.beehiiv.com/p/the-state-of-the-grooming-industry).
- Pay in job ads, December 2026: [groomers $24.20 an hour, bathers $15.49](../../08-industry-data/wages-and-labor/indeed-pet-groomer-pay.md). Canada: median CAD $19.00 for dog groomers, 2024-25 Job Bank data ([wage benchmarks](../staffing-compensation/wage-benchmarks-us-canada.md)).

More in [groomer shortage data](./groomer-shortage-data.md).

## Revenue impact estimate

Model shop (all inputs are unsourced estimates; replace with yours): four tables, three groomers plus the owner managing, two bathers, $75 average ticket, 6 dogs per groomer-day, 250 days, contribution of $0.41 per revenue dollar, one groomer and one bather leaving per year, one table empty.

| Lever | Change | Math | Annual effect on contribution |
|---|---|---|---|
| Fill the empty fourth table by graduating an apprentice | +5 dogs a day | 5 x $75 x 250 = $93,750 x 0.41 | +$38,400 a year, after a one-time cost of about $9,900 to $21,800 |
| Halve groomer turnover | 1 departure a year to 1 every 2 years | $20,755 / 2 | +$10,400 |
| Shorten vacancy when it happens | 8 weeks to 3 weeks, on 0.5 events a year | ($5,166 - $1,937) x 0.5 | +$1,600 |
| Cut client loss at departure | 20% to 8%, on 0.5 events a year | ($9,225 - $3,690) x 0.5 | +$2,800 |
| Halve bather turnover | 1 a year to 1 every 2 years | $2,953 / 2 | +$1,500 |
| Scorecard coaching: rebook and add-ons | +$4 average ticket across 3 groomers | $4 x 18 dogs x 250 = $18,000 x 0.41 | +$7,400 |
| Retention package for 4 groomers | PTO, education, tools, bonus | 4 x $4,320 | -$17,300 |
| **Net, steady state** | | | **about +$45,000 a year** |
| **Net, year one** (apprentice graduates at month 10; training cost paid; retention package for 3) | | $38,400 x 2/12 - $9,900 (or $21,800) + $10,700 from the other lines | **about +$7,000 to -$4,700** |

Notes on the estimate:

- **Paid time off can cost more than the wage.** If nobody covers the table, 10 days off also loses about $1,845 of contribution per groomer (10 x $450 x 0.41), or about $7,400 for four. Take that off the $45,000 unless your 250 days already allow for it.
- The filled table is $38,400 of $62,100 in gross gains, or 62%, before the package cost. In this model a trained groomer adds about $38,000 a year of contribution after her own pay.
- Every input is an assumption. The turnover lines also carry the overlap described in [turnover cost math](./turnover-cost-math.md).
- Year one is thin or negative because training is paid before the table produces. Year two carries the full benefit.
- Nothing here assumes new demand has to be bought. It assumes the shop is turning dogs away, as shops booked three weeks out are. If your book is not full, fix demand first; see [../../03-pet-marketing/](../../03-pet-marketing/).
- A 5% price increase on the same shop adds about $16,900 of revenue on three groomers and $21,600 with four; after commission, payroll cost and card fees the shop keeps about 43.5%, or $7,300 to $9,400. That covers about half of the retention package ($13,000 for three groomers, $17,300 for four), not all of it. See [levers ranked by profit impact](../unit-economics/levers-ranked-by-profit-impact.md).

### Scaled to other business types

| Business | Main lever | Rough annual value (unsourced) |
|---|---|---|
| Home-based solo | Part-time bather adding 2 dogs a day | about $12,600 contribution, plus longevity of the groomer's body |
| Mobile, 2 vans | Keeping the second-van groomer one more year | Avoids a vacancy and lost clients that can cost more than the van keeps in a year ($7,000 to $24,000 after overtime) |
| Salon, 4 tables | As modelled | about $45,000 |
| Multi-location, 5 units | Academy filling one extra table per unit, turnover cut by a third | $200,000+ at steady state, before the trainer's pay and about $50,000 to $110,000 of first-year training cost |

## How a groomer makes money with this

1. Set up the one-page tracker this week; fill it in on the first Monday of each month. It takes 15 minutes.
2. Calculate last year's turnover rate and vacancy cost. Put the dollar figure, not the percentage, in front of yourself when deciding on raises, PTO and training spend.
3. If utilisation is under 85% because of an empty table and the client waitlist is long, the largest line in this model is starting an [apprentice](./bather-to-groomer-apprenticeship.md).
4. Review source quality twice a year and move your recruiting effort to the two channels that produce hires who last 90 days.
5. Re-run the revenue impact table with your own ticket, commission and turnover history, and use it as the business case for a price increase that funds the retention package.
