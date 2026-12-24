---
title: Metrics — Measuring Average Ticket, Attach Rate and Their Guardrails
domain: marketing
type: upsell-cross-sell-average-ticket
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: upsell
related: [benchmarks.md, revenue-impact.md, scripts-and-templates.md, staff-incentives.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../customer-lifetime-value-unit-economics/cohort-analysis.md, ../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md, ../experimentation-testing/small-sample-testing.md, ../customer-experience-service-recovery/nps-csat-feedback.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Metrics

Track eight numbers and three guardrails. Leave required charges such as mat or flea fees out of attach rate; they are not sales. All can come from a booking/POS export plus the tally sheet in [scripts-and-templates.md](scripts-and-templates.md). Targets are unsourced working estimates; your own trend is the real benchmark (see [benchmarks.md](benchmarks.md) for why).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The eight numbers

| # | Metric | Formula | Cadence | Working target |
|---|---|---|---|---|
| 1 | **Average ticket** | (service + add-on + retail sales, excluding tips and tax) / paid visits | Weekly | Up 3-8% in 90 days |
| 2 | **Add-on attach rate** | visits with 1+ add-on / visits | Weekly | 25-35% |
| 3 | **Offer rate** | dogs offered something / dogs | Daily (tally) | 80%+ |
| 4 | **Acceptance rate** | offers accepted / offers made | Weekly | 25-40% |
| 5 | **Retail per visit** | retail sales / visits | Weekly | +$2-$3 over baseline |
| 6 | **Average cycle** | average weeks between consecutive visits of repeat clients | Monthly | Down 0.5-1 week |
| 7 | **Rebooked at checkout** | visits leaving with a next appointment / visits | Weekly | See [`../retention-loyalty-memberships/rebooking-systems.md`](../retention-loyalty-memberships/rebooking-systems.md) |
| 8 | **Revenue per groomer hour** | service + add-on sales / groomer hours on the floor | Monthly | Never falls when attach rises |

A useful ninth for a full shop is **dogs finished per groomer day**. If attach rises and this drops by even one dog a week, compare the lost $33.89 contribution with what the add-ons left you ([catalog](add-on-catalog-with-economics.md)).

Notes:

- **Attach = offer rate x acceptance rate.** If attach is low, look at which factor is low. Low offer rate is a habit problem (fix with tally and incentives). Low acceptance with a high offer rate is a menu, price or script problem.
- **Revenue per groomer hour** is the truth-teller in a full shop. If attach rises and this falls, you are selling slow add-ons.
- Report 1-5 and 7 **per staff member**. The spread is where the coaching is.
- Also useful: **add-ons per add-on ticket**, **package share of add-on tickets**, **retail attach rate** (visits with retail / visits), and **units per add-on** to decide what to cut.

## The three guardrails

Selling more is only good if clients stay. Watch these alongside.

| Guardrail | Formula | Red flag |
|---|---|---|
| **90-day return rate, add-on buyers vs non-buyers** | Clients who return within 90 days, split by whether last visit had an add-on | Buyers returning *less* than non-buyers |
| **Charge complaints and refunds** | Count per month of complaints, refunds or chargebacks mentioning price, fees or unapproved work | Any upward trend; any staff outlier |
| **Review language** | Reviews containing "upsell", "pushy", "hidden", "extra charge" | Any new occurrence |

Boulevard's platform data found add-on buyers 25% more likely to return within 90 days ([Boulevard](https://www.joinblvd.com/blog/boosting-revenue-with-add-ons)); if your split shows the opposite, look at how add-ons are being sold. With small numbers it may also be chance.

## How to pull the numbers

1. **Set up items correctly.** Each add-on, package and retail product is its own line item, with a category tag (Service / Add-on / Package / Retail). This is the step most shops are missing.
2. **Export "sales by item" and "sales by staff"** for the week. Most systems have both. Gingr, for example, has a report showing how often each add-on is applied ([Gingr](https://www.gingrapp.com/blog/a-guide-to-managing-add-ons-at-your-dog-grooming-business)).
3. **Attach rate** needs ticket-level data: count distinct tickets containing an Add-on or Package item. If your system cannot do this, export transactions to a spreadsheet and use a pivot table on ticket ID.
4. **Average cycle:** export appointment history, sort by client and date, subtract consecutive dates, average. Exclude gaps over 26 weeks (those are lapsed clients; see [`../lapsed-customer-reactivation/lapsed-segmentation.md`](../lapsed-customer-reactivation/lapsed-segmentation.md)).
5. **Offer rate:** only the tally sheet captures this. Keep the tally for at least the first 8 weeks, then sample one week a month.

## Worked example (hypothetical)

One week at the standard shop:

| | Shop | Groomer A | Groomer B |
|---|---|---|---|
| Visits | 60 | 31 | 29 |
| Sales (ex tips/tax) | $5,310 | $2,840 | $2,470 |
| Average ticket | $88.50 | $91.61 | $85.17 |
| Offers made | 44 | 29 | 15 |
| Offer rate | 73% | 94% | 52% |
| Accepted | 15 | 10 | 5 |
| Acceptance rate | 34% | 34% | 33% |
| Attach rate | 25% | 32% | 17% |

Reading it: both groomers convert about one offer in three. Groomer B's lower attach is entirely an **offer-rate** problem. The fix is not a better script; it is asking. If B asked on 94% of dogs at the same acceptance rate, B would sell about 9 add-ons instead of 5: at $14, about $56 a week or $2,800 a year in revenue from one person, of which the owner keeps about $1,120.

## Small-sample caution

At 60 visits a week, attach rate will bounce several points week to week by chance. Judge on 4-week rolling averages, and do not declare a script or price a winner on one week. Method in [`../experimentation-testing/small-sample-testing.md`](../experimentation-testing/small-sample-testing.md).

## Dashboard placement

Add average ticket, attach rate and retail per visit to the shop KPI sheet in [`../marketing-analytics-attribution/kpi-dashboard.md`](../marketing-analytics-attribution/kpi-dashboard.md). Revenue per groomer hour and utilization belong with [`../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md`](../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md).

## How a groomer makes money with this

- Tag every item in your POS as Service, Add-on, Package or Retail this week.
- Start the tally sheet tomorrow; offer rate is the cheapest number to move and it moves the rest.
- Every Monday, fill the weekly scorecard and split attach into offer rate and acceptance rate before deciding what to fix.
- Once a quarter, compare 90-day return for add-on buyers versus non-buyers and read reviews for charge complaints.
