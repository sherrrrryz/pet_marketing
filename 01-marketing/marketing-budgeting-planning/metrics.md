---
title: Metrics for Budgeting and Planning — What to Measure, How Often, and the Thresholds
domain: marketing
type: marketing-budgeting-planning
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [roi-and-payback-rules.md, budget-sizing.md, scripts-and-templates.md, ninety-day-plan.md, ../customer-lifetime-value-unit-economics/metrics.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../marketing-analytics-attribution/how-did-you-hear.md, ../marketing-analytics-attribution/call-and-booking-attribution.md, ../../02-pet-grooming/unit-economics/kpi-dashboard.md, ../../02-pet-grooming/capacity-scheduling/metrics.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Metrics

This page covers the numbers that govern the budget and the plan. Unit-economics definitions (CLV, contribution, retention) are in [../customer-lifetime-value-unit-economics/metrics.md](../customer-lifetime-value-unit-economics/metrics.md); how to capture source data is in [../marketing-analytics-attribution/](../marketing-analytics-attribution/kpi-dashboard.md). Thresholds are working conventions (unsourced) to be tuned to your business.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The budget scorecard (monthly)

| # | Metric | Formula | Healthy | Act when |
|---|---|---|---|---|
| 1 | Utilization | Grooms completed ÷ grooms possible | 85% to 95% | Under 80% (reopen acquisition) or over 95% (pause it) |
| 2 | Marketing as % of revenue | Total marketing spend, all six lines ÷ revenue | Stage band in [budget-sizing.md](budget-sizing.md) | Outside the band for 2 months |
| 3 | New clients by source | Count per "how did you hear" answer | Meets the plan's monthly need | Under 80% of need for 2 months |
| 4 | Blended CAC | Acquisition spend ÷ all new clients | Well under allowable cost | Rising 3 months in a row |
| 5 | Paid CAC by channel | Channel spend including offers and fees ÷ channel's new clients | At or under allowable cost | Over 100% for 60 days with sample met |
| 6 | Second-visit rate by channel | New clients from month M who returned within 90 days ÷ new clients in M | 60% or better (working target, no published rate) | Any channel under 40% |
| 7 | Budget variance | (Actual − planned) ÷ planned, per line | Within ±10% | Over +10% on any line, or under −25% (unspent plan) |
| 8 | Fixed share of budget | Fees + software ÷ total | Under about a third | Over 40% |

Five of the eight come straight from the booking system and the card statement. Numbers 5 and 6 require source tracking.

## The weekly scorecard (10 minutes)

Five numbers, the same five each week for a quarter ([ninety-day-plan.md](ninety-day-plan.md)):

1. Grooms completed.
2. New clients, with source.
3. Rebooked before leaving, %.
4. New Google reviews.
5. Marketing spend.

Swap one number to match the quarter's goal (for example average ticket in a ticket quarter), but keep five.

## Plan-health metrics (quarterly)

| Metric | Formula | Good |
|---|---|---|
| Goal attainment | Actual ÷ target for the ninety-day goal | 90% or more |
| Initiatives shipped on time | Live by planned date ÷ planned initiatives | 2 of 3 or better |
| Reviews held | Monthly reviews held ÷ 3 | 3 of 3 |
| Decisions logged | Channel decisions written down ÷ channels reviewed | All |
| Owner hours | Actual ÷ budgeted marketing hours | 80% to 120% |
| Tests completed | Tests with a written result | At least 1 a quarter |

These look administrative, yet a plan most often fails because it was not carried out, and these are the only numbers that show it.

## Exact definitions (so the numbers stay comparable)

**New client.** A household whose first-ever completed, paid appointment fell in the period. Not a lead, not a booking, not a second pet from an existing household.

**Source.** One answer per new client, from a fixed list: Google search or Maps, referral (named), drove or walked by, social media, mail piece, Nextdoor or neighborhood group, vet or partner, other. "Google" is ambiguous between free listings and ads; use call tracking or a booking-form parameter to split them ([../marketing-analytics-attribution/call-and-booking-attribution.md](../marketing-analytics-attribution/call-and-booking-attribution.md)).

**Acquisition spend.** Media, offers redeemed by new clients, referral rewards, the share of fees and software used for acquisition. Retention spend (reminders, loyalty rewards, win-back offers) is tracked separately.

**Marketing spend.** Acquisition plus retention plus production plus community. This is the numerator for metric 2.

**Grooms possible.** Realistic capacity with current staff and hours, not theoretical maximum. Use the method in [../../02-pet-grooming/capacity-scheduling/capacity-math-dogs-per-day.md](../../02-pet-grooming/capacity-scheduling/capacity-math-dogs-per-day.md) and keep the figure fixed between capacity changes.

## Derived checks

**Marketing efficiency ratio.** New-client first-year contribution ÷ acquisition spend. With 6 clients, $33.89 contribution, a 55% regular rate and 7 visits a year: first-year contribution per new client is about $33.89 + 0.55 × $33.89 × 6 = $146, so 6 clients on $400 of spend gives a ratio of 2.2 (hypothetical). Under 1.0 over a full year means acquisition is not paying back within the year.

**Clients needed vs clients arriving.** Each month compare metric 3 with the figure from step 4 of [budget-sizing.md](budget-sizing.md). This is the single best early warning that the year's objective is slipping.

**Marginal CAC.** (This month's channel spend − last month's) ÷ (this month's channel clients − last month's). Use only after a deliberate budget change, and only with a full month on each side.

**Free share.** New clients from unpaid sources ÷ all new clients. A rising free share is the dividend from reviews and referral work, and it is the reason the paid budget can fall over time.

## Reading the numbers together

| Pattern | Likely meaning | Budget response |
|---|---|---|
| Utilization low, new clients on plan, second-visit rate low | Leaky bucket | Move money from capture to keep |
| Utilization low, new clients under plan, CAC fine | Under-spending or channel is capped | Scale in 20% steps; add a channel |
| Utilization low, CAC rising | Channel saturating or competition | Check marginal CAC; shift to next-best channel |
| Utilization high, marketing % high | Paying for clients you cannot seat | Cut to base; raise prices |
| Blended CAC fine, one channel's CAC terrible | Average hiding a loser | Cut that channel |
| Spend under plan by 25% or more | Plan not executed | Fix execution before judging results |

## Reporting for a multi-location group

One row per location, the same eight metrics, plus open slots per week. Sort by utilization. Central costs are allocated by revenue so every location's CAC is fully loaded. Review as a group monthly; the conversation is about moving money between rows ([by-business-type.md](by-business-type.md)).

## What not to track here

Impressions, reach, followers, likes, click-through rate and cost per click are diagnostic numbers for the person running a channel. They belong in channel folders such as [../paid-search/metrics.md](../paid-search/metrics.md). They do not belong in a budget review, where the question is whether dollars became kept appointments.

## How a groomer makes money with this

- Build the eight-row scorecard in a spreadsheet tab and fill last month in. A layout is in [scripts-and-templates.md](scripts-and-templates.md).
- Fix the definition of "new client" and the source list with your front desk, and make the source field required on intake.
- Each month, find the row in "reading the numbers together" that matches your pattern and make the budget response the same day.
- Watch the free share. If it climbs from 50% to 65% over a year, you can cut paid spend by roughly 30% and meet the same client target.
