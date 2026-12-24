---
title: Client-mix metrics and the revenue impact of managing clients by type
domain: pet-grooming
type: customer-types-expectations
angle: metrics-and-revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [./client-lifetime-value.md, ./client-segments.md, ./high-value-vs-problem-clients.md, ./spend-and-frequency-data.md, ./mistakes-and-failure-modes.md, ../recurring-revenue-programs/metrics-ltv-and-rebook-rate.md, ../unit-economics/kpi-dashboard.md, ../capacity-scheduling/metrics.md, ../no-shows-deposits/benchmarks.md, ../customer-service-experience/service-metrics.md, ../software-booking-systems/category-overview-and-must-have-features.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Metrics and revenue impact

Shop-wide retention KPIs (rebook rate, retention, LTV formulas) are defined in [`../recurring-revenue-programs/metrics-ltv-and-rebook-rate.md`](../recurring-revenue-programs/metrics-ltv-and-rebook-rate.md). This file adds the **client-mix** metrics, the ones that tell you whether the right people are in the book, and estimates what managing by segment is worth.

Honest note on benchmarks: no published benchmark exists for most of these. Targets below are unsourced estimates meant as starting points; your own trend is the benchmark.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The eight client-mix metrics

| # | Metric | Formula | Target (unsourced estimate) | Cadence |
|---|---|---|---|---|
| 1 | Revenue concentration | Revenue from top 20% of clients / total revenue | 50-65%. Under 40% means few true regulars | Quarterly |
| 2 | Cadence share | Appointments from clients on a standing or prebooked schedule / all appointments | 60%+ salon; 85%+ mobile and home-based | Monthly |
| 3 | Coat compliance | Actual visits in 12 months / visits implied by the prescribed interval, per coat-need client | 80%+ | Quarterly |
| 4 | Interval drift | Clients whose last gap exceeded the prescribed interval by 2+ weeks / coat-need clients | Under 15% | Monthly |
| 5 | Segment mix | Share of appointments and revenue by segment tag | Set your own; watch the trend | Monthly |
| 6 | Grade mix | Share of active clients graded A, B, C, D | A+B at 70%+ | Quarterly |
| 7 | Revenue per table hour by segment | Segment revenue / segment table hours | Every segment within 15% of your target hourly rate | Quarterly |
| 8 | New-client second-visit rate by segment | New clients returning within 1.5x the prescribed interval / new clients | 60%+ overall; doodles and puppies 70%+ | Monthly |

For context on metric 3: the US average is about four professional grooms a year against the eight or nine a six-week coat needs ([APPA 2020 data in Frontiers, 2022](https://www.frontiersin.org/articles/10.3389/fvets.2022.827348/full)). On metric 8, figures of 30-40% or 30-50% of new clients not returning come from a business blog and a software vendor that show no data. Use your own.

Supporting service metrics (complaint rate, surprise-fee rate) are in [expectations-and-top-complaints](./expectations-and-top-complaints.md).

## How to get the data

1. **Export** 12 months of completed appointments: client, pet, date, service, price, groomer, duration.
2. **Add two columns** to the client list: segment tag and prescribed interval ([client-segments](./client-segments.md)). This is the only manual step: about 2 to 3 hours for 300 clients.
3. **Pivot:**
   - by client: visits, revenue, average gap between visits;
   - by segment: clients, visits, revenue, hours;
   - sort clients by revenue for metric 1.
4. **Compare** average gap to prescribed interval for metrics 3 and 4.

Check whether your software reports visits and revenue per client, and whether it can filter by tag. Compare options in [`../software-booking-systems/`](../software-booking-systems/category-overview-and-must-have-features.md).

## The monthly one-page report

```
CLIENT MIX REPORT                         Month: ________

Active clients (visited in last 12 months)        ____
New clients this month                            ____   returned from last month's new: ____%
Cadence share (standing + prebooked)              ____%  (target 60%+)

Segment        Clients   Appts   Revenue   $/table hr
MR regulars     ____      ____    ____       ____
DO doodles      ____      ____    ____       ____
DC double coat  ____      ____    ____       ____
SC short coat   ____      ____    ____       ____
PU puppies      ____      ____    ____       ____
SR seniors      ____      ____    ____       ____
CV / SP / PS    ____      ____    ____       ____

Interval drift list (2+ weeks over): ____ clients  -> call list attached
Clients re-graded: up ____  down ____  let go ____
Top complaint cause this month: ______________
```

## Revenue impact estimate

**Starting point.** Take the 300-client book in [client-lifetime-value](./client-lifetime-value.md), but assume it is not yet managed: 30 of the 90 small regulars come 5 times a year instead of 9, and 10 of the 45 doodles are twice-a-year rescues at $160. Revenue is then **$136,355** on 1,535 visits, with two groomers on 50% commission. All inputs are unsourced estimates.

| Action | Calculation | Extra visits | Revenue gain | Owner keeps |
|---|---|---|---|---|
| 1. Move 30 small regulars from 5 to 8 visits | 30 x 3 x $81 | 90 | $7,290 | $2,843 |
| 2. Move 10 rescue doodles to a schedule | 10 x ($944 - $320) | 60 | $6,240 | $2,434 |
| 3. Add $10 to doodle and double-coat grooms | 45 x 8 + 150 = 510 grooms x $10 | 0 | $5,100 | $2,219 |
| 4. Replace 15 one-off clients with new small regulars | 15 x ($729 - $65) | 120 | $9,960 | $3,884 |
| 5. Puppy intro series: 12 puppies, 7 convert, half a year of adult visits | 12 x $135 + 7 x $472 | 64 | $4,924 | $1,920 |
| **Total** | | **334** | **$33,514** | **about $13,300** |

"Owner keeps" is 39% of new-visit revenue and 43.5% of a price rise, before rent and other fixed costs. An owner who grooms the extra dogs herself keeps far more, but works the hours.

**Read it carefully:**

- **It needs open slots.** 334 visits is about seven a week. Two groomers have 2,880 slots a year ([slot arithmetic](./segments-by-business-type.md)), so there is room here. Check your own in [capacity metrics](../capacity-scheduling/metrics.md).
- **If you are full, only the price line works in full:** $5,100 of revenue, about $2,200 kept. Swapping a $65 one-off visit for an $81 regular visit adds just $16 a slot.
- **New clients are not free.** Finding 15 regulars at $190 to $285 each costs $2,850 to $4,275 in year one. That leaves roughly **$9,000 to $10,500**. Finding the 12 puppies costs too: at the $150 to $230 limit, another $1,800 to $2,760. With both, plan on roughly **$6,300 to $8,650**.
- **No price loss is assumed.** On a $118 groom a $10 rise is 8%. Losing about 8% of those visits would cancel the gain ([break-even](../pricing/price-increase-playbook.md)).
- **Not added in, to avoid double counting:** holding on to regulars. Each small regular who does not leave is $729 a year of revenue, or about $284 kept. Each prevented skipped visit is $81.

**What it costs in time.** About 3 hours to tag clients, 90 seconds per check-in (about 47 hours a year at 1,869 visits) and one hour a month for the report.

### Solo and mobile versions

| | Home-based solo (96-108 clients) | Mobile van (150 clients) |
|---|---|---|
| Biggest lever | If 70 slots are open: replacing 10 two-visit clients with 9-visit regulars, 10 x ($729 - $130) = $5,990 of revenue | Route-dense regulars only: recovering 75 lost visits a year at $140 a stop = $10,500 of revenue ([segments-by-business-type](./segments-by-business-type.md)) |
| Second lever | $5 price rise on 864 slots = $4,320, nearly all kept by a solo owner | Time-based price on large and double-coat dogs |
| Metric to watch | Grade mix; waitlist length | Cadence share (85%+); drive minutes per stop |

## Reading the trend: three warning patterns

1. **Busy but poorer.** Appointments up, revenue per table hour down: the mix has shifted to time-heavy or low-ticket segments. Check metric 7.
2. **Full book, rising new-client share.** New clients above about 15% of appointments in a mature shop (unsourced estimate) means regulars are leaking. Check metrics 4 and 8.
3. **Same clients, fewer visits.** Active client count flat, appointments down: interval stretching. In a 2026 survey 44% of US and 42% of Canadian owners who groom said inflation had reduced their use of grooming services ([Yummypets](https://globalpetindustry.com/article/brushing-up-on-grooming-data/)), and APPA reported lower grooming spend in 2025 ([APPA, 2026](https://americanpetproducts.org/news/americas-dog-owners-are-becoming-smarter-spenders)). Work the drift list.

## How a groomer makes money with this

1. **This week:** export the data, tag clients, and fill in the one-page report once. That gives the baseline.
2. **Pick the top two lines** in the impact table for your shop. If you have open slots, start with frequency (lines 1 and 2). If you are full and new clients wait four weeks, start with price (line 3), with 30 to 60 days' notice.
3. **Run the drift list every Monday:** contact every coat-need client who is two weeks past due with two open slots. Text only those with a written marketing opt-in, and include "Reply STOP to opt out"; phone the others.
4. **Review revenue per table hour by segment each quarter** and adjust prices where a segment sits more than 15% below target.
5. **Put one number on the wall:** cadence share. When it passes 60% in a salon or 85% in a van, the business depends much less on new clients.
