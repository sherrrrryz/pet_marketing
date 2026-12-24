---
title: Revenue Impact of Choice and Switching Behavior — Worked Model
domain: pet-marketing
type: how-owners-choose-and-switch-groomers
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [winning-switchers-playbook.md, preventing-defection.md, switching-triggers.md, ../rebooking-and-retention/revenue-impact.md, ../rebooking-and-retention/churn-diagnosis.md, ../marketing-metrics-and-benchmarks/_overview.md, ../../01-marketing/customer-lifetime-value-unit-economics/clv-calculation.md, ../../02-pet-grooming/unit-economics/salon-pnl-model.md, ../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Revenue Impact of Choice and Switching Behavior — Worked Model

This is a model, not a forecast. Every input is an assumption you should replace with your own numbers; the few sourced inputs are linked. It prices three levers that come out of this folder:

1. **Trial conversion:** more first-time clients coming back for visit 2.
2. **Defection prevention:** fewer established clients leaving for avoidable reasons.
3. **Switcher capture:** more inquiries from other groomers' leavers turning into bookings.

A fourth, one-off scenario prices a groomer departure. The broader rebooking and visit-frequency model is in [../rebooking-and-retention/revenue-impact.md](../rebooking-and-retention/revenue-impact.md); this file does not repeat it. Do not add the two models together without checking for overlap on retention.

Inputs differ from the shared reference in [../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md) because this model splits the first year into two steps (visit 2, then becoming a regular). The salon's 50% × 75% gives 37.5% of new dogs becoming regulars, below the reference's 55%, and the mobile's 60% × 80% gives 48%, below its 65%. The mobile ticket is $115 against $125, with 7 visits a year in both; the salon uses 5.5 visits against 6. The results here are therefore on the cautious side.

## What the evidence supports

- **Second-visit rate.** No reliable grooming figure exists. Hair-salon data across 4 million clients: 45% of first-timers return at an average salon, 70% at the top tenth ([Boulevard via Salon Today, 2023](https://www.salontoday.com/1088748/boulevard-report-reveals-top-performing-salons-retain-56-more-first-time-visitor)). Grooming vendor marketing says up to 30 to 50% of new clients do not return ([MoeGo](https://www.moego.pet/crm-roi), no source given), and a business-plan site gives figures that contradict each other ([Dojo Business, 2025](https://dojobusiness.com/blogs/news/pet-grooming-salon-customer-retention)). The model uses a 50% baseline for a salon and 60% for a solo mobile groomer (unsourced estimates).
- **Later-visit stickiness.** In the salon data 70% of second-visit clients come a third time and 79% of those a fourth ([same source](https://www.salontoday.com/1088748/boulevard-report-reveals-top-performing-salons-retain-56-more-first-time-visitor)). The model assumes 75% (salon) and 80% (mobile) of dogs that make visit 2 become regulars (unsourced estimates).
- **Unavoidable loss.** About 11% of Americans moved in 2024 ([CRE Daily, October 2025](https://www.credaily.com/briefs/mobility-decline-reaches-historic-low-in-2024/), from an analysis of Census data); with pet deaths and household changes the floor is roughly 12 to 18% a year, derived in [../rebooking-and-retention/churn-diagnosis.md](../rebooking-and-retention/churn-diagnosis.md). The model uses 15%.
- **Visit frequency and ticket** are assumptions; benchmark yours against [../../02-pet-grooming/pricing/us-canada-price-benchmarks.md](../../02-pet-grooming/pricing/us-canada-price-benchmarks.md).

## Business A: independent salon

**Assumptions (all unsourced estimates unless linked above):**

| Input | Value |
|---|---|
| Active pets | 600 |
| Average ticket | $85 |
| Visits per regular per year | 5.5 |
| Annual grooming revenue | 600 × 5.5 × $85 = **$280,500** |
| Value of a regular per year | 5.5 × $85 = **$467.50** |
| New dogs per year | 240 (20 a month) |
| Baseline second-visit rate | 50% |
| Share of second-visit dogs who become regulars | 75% |
| A new regular's visits in the 12 months after visit 1 | 4.5 more (5.5 total) = $382.50 |
| A second-visit-only dog | 1 more visit = $85 |
| Baseline annual loss of established pets | 28%, of which 15 points unavoidable, 13 avoidable |
| New-client inquiries per month | 30, of which 40% (12) are switchers |
| Baseline inquiry-to-booking rate for switchers | 50% |

### Lever 1: trial conversion

Extra revenue = 240 × (lift in second-visit rate) × [75% × $382.50 + 25% × $85] = 240 × lift × $308.13

| Case | Second-visit rate | Lift | Extra dogs returning | Extra first-year revenue |
|---|---|---|---|---|
| Conservative | 50% → 55% | 5 points | 12 | 12 × $308.13 = **$3,698** |
| Base | 50% → 62% | 12 points | 28.8 | 28.8 × $308.13 = **$8,874** |
| Strong | 50% → 70% | 20 points | 48 | 48 × $308.13 = **$14,790** |

The strong case equals the top-decile figure in the salon data. What produces the lift: the switcher first-visit steps in [winning-switchers-playbook.md](winning-switchers-playbook.md) and rebooking at checkout.

### Lever 2: defection prevention

Pets saved = 600 × (reduction in avoidable loss). A saved pet would have left, on average, mid-year, so year-one value is half a year: $233.75. Full run-rate value is $467.50.

| Case | Avoidable loss | Pets saved | Year-one revenue | Run-rate (full year) |
|---|---|---|---|---|
| Conservative | 13 → 11 points | 12 | 12 × $233.75 = **$2,805** | $5,610 |
| Base | 13 → 9 points | 24 | 24 × $233.75 = **$5,610** | $11,220 |
| Strong | 13 → 7 points | 36 | 36 × $233.75 = **$8,415** | $16,830 |

### Lever 3: switcher capture

First-12-month value of a new dog at baseline = $85 + 50% × [75% × $382.50 + 25% × $85] = $85 + 50% × $308.13 = **$239.06**

Extra new dogs per year = 12 switcher inquiries × 12 months × (lift in booking rate) = 144 × lift

| Case | Booking rate | Lift | Extra dogs a year | Extra first-year revenue |
|---|---|---|---|---|
| Conservative | 50% → 55% | 5 points | 7.2 | 7.2 × $239.06 = **$1,721** |
| Base | 50% → 60% | 10 points | 14.4 | 14.4 × $239.06 = **$3,442** |
| Strong | 50% → 70% | 20 points | 28.8 | 28.8 × $239.06 = **$6,885** |

### Salon total, year one

| Case | Lever 1 | Lever 2 | Lever 3 | Total | Share of $280,500 |
|---|---|---|---|---|---|
| Conservative | $3,698 | $2,805 | $1,721 | **$8,224** | 2.9% |
| Base | $8,874 | $5,610 | $3,442 | **$17,926** | 6.4% |
| Strong | $14,790 | $8,415 | $6,885 | **$30,090** | 10.7% |

Year two is larger: saved pets count for a full year, and each year's extra regulars stack on the last, less normal attrition.

## Business B: solo mobile groomer

**Assumptions (unsourced estimates):**

| Input | Value |
|---|---|
| Active pets | 220 |
| Average ticket | $115 |
| Visits per regular per year | 7 |
| Annual revenue | 220 × 7 × $115 = **$177,100** |
| Value of a regular per year | **$805** |
| New dogs per year | 48 |
| Baseline second-visit rate | 60% |
| Share of second-visit dogs who become regulars | 80% |
| A new regular's further visits in 12 months | 6 = $690 |
| Baseline annual loss | 20%, of which 15 unavoidable, 5 avoidable |
| New-client inquiries per month | 12, of which 50% (6) are switchers |
| Baseline booking rate for switchers | 50% |

**Lever 1:** 48 × lift × [80% × $690 + 20% × $115] = 48 × lift × $575

| Case | Second-visit rate | Extra revenue |
|---|---|---|
| Conservative | 60% → 64% | 48 × 0.04 × $575 = **$1,104** |
| Base | 60% → 70% | 48 × 0.10 × $575 = **$2,760** |
| Strong | 60% → 78% | 48 × 0.18 × $575 = **$4,968** |

**Lever 2:** 220 × reduction × half-year value of $402.50

| Case | Avoidable loss | Pets saved | Year-one revenue |
|---|---|---|---|
| Conservative | 5 → 4 points | 2.2 | **$886** |
| Base | 5 → 3 points | 4.4 | **$1,771** |
| Strong | 5 → 2 points | 6.6 | **$2,657** |

**Lever 3:** first-12-month value of a new dog = $115 + 60% × $575 = **$460**. Extra dogs = 6 × 12 × lift = 72 × lift.

| Case | Booking rate | Extra dogs | Extra revenue |
|---|---|---|---|
| Conservative | 50% → 55% | 3.6 | **$1,656** |
| Base | 50% → 62% | 8.64 | **$3,974** |
| Strong | 50% → 70% | 14.4 | **$6,624** |

**Mobile total, year one:**

| Case | Total | Share of $177,100 |
|---|---|---|
| Conservative | $1,104 + $886 + $1,656 = **$3,646** | 2.1% |
| Base | $2,760 + $1,771 + $3,974 = **$8,505** | 4.8% |
| Strong | $4,968 + $2,657 + $6,624 = **$14,249** | 8.0% |

**Capacity caveat for mobile and home-based groomers.** A full van cannot add 15 dogs. If you are at capacity, the same improvements pay differently: a waitlist that supports a price increase, the freedom to release your lowest-value or longest-drive clients, and tighter routes. A 5% price increase on $177,100 is $8,855 a year, and a full, loyal book is what makes that increase safe. See [../price-increases-and-communication/_overview.md](../price-increases-and-communication/_overview.md).

**Home-based solo groomers** can use the mobile table with their own ticket. At a $75 ticket, 160 pets and 6.5 visits, revenue is $78,000, and the same percentage gains give roughly $1,600 (conservative), $3,700 (base) and $6,300 (strong).

## Scenario C: a groomer leaves a multi-groomer shop

| Input | Value |
|---|---|
| Departing groomer's regular dogs | 180 |
| Value per regular per year | $467.50 |
| Revenue attached to that groomer | 180 × $467.50 = **$84,150** |
| Share of regulars lost with no handover plan | 60% (unsourced estimate; no measured rate exists) |
| Share lost with the plan in [preventing-defection.md](preventing-defection.md) | 35% (unsourced estimate) |

| | Dogs lost | Annual revenue lost |
|---|---|---|
| No plan | 108 | $50,490 |
| With plan | 63 | $29,453 |
| **Difference** | **45 dogs** | **$21,038 a year** |

Conservative and strong versions: if the plan only moves the loss from 60% to 50%, it saves 18 dogs and $8,415; from 60% to 25%, 63 dogs and $29,453. This assumes you can staff the chairs. If the seat stays empty, capacity, not loyalty, sets the loss: one remaining groomer at 67% full has room for about 90 of the 180 dogs ([slot count](groomer-departure-and-client-handover.md#if-she-has-already-gone-the-first-ten-days); [../employer-brand-and-groomer-recruiting/_overview.md](../employer-brand-and-groomer-recruiting/_overview.md)).

## What it costs

| Item | Cost |
|---|---|
| Longer first appointments (20 minutes × 240 new dogs) | 80 hours a year of groomer time |
| Weekly defection routine (30 minutes) | 26 hours a year |
| Free touch-ups and waived grooms (say 15 a year at $85) | $1,275 |
| Second-visit incentive ($10 × about 150 redemptions) | $1,500 |
| Missed-call text-back or booking software | Often included in grooming software; otherwise $20 to $100 a month (unsourced estimate) |

The totals above are revenue. At the 45% a commissioned salon keeps, the base case is about $8,100 and the conservative case about $3,700, against direct cash costs of just under $4,000. So the base case leaves about $4,100, and the conservative case loses about $275. The time cost is real: 106 hours is roughly 70 grooms not done if the shop is at capacity, about $5,950 at $85. In a full shop, fund the time with a price increase, or apply the longer first visit only to switchers and high-value coats.

## Sensitivity: which input matters most

| Change one input (salon, base case) | Effect on total |
|---|---|
| Ticket $85 → $100 | Total scales by 100/85: $17,926 → about $21,090 |
| New dogs 240 → 120 a year | Lever 1 halves to $4,437; lever 3 is unchanged if inquiries hold |
| Baseline second-visit rate is really 65%, so only a 5-point lift is available | Lever 1 falls to $3,698 |
| Avoidable loss is really 6 points, so only 2 are recoverable | Lever 2 falls to $2,805 |

The model is most sensitive to how bad your baseline really is. Measure it before believing any of this.

## How to measure your own inputs in an hour

1. **Second-visit rate:** take every new pet whose first visit was 6 to 12 months ago. What share came back at least once?
2. **Annual loss:** pets active 12 months ago that have had no visit in the last 26 weeks, divided by pets active 12 months ago.
3. **Avoidable share:** tag each lost pet (moved, died, unknown, other). "Unknown" and "other" are the avoidable pool.
4. **Switcher share and booking rate:** for four weeks, tally each new inquiry as first-timer or switcher, and booked or not.

Definitions and report names by software are in [../rebooking-and-retention/metrics.md](../rebooking-and-retention/metrics.md).

## How a groomer makes money with this

- **Measure the four inputs first.** If your second-visit rate is under 55%, lever 1 is your largest opportunity; if it is over 70%, work on lever 2 or raise prices.
- **Salon, base case: about $17,900 of revenue in year one, about $8,100 after groomer pay and $4,100 after the cash costs above,** from a 12-point lift in second-visit rate, four points less avoidable loss, and a 10-point lift in switcher booking rate.
- **Solo mobile, base case: about $8,500,** or the equivalent in pricing power if the van is full.
- **Multi-groomer shops: write the departure plan.** It covers employees only; a table renter's clients are generally the renter's. In the base scenario it saves about $21,000 of revenue a year per departing groomer, about $9,500 after groomer pay, if you have the slots. It costs [about $1,500](groomer-departure-and-client-handover.md#what-a-handover-is-worth).
- **Fund the work from the first lever.** The cash costs take about half the base-case gain, so start with the free steps; the other constraint is groomer time on first visits. Price that time in.
