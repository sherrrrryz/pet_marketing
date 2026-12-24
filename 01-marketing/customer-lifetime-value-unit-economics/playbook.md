---
title: Unit Economics Playbook — From No Numbers to a Monthly Routine
domain: marketing
type: customer-lifetime-value-unit-economics
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [worked-models.md, scripts-and-templates.md, metrics.md, cohort-analysis.md, allowable-acquisition-cost.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../marketing-budgeting-planning/ninety-day-plan.md, ../marketing-analytics-attribution/how-did-you-hear.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Playbook

A sequence a busy owner can follow: one afternoon to get first numbers, one month to make them trustworthy, then 45 minutes a month. Examples use the hypothetical salon in [worked-models.md](worked-models.md).

## Phase 1: the first afternoon (about 3 hours)

### Step 1. Pull four reports (45 min)

From booking or point-of-sale software, for the last 12 full months:

1. Service revenue (no tips, no tax) and number of completed appointments.
2. Number of distinct clients seen.
3. Number of first-time clients.
4. Client list with first visit date, last visit date and visit count (CSV).

From your bank or accounting software: every expense for the same 12 months.

If a report is missing, send the support request in [scripts-and-templates.md](scripts-and-templates.md) and continue with estimates.

### Step 2. Contribution per visit (30 min)

Mark each expense line V (variable) or F (fixed) using the test "does it rise if I groom one more dog?" Sum V, divide by appointments, subtract from average ticket. Detail: [contribution-margin.md](contribution-margin.md).

Checkpoint: commission salons usually land near 35% to 45% of ticket; owner-operators 80% to 93% before their own wage (ranges from the hypothetical models, not industry data).

### Step 3. Retention inputs (45 min)

In the client CSV:

- Second-visit rate: of clients whose first visit was 4 to 16 months ago, the share with 2 or more visits.
- Regular rate (the model input): of clients who started 6 to 18 months ago, the share with 3 or more.
- Annual retention: of clients with 2+ visits who were seen in the prior 12 months, the share seen in the latest 12 months. If you only have one year of data, use 75% as a placeholder and replace it later.
- Visits per year for a regular: appointments by clients with 3+ visits ÷ number of those clients.

Formulas: [cohort-analysis.md](cohort-analysis.md).

### Step 4. Capacity (15 min)

Groomers × dogs per groomer per day × days per week. Then utilization = average weekly appointments ÷ that figure.

### Step 5. Fill in the model (30 min)

Enter everything in the sheet from [worked-models.md](worked-models.md). Read:

- Contribution per visit
- New-client CLV
- Allowable CAC
- Break-even utilization vs current utilization
- New clients per year to stand still vs first-time clients you actually had

### Step 6. Make one decision (15 min)

| What the sheet shows | Decision |
|---|---|
| Utilization below break-even + 10 points | Fill the book: reactivation first, then paid acquisition up to allowable CAC |
| Second-visit rate under 60% | Fix first visit and rebooking before buying more first visits |
| Annual retention under 70% | Diagnose churn ([../retention-loyalty-memberships/churn-diagnosis.md](../retention-loyalty-memberships/churn-diagnosis.md)) |
| Utilization over 90% | Price increase and mix; cut acquisition spend |
| Actual new clients below stand-still number | Shrinking book; treat as urgent |
| A channel's CAC above allowable CAC | Pause it |

The 60%, 70% and 90% triggers are working thresholds (unsourced); set your own once you have a baseline.

## Phase 2: the first month, making the numbers real

**Week 1: source tracking.** Add a required "How did you hear about us?" field to new-client intake with fixed choices (Google search, Google Maps, referral from [name], Facebook/Instagram, Nextdoor, drove by, mailer, vet/partner, other). Brief every person who answers the phone ([../marketing-analytics-attribution/how-did-you-hear.md](../marketing-analytics-attribution/how-did-you-hear.md)).

**Week 2: cost tracking.** One tab listing monthly spend per channel including discounts given to new clients and referral rewards. Ten minutes a month.

**Week 3: cohort sheet.** Build the three-sheet cohort workbook ([cohort-analysis.md](cohort-analysis.md)).

**Week 4: per-hour table.** Time your top eight services for a week (start and finish on the appointment note). Build the contribution-per-hour table.

## Phase 3: the monthly 45 minutes

First Monday of each month:

1. Refresh the visit export (5 min).
2. Update the scorecard in [metrics.md](metrics.md): utilization, new clients vs stand-still pace, latest 90-day second-visit rate, CAC by channel, contribution per visit (15 min).
3. Compare each paid channel with allowable CAC. Adjust budgets (10 min).
4. Look at next month's calendar: which days are under 70% booked? Plan the gap-filling message (10 min).
5. Write one line: "This month the constraint is ___, so I will ___." (5 min).

## Phase 4: quarterly and annual

**Quarterly (90 min):** cohort table by source and by groomer; recompute CLV and allowable CAC; review the per-hour table and reprice the bottom services; chains compare locations.

**Annually:** recompute all inputs from a full year; rebuild break-even with new rent, wages and prices; set next year's marketing budget from (new clients needed) × (target blended CAC) ([../marketing-budgeting-planning/budget-sizing.md](../marketing-budgeting-planning/budget-sizing.md)).

Budget check for the hypothetical salon: 234 new clients needed, roughly half arriving free through referrals and walk-bys (unsourced assumption), 117 paid at up to $90 allowable but $63 actual = about $7,400 a year, or 2.4% of revenue.

## Common blockers

- **"My software can't export that."** Nearly all can export appointments or sales. Ask support. Failing that, the simpler annual check in [cohort-analysis.md](cohort-analysis.md) needs only first and last visit dates.
- **"My numbers are too small."** Use quarters instead of months and counts instead of percentages.
- **"I don't know my expenses."** Use bank and card statements for the last 3 months and multiply by 4.
- **"I groom, so I have no labor cost."** You do. Impute it ([contribution-margin.md](contribution-margin.md)).

## How a groomer makes money with this

- Block three hours this week and complete Phase 1. The decision in step 6 is where the money is; the rest is preparation.
- Add the source question to intake today. Without it, six months from now you still cannot compare channels.
- Put the monthly 45 minutes on the calendar as a recurring appointment with yourself, and protect it like a client booking.
