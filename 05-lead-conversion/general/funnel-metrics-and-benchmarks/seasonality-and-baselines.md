---
title: Seasonality and baselines — knowing what normal looks like before judging a change
domain: lead-conversion
layer: general
type: funnel-metrics-and-benchmarks
angle: seasonality-and-baselines
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, scorecard-template.md, capacity-adjusted-funnel.md, standard-assumptions.md, ../ab-testing-booking-funnel/small-sample-methods.md, ../ab-testing-booking-funnel/test-log-template.md, ../funnel-leak-diagnosis/diagnostic-framework.md, ../../../01-marketing/seasonal-promotional-calendar/_overview.md, ../../../03-pet-marketing/seasonal-and-holiday-campaigns/_overview.md]
builds_on: []
sourcing: mixed
last_updated: 2026-12-24
---

# Seasonality and baselines

A small business's funnel numbers move every week for reasons that have nothing to do with anything the owner did: weather, school holidays, pay weeks, and plain chance when the counts are small. An owner who installs a text-back tool in March and sees bookings rise in April has learned very little, because April may always be better than March. This file gives a method for establishing what "normal" is, with worked numbers, so a real change can be told from routine movement. Test design for deliberate experiments is in [small-sample-methods](../ab-testing-booking-funnel/small-sample-methods.md); this file is about the baseline you need before any of that.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Two kinds of movement to separate

1. **Seasonal pattern**: the same months are high or low every year. It affects volumes (leads, bookings) far more than rates (answer rate, booking rate).
2. **Routine noise**: unpredictable movement around the pattern. With small counts it is large.

No published month-by-month demand data for grooming was found for this file; vendor and trade articles describe a pre-holiday peak and a quiet stretch after it, without figures. Your own two years of records are the only reliable source. Promotional timing belongs to [01 seasonal promotional calendar](../../../01-marketing/seasonal-promotional-calendar/_overview.md) and [03 seasonal and holiday campaigns](../../../03-pet-marketing/seasonal-and-holiday-campaigns/_overview.md).

## How big is routine noise? Bigger than you think

For a rate measured on n leads, chance alone moves the result by roughly ±2 × √(p × (1 − p) ÷ n). At a true booking rate of 55%:

| Leads in the period | Typical for | Routine range of the measured booking rate |
|---|---|---|
| 15 | One week, small salon | 29% to 81% |
| 30 | Two weeks | 37% to 73% |
| 65 | One month | 43% to 67% |
| 130 | Two months | 46% to 64% |
| 200 | One quarter | 48% to 62% |
| 400 | Six months | 50% to 60% |

A week at 40% followed by a week at 67% is nothing. Month to month, a move of ten points can be nothing. This is arithmetic, not a benchmark, and it is the reason the [scorecard](scorecard-template.md) should show a four-week rolling rate beside the weekly one.

## Method 1: a baseline with limits (for any monthly number)

This is the individuals and moving-range chart from quality control, done by hand. The limits are the average plus and minus 2.66 times the average month-to-month change; 2.66 is 3 divided by a constant (1.128) that converts an average moving range into a standard deviation ([JMP statistics portal](https://www.jmp.com/en/statistics-knowledge-portal/quality-and-reliability-methods/control-charts/imr-chart)).

**Steps**

1. List the number for the last 12 months (8 is a workable minimum; unsourced rule of thumb).
2. Average them.
3. Write the absolute change from each month to the next (the moving ranges) and average those.
4. Upper limit = average + 2.66 × average moving range. Lower limit = average − 2.66 × average moving range.
5. Anything inside the limits is routine. Do not explain it, reward it or punish it.

**Worked example: new-client leads per month**

| Month | Leads | Change from previous |
|---|---|---|
| Jan | 52 | — |
| Feb | 48 | 4 |
| Mar | 61 | 13 |
| Apr | 66 | 5 |
| May | 72 | 6 |
| Jun | 75 | 3 |
| Jul | 70 | 5 |
| Aug | 64 | 6 |
| Sep | 58 | 6 |
| Oct | 60 | 2 |
| Nov | 68 | 8 |
| Dec | 78 | 10 |

- Average = 772 ÷ 12 = 64.3
- Average moving range = 68 ÷ 11 = 6.2
- Limits = 64.3 ± (2.66 × 6.2) = 64.3 ± 16.4, so **48 to 81**

Reading: for this business, any month between 48 and 81 leads is normal. A January of 50 is not a crisis and a December of 78 is not a triumph. A month of 90 or 40 is a signal worth investigating.

**Signals** (the first two match the control-chart rules in the [NIST handbook](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc32.htm); the third is a common rule of thumb, unsourced):

- One month outside the limits.
- Eight months in a row on the same side of the average.
- Three of four consecutive months much closer to one limit than to the average.

These limits include the seasonal swing, which makes them wide. That is correct for the question "is this month abnormal for my business?" For "did my change work?" use Method 2 or 3.

## Method 2: same month, last year (for volumes)

Compare each month with the same month a year before, never with the month before.

| | Feb last year | Feb this year | Change |
|---|---|---|---|
| Leads | 48 | 51 | +6% |
| Booked | 24 | 31 | +29% |
| Booking rate | 50% | 61% | +11 points |

The lead count barely moved, so the season is similar; the booking rate rose after a text-back tool went in during January. Is 11 points real? The routine noise on the difference of two rates is about √(0.50 × 0.50 ÷ 48 + 0.61 × 0.39 ÷ 51) = 10 points. An 11-point difference is about one unit of noise: promising, not proven. Keep going:

| | Feb–Apr last year | Feb–Apr this year |
|---|---|---|
| Leads | 175 | 181 |
| Booked | 89 | 109 |
| Booking rate | 51% | 60% |

Noise on the difference is now about 5 points, and the gap is 9, nearly two units. That is good enough to keep the tool and move on. As a working rule (unsourced): under one unit of noise, no conclusion; one to two, keep watching; two or more, treat as real.

## Method 3: a seasonal index (for planning and for year-round comparison)

With 24 months of data, divide each month's average by the overall monthly average.

| Month | Year 1 | Year 2 | Two-year average | Index (÷ 64.9) |
|---|---|---|---|---|
| Feb | 48 | 51 | 49.5 | 0.76 |
| Jun | 75 | 79 | 77.0 | 1.19 |
| Dec | 78 | 82 | 80.0 | 1.23 |

(Overall monthly average across both years in this example: 64.9.) To compare unlike months, divide each by its index: a June of 84 leads is 84 ÷ 1.19 = 71 season-adjusted; a February of 58 is 58 ÷ 0.76 = 76. February was the stronger month. Two years is a thin base for an index; refresh it every January.

## What to baseline, and how often

| Number | Seasonal? | Baseline with | Review |
|---|---|---|---|
| New-client leads | Strongly | Methods 1 and 2 | Monthly |
| Answer rate | Slightly (busy seasons lower it) | Method 1 on monthly figures | Monthly |
| Booking rate on qualified leads | Slightly, through capacity | 4-week rolling rate; Method 2 | Monthly |
| Show rate | Slightly (holidays, weather) | Quarterly figures | Quarterly |
| Cost per booked appointment | Yes; ad prices move with demand | Method 2 | Monthly |
| Median response time | No | Method 1 | Monthly |

Booking rate has a hidden seasonal driver: in busy months the wait for a first appointment lengthens and more leads are lost to "no suitable time". Read it together with lead time, as described in [capacity-adjusted-funnel.md](capacity-adjusted-funnel.md).

## Rules before judging any change

1. **Write the baseline down before you change anything**: the number, the period, the limits. Use the log in [test-log-template](../ab-testing-booking-funnel/test-log-template.md).
2. **One change at a time**, or you cannot say which one worked.
3. **Judge on rates, not volumes**, unless the change was meant to move volume.
4. **Compare like with like**: same months a year apart, or at least three months before against three months after with the seasonal index applied.
5. **Decide the review date in advance** and do not peek daily. With 60 leads a month, most handling changes need two to three months to show.
6. **Note anything unusual** in the period: a staff change, a storm week, a price rise, a competitor closing. A baseline with an unexplained event in it is not a baseline.
7. **Expect regression.** A change made right after your worst month will look good next month whatever it was, because the worst month was partly bad luck.

## No history yet?

Start counting today. In the meantime: pull monthly new-client appointments from your booking software for the past two years (most systems export them); that gives the seasonal shape of bookings even if leads were never logged. Pull monthly call counts from your phone bill or carrier portal for inbound volume. Mark both as partial.

## Worked dollar math: the cost of reacting to noise

A salon with about 15 leads a week sees booking rate fall from 60% to 40% in one week and responds with a $15 first-visit discount for a month. Assumptions (unsourced): 65 leads in the month, 36 book, the discount changes nothing because nothing was wrong.

- Cost of the discount: 36 × $15 = **$540**, plus the lower anchor price for those clients.
- A real 11-point gain confirmed with Method 2, on 60 leads a month: 6.6 more bookings × $322 of year-one revenue per booked client ([standard-assumptions.md](standard-assumptions.md)) = about **$2,100 per month of leads**.

Baselines save the first kind of money and let you recognize the second.

## How a groomer makes money with this

- Tonight: export 24 months of new-client appointments and write the monthly counts in one column. Compute the average, the average moving range and the limits. It takes 20 minutes.
- Add a "same month last year" column to the monthly page of your scorecard.
- Add the routine-range table to the wall beside the scorecard, with your own row circled, so nobody reacts to a single week.
- Before any change to scripts, tools, prices or offers, write the baseline and the review date in the test log.
- Use the seasonal index to plan: staff the phone harder and pause offers in index-above-1.1 months; schedule reactivation campaigns (only to people who agreed to marketing messages) and conversion pushes for index-below-0.9 months, when there are slots to fill.
