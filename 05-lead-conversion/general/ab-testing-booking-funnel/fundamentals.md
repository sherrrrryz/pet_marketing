---
title: Testing with small lead volumes — fundamentals and sample-size math
domain: lead-conversion
layer: general
type: ab-testing-booking-funnel
angle: fundamentals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [small-sample-methods.md, what-to-test-first.md, mistakes.md, ../funnel-metrics-and-benchmarks/metric-definitions.md, ../funnel-leak-diagnosis/fundamentals.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Testing with small lead volumes — fundamentals and sample-size math

## What a test is

A test compares two ways of doing one thing, version A (what you do now) and version B (the change), on the same measure, with everything else held as steady as you can manage. In a classic A/B test, software assigns each visitor at random to A or B at the same time, so the only systematic difference between the groups is the change. Small shops can rarely do that for calls and texts, which is why [small-sample-methods.md](small-sample-methods.md) uses alternating weeks and other approximations.

## Why noise is the whole problem

Suppose your true booking rate is 40% and never changes. With 40 leads in a month you will not book exactly 16. Chance alone gives:

| Bookings out of 40 | Rate | How often |
|---|---|---|
| 11 or fewer | 28% or less | about 7% of months |
| 12 to 20 | 30% to 50% | about 85% of months |
| 21 or more | 53% or more | about 7% of months |

(Binomial calculation by the author.) So a new script "raising" bookings from 16 to 19 in its first month proves nothing: that happens routinely with no change at all. A test has to produce a difference larger than this background wobble, or run long enough for the wobble to average out.

## The sample-size math

The standard formula for comparing two conversion rates, at the conventional settings of 5% significance (two-sided) and 80% power, is approximately:

**n per version ≈ 16 × p × (1 − p) ÷ d²**

where p is the baseline rate and d is the absolute difference you want to be able to detect. This is the rule of thumb given by statistician Evan Miller, whose 2010 essay on A/B testing remains the standard short reference ([Evan Miller, "How Not To Run an A/B Test"](https://www.evanmiller.org/how-not-to-run-an-ab-test.html)). His free calculator gives exact figures ([sample-size calculator](https://www.evanmiller.org/ab-testing/sample-size.html)).

"80% power" means that if the change really is that good, the test will detect it four times in five. "5% significance" means that if the change does nothing, the test will wrongly declare a winner one time in twenty.

Exact figures computed by the author with the two-proportion formula at those settings:

| Baseline → new rate | What that looks like | Leads or visitors needed **per version** |
|---|---|---|
| 3.0% → 3.6% | Website visitors who book, a 20% relative lift | 13,900 |
| 3.0% → 4.5% | The same page, a 50% relative lift | 2,500 |
| 10% → 12% | Booking-page starts that inquire | 3,800 |
| 40% → 44% | Leads booked, a modest script improvement | 2,400 |
| 40% → 50% | Leads booked, a strong improvement | 390 |
| 40% → 60% | Leads booked, a very large improvement | 97 |
| 50% → 75% | For example offer rate, after a clear behavior change | 58 |

Read the table against your volume:

- A salon website with 300 visitors a month would need 13,900 × 2 ÷ 300 = 93 months to detect a 20% relative lift in a 3% conversion rate. Button-color tests are out of reach, permanently.
- A salon with 60 leads a month, split 30 and 30, needs 13 months to detect 40% → 50%, and about 3 months to detect 40% → 60%.
- Only very large effects on high-baseline measures (the bottom rows) are detectable in a month or two.

That last point is the working conclusion: **at 20–100 leads a month you can only confirm big changes, so only test things that could plausibly produce a big change.** Optimizely's guidance for low-traffic sites says the same: test bold, high-impact changes, measure the step you changed instead of a distant final conversion, and consider accepting a lower confidence level ([Optimizely documentation](https://docs.optimizely.com/experimentation-strategy/docs/test-tips-for-low-traffic-sites)).

## Three ways to need fewer leads

1. **Aim for bigger effects.** Halving the detectable difference quadruples the sample (d is squared). Going from "detect 4 points" to "detect 20 points" cuts the requirement by 25 times. See [what-to-test-first.md](what-to-test-first.md).
2. **Measure closer to the change.** Every lead that is reached generates an "offered a slot: yes or no" data point. Only some generate a booking. The effect of a script on the offer rate is larger and faster to see than its diluted effect on final bookings.
3. **Accept more risk of being wrong, when being wrong is cheap.** The 5% significance convention suits drug trials and million-visitor websites. If version B is free and can be reversed tomorrow, adopting it on 80–90% confidence is rational. At a one-sided 20% false-alarm rate and 80% power, detecting 40% → 60% needs about 35 leads per version instead of 97 (author's calculation). Thresholds by situation are in [small-sample-methods.md](small-sample-methods.md).

## Peeking

Checking results repeatedly and stopping the first time they look good inflates false positives badly. In Miller's example, checking after every observation up to 150 and stopping at the first "significant" reading declared a winner 26.1% of the time when there was no real difference, against the nominal 5% ([Evan Miller](https://www.evanmiller.org/how-not-to-run-an-ab-test.html)). For a small shop the equivalent is the owner who looks at the numbers every Friday and calls the test the first week B is ahead. Decide the number of leads before you start, and decide once, at the end. A limited, planned early look is described in the sequential plan in [small-sample-methods.md](small-sample-methods.md).

## What is learnable at each volume

Durations assume a 20-point effect on a measure with a 40–50% baseline and the relaxed decision rule (unsourced planning estimates based on the calculations above).

| New leads a month | Realistic testing | Not realistic |
|---|---|---|
| Under 20 | No statistical tests. Use mystery shops, reading lost threads, and copying well-evidenced practice. One before/after comparison a quarter at most | Anything requiring a rate comparison |
| 20–40 | One big-change test per quarter, pooled over 2–4 months, on a near-step measure | Monthly tests; website tests |
| 40–100 | One near-step test every one to two months (about 35 leads per version); a final-bookings test over 2–3 months | Detecting improvements under about 15 points; multi-version tests |
| 100–300 | Monthly tests on final bookings for big changes; 10-point effects over a quarter | Website micro-changes |
| Multi-location, 500+ | Location-randomized or lead-randomized tests approaching the classic method | — |

## Vocabulary, briefly

| Term | Plain meaning |
|---|---|
| Baseline | The rate under version A |
| Lift | The change from A to B. State whether absolute (40% to 50% is 10 points) or relative (25%) |
| Primary metric | The one number, chosen in advance, that decides the test |
| Guardrail metric | A number that must not get worse (show rate, average ticket, complaints) |
| False positive | Declaring B better when it is not |
| Power | The chance the test detects a real improvement of the planned size |
| Confounder | Something else that changed at the same time (season, staff, lead source, price) |

## How a groomer makes money with this

- Stop running tests you cannot read. If your site gets a few hundred visitors a month, do not test headlines or button colors; apply established practice from [website-and-landing-page-conversion](../website-and-landing-page-conversion/audit-checklist.md) and spend testing effort on phone, text and follow-up, where baselines are high and effects are large.
- Before any test, write the baseline rate, the smallest improvement that would matter in dollars, and the number of leads the table says you need. If it is more than three months of leads, choose a bigger change or a nearer measure.
- Decide once, at the planned end. That single habit prevents most false wins.
