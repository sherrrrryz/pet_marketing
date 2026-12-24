---
title: Seasonal and Promotional Calendar — Metrics
domain: marketing
type: seasonal-promotional-calendar
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [demand-seasonality.md, frameworks.md, benchmarks.md, revenue-impact.md, ../offers-pricing-psychology/metrics.md, ../retention-loyalty-memberships/metrics.md, ../booking-funnel/metrics.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../experimentation-testing/small-sample-testing.md, ../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md, ../../02-pet-grooming/capacity-scheduling/metrics.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Metrics

Twelve measures in three groups. All targets are unsourced rules of thumb unless linked; use them as starting points and replace them with your own trend. General KPI setup is in [`../marketing-analytics-attribution/kpi-dashboard.md`](../marketing-analytics-attribution/kpi-dashboard.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## A. Demand shape

| # | Metric | Formula | Read it |
|---|---|---|---|
| 1 | **Seasonal index** | Week's appointments ÷ average week × 100 | Above 110 peak, below 90 trough |
| 2 | **Peak-to-trough ratio** | Highest 4-week average ÷ lowest 4-week average | 1.2 or below is a smooth book; above 1.5 means large idle cost in the trough. Track yearly — the goal of this whole type is to lower it without lowering the peak |
| 3 | **Fill rate (utilization)** | Booked slots ÷ available slots, by week | Target 85-95% in shoulder weeks; see [`../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md`](../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md) |
| 4 | **Unmet demand** | Requests turned away + waitlist not served, by week | Any consistent count above about 10% of weekly capacity justifies more capacity or a premium |
| 5 | **New-client inquiries by month** | Calls, forms, messages from non-clients | Times acquisition effort; compare with Google Trends shape |

## B. Peak yield

| # | Metric | Formula | Read it |
|---|---|---|---|
| 6 | **Revenue per available hour** | Revenue ÷ groomer hours scheduled, by week | The single yield number. Should be highest in peak weeks; if not, mix or pricing is off. Trade version in [`../../02-pet-grooming/capacity-scheduling/metrics.md`](../../02-pet-grooming/capacity-scheduling/metrics.md) |
| 7 | **Holiday no-show and late-cancel rate** | (No-shows + cancels inside the window) ÷ holiday-window bookings | Target under 2% with deposits. No independent grooming benchmark exists ([benchmarks.md](benchmarks.md)) |
| 8 | **Regular coverage** | Active regulars with a booking in the final 2 weeks before Christmas ÷ active regulars who wanted one | Target 100%. Every miss is a retention risk |
| 9 | **Peak add-on attach rate** | Peak-window tickets with at least one add-on ÷ tickets | Compare to shoulder weeks; see [`../upsell-cross-sell-average-ticket/`](../upsell-cross-sell-average-ticket/_overview.md) |

## C. Trough and promotions

| # | Metric | Formula | Read it |
|---|---|---|---|
| 10 | **Echo rebook rate** | Clients seen Nov 15 - Dec 24 who left with a January-February appointment ÷ clients seen | Target 70%. One vendor suggests 60-70% rebooking at checkout generally ([Franpos](https://franpos.com/grooming-slow-season), unverified) |
| 11 | **Promotion incrementality** | (Bookings in the promo window − expected bookings) ÷ redemptions | Below 50% means most redemptions were people coming anyway |
| 12 | **Discount share of revenue** | Total discounts and credits given ÷ gross revenue, by month | Cap suggested in [`../offers-pricing-psychology/discounting-rules.md`](../offers-pricing-psychology/discounting-rules.md); should be near zero in peak months |

## How to estimate "expected bookings"

A small shop cannot run a randomized test for every offer. Three workable baselines, best first:

1. **Holdout**: leave a random tenth of the eligible list out of the offer and compare booking rates. Even 30-40 people held out gives a direction. See [`../experimentation-testing/small-sample-testing.md`](../experimentation-testing/small-sample-testing.md).
2. **Same weeks last year**, adjusted by the year-over-year change in the four weeks before the promotion. If you were running 8% ahead, expected = last year × 1.08.
3. **Redemption mix**: classify each redemption as new, lapsed (overdue more than 1.25 times interval) or regular-due-anyway. Count only the first two as incremental.

## Promotion scorecard (fill in after each one)

| Line | Example (hypothetical) |
|---|---|
| Promotion | Winter bounce-back, $4 |
| Issued / redeemed | 310 / 96 (31%) |
| Redemptions by regulars already booked | 61 |
| Incremental visits (holdout or mix method) | 35 |
| Incentive cost | $384 |
| Incremental revenue | 35 × $85 = $2,975 |
| Incremental contribution (60% after commission) | $1,785 |
| Net | +$1,401 |
| Reference-price risk | Low — once a year, fenced to trough weekdays |
| Repeat next year? | Yes; test non-price version on half |

## Leading indicators to watch weekly

- **Forward fill**: percentage booked for each of the next four weeks, compared with the same point last year. This is the early warning that lets you act while a fix is still cheap.
- **Holiday pace**: share of December slots booked as of October 1, November 1 and December 1. Hypothetical pacing targets: 50%, 85%, 98%.
- **Regulars confirmed** for the holiday window as of September 30.
- **Package and gift-card sales** in November-December, in dollars — these are booked January-February demand.

## Reporting rhythm

| When | What |
|---|---|
| Weekly (Monday check) | Forward fill, soft days, unmet-demand tally in peak |
| Monthly | Fill rate, discount share, promotion scorecard |
| January | Peak review: metrics 6-9, turned-away count, echo rebook rate |
| March | Trough review: fill versus last year, each trough promotion's scorecard, peak-to-trough ratio |
| Yearly | Rebuild the index; compare peak-to-trough ratio with the prior year |

## Gift cards: two numbers to keep separate

- **Sold** in the period (cash in, a liability until redeemed).
- **Redeemed** in the period, and by whom — new versus existing client. A beauty-industry benchmark found about a quarter of gift cards redeemed by new customers ([Zenoti, 2026](https://www.zenoti.com/thecheckin/salon-gift-card-best-practices)). Treat unredeemed balances according to your state or province's rules ([`../legal-compliance/gift-card-and-membership-auto-renewal-law.md`](../legal-compliance/gift-card-and-membership-auto-renewal-law.md)) and ask your accountant how to book them.

## How a groomer makes money with this

- Start with three numbers only: seasonal index, echo rebook rate and discount share of revenue. They cover reading demand, fixing the trough and stopping leakage.
- Check forward fill every Monday; acting three weeks out costs a text message, acting three days out costs a discount.
- Fill in a scorecard for every promotion. After one year you will know which two to keep — most shops find the rest did not pay.
- If peak-week revenue per available hour is not at least 10% above your shoulder weeks, your December is busy but not profitable: change the mix and plan a premium-day rate for next season, with 30 to 60 days of notice and clients' written agreement.
