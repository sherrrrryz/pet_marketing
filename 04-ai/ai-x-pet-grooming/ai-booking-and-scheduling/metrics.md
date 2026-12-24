---
title: Metrics for booking and scheduling — what to measure and how
domain: ai
type: ai-booking-and-scheduling
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, capacity-math.md, revenue-impact.md, playbook.md, overbooking-and-buffers.md, waitlist-and-gap-filling.md, prompts-and-templates.md, ../no-show-prediction-and-prevention/_overview.md, ../../ai-x-marketing/ai-marketing-analytics-and-reporting/weekly-ai-report.md, ../ai-business-planning-and-finance/kpi-dashboard-in-a-spreadsheet.md, ../../cost-and-roi/measurement-plan.md, ../../../02-pet-grooming/capacity-scheduling/metrics.md, ../../../02-pet-grooming/unit-economics/kpi-dashboard.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Metrics

Twelve numbers describe how well your calendar turns hours into revenue. You do not need a dashboard product: a monthly export and the health-report prompt in [prompts-and-templates.md](prompts-and-templates.md) produce all of them. Target ranges below are working rules of thumb (unsourced estimates) — no public grooming benchmark set exists; your own trend matters more than any target.

## The scorecard

| # | Metric | Formula | Working target | If it is off |
|---|---|---|---|---|
| 1 | **Utilization** | Hands-on booked minutes / bookable minutes | 85-90% | Low with a waiting list: durations too long or holes. Low without: demand problem. Over 92%: running late; raise prices |
| 2 | **Dogs per groomer per day** | Completed dogs / groomer-days | Trend up, mix-adjusted | Compare only alongside metric 3; six baths are not six doodles |
| 3 | **Revenue per groomer paid hour** | Service revenue / paid hours | Trend up | The headline number for capacity decisions |
| 4 | **Revenue per booked minute, by service** | Price / hands-on minutes | Within 15% of shop average | Reprice or re-time the outliers |
| 5 | **Duration accuracy** | Median of (actual − booked) minutes, by service variant | Within +/-10 min | Adjust that variant's duration |
| 6 | **Late-day rate** | Days ending more than 20 min late / days worked | 5-20% | Above: add Flex or lengthen worst service. Below 5%: too much slack |
| 7 | **Gap fill rate** | Cancellation gaps refilled / cancellation gaps | 50-70% | Build standby list; faster routine |
| 8 | **Time to fill** | Minutes from cancellation to rebooked | Under 60 min for 24h+ notice | Offer in waves sooner |
| 9 | **Online booking share** | Online bookings / all bookings | Rising | Promote the link; simplify the page |
| 10 | **After-hours booking share** | Online bookings created outside open hours / online bookings | Your own baseline | Evidence of demand you would otherwise miss |
| 11 | **Re-size rate** | Bookings whose service or duration was changed after booking / bookings | Under 10%; new clients under 20% | Improve intake questions and service names |
| 12 | **Booking-page completion** | Completed bookings / booking starts | Trend up | Too many questions or steps |

No-show and late-cancel rates are tracked in the sibling type ([no-show-prediction-and-prevention](../no-show-prediction-and-prevention/_overview.md)); they feed metric 7 here.

## How to get each number

**Bookable minutes (for 1 and 3).** Write them down once per person: paid shift minus setup, cleanup, admin and paid breaks ([capacity-math.md](capacity-math.md)). Multiply by days worked. Do not use opening hours.

**Hands-on minutes (1, 4, 5).** Best: logged actual minutes. Acceptable: booked minutes, once your durations have been calibrated. Until then, utilization from booked minutes overstates reality for small dogs and understates it for large ones.

**Late-day rate (6).** Simplest reliable method: each groomer records the time they finished their last dog versus the scheduled end. A tick-box on the time log is enough.

**Gap log (7, 8).** One line per cancellation inside your refill window (say 72 hours): date, minutes, groomer, time cancelled, filled Y/N, time filled, source (waitlist / standby / walk-in / add-on), revenue recovered. A shared sheet works; some systems report waitlist conversions — ask your vendor.

**Online and after-hours share (9, 10).** Export bookings with "created at" timestamp and source. Filter source = online; count those with a created time outside opening hours.

**Google channel.** In the Business Profile, **Booking > Manage preferences > Featured book button > View performance** shows activity for integrated providers (described in [PPC Land's Dec 2026 report](https://ppc.land/google-hands-local-businesses-the-off-switch-for-their-booking-partners/); what the report contains is not detailed there). Add "How did you find us?" to intake as a cross-check.

**Re-size rate (11).** If your software logs edits, count appointments whose service changed after creation. Otherwise have the front desk tally for two weeks.

**Completion (12).** MoeGo lists abandoned bookings ([MoeGo scheduling](https://moego.pet/scheduling)); completion = completed / (completed + abandoned). Other systems may need website analytics on the booking page.

## Reading the numbers together

Single metrics mislead. Use pairs:

| Pattern | Meaning | Action |
|---|---|---|
| Utilization high, late-day rate high | Overpacked or durations too short | Add Flex; fix durations for the services with positive metric 5 |
| Utilization low, booked out two weeks | Durations too long or holes in the day | Shorten over-long variants; change display rules |
| Utilization low, open slots this week | Not enough demand | Marketing and rebooking, not scheduling |
| Dogs/day up, revenue/hour flat | Mix shifted to cheap, short services | Check revenue per minute; protect prime slots for higher-yield dogs |
| Revenue/hour differs 20%+ between groomers | Speed, mix or assignment bias | Check assignment fairness and per-staff durations |
| Fill rate low, standby list long | Routine too slow or poor fit filtering | Waves of three within 10 minutes; filter by minutes |
| Online share up, re-size rate up | Page lets wrong bookings in | Tighten service restrictions and intake |

## Cadence

- **Daily (2 minutes):** yesterday's finish time vs plan; gaps filled or not.
- **Weekly (10 minutes):** utilization and dogs per day per groomer; next week's soft days.
- **Monthly (30 minutes):** full scorecard; change at most three settings; note what you changed so next month's numbers can be read.
- **Every six months:** re-run the duration analysis.

Change few things at a time. With a small shop's volumes, a month is barely enough data to see one change; three simultaneous changes cannot be told apart.

## A simple scorecard layout

Keep one row per month in a spreadsheet:

```
Month | Groomer-days | Bookable min | Hands-on min | Utilization |
Dogs | Dogs/groomer-day | Service revenue | Paid hours | Rev/paid hr |
Late days | Late-day rate | Gaps | Gaps filled | Fill rate |
Recovered $ | Online bookings | After-hours online | Re-sized |
Changes made this month
```

The last column is the important one.

## Small-number cautions

- A solo groomer has about 20 working days a month. One bad day moves the late-day rate by 5 points. Look at three-month averages.
- Per-service figures with fewer than 8 appointments in the period are not reliable.
- Seasonality is real (pre-holiday peaks, summer shave-downs). Compare with the same month last year where you can.

## Proving the gain

To claim that a change worked, compare the four weeks before and after on metrics 1, 3 and 6 together. More dogs with a higher late-day rate is not a gain; it is borrowed time. The honest test: revenue per paid hour up, late-day rate flat or down, team not more tired. ROI method and measurement plans are in [cost-and-roi](../../cost-and-roi/measurement-plan.md).

## How a groomer makes money with this

- **Start with three numbers:** utilization, revenue per groomer paid hour, late-day rate. They take 15 minutes a month and tell you whether the schedule is too loose, too tight or priced too low.
- **Add the gap log.** You cannot improve a fill rate you do not record; moving it from 20% to 60% on 250 gaps a year is 100 dogs: $8,000 of revenue at $80, about $3,400 kept by a commission salon.
- **Use the pairs table to choose the next action** instead of guessing.
- **Raise prices, with 30 to 60 days' notice, when utilization stays above 90% and you are booked more than two weeks out**; the calendar is telling you demand exceeds supply.
- **Write down every change** so you learn which ones paid.
