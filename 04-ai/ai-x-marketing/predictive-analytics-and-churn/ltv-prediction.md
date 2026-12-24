---
title: Lifetime value prediction for a grooming client list
domain: ai
type: predictive-analytics-and-churn
angle: ltv-prediction
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, spreadsheet-and-llm-methods.md, churn-and-lapse-scoring.md, when-data-is-too-small.md, revenue-impact.md, ../ai-paid-ads/_overview.md, ../ai-personalization-and-segmentation/_overview.md, ../../cost-and-roi/roi-formulas.md, ../../../01-marketing/customer-lifetime-value-unit-economics/clv-calculation.md, ../../../01-marketing/customer-lifetime-value-unit-economics/allowable-acquisition-cost.md, ../../../03-pet-marketing/marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md, ../../../02-pet-grooming/recurring-revenue-programs/metrics-ltv-and-rebook-rate.md, ../../../05-lead-conversion/pet-industry-specifics/first-visit-to-standing-appointment/]
sourcing: mixed
last_updated: 2026-12-24
---

# Lifetime value prediction

Lifetime value (LTV) prediction answers three money questions: how much can I pay to get a new client, which existing clients deserve protection, and which kind of client should my marketing aim at. The general formula and its theory are in [clv-calculation.md](../../../01-marketing/customer-lifetime-value-unit-economics/clv-calculation.md). This file is the predictive, per-client version that runs on the workbook from [spreadsheet-and-llm-methods.md](spreadsheet-and-llm-methods.md).

Assumptions used throughout (state yours in `Settings`): contribution margin on an extra groom 45% after groomer commission, supplies and card fees (unsourced estimate; see [break-even-and-contribution-margin](../../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md) for your own figure); three-year horizon; no discounting, because over three years it changes the answer by a few percent and adds a way to make errors.

## Three numbers, not one

| Number | Question it answers | Built from |
|---|---|---|
| Next-12-month value of an existing client | Who do I protect, who gets the Saturday slot | Their own ticket and cycle × chance they are still active |
| Three-year value of an existing client | Is this client worth a personal call, a pickup favour, a price hold | Above × annual retention |
| Expected value of a brand-new client | What can I spend to acquire one | First ticket + chance of a second visit × ongoing value |

## Measure two rates first

**Annual retention of active clients (r).** Add two flag columns to `Clients`:

```
Z  (active_2025): =COUNTIFS(Visits!$A:$A,A2,Visits!$D:$D,">="&DATE(2025,1,1),Visits!$D:$D,"<"&DATE(2026,1,1),Visits!$G:$G,"completed")>=2
AA (active_2026): =COUNTIFS(Visits!$A:$A,A2,Visits!$D:$D,">="&DATE(2026,1,1),Visits!$D:$D,"<"&DATE(2027,1,1),Visits!$G:$G,"completed")>=1
```

```
r: =COUNTIFS(Clients!$Z:$Z,TRUE,Clients!$AA:$AA,TRUE)/COUNTIF(Clients!$Z:$Z,TRUE)
```

Move both years forward each January. "Active" here means two or more visits in the base year, so one-time visitors do not drag the figure down; they are handled separately below. Put the result in `Settings!B4`. A healthy grooming book should land above general salon figures: Phorest reports roughly 68% retention for existing hair-salon clients ([Phorest](https://www.phorest.com/?p=10215)). Grooming is a recurring need with fewer substitutes, and 75-85% is a plausible range for established regulars (unsourced estimate).

**Second-visit rate (p2).** Of new clients who had time to come back, what share did?

```
=COUNTIFS(Clients!$D:$D,"<"&Settings!$B$1-180,Clients!$D:$D,">="&Settings!$B$1-545,Clients!$F:$F,">=2")
 /COUNTIFS(Clients!$D:$D,"<"&Settings!$B$1-180,Clients!$D:$D,">="&Settings!$B$1-545)
```

That takes everyone whose first visit was 6 to 18 months ago and counts who has two or more visits. A 24-month export can make an old, occasional client look new; if your software stores a client-created date, use it for `first_visit` here. No measured second-visit rate for grooming has been published. Figures of 45% to 70% on business-plan blogs name no source, so compare yourself with your own last quarter instead.

## Per-client columns

P(active) comes from the backtest table in [churn-and-lapse-scoring.md](churn-and-lapse-scoring.md). Put your five bucket rates in `Settings!G2:H6` (lower bound of lateness in G, return rate in H) and add:

| Col | Name | Formula |
|---|---|---|
| AB | p_active | `=IF(N2,0.95,IF(Q2="Y",0.95,XLOOKUP(M2,Settings!$G$2:$G$6,Settings!$H$2:$H$6,0.04,-1)))` |
| AC | next12_value | `=T2*AB2` |
| AD | value_3yr | `=AC2*(1+Settings!$B$4+Settings!$B$4^2)` |
| AE | margin_3yr | `=AD2*Settings!$B$3` |

`XLOOKUP(..., -1)` returns the row for the largest lower bound not above the client's lateness. With G = 0, 1, 1.5, 2.5, 4 and H = 0.90, 0.65, 0.31, 0.11, 0.04, a client at lateness 1.9 gets 0.31. Booked and standing clients get 0.95 (an assumption; use your own show-and-stay rate).

Using a 90-day return rate as "probability still active" is a simplification. It is slightly conservative for on-cycle clients and it is the best a small list supports.

### Worked rows (r = 0.80, margin 45%)

| Client | Annual value (T) | p_active | Next 12 mo | 3-year value | 3-year margin |
|---|---|---|---|---|---|
| Coco, shih tzu, standing 4-weekly, $72 | $876 | 0.95 | $832 | $2,030 | $914 |
| Doodle on a 5-week cycle, $105, on cycle | $1,095 | 0.90 | $986 | $2,405 | $1,082 |
| Bella, doodle, $95, at risk | $708 | 0.31 | $219 | $535 | $241 |
| Lab, bath every 12 weeks, $55, on cycle | $239 | 0.90 | $215 | $525 | $236 |

The multiplier is 1 + 0.8 + 0.64 = 2.44.

Three readings:

1. **A 4.6x spread between ordinary clients.** The 5-week doodle is worth $1,095 a year at full activity; the 12-week lab $239. Both are "a client" in a headcount report.
2. **Bella's number is the cost of doing nothing.** At full activity she is worth $708 × 2.44 = $1,728 over three years. Today's expected value is $535. The $1,193 difference is the revenue a successful save is worth, about $540 of it margin, and it justifies a ten-minute call from the owner.
3. **Frequency beats ticket.** Coco's ticket is lower than Bella's but her three-year value is nearly four times higher, because she comes twelve times a year and is close to certain to stay.

## New-client expected value

```
= first_ticket + p2 × typical_annual_value × (1 + r + r^2)
```

Three-groomer salon example: first ticket $85, p2 = 0.55, typical annual value of a retained client $590 (the median of column T among clients with 3+ visits), r = 0.80.

- $85 + 0.55 × $590 × 2.44 = $85 + $792 = **$877 of three-year revenue**
- At 45% margin: **about $395 of contribution**

So the salon can pay up to roughly $130 to acquire a client and still keep a 3:1 margin-to-cost ratio; what ratio to demand is in [allowable-acquisition-cost.md](../../../01-marketing/customer-lifetime-value-unit-economics/allowable-acquisition-cost.md).

The formula also shows where the leverage is. Raise p2 from 0.55 to 0.65 and each new client is worth 0.10 × $590 × 2.44 = **$144 more** in revenue, about $65 of it margin. At 25 new clients a month that is $3,600 of future revenue added per monthly cohort, about $43,000 per year of cohorts, without one extra lead. That is why the first-visit rebook is the highest-value prediction-driven action in most shops: see [first-visit-to-standing-appointment](../../../05-lead-conversion/pet-industry-specifics/first-visit-to-standing-appointment/).

## LTV by segment: where to point marketing

Pivot `Clients` (first visit more than 12 months ago) by a segment column and show count, share with 2+ visits, and average total spend in the first 12 months.

For first-12-month spend add:

```
AF: =SUMIFS(Visits!$F:$F,Visits!$A:$A,A2,Visits!$D:$D,"<"&D2+365,Visits!$G:$G,"completed")
```

Illustrative output (invented; shape is typical):

| Segment | Clients | Came back | First-12-month spend | Read |
|---|---|---|---|---|
| Referral | 64 | 78% | $610 | Best source; fund a referral reward (never for a vet clinic or its staff) |
| Google search / Maps | 118 | 61% | $470 | Solid |
| Paid social offer | 41 | 39% | $240 | Discount shoppers; cap the budget |
| Doodles and poodle mixes | 96 | 74% | $720 | Aim ads and content here |
| Short coat, bath only | 88 | 48% | $210 | Fine as filler for slow weeks, poor ad target |

With 41 clients in a row, a 39% rate carries a margin of about ±15 points, so act on big gaps only. Rules for that are in [when-data-is-too-small.md](when-data-is-too-small.md). To feed value back into ad platforms so they optimize for good clients, see [conversion-tracking-for-ai-bidding](../ai-paid-ads/conversion-tracking-for-ai-bidding.md).

## What about real CLV models?

The academic standard for businesses without contracts is the BG/NBD model, which needs only each customer's recency and frequency; its authors publish a step-by-step Excel implementation that fits the parameters with Solver ([Fader, Hardie and Lee's spreadsheet note](https://brucehardie.com/notes/004/bgnbd_spreadsheet_note.pdf); more notes at [brucehardie.com](https://brucehardie.com/notes)). An assistant with code execution can fit the same model in Python in a few minutes.

It is rarely worth it for a groomer:

- The model assumes purchases arrive at random around an average rate. Grooming visits are regular by design, which is exactly the information column K already uses.
- Under about 1,000 clients the fitted parameters are unstable (unsourced estimate), and the output ranks clients almost identically to `next12_value`.
- You cannot explain it to a front-desk employee. You can explain "she is two cycles late and worth $700 a year".

Use it only as a cross-check at multi-location scale, or when a buyer or lender wants a client-base valuation.

Platform-built predicted CLV has its own floor: Klaviyo will not compute it until an account has at least 500 customers with orders, 180 days of history, and some customers with three or more orders ([Klaviyo help](https://help.klaviyo.com/hc/en-us/articles/360020919731)).

## Mistakes specific to LTV

- **Using revenue as value.** A $110 groom that takes 2.5 hours can be worth less than a $70 groom that takes one. If you track minutes per dog, rank by margin per hour instead.
- **Averaging everyone.** One blended LTV hides the 4.6x spread. Always look at the distribution: `=PERCENTILE(Clients!AC:AC,0.9)` against the median.
- **Counting one-and-done clients in retention.** It makes regulars look disloyal and new-client acquisition look better than it is. Keep p2 and r separate.
- **Projecting ten years.** A dog's grooming life is finite and people move. Three years is defensible; beyond that you are guessing.
- **Ignoring household value.** Two dogs on one client_id is one decision-maker. Score the household.

## How a groomer makes money with this

1. Compute r and p2 this week. They are two cells and they tell you whether your problem is keeping regulars or converting first-timers.
2. Sort by `margin_3yr`. Tag the top 20% as VIP in your software: first call on holiday slots, their groomer of choice, never bumped. Losing one costs about $1,000 of margin.
3. Set an acquisition ceiling from the new-client formula (about $130 in the salon example) and stop any channel whose cost per booked new client exceeds it.
4. Put effort into p2 before buying more leads: a 10-point gain is worth $144 of revenue ($65 of margin) per new client in the example.
5. Shift ad and content targeting toward the segments with the highest first-12-month spend, and stop discounting to segments that do not come back.
