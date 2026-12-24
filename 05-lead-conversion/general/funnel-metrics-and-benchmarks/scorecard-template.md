---
title: Weekly booking-funnel scorecard template
domain: lead-conversion
layer: general
type: funnel-metrics-and-benchmarks
angle: scorecard-template
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [metric-definitions.md, benchmarks.md, fundamentals.md, ../lead-tracking-crm-pipeline/minimum-viable-tracker.md, ../lead-tracking-crm-pipeline/daily-and-weekly-routine.md, ../front-desk-training-and-accountability/incentives-and-scorecards.md, ../funnel-leak-diagnosis/diagnostic-framework.md, ../../pet-industry-specifics/grooming-funnel-benchmarks/scorecard.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Weekly booking-funnel scorecard

A scorecard is one page that shows, every week, whether the funnel is healthy and where it is not. This template is original to this knowledge graph. It is filled in from the `Summary` tab of the lead tracker ([../lead-tracking-crm-pipeline/minimum-viable-tracker.md](../lead-tracking-crm-pipeline/minimum-viable-tracker.md)) during the weekly review ([../lead-tracking-crm-pipeline/daily-and-weekly-routine.md](../lead-tracking-crm-pipeline/daily-and-weekly-routine.md)). Formulas are in [metric-definitions.md](metric-definitions.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Design rules

1. **One page, about fifteen rows at most.** More and nobody reads it.
2. **Counts next to rates.** At small volume the count is the truth and the rate is a summary.
3. **Weekly columns plus a four-week total.** Decide on the four-week column.
4. **A target and a colour for each rate.** So that the weak stage is visible in five seconds.
5. **One action line at the bottom.** A scorecard without a decision is a report.

## The template

Copy into a new spreadsheet tab. Comma-separated header and rows for pasting:

```
Metric,Target,Wk 1,Wk 2,Wk 3,Wk 4,4-wk total,Status
A. New leads (count),,,,,,,
B. Reached by a person (count),,,,,,,
C. Reach rate (B/A),95%,,,,,,
D. Median response time - open hours (min),5,,,,,,
E. Qualified leads (count),,,,,,,
F. Booked first appointments (count),,,,,,,
G. Booking rate (F/E),60%,,,,,,
H. First appointments due (count),,,,,,,
I. Kept (count),,,,,,,
J. Show rate (I/H),90%,,,,,,
K. Rebooked at or after first visit (count),,,,,,,
L. Rebook rate (K/I),60%,,,,,,
M. Marketing spend ($),,,,,,,
N. Cost per kept appointment (M/I),,,,,,,
O. Open leads past next-action date (count),0,,,,,,
Top lost reason this week,,,,,,,
One change for next week + owner,,,,,,,
```

The same layout as a table, filled with a sample month for a salon:

| Metric | Target | Wk 1 | Wk 2 | Wk 3 | Wk 4 | 4-wk total | Status |
|---|---|---|---|---|---|---|---|
| A. New leads | — | 14 | 17 | 13 | 16 | 60 | |
| B. Reached by a person | — | 12 | 15 | 11 | 14 | 52 | |
| C. Reach rate (B ÷ A) | 95% | 86% | 88% | 85% | 88% | **87%** | Red |
| D. Median response, open hours (min) | 5 | 14 | 9 | 22 | 11 | **12** | Amber |
| E. Qualified leads | — | 12 | 15 | 11 | 14 | 52 | |
| F. Booked first appointments | — | 6 | 9 | 5 | 8 | 28 | |
| G. Booking rate (F ÷ E) | 60% | 50% | 60% | 45% | 57% | **54%** | Amber |
| H. First appointments due | — | 5 | 7 | 8 | 6 | 26 | |
| I. Kept | — | 5 | 6 | 7 | 5 | 23 | |
| J. Show rate (I ÷ H) | 90% | 100% | 86% | 88% | 83% | **88%** | Amber |
| K. Rebooked | — | 3 | 4 | 4 | 3 | 14 | |
| L. Rebook rate (K ÷ I) | 60% | 60% | 67% | 57% | 60% | **61%** | Green |
| M. Marketing spend | — | $300 | $300 | $300 | $300 | $1,200 | |
| N. Cost per kept appointment (M ÷ I) | under $75 | $60 | $50 | $43 | $60 | **$52** | Green |
| O. Open leads past next-action date | 0 | 3 | 1 | 4 | 2 | — | Amber |
| Top lost reason | | L1 no response | L2 quiet after quote | L1 | L1 | **L1** | |
| One change for next week + owner | | | | | | **Return every missed call within 15 minutes (front desk)** | |

Reading the sample: reach rate is the red line and the top lost reason is "no response", so both point at the same stage. Eight leads in four weeks were never reached; that is the week's action. The booking and show rates are amber but should not be touched until the reach problem is fixed, so that next month's numbers show the effect of one change.

Notes on the rows:

- **Rows H–L are calendar counts** (appointments that fell due this week), while A–G follow the week's leads. That is acceptable on a weekly page as long as rates are read on the four-week column. For strict cohort rates use the tracker's `Summary` tab with a date range that ended at least two weeks ago.
- **Row D** uses opening-hours leads only. Track after-hours response as a separate line if after-hours leads are more than about a quarter of the total.
- **Row N** uses media spend only, for speed. Calculate fully loaded CAC monthly ([cost-per-booked-appointment.md](cost-per-booked-appointment.md)).

## Targets and colours

Set targets from your own last quarter plus a stretch, informed by [benchmarks.md](benchmarks.md). The defaults below are starting points for a salon-type appointment business (unsourced estimates informed by the benchmark table: 40–60% is the ordinary booking range in published data and 70% is the level vendors call achievable).

| Metric | Green | Amber | Red |
|---|---|---|---|
| Reach rate | 95%+ | 88–94% | under 88% |
| Median response, open hours | 5 min or less | 6–30 min | over 30 min |
| Booking rate (qualified) | 60%+ | 45–59% | under 45% |
| Show rate, first appointments | 90%+ | 82–89% | under 82% |
| Rebook rate | 60%+ | 45–59% | under 45% |
| Cost per kept appointment | under your break-even × 0.5 | between 0.5 and 1.0 × break-even | over break-even |
| Open leads past next-action date | 0 | 1–3 | 4+ |

Break-even cost per kept appointment is calculated in [cost-per-booked-appointment.md](cost-per-booked-appointment.md). The response-time target follows the speed-to-lead evidence in [../speed-to-lead/response-time-data.md](../speed-to-lead/response-time-data.md). Rebook targets vary by trade; grooming-specific targets are in [../../pet-industry-specifics/grooming-funnel-benchmarks/scorecard.md](../../pet-industry-specifics/grooming-funnel-benchmarks/scorecard.md).

Spreadsheet colouring: select a rate cell, Format → Conditional formatting, and add rules such as "greater than or equal to 0.6 → green", "between 0.45 and 0.599 → amber", "less than 0.45 → red".

## How to read it in five minutes

1. **Start at the four-week column.** Find the first red, top to bottom. The funnel is sequential; an upstream problem depresses everything below it.
2. **Check the count.** Is the red based on 5 leads or 50? Under about 20 in the denominator, treat red as "watch", not "act".
3. **Look across the weeks.** One bad week inside three good ones is noise. Four ambers in a row are a trend.
4. **Read the top lost reason.** It should agree with the red stage. If they disagree, the data needs cleaning.
5. **Write one change and one owner.** Review it next week before anything else.

Which fix matches which red line:

| Red line | First place to look |
|---|---|
| Reach rate, response time | [../speed-to-lead/five-minute-playbook.md](../speed-to-lead/five-minute-playbook.md), [../missed-calls-and-after-hours/_overview.md](../missed-calls-and-after-hours/_overview.md) |
| Booking rate | [../phone-call-handling/_overview.md](../phone-call-handling/_overview.md), [../follow-up-cadences/_overview.md](../follow-up-cadences/_overview.md), [../pricing-disclosure-and-quotes/_overview.md](../pricing-disclosure-and-quotes/_overview.md) |
| Show rate | [../booked-to-show-conversion/_overview.md](../booked-to-show-conversion/_overview.md) |
| Rebook rate | Layer 2: [../../pet-industry-specifics/first-visit-to-standing-appointment/_overview.md](../../pet-industry-specifics/first-visit-to-standing-appointment/_overview.md) |
| Cost per kept appointment | [cost-per-booked-appointment.md](cost-per-booked-appointment.md), [../lead-tracking-crm-pipeline/lead-source-attribution.md](../lead-tracking-crm-pipeline/lead-source-attribution.md) |

A full method is in [../funnel-leak-diagnosis/diagnostic-framework.md](../funnel-leak-diagnosis/diagnostic-framework.md).

## Monthly add-on (second page)

Once a month add three small tables from the tracker:

```
BY SOURCE (month)
Source, Leads, Booked, Kept, Spend, Cost per kept, Booking rate

LOST REASONS (month)
Code, Count, Share of lost

FULLY LOADED CAC (month)
Spend + labor + tools + discounts = total; ÷ kept = CAC; ÷ rebooked = cost per client
```

## Versions by business type

| Business | Adjustment |
|---|---|
| Solo operator | Keep rows A to K and O. Set row D's target to 120 minutes (2 hours). Review fortnightly; weekly counts are too small to read |
| Salon with front desk | Full template; post it where staff can see it |
| Multi-location | One scorecard per site in identical layout, plus a comparison sheet with each site's four-week rates side by side. Flag any site more than about 15 points below the group on booking rate. Layer 2: [../../pet-industry-specifics/multi-location-grooming-lead-handling/scorecards-by-location.md](../../pet-industry-specifics/multi-location-grooming-lead-handling/scorecards-by-location.md) |

Using the scorecard for staff pay or bonuses changes how it gets filled in; read [../front-desk-training-and-accountability/incentives-and-scorecards.md](../front-desk-training-and-accountability/incentives-and-scorecards.md) first.

## Worked dollar math: the value of acting on the sample

The sample month's action is to reach the 8 unreached leads. If a callback routine reaches 6 of them and they convert like all reached leads (28 booked of 52 reached = 54%, since some will not be a fit; 88% show):

- Extra bookings: 6 × 54% = 3.2
- Extra kept: 3.2 × 88% = 2.9
- First-year revenue at $365.50 per kept client ([standard assumptions](standard-assumptions.md), unsourced estimate): **about $1,040 per month of leads, or $12,500 a year**, about $5,300 of it margin at 42%

The scorecard cost about 30 minutes a week to produce.

## How a groomer makes money with this

- Copy the template into your tracker file today and fill in last week from memory and the booking system; rough numbers are enough to start.
- Fill it every week at the same time. Four weeks gives you the first readable column.
- Find the first red line from the top, check the count, and pick one change.
- Post the scorecard where staff see it and talk through it for five minutes a week.
- Reset targets each quarter to your own last four-week total plus a few points.
