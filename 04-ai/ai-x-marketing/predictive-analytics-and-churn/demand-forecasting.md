---
title: Demand forecasting for a grooming book — weekly grooms, empty slots, staffing
domain: ai
type: predictive-analytics-and-churn
angle: demand-forecasting
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, spreadsheet-and-llm-methods.md, churn-and-lapse-scoring.md, when-data-is-too-small.md, playbook.md, ../../ai-x-pet-grooming/ai-booking-and-scheduling/waitlist-and-gap-filling.md, ../../ai-x-pet-grooming/ai-dynamic-pricing-and-quoting/_overview.md, ../../ai-x-pet-grooming/ai-hiring-and-staffing/_overview.md, ../../../02-pet-grooming/capacity-scheduling/capacity-math-dogs-per-day.md, ../../../01-marketing/seasonal-promotional-calendar/demand-seasonality.md, ../../../03-pet-marketing/seasonal-and-holiday-campaigns/slow-season-fillers.md, ../../../03-pet-marketing/seasonal-and-holiday-campaigns/holiday-rush-playbook.md, ../../../01-marketing/capacity-yield-management/demand-shaping.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Demand forecasting for a grooming book

A grooming business has an advantage most small businesses lack: demand is largely scheduled by coat growth. If you know each client's cycle and last visit, you know roughly when they are due. Forecasting here is less about clever models and more about combining three simple views: what happened this week last year, what is already on the books, and who is due.

The forecast is worth money only when it changes a decision 2-6 weeks ahead: staff hours, a bather shift, when to send rebook nudges, whether to run a slow-week filler, when to close new-client booking before a peak.

Running example: a three-groomer salon, about $35,000 a month at a $78 average ticket, so about 449 grooms a month or 104 a week. Capacity with a bather is 3 groomers × 5 days × 8 dogs = 120 slots a week (assumption; your own math is in [capacity-math-dogs-per-day](../../../02-pet-grooming/capacity-scheduling/capacity-math-dogs-per-day.md)).

## What the pattern usually looks like

There is no independent dataset on grooming seasonality that I could find; what exists is vendor and trade writing, and it is consistent. The weeks before Thanksgiving and Christmas are the peak, with clients booking six to eight weeks ahead ([Revelation Pets](https://www.revelationpets.com/blog/how-to-maximize-pet-grooming-appointments-before-the-holidays)). One point-of-sale vendor describes two dips in most U.S. markets, mid-January through February and late summer, with depth depending on climate and clientele ([FranPOS](https://franpos.com/grooming-slow-season)). A trade magazine adds weather, school terms and vacation season as local causes ([Groomer to Groomer](https://www.groomertogroomer.com/the-seasons-of-your-life-as-a-groomer/)). Your own two years of data beat all of it.

## The Weekly tab

Column A: week start dates (Mondays), from 104 weeks ago to 12 weeks ahead. Then:

```
B (completed grooms): =COUNTIFS(Visits!$D:$D,">="&A2,Visits!$D:$D,"<"&A2+7,Visits!$G:$G,"completed")
C (revenue):          =SUMIFS(Visits!$F:$F,Visits!$D:$D,">="&A2,Visits!$D:$D,"<"&A2+7,Visits!$G:$G,"completed")
D (booked, future):   =COUNTIFS(Visits!$D:$D,">="&A2,Visits!$D:$D,"<"&A2+7,Visits!$G:$G,"booked")
```

## Method 1: same week last year × recent growth

The simplest forecast that respects seasonality. In a cell (say `H1`), compute growth as the last 8 completed weeks over the same 8 weeks a year earlier. If the last completed week is row 105:

```
H1: =SUM(B98:B105)/SUM(B46:B53)
```

Forecast for a future week in row 108:

```
E108: =B56*$H$1
```

(row 56 is 52 weeks before row 108). Holidays move: Thanksgiving and Easter weeks should be matched to last year's holiday week by hand, not by row offset.

Example: the week of January 11, 2027. Same week last year 88 grooms; growth 1.05. Forecast 92.

## Method 2: pickup from what is already booked

If your export includes the date each booking was created, measure how full a week usually is at each lead time. For past weeks compute "booked as of N days before" ÷ final completed count, then average:

| Days before the week starts | Typical share of final count already booked (illustrative) |
|---|---|
| 28 | 45% |
| 21 | 58% |
| 14 | 72% |
| 7 | 88% |

```
F (pickup forecast): =D108/XLOOKUP(A108-Settings!$B$1,Pickup!$A$2:$A$5,Pickup!$B$2:$B$5,,-1)
```

Example: 18 days before January 11, the week has 58 bookings. Typical fill at 18 days sits between the 14-day and 21-day figures, about 65%, so the pickup forecast is 58 / 0.65 = 89. The formula as written takes the nearest shorter lead time in the table (14 days, 72%, giving 81), so either interpolate by hand or build the Pickup table in daily steps.

Without a booking-created date you cannot build the curve from history. Start recording it now: each Monday, write down the booked count for each of the next six weeks. In two months you have a usable curve.

The share of your book that is prebooked changes this curve a lot; a shop that rebooks 70% at checkout sees most of the week 6 weeks out. See [prebooking-system](../../../02-pet-grooming/recurring-revenue-programs/prebooking-system.md).

## Method 3: who is due (bottom-up)

Add to `Clients`:

```
AG (next_due): =E2+K2
```

On `Weekly`, count unbooked clients whose due date falls in the week, weighted by their chance of returning (`p_active`, column AB from [ltv-prediction.md](ltv-prediction.md)):

```
G (due, unbooked, weighted):
=SUMPRODUCT((Clients!$AG$2:$AG$1000>=A108)*(Clients!$AG$2:$AG$1000<A108+7)*(Clients!$N$2:$N$1000=FALSE)*Clients!$AB$2:$AB$1000)
```

A bottom-up week forecast is then booked × show rate + a share of G. Clients do not book exactly on their due date, so G is better read as a **pool** than a point forecast: "there are 40 unbooked clients due in the week of January 11, and 31 due the week after". That pool is your lever. If the forecast is short, those 71 names are who to contact first (text only the ones who opted in), and they are the clients most likely to say yes because they are due anyway.

## Combine and compare with capacity

| Week of Jan 11, 2027 | Value |
|---|---|
| Method 1 (last year × growth) | 92 |
| Method 2 (pickup) | 89 |
| Blend (simple average) | 90 |
| Capacity | 120 |
| Typical week | 104 |
| Shortfall vs typical | 14 grooms ≈ $1,092 of revenue |
| Empty slots vs capacity | 30 |
| Unbooked clients due that week and the week after (Method 3 pool) | 71 |

Averaging two simple forecasts is a standard way to cut error without adding complexity (model knowledge).

Decision table:

| Forecast vs capacity | Action 2-4 weeks ahead |
|---|---|
| Over 100% | Close online booking to new clients for that week, open a waitlist, add a bather shift or a Saturday, hold prices firm, pre-book regulars first. See [holiday-rush-playbook](../../../03-pet-marketing/seasonal-and-holiday-campaigns/holiday-rush-playbook.md) |
| 90-100% | Nothing. Protect buffers |
| 75-90% | Offer the due pool two specific slots, no discount: text clients who agreed to marketing texts and have not opted out (business name, "Any health change or bite since?", STOP line, 10am-7pm Mon-Sat, no legal holidays); call the rest and ask the same question |
| Under 75% | Due pool first, then at-risk list, then a filler offer for bath-only clients; trim hourly bather shifts; schedule training or deep cleaning. See [slow-season-fillers](../../../03-pet-marketing/seasonal-and-holiday-campaigns/slow-season-fillers.md) |

For the January week: contact the 71-client due pool on December 28, by text if they opted in and by phone if not. If one in five books into that week, that is 14 grooms and the gap to a typical week is closed, about $1,092 of revenue or $490 of contribution at 45%, for an hour of work and no discount. Some of those visits are pulled forward from later weeks; count about half as truly added.

## Built-in forecast functions

| Function | Where | Use |
|---|---|---|
| `FORECAST.LINEAR(x, known_y, known_x)` | Excel and Sheets | Trend only. Ignores seasons, so it under-forecasts December and over-forecasts January |
| `FORECAST.ETS(target_date, values, timeline, [seasonality])` | Excel desktop. Microsoft says it is not available in Excel for the web, iOS or Android ([Microsoft support](https://support.microsoft.com/en-us/excel/forecast-ets-function)) | Exponential smoothing with seasonality. Needs evenly spaced dates; tolerates up to 30% missing points per the same page |
| Google Sheets seasonal function | I could not confirm that Sheets has a native `FORECAST.ETS` (unverified; type it in a cell to check). A third-party add-on, ForecastSheets, offers Holt-Winters smoothing ([Workspace Marketplace](https://workspace.google.com/marketplace/app/forecastsheets/917435902005)); pricing unverified | |

Excel example for weekly data with yearly seasonality:

```
=FORECAST.ETS(A108,$B$2:$B$105,$A$2:$A$105,52)
```

With only 104 weeks you have exactly two cycles, which is the practical minimum for a 52-week season (model knowledge), and holiday weeks that shift dates will be smeared. In practice Method 1 plus Method 2 is as accurate and easier to explain. If you want a model-based third opinion, upload the weekly counts to an assistant with code execution and ask for a seasonal forecast with a backtest; prompt in [prompts-and-templates.md](prompts-and-templates.md).

## How accurate can this be?

Weekly counts are small numbers and small numbers are noisy. As a floor, a count averaging N varies by about ±√N from chance alone (a Poisson rule of thumb):

| Business | Typical week | Chance noise | Best realistic weekly error |
|---|---|---|---|
| 3-groomer salon | 104 | ±10 | about 8-10% |
| Mobile van, 6 dogs × 5 days | 30 | ±5.5 | about 15-20% |
| Home-based solo, 5 dogs × 5 days | 25 | ±5 | about 20% |

So a solo operator should forecast by month, not by week, and use Method 3's due pool as the weekly tool. Track accuracy with one cell:

```
MAPE: =AVERAGE(ARRAYFORMULA(ABS(B94:B105-E94:E105)/B94:B105))
```

(`ARRAYFORMULA` is Sheets; in Excel 365 drop it.) If your 12-week error is under about 12% for a salon, the forecast is good enough to schedule staff on. If Method 1 alone beats your blend, drop the blend.

## What AI adds, and what it does not

- Useful: an assistant builds the Weekly tab from the export, aligns moving holidays, backtests the three methods and tells you which wins in your data.
- Useful: turning the forecast into a plain weekly note ("Week of Jan 11 is 14 short; here are the 20 best clients to contact").
- Not useful for a single shop: weather-driven or event-driven machine learning forecasts. With about 100 weekly data points there is nothing for them to learn that the three methods miss.
- Demand-based pricing built on the forecast is covered in [ai-dynamic-pricing-and-quoting](../../ai-x-pet-grooming/ai-dynamic-pricing-and-quoting/_overview.md); gap filling on the day in [waitlist-and-gap-filling](../../ai-x-pet-grooming/ai-booking-and-scheduling/waitlist-and-gap-filling.md).

What to do with a forecast is covered in [demand shaping](../../../01-marketing/capacity-yield-management/demand-shaping.md).

## How a groomer makes money with this

1. Build the Weekly tab and compute Method 1 for the next 12 weeks. Mark every week under 85% of capacity.
2. For each weak week, pull the due pool (Method 3) three weeks ahead and offer two specific openings, by text to opted-in clients and by phone to the rest. In the example that fills one January week with about $1,092 of revenue and no discount, about half of it truly added.
3. Start logging booked-ahead counts every Monday so a pickup curve exists in two months.
4. For weeks forecast above capacity, pre-book regulars first and stop taking new one-time clients into those slots; a regular bumped in December is the client you lose in February.
5. Schedule hourly bather shifts from the forecast, not habit. Cutting two unneeded six-hour shifts a month at $17 an hour saves about $200 (unsourced estimate); adding one in a peak week that lets each groomer do one more dog a day adds 15 grooms, about $1,170 of revenue and $525 of contribution before the shift's wages.
