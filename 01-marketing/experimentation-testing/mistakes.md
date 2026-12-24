---
title: Testing Mistakes and Failure Modes
domain: marketing
type: experimentation-testing
angle: mistakes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [small-sample-testing.md, fundamentals.md, benchmarks.md, metrics.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Testing Mistakes

## Fourteen ways small-shop tests go wrong

| Mistake | What happens | Fix |
|---|---|---|
| Stopping when B is ahead | Luck gets declared a win | Fixed end date and rule |
| Comparing December with November | The season gets the credit | Same weeks last year plus an untouched series |
| Changing several things at once by accident | Cause unknown | Freeze other changes on that touchpoint; log surprises |
| Counting only people who opened or clicked | Engaged clients book more anyway | Compare everyone assigned, holdout included |
| Judging on bookings, not money | Discounts "win" | Contribution per arm ([offer-testing.md](offer-testing.md)) |
| Counting pre-bookings as visits | Cancellations hide | Count kept appointments |
| Trusting platform "attributed revenue" | Credit for visits that would happen anyway | Holdout |
| One groomer runs A, another runs B | You tested the groomer | Everyone runs both, by week |
| Testing a touchpoint with 20 events a month | Never finishes | Big swing, or adopt on judgment |
| Watching many metrics, picking the good one | Something always moves | One decision metric, named in advance |
| No record of losers | Same idea retried next year | Log every test |
| Never re-checking wins | Novelty fades unnoticed | Re-check after 8 to 12 weeks |
| Holding out reminders or earned rewards | Clients miss visits or lose what they are owed | Hold out optional marketing only ([list](small-sample-testing.md#3-holdout-groups)) |
| Splitting one household into both groups | One parent tells the other; the result blurs | One row, one group per household |

## Three that cost the most

**The December miracle (hypothetical).** An owner switches booking software in November and sees revenue up 18% in December. Holiday demand did that. Compare with the same weeks last year before crediting anything.

**The winning discount (hypothetical).** A 30% first-visit offer doubles new bookings on an $85 groom. If the groomer's 50% is paid on the discounted price, contribution falls from $33.89 to $22.78, and the offer needs 1.5 times the bookings to tie on first visits. If the groomer is paid on the full price, it falls to $9.05, and even double the bookings loses: you need 3.7 times.

**The staff-split test (hypothetical).** The best salesperson happens to get version B. Rotate the version by week across everyone.

## Warning signs mid-test

- Staff cannot say which version is live.
- Tally totals are far below the booking system's checkout count.
- Someone has added "a small tweak" to B.
- You are already planning the rollout in week two.

## How a groomer makes money with this

- Check your last three "that worked" stories against the table. Re-test any that relied on a before/after across different seasons.
- Before any discount, compute the bookings multiple needed to tie: old contribution divided by new contribution.
- Do the 5-minute audit each Friday: tally versus system count.
