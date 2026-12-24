---
title: A/B testing the booking funnel with small lead volumes — overview
domain: lead-conversion
layer: general
type: ab-testing-booking-funnel
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [../funnel-leak-diagnosis/_overview.md, ../funnel-metrics-and-benchmarks/_overview.md, ../front-desk-training-and-accountability/_overview.md, ../lead-tracking-crm-pipeline/_overview.md, ../../../01-marketing/_taxonomy.md, ../../../01-marketing/booking-funnel/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# A/B testing the booking funnel with small lead volumes — overview

## What this type is

Testing means changing one thing in how leads are handled and checking, with counts, whether more of them booked. The textbook method, a randomized A/B test run to statistical significance, was built for websites with tens of thousands of visitors. A local service business with 20 to 100 leads a month cannot run it: detecting a lift from 40% to 44% booked needs about 2,400 leads per version (see [fundamentals.md](fundamentals.md)).

This type explains what such a business can do instead: test only big changes, measure the step nearest the change, alternate versions by week, use a decision rule matched to how costly a wrong call would be, and write every test down.

## Why it matters for grooming revenue

Owners change scripts, offers and booking pages all the time and judge by feel. With small numbers, feel is wrong often: a salon with a steady 40% booking rate and 40 leads a month will see months anywhere between 30% and 50% from chance alone, and about one month in seven outside that range. Without a method, good changes get dropped after one unlucky month and useless ones get kept after one lucky month.

With a method, a salon can run one test every month or two and keep the ones that hold up. Illustration only: if three real improvements of five to ten points each held up at different stages, a funnel at 66% reach, 72% offer and 71% close (34% of leads booked) becomes 76% × 82% × 76% (47% booked), which is 40% more bookings from the same leads. At this volume you cannot confirm gains that small one at a time, so test changes that could move a step 15 points or more, and expect measured wins to shrink.

## Files in this type

| File | What it covers |
|---|---|
| [fundamentals.md](fundamentals.md) | What a test is, why classic A/B tests need thousands, the sample-size math, and what is and is not learnable at 20–100 leads a month |
| [what-to-test-first.md](what-to-test-first.md) | Five selection rules and the kinds of change worth a small shop's testing time |
| [small-sample-methods.md](small-sample-methods.md) | Before/after, alternating weeks, per-lead alternation, a chance-of-better calculation, decision thresholds and a simple sequential plan |
| [test-backlog.md](test-backlog.md) | Sixteen prioritized tests with hypothesis, metric, method and minimum sample |
| [test-log-template.md](test-log-template.md) | A copy-paste test log, a filled example and the monthly routine |
| [mistakes.md](mistakes.md) | Thirteen ways small-volume tests go wrong |

## Related types

- Finding what to test: [funnel-leak-diagnosis](../funnel-leak-diagnosis/_overview.md), especially [prioritizing-fixes.md](../funnel-leak-diagnosis/prioritizing-fixes.md)
- The metrics being moved: [funnel-metrics-and-benchmarks](../funnel-metrics-and-benchmarks/_overview.md)
- The data source: [lead-tracking-crm-pipeline](../lead-tracking-crm-pipeline/_overview.md)
- Testing staff behavior: [front-desk-training-and-accountability](../front-desk-training-and-accountability/_overview.md)
- Offer economics before testing an offer: [offer-math.md](../first-time-offers-and-risk-reversal/offer-math.md)
- General experimentation as a marketing discipline is listed in the [01-marketing taxonomy](../../../01-marketing/_taxonomy.md); the funnel concept in [01-marketing/booking-funnel](../../../01-marketing/booking-funnel/_overview.md)

## How a groomer makes money with this

1. Read the lookup table in [small-sample-methods.md](small-sample-methods.md) so you know how big a difference has to be before you believe it.
2. Take the top test from [test-backlog.md](test-backlog.md) that matches your biggest leak.
3. Run it for the planned number of leads, record it in the [test log](test-log-template.md), decide by the rule you wrote down in advance, and move to the next.
