---
title: Cohort Analysis for a Grooming Client Base
domain: marketing
type: customer-lifetime-value-unit-economics
angle: cohort-analysis
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [clv-calculation.md, metrics.md, scripts-and-templates.md, ../retention-loyalty-memberships/churn-diagnosis.md, ../lapsed-customer-reactivation/lapsed-segmentation.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../marketing-automation-crm/data-hygiene-and-fields.md, ../experimentation-testing/small-sample-testing.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Cohort analysis

A cohort is a group of clients who started in the same period. Cohort analysis follows each group forward and asks: how many came back, how often, and how much did they spend? It is the only way to see whether the business is getting better at keeping clients, because totals (revenue, active clients) mix old loyal clients with new uncertain ones. The method here is standard marketing analytics practice; all numbers are hypothetical.

## Why averages mislead

- **Old clients flatter the retention rate.** Clients who have been with you five years almost never leave. New clients leave often. A blended 80% retention can hide a 50% loss of first-timers.
- **Survivors get more loyal.** Within any cohort, the people most likely to leave do so first, so the cohort's retention rate rises with age even if nobody's loyalty changed. This is why "1 ÷ (1 − r)" with one r is an approximation and why the two-stage model in [clv-calculation.md](clv-calculation.md) works better.
- **Changes show up in new cohorts first.** If you added a rebooking script in June, the June cohort's second-visit rate shows the effect within 10 weeks. The overall retention number will not move for a year.

## The data you need

Export a visit log from your booking software: one row per completed appointment with client ID, date, amount, groomer, and (once per client) acquisition source. Most grooming and salon platforms export appointments or sales to CSV; if you cannot find it, ask support using the wording in [scripts-and-templates.md](scripts-and-templates.md).

Two sheets:

**Sheet `Visits`:** A = client ID, B = date, C = service revenue (no tips, no tax), D = groomer.

**Sheet `Clients`:** one row per client ID in column A, then:

| Col | Field | Formula (row 2) |
|---|---|---|
| B | First visit | `=MINIFS(Visits!B:B,Visits!A:A,A2)` |
| C | Cohort month | `=TEXT(B2,"yyyy-mm")` |
| D | Total visits | `=COUNTIFS(Visits!A:A,A2)` |
| E | Returned (2+ visits) | `=IF(D2>=2,1,0)` |
| F | Second visit within 90 days | `=IF(COUNTIFS(Visits!A:A,A2,Visits!B:B,">"&B2,Visits!B:B,"<="&B2+90)>0,1,0)` |
| G | Visits in first 12 months | `=COUNTIFS(Visits!A:A,A2,Visits!B:B,"<="&EDATE(B2,12))` |
| H | Revenue in first 12 months | `=SUMIFS(Visits!C:C,Visits!A:A,A2,Visits!B:B,"<="&EDATE(B2,12))` |
| I | Last visit | `=MAXIFS(Visits!B:B,Visits!A:A,A2)` |
| J | Active now (visit in last 84 days) | `=IF(TODAY()-I2<=84,1,0)` |
| K | Active in months 13 to 24 | `=IF(COUNTIFS(Visits!A:A,A2,Visits!B:B,">"&EDATE(B2,12),Visits!B:B,"<="&EDATE(B2,24))>0,1,0)` |
| L | Source | typed or looked up |

**Sheet `Cohorts`:** cohort months down column A (`2025-01`, `2025-02`, ...), then:

| Col | Metric | Formula (row 2) |
|---|---|---|
| B | New clients | `=COUNTIFS(Clients!C:C,A2)` |
| C | 90-day second-visit rate | `=SUMIFS(Clients!F:F,Clients!C:C,A2)/B2` |
| D | Visits per client, first 12 months | `=SUMIFS(Clients!G:G,Clients!C:C,A2)/B2` |
| E | Revenue per client, first 12 months | `=SUMIFS(Clients!H:H,Clients!C:C,A2)/B2` |
| F | 12-month contribution per client | `=E2*margin` (your contribution margin %) |
| G | Still active in year 2 | `=SUMIFS(Clients!K:K,Clients!C:C,A2)/B2` |

Only read a metric for cohorts old enough to have completed the window: 90-day rate for cohorts at least 3 months old, 12-month figures for cohorts at least 12 months old.

## Reading the table

Hypothetical salon, quarterly cohorts to keep counts readable:

| Cohort | New clients | 90-day second visit | Visits, first 12 mo | Revenue, first 12 mo | Active in year 2 |
|---|---|---|---|---|---|
| 2025 Q1 | 52 | 54% | 3.9 | $318 | 41% |
| 2025 Q2 | 61 | 52% | 3.7 | $305 | 39% |
| 2025 Q3 | 49 | 55% | 4.0 | $331 | 43% |
| 2025 Q4 (holiday promo) | 78 | 41% | 2.9 | $226 | 29% |
| 2026 Q1 (rebooking script added) | 55 | 65% | 4.6 | $388 | not yet known |

What it says:

- The holiday promotion brought the most new clients and the worst ones. 78 clients × $226 = $17,628 of first-year revenue; a normal quarter's 54 clients at $318 bring $17,172. The promotion produced 44% more clients and about 3% more revenue, before counting the discount.
- The rebooking script moved the 90-day rate from the mid-50s to 65%. At a 39.9% margin, first-year contribution per new client rose from about $127 to $155.
- Realized first-year contribution of about $127 to $155 is the figure to check against your formula. The [reference salon](standard-assumptions.md) predicts $146 per kept new client.

## Useful cuts

Run the same table with one extra condition in each COUNTIFS/SUMIFS:

- **By source** (`Clients!L:L,"Google Ads"`): gives CLV and second-visit rate per channel, which is what makes CAC comparisons fair ([cac-and-payback.md](cac-and-payback.md)).
- **By first groomer:** look up the groomer on each client's first visit. Differences of 15 to 20 points in second-visit rate between groomers are a coaching conversation, not a marketing problem.
- **By first service:** full groom vs bath vs nail trim.
- **By location** for chains.

## Small numbers

A solo groomer may get 3 new clients a month. Monthly cohorts of 3 are noise.

- Use quarterly or half-year cohorts until each has at least 30 clients (unsourced rule of thumb).
- Treat differences under 10 points on fewer than 50 clients as unproven.
- Prefer counts to percentages when small: "7 of 12 came back" is more honest than "58%". More on reading small samples in [../experimentation-testing/small-sample-testing.md](../experimentation-testing/small-sample-testing.md).

## A simpler annual check (no visit log)

If all you can export is a client list with first and last visit dates:

- Annual retention = clients who visited in both the prior year and this year ÷ clients who visited in the prior year.
- Second-visit rate = clients whose first visit was 4 to 16 months ago and whose last visit date is later than their first ÷ all clients whose first visit was in that window.

```
=COUNTIFS(first,">="&EDATE(TODAY(),-16),first,"<="&EDATE(TODAY(),-4),visits,">=2")
 /COUNTIFS(first,">="&EDATE(TODAY(),-16),first,"<="&EDATE(TODAY(),-4))
```

## How a groomer makes money with this

- Build the three sheets once; refresh the export monthly. The 90-day second-visit rate of your latest complete cohort is the earliest warning and the earliest proof you have.
- After any change (new check-out script, price rise, new groomer, a promotion), compare the next cohort against the previous three before deciding whether it worked.
- Cut by source once a quarter and rank channels by 12-month contribution per client minus CAC. Fund the top, starve the bottom.
- Cut by first groomer or location, find the best, and copy what they do at check-in and check-out ([../customer-experience-service-recovery/first-visit-experience.md](../customer-experience-service-recovery/first-visit-experience.md)).
