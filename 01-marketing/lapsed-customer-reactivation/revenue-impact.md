---
title: Lapsed Customer Reactivation — Revenue Impact Estimate
domain: marketing
type: lapsed-customer-reactivation
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [benchmarks.md, metrics.md, database-reactivation-campaign.md, lapsed-segmentation.md, ../customer-lifetime-value-unit-economics/worked-models.md, ../customer-lifetime-value-unit-economics/clv-calculation.md, ../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md, ../growth-strategy-frameworks/growth-levers-equation.md, ../marketing-budgeting-planning/roi-and-payback-rules.md, ../../02-pet-grooming/]
sourcing: mixed
last_updated: 2026-12-24
---

# Revenue Impact Estimate

All models here are **hypothetical**. Ticket and contribution come from the [standard assumptions](../customer-lifetime-value-unit-economics/standard-assumptions.md). Return rates come from [`benchmarks.md`](benchmarks.md) and are our estimates; no grooming data exists. **Contribution** is what is left after groomer pay, payroll tax, supplies and card fee. Rent and owner pay still come out of it.

## The formula

`Extra clients = Σ over segments: reachable clients × (return rate − return-anyway rate)`

`Contribution = extra clients × visits in 12 months × contribution per visit − campaign cost`

## What one extra returning client is worth

| Line | Math | Amount |
|---|---|---|
| Visits in 12 months | 1 + 31% × 6 | 2.86 |
| Revenue | 2.86 × $85 | $243 |
| **Contribution** | 2.86 × $33.89 | **$97** |

The 31% is the share of recovered guests who came again in [one nail salon case](https://www.zenoti.com/resources/qq-nails-and-spa). We assume those clients go back to 7 visits a year, which is generous, and that the rest never return, which is harsh.

## Model 1 — One-time campaign, single salon

**Shop:** 800 clients seen in the last 24 months, open slots available, groomers on 50% commission.

| Segment | In database | Reachable | Planning rate | Come back | Would have anyway | **Extra** |
|---|---|---|---|---|---|---|
| Overdue | 100 | 90 | 20% | 18 | 9 (10%) | 9 |
| At-risk | 110 | 95 | 8% | 8 | 2 (2%) | 6 |
| Lost | 90 | 70 | 3% | 2 | 1 (1%) | 1 |
| **Total** | 300 | 255 | 11% | **28** | **12** | **16** |

**Cost**

| Line | Math | Amount |
|---|---|---|
| Text messages | ~765 segments × ~$0.015 | $11 |
| Postcards | 150 × $0.902 ([PostGrid](https://www.postgrid.com/pricing-print-mail/) 4x6 First-Class) | $135 |
| At-risk add-ons | 8 × $5 product | $40 |
| Lost-tier credit and add-on | 2 × $20 | $40 |
| **Cash cost** | | **$226** |
| Owner or staff time | ~8 hours at $30 | $240 |
| **Total** | | **$466** |

Offers are paid to everyone who redeems them, including those who were coming anyway.

**Result over 12 months**

| Line | Math | Amount |
|---|---|---|
| Revenue from extra clients | 16 × $243.10 | $3,890 |
| Contribution | 16 × $96.93 | $1,551 |
| Campaign cost | | −$466 |
| **Contribution after campaign cost** | | **$1,085** |

Your booking screen would show 28 returns and $2,380 of first visits. Twelve of those clients were coming anyway, so do not report the $2,380 as the campaign's result.

## Sensitivity

| Case | Rates (overdue / at-risk / lost) | Come back | Extra | Contribution | Total cost | After cost |
|---|---|---|---|---|---|---|
| Low | 10% / 4% / 1% | 14 | 2 | $194 | $426 | **−$232** |
| Planning | 20% / 8% / 3% | 28 | 16 | $1,551 | $466 | **+$1,085** |
| High | 30% / 15% / 6% | 45 | 33 | $3,199 | $536 | **+$2,663** |

The campaign can lose money. It breaks even at about **5 extra clients**. If you are unsure of your list, skip the postcards first: they are 60% of the cash cost.

**Second visits matter most after that.** Raising the second-visit share from 31% to 50% across all 28 returning clients adds about 5 regulars: 28 × 19% × 6 visits × $33.89 = **$1,082** of contribution. That nearly doubles the result, and it depends on rebooking at checkout, not on the message.

## Model 2 — The always-on trickle

- Suppose 25 clients cross into overdue each month (hypothetical; use your own count from [`metrics.md`](metrics.md)).
- At the planning rates, the sequence adds 10 points: **2.5 extra clients a month**, 30 a year.
- 30 × $96.93 = **$2,908 of contribution**, on $7,293 of revenue, earned over each client's following 12 months. About two-thirds of it lands in the first calendar year.
- Time: 20 minutes a week at $30 an hour is $520 a year. **After that cost: about $2,390**, before a few dollars of messages.

Over a year this is worth more than one campaign, which is the case for building the sequence. Do not count the same client in both models.

## Model 3 — By business type (planning rates, hypothetical lists)

Same method, with [each type's own ticket and contribution](../customer-lifetime-value-unit-economics/standard-assumptions.md). Before campaign cost.

| | Home-based solo | Mobile, one van | Salon | 4-location group |
|---|---|---|---|---|
| Reachable lapsed | 55 | 95 | 255 | 1,020 |
| Come back | 6 | 10 | 28 | 112 |
| **Extra** | 3 | 6 | 16 | 64 |
| Ticket | $70 | $107 | $85 | $82 |
| 12-month revenue, extra clients | $601 | $1,836 | $3,890 | $15,009 |
| **12-month contribution** | $558 | $1,561 | $1,551 | $6,317 |
| Same, after paying the owner a wage for the grooming | $172 | $660 | $1,551 | $6,317 |
| Slots needed in the first month | 6 | 10 | 28 | 112 |

For a solo groomer, this is a handful of personal messages, not a campaign. Skip the postcards and setup time.

## Compared with buying new clients

In the planning case each **extra** returning client costs $466 ÷ 16 = **$29**, time included. The [standard assumptions](../customer-lifetime-value-unit-economics/standard-assumptions.md) allow up to $90 for a new client and value one at $146 of first-year contribution, against $97 here. So win-back is cheaper per client, but a new client may be worth more in the first year because more of them are assumed to become regulars. In the low case an extra client costs $213, and new-client marketing wins. Compute your own cost in [`../customer-lifetime-value-unit-economics/cac-and-payback.md`](../customer-lifetime-value-unit-economics/cac-and-payback.md).

## Limits and honest caveats

- **Capacity caps the upside.** A full book cannot absorb 28 returning dogs, and extra visits earn nothing without open slots. If you are at capacity, the value of reactivation is *mix*: replacing low-value or difficult clients with better former ones, or supporting a price increase. See [`../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md`](../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md).
- **The return-anyway rate is a guess.** We used 10% / 2% / 1%. If 15% of your overdue clients return alone, the planning case drops from 16 extra clients to about 11. [Measure it](lapsed-list-spreadsheet-method.md).
- **It is a shrinking pool.** A second campaign to the same list six months later will produce far less. The durable return is the always-on trickle and the operational fixes the reasons reveal.
- **First visits back can be hard grooms.** Budget the extra time and charge for it, or the revenue comes at the cost of a groomer's afternoon.
- **A legal mistake erases the gain.** Damages can reach $500 to $1,500 per message ([DLA Piper](https://www.dlapiper.com/en/insights/publications/2026/10/fcc-tcpa-rule)). Three unlawful texts could cost more than the whole planning-case gain. See [`../legal-compliance/tcpa-sms-and-calls.md`](../legal-compliance/tcpa-sms-and-calls.md).

## Fill-in worksheet

```
                          Reachable × (return rate − return-anyway rate)
A. Overdue                ____ × (0.20 − 0.10) = ____
B. At-risk                ____ × (0.08 − 0.02) = ____
C. Lost                   ____ × (0.03 − 0.01) = ____
D. Extra clients (A+B+C)                         ____
E. Contribution per visit                       $____   (example $33.89)
F. Visits in 12 months: 1 + second-visit share × 6   ____   (example 2.86)
G. Contribution  D × E × F                      $____
H. Campaign cost, time included                 $____
I. Result  G − H                                $____
J. All returns to serve, extra or not            ____   (reachable × return rate)
K. Open slots in the next 4 weeks                ____   (if K < J, send in waves)
```

## How a groomer makes money with this

- **Fill in the worksheet with your counts first.** If line D is under 5, skip the campaign and write personal messages to your best ten former clients.
- **Work on second visits.** Rebook every returning client at checkout. In the example that is worth almost as much as the campaign itself.
- **Protect your slots.** If open slots are fewer than expected returns, send in waves, best clients first.
- **Keep the overdue sequence running afterward.** Two or three extra clients a month outweigh a single push over a year.
