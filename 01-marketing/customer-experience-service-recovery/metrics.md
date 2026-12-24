---
title: Metrics — Measuring Experience and Recovery
domain: marketing
type: customer-experience-service-recovery
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [benchmarks.md, nps-csat-feedback.md, complaint-handling.md, revenue-impact.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../customer-lifetime-value-unit-economics/cohort-analysis.md, ../retention-loyalty-memberships/metrics.md, ../reviews-reputation/metrics.md, ../experimentation-testing/small-sample-testing.md, ../../03-pet-marketing/rebooking-and-retention/metrics.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Metrics

Measure behaviour first (did they come back), operations second (did we do what we promised), opinions third (what they said). Target ranges are in [benchmarks.md](benchmarks.md); definitions and targets here are my own recommendations (unsourced) unless linked.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The scorecard

| # | Metric | Formula | Cadence | Source |
|---|---|---|---|---|
| 1 | **First-visit return rate** | New clients in a cohort month with a 2nd visit within 90 days ÷ new clients in that month | Monthly, read 90 days in arrears | Booking software |
| 2 | **Rebook-at-pick-up rate** | Visits that leave with a future appointment ÷ visits | Weekly | Booking software |
| 3 | **On-time ready rate** | Dogs ready at or before the promised time ÷ dogs groomed | Weekly | Tick box on the daily sheet |
| 4 | **No-surprise rate** | Unexpected events (injury, style change, price change) disclosed before pick-up ÷ all such events | Monthly | Complaint/incident log |
| 5 | **Complaints per 100 grooms** | Complaints logged ÷ grooms × 100 | Monthly | Complaint log |
| 6 | **Time to first response** | Median minutes from complaint received to first human reply, by severity | Monthly | Complaint log |
| 7 | **Complaint save rate** | Complaining clients with a visit in the following 90 days ÷ complaining clients | Quarterly | Log + software |
| 8 | **Recovery spend %** | Refunds + credits + free re-do value ÷ revenue | Monthly | Log + POS |
| 9 | **CSAT** | Replies of 4-5 ÷ all replies to the 24-hour check-in | Monthly | Check-in texts |
| 10 | **Check-in reply rate** | Replies ÷ check-ins sent | Monthly | Same |
| 11 | **NPS** | % scoring 9-10 minus % scoring 0-6 | Twice a year | Relationship survey |
| 12 | **Public low-review rate** | New 1-3 star reviews ÷ grooms × 1,000 | Monthly | Review platforms |

If you track only three: 1, 3 and 5.

## Notes on each

**1. First-visit return.** The single best experience metric for a groomer, because it is behaviour and it isolates the audition visit. Use 90 days so that 8-week-cycle clients are counted. Split by acquisition source and by groomer once you have 30+ new clients per group. Cohort method: [../customer-lifetime-value-unit-economics/cohort-analysis.md](../customer-lifetime-value-unit-economics/cohort-analysis.md).

**2. Rebook at pick-up.** Belongs to retention ([../retention-loyalty-memberships/metrics.md](../retention-loyalty-memberships/metrics.md)) but doubles as a real-time read on how the ending went.

**3. On-time ready.** Requires writing the promised time on the ticket. Without this you only hear about lateness from angry clients.

**4. No-surprise rate.** Target 100%. This is a culture metric: a falling rate means staff are hiding things.

**5. Complaints per 100 grooms.** A rise right after you add the pick-up question and check-in text is good news: you are hearing what was already there. Judge by category mix and by metric 12 falling.

**6. Time to first response.** Report S1-S2 separately from S3-S4.

**7. Complaint save rate.** Compare with your normal 90-day return rate for regulars. A gap of more than about 20 points means recovery is not working. Matching the normal rate is the ceiling to aim for; do not expect recovered clients to beat it ([service-recovery.md](service-recovery.md)).

**8. Recovery spend.** Too low with complaints present means stinginess; too high means a reliability problem upstream.

**9-11. Survey scores.** Read with sample size in mind (below). Keep every verbatim comment.

**12. Public low reviews.** The outcome you are trying to prevent; lagging and rare, so watch the trend over quarters.

## Small-sample discipline

A single shop generates few data points. Rules of thumb:

| Responses or cases | What you can conclude |
|---|---|
| Under 20 | Read every case individually; ignore percentages |
| 20-50 | Large differences only (for example 55% versus 80%) |
| 50-150 | Trends over two or more periods |
| 150+ | Comparisons between groomers, sources or locations |

Worked example: first-visit return of 11 out of 20 (55%) one month and 14 out of 20 (70%) the next is a difference of three clients. It could be chance. Sum three months before deciding anything. More in [../experimentation-testing/small-sample-testing.md](../experimentation-testing/small-sample-testing.md).

NPS arithmetic: with 30 responses, one client moving from promoter to detractor changes the score by about 6.7 points.

## Diagnostic splits

When a number is off, cut it by:

- **Groomer** (per 100 grooms, never raw counts).
- **Day and time** (late finishes cluster on Saturdays and before holidays — unsourced observation).
- **New versus returning client.**
- **Service type or coat type** (doodles and matting-prone coats generate disproportionate style disputes — unsourced observation).
- **Acquisition source** for first-visit return.
- **Journey stage** for comments ([customer-journey-map.md](customer-journey-map.md)).

## Setting it up in an hour

1. Add a "promised ready time" field or write it on the ticket.
2. Create the complaint log sheet ([complaint-handling.md](complaint-handling.md)) with dropdowns.
3. Save a monthly report in your booking software: new clients by month with visit counts.
4. Add a tab "Scorecard" with the 12 rows above and one column per month.
5. Put a 20-minute monthly review on the calendar.

A simple monthly layout:

```
                         Oct    Nov    Dec    Target
First-visit return*      58%    61%    —      65%+
Rebook at pick-up        52%    57%    60%    65%+
On-time ready            88%    91%    93%    95%+
Complaints / 100         1.1    2.3    2.0    1-3
  of which S1-S2         2      3      2      falling
Save rate (qtr)                        71%    75%+
Recovery spend %         0.3%   0.8%   0.6%   <1%
CSAT (n)                 —      92%(48) 94%(61)
New 1-3 star reviews     2      1      0      0
*90 days in arrears      (illustrative numbers, hypothetical)
```

## What not to do with metrics

- Do not pay bonuses on CSAT or NPS ([mistakes.md](mistakes.md), item 14).
- Do not compare your NPS to published industry numbers; compare to your last period.
- Do not celebrate zero complaints unless first-visit return and reviews confirm it.
- Do not survey more than once per visit or track more numbers than you will read.

## Multi-location additions

Per-location versions of 1, 3, 5, 7 and 9 on one page; rank locations; investigate the spread between best and worst instead of the average. Roll into the company dashboard: [../marketing-analytics-attribution/kpi-dashboard.md](../marketing-analytics-attribution/kpi-dashboard.md).

## How a groomer makes money with this

- Calculate first-visit return this week. Every 5 points is about 1 extra regular per 20 new clients, worth about $510 in added first-year revenue and $203 in contribution (assumption; needs open slots).
- Start recording promised versus actual ready time; lateness is invisible until measured and is among the cheapest things to fix with scheduling rules.
- Use the complaint save rate to judge whether your recovery ladder is generous and fast enough, and recovery spend % to make sure it is not masking a quality problem.
- Review the scorecard monthly and pick one number to move; link the dollar value using [revenue-impact.md](revenue-impact.md).
