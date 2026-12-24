---
title: Metrics — Measuring Price and Offer Changes
domain: marketing
type: offers-pricing-psychology
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [benchmarks.md, tools-and-vendors.md, revenue-impact.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../experimentation-testing/price-testing.md, ../experimentation-testing/small-sample-testing.md, ../customer-lifetime-value-unit-economics/cohort-analysis.md, ../retention-loyalty-memberships/churn-diagnosis.md, ../upsell-cross-sell-average-ticket/metrics.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Metrics — Measuring Price and Offer Changes

A small shop cannot run a clean A/B test on price. It can keep a baseline, change one thing at a time, and compare like periods. This file defines what to track. Targets are unsourced starting points from [benchmarks.md](benchmarks.md); your own trend is the real benchmark. General dashboard: [`../marketing-analytics-attribution/kpi-dashboard.md`](../marketing-analytics-attribution/kpi-dashboard.md).

## The core eleven

| # | Metric | Formula | Cadence | Why |
|---|---|---|---|---|
| 1 | Average ticket (net) | Net service revenue ÷ completed grooms | Weekly | Headline result of price, mix and discounts |
| 2 | Revenue per table-hour | Net service revenue ÷ groomer hours on dogs | Monthly, by dog category | The truest price metric for a capacity-bound business |
| 3 | Price realization | Net revenue ÷ (list price × grooms) | Monthly | Share of list price you actually pocket |
| 4 | Discount rate | Discounts ÷ gross service revenue | Monthly, by code and employee | Leakage; policy compliance |
| 5 | Tier mix | % of grooms in Good / Better / Best | Weekly, by groomer and channel | Whether the menu and scripts work |
| 6 | Visits per active client per year | Grooms ÷ active clients | Quarterly | Detects clients stretching intervals after an increase |
| 7 | Client loss after increase (use with metric 6: total visits lost is what break-even measures) | Clients active before with no visit and no future booking by day 90 ÷ clients active before | Day 60 and 90 | Compare with break-even |
| 8 | Price-objection rate | Inquiries or checkouts with a price objection ÷ total | Weekly for 60 days after a change | Near zero = under-priced |
| 9 | New-inquiry conversion | New-client bookings ÷ new inquiries | Monthly | Whether new-client prices have gone past the market |
| 10 | Second-visit rate by offer | New clients returning within 8 weeks ÷ new clients | Monthly, by offer and channel | Offer quality |
| 11 | Guarantee claim rate | Re-grooms + refunds ÷ grooms | Monthly, by groomer | Cost of the guarantee; training signal |

Add-on attach rate and retail attach are tracked in [`../upsell-cross-sell-average-ticket/metrics.md`](../upsell-cross-sell-average-ticket/metrics.md).

## Baseline before any change

Record for the trailing 12 months and the trailing 8 weeks: metrics 1-6 and 9, plus days booked out for the next open weekday and Saturday. Save the file with the date. Without it, every later number is an argument.

## Reading a price increase

The most common misread: "we lost clients" based on three loud conversations. Use this sequence at day 90.

1. **Count** clients lost (metric 7). Subtract your normal 90-day attrition from the same period last year — some of those clients would have left anyway (moved, pet died).
2. **Convert to visits.** Total visits lost = 1 − (1 − excess client loss) × (1 − drop in visits per client). Compare that with your break-even ([frameworks.md](frameworks.md)).
3. **Check interval stretch** (metric 6): a client who moves from 6 to 8 weeks has cut their spend 25% without "leaving". If average interval lengthened by more than about a week, promote the frequency price or maintenance bath.
4. **Check tier downshift** (metric 5): some clients respond by dropping a tier. Net ticket (metric 1) captures the combined effect.
5. **Check capacity refill:** were vacated slots resold, and at what price?

**Worked reading (hypothetical).** Commission salon paying 50%: 400 active clients; 8% increase; margin 45%; break-even loss of visits 8.2% ([commission formula](frameworks.md)). At day 90: 31 clients gone; same quarter last year 19 gone. Excess loss = 12 = 3.0%. Average interval 6.1 → 6.3 weeks (−3% visits). Tier mix unchanged. Net ticket +7.6%. Total visits lost = 1 − 0.97 × 0.97 = 5.9%, inside the 8.2% break-even but not by much, and half of it came from longer gaps, not departures. Verdict, before refilling slots: revenue up 1.076 × 0.941 − 1 ≈ 1.2%; owner contribution up about 2%, because groomers received half the rise; groomers' total pay up about 1.2%. An owner-operator with the same numbers would be up about 10% on contribution. Fix the interval drift first, then schedule the next increase.

## Reading an offer

For each offer and each channel code:

```
Cost per new client   = (offer cost + channel cost) ÷ new clients
Second-visit rate     = returned within 8 weeks ÷ new clients
Cost per retained     = total cost ÷ clients with 2+ visits
12-month contribution = visits × ticket × margin, for that cohort
```

Compare offers on **cost per retained client**, never on redemptions. Cohort method: [`../customer-lifetime-value-unit-economics/cohort-analysis.md`](../customer-lifetime-value-unit-economics/cohort-analysis.md).

## Small-sample discipline

- **One change at a time** where possible; if you change price and menu together, accept that you can only read the combined effect.
- **Compare to the same weeks last year**, not to last month — grooming is seasonal ([`../seasonal-promotional-calendar/demand-seasonality.md`](../seasonal-promotional-calendar/demand-seasonality.md)).
- **Wait for a full visit cycle** (8-10 weeks) before judging.
- **Do not show different prices to different existing clients at the same time** for the same service as a "test" — it is a fairness and reputation problem. Test on new clients over alternating periods, or across locations ([`../experimentation-testing/price-testing.md`](../experimentation-testing/price-testing.md), [`../experimentation-testing/small-sample-testing.md`](../experimentation-testing/small-sample-testing.md)).
- With fewer than about 100 observations per condition (unsourced rule of thumb), treat differences under 10 percentage points as noise.

## Templates

**Objection log**

| Date | Client / pet | Channel (phone, counter, text) | What they said | Response given | Outcome (stayed / downgraded / left) |
|---|---|---|---|---|---|

**Tier mix tracker (weekly)**

| Week | Groomer | Essential | Signature | Spa Day | % Signature+ | Avg ticket |
|---|---|---|---|---|---|---|

**Discount ledger (monthly)**

| Month | Code / reason | Uses | $ given | % of revenue | Given by |
|---|---|---|---|---|---|

**Offer scorecard**

| Offer | Channel | New clients | Cost | Second-visit rate | Cost per retained client | Visit-two tier |
|---|---|---|---|---|---|---|

**Price change record**

| Date announced | Effective | Change | Reason given | Baseline ticket | Day-90 ticket | Excess client loss | Notes for next time |
|---|---|---|---|---|---|---|---|

## Warning thresholds (unsourced starting points)

| Signal | Likely meaning | Action |
|---|---|---|
| Objection rate near 0% for a year | Under-priced | Bring next increase forward |
| Objection rate above ~25% of new inquiries, conversion falling | New-client price ahead of perceived value | Improve presentation and proof before cutting price |
| Middle-tier share under 40% | Menu or script problem | Rebuild the middle tier; retrain |
| Discount rate above 5% | Policy not followed | Report by employee; remove codes |
| Guarantee claims above 3% from one groomer | Training or consult issue | Coach check-in consult |
| Total visits lost above break-even | Increase too large or badly communicated | Hold next increase; win-back at full price with a value-add |

## How a groomer makes money with this

- Save the baseline today; it takes 30 minutes and makes every later decision cheaper.
- Start the objection log on the day you announce. It replaces the impression that "everyone is upset" with a count.
- Review metrics 1-5 monthly in ten minutes; review 6-11 quarterly. Any metric that drifts gets one action from the table above.
