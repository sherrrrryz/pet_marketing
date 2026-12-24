---
title: Dispute and recovery math for first-visit clients
domain: lead-conversion
layer: pet-industry-specifics
type: first-visit-disputes-and-recovery
angle: math
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [refund-and-redo-policy.md, chargebacks-and-reviews.md, fundamentals.md, ../groomer-dollar-math/value-of-a-lead.md, ../matted-coat-conversation-and-release/pricing-and-time-math.md]
builds_on: [../../general/first-time-offers-and-risk-reversal/offer-math.md, ../../general/first-time-offers-and-risk-reversal/guarantee-design.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Dispute and recovery math

The cost side of a promise is worked generally in [offer math](../../general/first-time-offers-and-risk-reversal/offer-math.md) and [guarantee design](../../general/first-time-offers-and-risk-reversal/guarantee-design.md). Here the inputs are grooming ones: table time, a coat that grows back, and a client whose whole value is still ahead. Only the card fees are sourced. **Everything else is an unsourced estimate**; substitute your log.

## Assumptions

- New dogs a month: 20
- Unhappy first visits: 8%, so 1.6 a month
- Ticket: $110
- Value of a client you keep: $660 for the rest of year one. That is a regular's six further visits at $110; the first is already paid. Visit count from the [canonical model](../groomer-dollar-math/fundamentals.md); the ticket is higher than its $85 because many disputes involve large or matted coats.
- Revenue per groomer-hour: $49
- Redo: 40 minutes = $33 of table time

## What recovery is worth

| | No routine | With routine |
|---|---|---|
| Share of unhappy clients you hear from | 40% | 80% (day-two text) |
| Share of those you keep | 50% | 70% |
| Share of the silent ones you keep | 10% | 10% |
| Overall kept | 0.4 x 0.5 + 0.6 x 0.1 = **26%** | 0.8 x 0.7 + 0.2 x 0.1 = **58%** |

Extra clients kept per month: 1.6 x (0.58 - 0.26) = **0.51**. At $660 each, that is about **$340 of further year-one revenue from each month's new dogs**, or $4,050 from a year of intake.

Cost: 0.8 x 1.6 = 1.28 redos x $33 = $42 a month, against 0.64 x $33 = $21 without the routine, plus 20 day-two texts at about a minute each (about $16 of time). The added cost is near $40 a month.

The result depends on the keep rates, which nobody has published for grooming. Revenue is not profit: at a 42% margin the $340 is about $143. Halve the improvement and the margin is about $71, still more than the $40 cost.

## Redo or refund

A client you keep is worth $660 in revenue, or about $277 in margin (42%).

| Option | Cost today | Break-even: how often it must save the client ($277) |
|---|---|---|
| Redo | $33 | 1 in 8 |
| Refund | $110 | 1 in 2.5 |
| Refund and redo | $143 | 1 in 1.9 |

Break-even = cost / $277. A redo usually pays. A refund pays only when it clearly improves the odds, which it usually does after your own error. It adds little where the client approved the work and leaves unhappy anyway.

This ignores the hours the client would occupy. With a full book, the replacement client is free to you, and the value of saving a difficult one is much lower.

## The redo slot

If redos fill otherwise empty time, the real cost is near zero. If they displace a paid groom, the cost is the displaced $33. One held 20-minute opening a day is 1.7 hours a week of five days, about $82 if never used, far more than 1.6 redos a month need. Hold slots by the week, not the day, unless your volume is higher.

## Should you contest a chargeback?

Stripe US: $15 received fee (never returned) and $15 to counter (returned if you win) ([Stripe](https://support.stripe.com/questions/june-2025-pricing-updates-for-disputes)). Disputed amount $150.

| Outcome | Your total loss |
|---|---|
| Accept | $165 |
| Contest and win | $15 |
| Contest and lose | $180 |

Expected loss if contesting = 180 - 165p, where p is your chance of winning. Contesting beats accepting when 180 - 165p < 165, so **p > 9%** on fees alone.

Add your time. One hour at $49: contesting pays when 165p > 15 + 49, so **p > 39%**. With a saved evidence template that takes 20 minutes ($16): p > 19%.

So: with a signed release, photos and texts, contest. With nothing on file, accept. Square charges no dispute fee ([Square](https://squareup.com/help/us/en/article/3882-payment-disputes-walkthrough)), so there the only cost of contesting is time.

Winning the money does not win back the client. Do not count lifetime value on the contest side.

## Refund before the dispute

If you know you erred on style or price (for an injury, talk to your insurer first): refunding $150 costs $150. Waiting for a chargeback costs $165 or more, adds to your dispute rate, and usually comes with a review.

## What a missing record costs

Suppose 12 matted or price-changed first visits a month and 1 in 24 ends in a challenge you cannot document: 0.5 a month x $150 = $75, about $900 a year, plus fees. The record takes 3 minutes x 12 = 36 minutes, about $29 of time a month, $350 a year. The record also shortens the conversation that would otherwise become the challenge.

## Scorecard

| Measure | Formula | Target |
|---|---|---|
| First-visit complaint rate | complaints / new dogs | under 8%, and do not push it to zero by not asking |
| Heard rate | complaints raised to you / all, including review-only and silent ones you later learn of | rising |
| Save rate | complainants who rebook / complainants | over 50% |
| Recovery cost per new client | redo time + refunds / new dogs | under $3 |
| Disputes per 100 new clients | | under 1 |

Targets are starting points `(unsourced)`. With 20 new dogs a month the counts are small; look at quarters, not months.

## How a groomer makes money with this

1. Fill in your own ticket, client value and unhappy share.
2. Send the day-two text; "heard rate" is the biggest lever in this model.
3. Default to a redo for finish problems.
4. Set your contest rule: documented, contest; undocumented, accept. If the pet was hurt, call your insurer before you do either.
5. Recheck quarterly against the log.
