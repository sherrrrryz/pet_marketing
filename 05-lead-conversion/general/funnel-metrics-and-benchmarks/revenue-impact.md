---
title: Revenue impact — what each point of funnel improvement is worth
domain: lead-conversion
layer: general
type: funnel-metrics-and-benchmarks
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, metric-definitions.md, benchmarks.md, cost-per-booked-appointment.md, show-rate.md, ../funnel-leak-diagnosis/prioritizing-fixes.md, ../speed-to-lead/revenue-impact.md, ../missed-calls-and-after-hours/revenue-impact.md, ../follow-up-cadences/revenue-impact.md, ../../pet-industry-specifics/groomer-dollar-math/sensitivity-table.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Revenue impact of funnel improvements

This file turns stage rates into dollars, so that an owner can answer two questions: *what is one point of improvement worth at each stage*, and *which stage should I fix first*. The model is illustrative (unsourced estimates unless linked). Its ticket, show rate, regular share and visits are the [standard assumptions](standard-assumptions.md) for a salon. Substitute your own numbers; a blank version is at the end.

## The model

```
Clients per month = Leads × Reach × Qualified × Booking (of reached, fit) × Show × Rebook
Revenue           = Clients × first-year value
                  + one-time visitors × first ticket
```

### Baseline: a single-location salon

| Input | Value | Note |
|---|---|---|
| New leads per month | 60 | |
| Reach rate | 87% | 8 leads a month never reached |
| Fit rate among reached | 85% | |
| Booking rate (reached, fit) | 63% | Equivalent to roughly 54% of qualified leads once unreached leads are counted, inside the ordinary 40–60% range in [benchmarks.md](benchmarks.md) |
| Show rate | 88% | |
| Rebook rate | 55% | Share of first-timers who become regulars |
| First ticket | $85 | |
| First-year revenue from a regular | $595 | 7 visits, including the first |

Baseline flow:

| Stage | Calculation | Count |
|---|---|---|
| Leads | | 60.0 |
| Reached | 60 × 87% | 52.2 |
| Reached and fit | 52.2 × 85% | 44.4 |
| Booked | 44.4 × 63% | 28.0 |
| Kept | 28.0 × 88% | 24.6 |
| Clients | 24.6 × 55% | 13.5 |
| One-time visitors | 24.6 − 13.5 | 11.1 |

Baseline first-year revenue from one month of leads: 13.5 × $595 + 11.1 × $85 = $8,050 + $941 = **$8,991** (computed from unrounded counts). That is $365.50 per kept first visit.

## What each improvement is worth

Each row changes one input and holds the rest.

| Change | New clients / month | First-year revenue per month of leads | Gain per month | Gain per year | Typical cost |
|---|---|---|---|---|---|
| Baseline | 13.5 | $8,991 | — | — | — |
| Reach 87% → 95% | 14.8 | $9,818 | +$827 | +$9,920 | A callback routine; perhaps missed-call text-back |
| Booking 63% → 73% | 15.7 | $10,418 | +$1,427 | +$17,130 | Script, offer of two times, follow-up cadence |
| Show 88% → 92% | 14.1 | $9,400 | +$409 | +$4,900 | Confirmations, reminders, possibly deposits |
| Rebook 55% → 65% | 16.0 | $10,245 | +$1,255 | +$15,050 | Asking at checkout |
| Leads 60 → 72 (+20%) | 16.2 | $10,789 | +$1,798 | +$21,580 | About 12 × $31.50 = $378 a month in ads at benchmark cost per lead ([LocaliQ](https://localiq.com/blog/search-advertising-benchmarks/)), about $4,540 a year |
| **All four conversion changes together** | 21.2 | $13,553 | **+$4,562** | **+$54,740** | Mostly time and habit |

(Figures are computed from unrounded stage counts and rounded for display.)

Observations:

1. **The booking fix and the rebook fix each deliver 70–80% of what 20% more leads delivers, without the ad bill, and the two together deliver far more.** All four together lift first-year revenue by about 51% with the same 60 leads.
2. **Gains compound because rates multiply.** The four changes sum to $3,917 when taken one at a time, but deliver $4,562 together.
3. **More leads into a leaky funnel leak at the same rate.** The +20% leads row buys 12 leads and produces 2.7 clients. After the conversion fixes, the same 12 leads would produce 4.2.
4. **These are year-one figures.** Clients who stay beyond a year make every row larger. Lifetime value is covered under customer lifetime value in [../../../01-marketing/_taxonomy.md](../../../01-marketing/_taxonomy.md).

## Value of one point

A shortcut for quick judgments, from the baseline above:

| One percentage point of… | Extra first-year revenue per month of leads | Per year |
|---|---|---|
| Reach rate | about $103 | $1,240 |
| Booking rate | about $143 | $1,710 |
| Show rate | about $102 | $1,230 |
| Rebook rate | about $125 | $1,510 |

Scale these in proportion to your lead count: a business with 30 leads a month halves them; one with 120 doubles them.

## Is the size of improvement realistic?

- **Reach.** In Invoca's home-services call data only 73% of calls lasting over 30 seconds were answered by a person ([Invoca](https://invoca.com/reports/the-invoca-home-services-lead-conversion-benchmarks-report-2026)), so a business that returns every missed call promptly has real room to gain.
- **Booking.** Published averages sit at 40–60%, and vendors and top performers report 70% and above ([benchmarks.md](benchmarks.md)). Only 36% of calls in Invoca's data included a request for the sale or appointment ([Invoca](https://www.invoca.com/blog/lead-conversion-rate-benchmarks)), so simply asking is an available lever. Ten points is a plausible gain for a business starting in the 50s; treat it as a goal, not a forecast.
- **Show.** Salon software data shows 3% no-shows and 8% cancellations across all appointments ([Zenoti](https://www.zenoti.com/thecheckin/beauty-wellness-industry-statistics-2025)), so 92% for first appointments is within reach where reminders are automated. See [show-rate.md](show-rate.md).
- **Combined effect.** Invoca's own modelling says five-point lifts in answer rate, lead rate and conversion rate together yield about 38% more conversions from the same calls. That is a vendor calculation, and it is the same arithmetic as this file.

## Which stage first

Three rules, in order.

**1. Fix upstream before downstream, if upstream is broken.** If a quarter of inquiries never get a reply, nothing else can be read properly. "Broken" means red on the scorecard ([scorecard-template.md](scorecard-template.md)).

**2. Otherwise rank by dollars per hour of effort.**

| Fix | Annual revenue gain, before groomer pay and costs, if slots are open | Setup effort (unsourced estimate) | Ongoing effort | Rough rank |
|---|---|---|---|---|
| Ask for the rebook at checkout | $15,050 | 1 hour (script, practice) | Seconds per client | 1 |
| Offer two times on every call + follow up unbooked leads who agreed to it | $17,130 | 3–5 hours | 10 minutes a day | 2 |
| Return missed calls and messages within minutes | $9,920 | 2 hours | 10 minutes a day | 3 |
| Confirmation and reminder sequence | $4,900 | 2–3 hours, one time | None if automated | 4 |
| Buy 20% more leads | $21,580 of revenue, about $9,060 at a 42% margin, less $4,540 in ads: about $4,520 | 2 hours | Ongoing spend | After the above |

**3. Change one thing at a time** and hold it for four weeks, so the scorecard can show whether it worked. See [../funnel-leak-diagnosis/prioritizing-fixes.md](../funnel-leak-diagnosis/prioritizing-fixes.md) and [../ab-testing-booking-funnel/what-to-test-first.md](../ab-testing-booking-funnel/what-to-test-first.md).

## Capacity check

Extra clients are worth nothing if there is no chair time to serve them. Before chasing conversion, check the next four weeks:

- **Slots open:** conversion gains turn directly into revenue. Proceed.
- **Book nearly full:** the same gains show up as a longer wait, which lowers booking and show rates. The profitable moves are then price, waitlist handling and stricter qualification: [../waitlists-and-full-book/capacity-signals-to-raise-price.md](../waitlists-and-full-book/capacity-signals-to-raise-price.md), [../lead-qualification-and-bad-fit/qualification-criteria.md](../lead-qualification-and-bad-fit/qualification-criteria.md).

At the baseline, 13.5 new regulars a month at seven visits a year adds about 95 appointments a year for each month of leads. The combined scenario adds about 148. Make sure the calendar can hold them.

## Other files that put dollars on a single stage

To avoid duplication, the stage-specific revenue models live with their topics: response speed in [../speed-to-lead/revenue-impact.md](../speed-to-lead/revenue-impact.md); missed calls in [../missed-calls-and-after-hours/revenue-impact.md](../missed-calls-and-after-hours/revenue-impact.md); follow-up in [../follow-up-cadences/revenue-impact.md](../follow-up-cadences/revenue-impact.md). Grooming-specific models by business type are in Layer 2: [../../pet-industry-specifics/groomer-dollar-math/_overview.md](../../pet-industry-specifics/groomer-dollar-math/_overview.md) and [../../pet-industry-specifics/groomer-dollar-math/sensitivity-table.md](../../pet-industry-specifics/groomer-dollar-math/sensitivity-table.md).

## Blank model

```
INPUTS                                   YOURS
a  New leads per month                   ______
b  Reach rate                            ______ %
c  Fit rate among reached                ______ %
d  Booking rate (reached, fit)           ______ %
e  Show rate (first appointments)        ______ %
f  Rebook rate                           ______ %
g  First ticket                         $______
h  First-year revenue from a regular     $______

FLOW
Kept    = a × b × c × d × e            = ______
Clients = Kept × f                     = ______
Revenue = Clients × h + (Kept − Clients) × g = $______

WHAT-IF: change one rate, recompute, subtract.
Value of one point of any rate ≈ Revenue × (0.01 ÷ that rate)
  (slightly less for the rebook rate, because one-time visitors still pay g)
```

In a spreadsheet, put the inputs in B1:B8 and use:

```
Kept     =B1*B2*B3*B4*B5
Clients  =B1*B2*B3*B4*B5*B6
Revenue  =B1*B2*B3*B4*B5*(B6*B8+(1-B6)*B7)
```

## How a groomer makes money with this

- Put your own eight inputs into the blank model; it takes ten minutes once the tracker has a month of data.
- Compute the value of one point at each stage. Tape the four numbers next to the scorecard, so every staff member knows what a saved booking is worth.
- Start with the cheapest high-value fix: ask every first-time customer to book the next visit before they leave.
- Do not increase ad spend until reach rate is green and booking rate is at least in the ordinary range; otherwise you are paying for leads that leak.
- Check capacity before each push. If the book is full, tighten qualification instead of converting harder, and raise prices when new clients have waited more than three weeks for two months running, not counting the holiday and spring rushes.
