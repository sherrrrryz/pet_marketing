---
title: Metrics — penetration, segment mix and research health, and how to measure them
domain: marketing
type: market-research-segmentation
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [local-market-sizing.md, customer-segmentation.md, benchmarks.md, revenue-impact.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../marketing-analytics-attribution/how-did-you-hear.md, ../customer-lifetime-value-unit-economics/cohort-analysis.md, ../retention-loyalty-memberships/churn-diagnosis.md, ../../02-pet-grooming/unit-economics/kpi-dashboard.md, ../../02-pet-grooming/capacity-scheduling/metrics.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Metrics

Twelve numbers that turn market research into something you can track. All come from a booking-software export plus the sizing worksheet in [scripts-and-templates.md](scripts-and-templates.md). Targets are rules of thumb (unsourced estimates); your own trend matters more than any target. General marketing KPIs are in [../marketing-analytics-attribution/kpi-dashboard.md](../marketing-analytics-attribution/kpi-dashboard.md).

## Market metrics

### 1. Penetration by ZIP

`active client households in ZIP / estimated dog households in ZIP`

"Active" means at least one visit in the last 12 months. Hypothetical example using the cluster from [local-market-sizing.md](local-market-sizing.md) and a 400-client salon:

| ZCTA | Client households | Dog households | Penetration |
|---|---|---|---|
| A | 230 | 4,982 | 4.62% |
| B | 120 | 3,591 | 3.34% |
| C | 50 | 2,417 | 2.07% |
| Total | 400 | 10,990 | 3.64% |

Reading it: A is the stronghold. B has 3,591 dog households at lower penetration; raising B to A's 4.62% would add 0.0462 x 3,591 - 120 = 46 households, worth about 46 x $467 average annual value ($186,650 / 400) = $21,500 a year. That is a ceiling: it assumes B's households are as willing to pay as A's and that you have about 255 open slots (46 x 5.55 visits). C is apartment-heavy and may never match A, so B is the growth ZIP.

Review quarterly. Falling penetration in a core ZIP is an early warning of a new competitor.

### 2. Share of local grooming visits

`your annual grooms / estimated annual visits in the trade area`

Use the low-case visit estimate. A solo groomer at 1,500 grooms in the hypothetical cluster holds 11.8%. This is the number to check before adding capacity: going from one groomer to four means going from 12% to 47% of low-case visits.

### 3. Dog households per groomer FTE

`dog households in area / groomer FTEs in area (all competitors plus you)`

A supply-pressure gauge. At the national average of 4 visits, each groomer needs about 313 paying households (1,500 / (1.2 x 4)), and 30-40% of dog households pay for grooming ([benchmarks.md](benchmarks.md)), so a market needs roughly 780-1,040 dog households per groomer to keep everyone busy (313 / 0.40 to 313 / 0.30). Well above that range suggests room; well below suggests price pressure.

### 4. Unmet requests per week

Count of bookings you could not take because you were full, from a one-week tally each quarter. Multiply by average ticket to state it in dollars. This is direct evidence of demand exceeding capacity and the trigger for price or capacity decisions.

## Segment metrics

### 5. Segment mix

Share of clients and of revenue in Standing, Regular, Occasional and One-time ([customer-segmentation.md](customer-segmentation.md)). Track quarterly. The direction to push: clients moving up a row.

| Health check | Target |
|---|---|
| Standing + Regular share of clients | over 50% |
| Standing + Regular share of revenue | over 80% |
| One-time share of last year's new clients | under 30% |

### 6. Revenue concentration

`revenue from top 20% of clients / total revenue`

High concentration is normal in grooming. Above about 60% means a handful of clients carry the business, so retention of that group deserves personal attention.

### 7. Revenue per groomer hour, by segment or dog type

`ticket / hours on the table (include bath and dry time)`

The basis for deciding who gets capacity and what to re-price ([frameworks.md](frameworks.md), model 7). Mobile: use **revenue per route hour**, adding drive time to the denominator.

### 8. Second-visit rate

`new clients who return within 10 weeks / new clients`

The single best indicator of whether you are attracting the right segment and delivering on the first visit. Compute it by acquisition source and by coat type. A source with a low second-visit rate is delivering the wrong customers even if its cost per lead is low.

### 9. Regulars per channel and cost per regular

`new clients from channel who reach 3+ visits in 6 months` and `channel spend / that count`

Replaces cost per lead as the figure used to move budget ([by-stage.md](by-stage.md)). Requires a source field on every client ([../marketing-analytics-attribution/how-did-you-hear.md](../marketing-analytics-attribution/how-did-you-hear.md)).

### 10. Target-segment share of new clients

`new clients matching the target segment / all new clients`

If the website and ads were rewritten for doodle and drop-coat cadence clients, this percentage should rise within a quarter. If it does not, the message is not reaching them.

## Territory metrics (mobile)

| Metric | Formula | Watch for |
|---|---|---|
| Stops inside core zones | in-zone stops / all stops | Below 85% |
| Average minutes between stops | total drive minutes / (stops - days) | Above 15 |
| Grooms per route day | grooms / days | Falling as territory spreads |
| Clients per street or subdivision | count of 2+ client clusters | Rising is the goal |

Route detail: [../../02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md](../../02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md).

## Research-health metrics

| Metric | Target |
|---|---|
| Client interviews completed, last 6 months | 5 or more |
| Non-return survey response rate | 20% or more by text (unsourced estimate; [client-survey-kit.md](client-survey-kit.md)) |
| Share of client records with breed, coat, ZIP and source filled in | 95% or more |
| Months since market size and competitor count were refreshed | 12 or fewer |
| Decisions made from the last research round | 3; zero means the research was wasted |

## One-page quarterly dashboard

```
MARKET            This qtr   Last qtr
Penetration, ZIP A   ____%     ____%
Penetration, ZIP B   ____%     ____%
Dog HH per FTE       ____      ____
Unmet requests/wk    ____      ____

SEGMENTS
Standing: clients / revenue %    ____ / ____
Regular: clients / revenue %     ____ / ____
Occasional: clients / revenue %  ____ / ____
One-time: clients / revenue %    ____ / ____
Second-visit rate                ____%
Target-segment share of new      ____%
Revenue per groomer hour: top segment $____  bottom segment $____

CHANNELS (cost per regular)
Google ____  Referral ____  Social ____  Mail ____
```

## How to compute them without special software

1. Export appointments for 12 months to a spreadsheet.
2. Pivot by client: count of visits, sum of revenue, first visit date, ZIP, source.
3. Add a segment column with a formula on visit count (13+ Standing, 6-12 Regular, 2-5 Occasional, 1 One-time; adjust to your cadence).
4. Pivot by ZIP for penetration; by segment for mix; by source for regulars per channel.
5. Save the file as a template. The quarterly refresh then takes under an hour.

## Measurement cautions

- Dog-household estimates carry error, so penetration is more reliable as a trend and for comparing ZIPs than as an absolute figure.
- Small counts swing widely. A source that brought 6 clients cannot be judged on its second-visit rate; wait for 20 or more ([../experimentation-testing/small-sample-testing.md](../experimentation-testing/small-sample-testing.md)).
- Count households, not pets, for penetration; count pets for capacity.

## How a groomer makes money with this

- Compute penetration by ZIP and aim the next quarter's local spend at the ZIP with strong demographics and the lowest penetration; in the example, closing the gap in ZIP B is worth up to about $21,500 a year in revenue, or about $8,600 after groomer pay, supplies and card fees. Set spending from the second figure.
- Track second-visit rate by source monthly and cut any source that stays under half your average once it has brought at least 20 clients (rule of thumb).
- Watch unmet requests; when they exceed about 10 a week for two quarters, raise prices or add capacity (unsourced threshold).
- Use revenue per groomer hour by segment to choose which waitlisted clients to accept first.
