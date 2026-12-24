---
title: Unit Economics Metrics — Scorecard, Definitions and Cadence
domain: marketing
type: customer-lifetime-value-unit-economics
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [fundamentals.md, playbook.md, cohort-analysis.md, scripts-and-templates.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../retention-loyalty-memberships/metrics.md, ../booking-funnel/metrics.md, ../growth-strategy-frameworks/goal-setting.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Metrics

Fundamentals explains what the terms mean. This page fixes exact measurement rules so the numbers are comparable month to month, sets a cadence, and gives alert thresholds. Thresholds are working rules (unsourced); calibrate to your own six-month baseline. Example values are the hypothetical salon in [worked-models.md](worked-models.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The five-number monthly scorecard

| # | Metric | Exact definition | Salon example | Alert |
|---|---|---|---|---|
| 1 | Utilization | Completed grooms ÷ (groomers × planned dogs per day × days open), per week, averaged over the month | 80% | Under break-even + 5 points, or over 90% |
| 2 | Contribution per visit | (Service revenue − commission and payroll tax − supplies − card fees − per-visit travel) ÷ completed grooms | $33.89 | Down 5% or more vs 3-month average |
| 3 | New clients vs stand-still pace | First completed visits this month ÷ (annual stand-still number ÷ 12) | 19 to 20 needed | Under 100% for 2 months running |
| 4 | 90-day second-visit rate | Of clients whose first visit was 3 to 4 months ago, share with a second completed visit within 90 days | 54% | Under 50%, or a 10-point drop |
| 5 | Paid CAC vs allowable | (Channel spend + discounts + rewards) ÷ first completed visits from that channel, compared with allowable CAC | $63 vs $90 | Any channel above allowable for 2 months |

Note the two second-visit measures: the 90-day rate is the fast monthly signal; the regular rate (55% in the model, clients who reach a third visit) is the CLV input. They measure different things, so they need not match; watch each against its own past.

## Supporting metrics

### Revenue and margin

| Metric | Definition | Cadence |
|---|---|---|
| Average ticket | Service revenue ÷ completed grooms; no tips, tax or retail | Monthly |
| Add-on attach rate | Visits with at least one add-on ÷ visits | Monthly |
| Contribution margin % | Contribution ÷ service revenue | Monthly |
| Contribution per groomer-hour | Contribution ÷ booked table hours (plus drive hours for mobile) | Quarterly, by service |
| Effective card rate | Processing fees ÷ card volume | Quarterly |

### Clients

| Metric | Definition | Cadence |
|---|---|---|
| Active clients | Distinct clients with a completed visit in the last 84 days (or your fixed window) | Monthly |
| Visits per regular per year | Visits in last 12 months by clients with 3+ lifetime visits ÷ those clients | Quarterly |
| Annual retention (r) | Clients with 2+ visits seen in prior 12 months who were also seen in latest 12 months ÷ the former | Quarterly |
| Regular CLV | Visits per year × contribution per visit ÷ (1 − r), capped | Quarterly |
| New-client CLV | Contribution per visit + regular rate × (regular CLV − contribution per visit) | Quarterly |
| 12-month contribution per new client | From cohort sheet, cohorts 12+ months old | Quarterly |
| Rebook-at-checkout rate | Visits where next appointment was booked before leaving ÷ visits | Weekly, by groomer |

### Acquisition

| Metric | Definition | Cadence |
|---|---|---|
| Blended CAC | All marketing cost ÷ all new clients | Monthly |
| Lead-to-first-visit rate | First completed visits ÷ leads (calls, forms, messages) | Monthly, by channel |
| Payback | Visit number at which cohort contribution exceeds CAC | Quarterly, by channel |
| LTV:CAC | New-client CLV for that channel ÷ that channel's CAC | Quarterly |
| Share of new clients from referral | Referral-sourced ÷ all new | Monthly |

### Capacity

| Metric | Definition | Cadence |
|---|---|---|
| Utilization by day of week | As #1, per weekday | Weekly |
| Break-even utilization | Fixed costs ÷ contribution per groom ÷ capacity | Quarterly and after any rent, wage or price change |
| No-show and late-cancel rate | Such appointments ÷ booked appointments | Weekly |
| No-show cost | No-shows × contribution per groom | Monthly |
| Booking lead time | Days until the next open slot for a regular | Weekly |
| Mobile: stops per day, miles per stop | From route log | Weekly |

### Multi-location additions

Four-wall contribution per location; utilization, second-visit rate, average ticket and CAC per location; spread between best and worst site on each.

## Reading the scorecard: common patterns

| Pattern | Likely meaning | First action |
|---|---|---|
| Utilization down, new clients on pace | Regulars stretching intervals or leaving | Retention check; reminder and rebooking audit |
| Utilization down, new clients under pace | Demand problem | Reactivation, then acquisition |
| New clients up, second-visit rate down | A channel or offer is bringing poor-fit clients | Cut by source in the cohort sheet |
| Contribution per visit down, ticket flat | Supplies, card mix or commission creep | Line-by-line variable cost review |
| Contribution per visit down, ticket down | Discounting or mix shift to small services | Discount audit |
| Utilization over 90%, lead time over 2 weeks | Underpriced | Price increase |
| CAC rising on stable spend | Competition or tracking break | Check lead-to-first-visit rate first, then bids |

## Measurement rules

1. **Completed visits only.** Booked is not groomed.
2. **Service revenue excludes tips and sales tax.** Report retail separately.
3. **One definition of "active" and one of "new".** A returning client after 18 months is reactivated, not new; track them as a third category.
4. **Households vs pets:** choose one unit for client counts and stay with it.
5. **Close the month before reading it.** Second-visit and retention metrics need their window to finish.
6. **Write the date and definition next to every number** so someone else could reproduce it.

## Targets

No audited grooming benchmarks exist for most of these ([benchmarks.md](benchmarks.md)). Set targets as improvement on your own baseline: for example, 90-day second-visit rate +5 points in two quarters, utilization on the weakest weekday +10 points, contribution per hour on the bottom two services up to the menu median.

## How a groomer makes money with this

- Copy the five-number scorecard into a sheet and fill it for last month today, even with rough numbers.
- Review it the first Monday of each month and act on any alert before doing anything else in marketing.
- Share numbers 1 and 4 (utilization and second-visit rate) plus rebook-at-checkout with the team weekly; these are the ones staff behavior moves, and a small bonus tied to rebook rate (paid through payroll, with its effect on overtime checked first) is cheap next to the $949 a retained regular is worth ([../upsell-cross-sell-average-ticket/staff-incentives.md](../upsell-cross-sell-average-ticket/staff-incentives.md)).
- Use the pattern table to turn a bad number into a specific first action instead of a general worry.
