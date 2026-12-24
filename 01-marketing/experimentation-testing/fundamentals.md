---
title: Experimentation Fundamentals — Definitions in Plain English
domain: marketing
type: experimentation-testing
angle: fundamentals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [small-sample-testing.md, benchmarks.md, frameworks.md, mistakes.md, ../marketing-analytics-attribution/fundamentals.md, ../marketing-analytics-attribution/attribution-models-and-limits.md, ../customer-lifetime-value-unit-economics/contribution-margin.md, ../seasonal-promotional-calendar/demand-seasonality.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Experimentation Fundamentals

A test answers one question: **did the change cause the difference, or would it have happened anyway?** Everything below is vocabulary for that question. Every grooming figure on this page is hypothetical.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The parts of a test

| Term | Meaning | Grooming example |
|---|---|---|
| Hypothesis | A sentence that names the change, the expected effect and the reason | "Asking 'same time in six weeks?' at checkout will lift rebooking from 60% to 70% because it replaces an open question with a default" |
| Control (A) | The current way of doing things | Today's checkout wording |
| Variant (B) | The changed version | The new wording |
| Unit | The thing that gets A or B | A client, a checkout, a week, a postcard route, a location |
| Primary metric | The single number that decides the test | Share of checkouts that leave with a next appointment |
| Guardrail metric | A number that must not get worse | Average ticket, complaints, no-show rate |
| Baseline | The metric's normal level before the test | 60% over the last 8 weeks |
| Lift | The change, stated in points and in percent | 60% to 70% is +10 points, or +17% relative |
| Incrementality | Results that would not have happened without the change | Win-back bookings minus the bookings the holdout group made on their own |

Always say which kind of lift you mean. "10% better" on a 60% rebook rate could mean 66% (relative) or 70% (points), and the required sample differs by a factor of about three.

## Noise

Every count wobbles with no cause. For counts of independent events (new clients, calls, add-ons sold), the typical wobble is about the square root of the count (standard statistics for count data, not a sourced benchmark):

| Monthly average | Normal range in about 19 months out of 20 |
|---|---|
| 10 | 4 to 16 |
| 25 | 15 to 35 |
| 40 | 28 to 52 |
| 100 | 80 to 120 |

A shop averaging 25 new clients a month that gets 33 after a website change has learned nothing yet: 33 is inside the normal range. Real shops are noisier than this table, because weather, holidays, school calendars and a groomer's week off add their own swings ([demand seasonality](../seasonal-promotional-calendar/demand-seasonality.md)).

**Quick check for two counts.** If two comparable periods (or two equal halves) produced counts A and B, the gap starts to be believable when it is larger than twice the square root of their sum. 25 versus 35: gap 10, threshold 2 x √60 = 15.5, so not yet. 25 versus 45: gap 20, threshold 16.7, so probably real. This is a rough rule from the same count statistics; it assumes nothing else changed between the periods.

## Significance, confidence and power

- **Statistical significance** is a statement about noise: if the change truly did nothing, how often would a gap this large appear by luck? The usual bar is less than 5% of the time, described as "95% confidence." It does **not** mean there is a 95% chance that B is better.
- **Power** is the chance your test detects an effect that really exists. The convention is 80%. A test with too few observations has low power: it will usually report "no difference" even when B is better.
- **Two-sided or one-sided.** A two-sided test asks "is B different, better or worse?" A one-sided test asks only "is B better?" and needs less data, but can miss harm. The sample tables in this folder are two-sided.
- **Minimum detectable effect (MDE)** is the smallest lift your volume can reliably detect. For a single shop the MDE is usually large, often 25% to 100% relative ([benchmarks.md](benchmarks.md)).
- **Sample size** follows from the three above. Evan Miller's widely used rule of thumb is n = 16σ²/δ² per group, where δ is the lift in points and σ² = p x (1 - p) for a rate p ([Evan Miller, "How Not To Run an A/B Test"](https://www.evanmiller.org/how-not-to-run-an-ab-test.html)). The 16 matches 95% confidence, two-sided, with 80% power (author's check: 2 x (1.96 + 0.84)² = 15.7). Worked examples are in [small-sample-testing.md](small-sample-testing.md).

Two things follow for a small shop. First, "not significant" means "could not tell," not "no effect." Second, 95% is a convention from science and medicine, where a false claim is costly. For a cheap, reversible change such as checkout wording, acting on about 80% confidence is reasonable ([frameworks.md](frameworks.md)).

### The same thing without statistics

Think of a smoke alarm.

- **Significance is the false alarm rate.** At the usual setting, a change that does nothing still looks like a winner or a loser about 1 time in 20.
- **Power is how often the alarm goes off in a real fire.** At 80%, a change that truly works is still missed 1 time in 5.
- **Sample size is how long you must listen.** A roaring fire (a big improvement) is obvious quickly. A faint smell (a small improvement) takes a very long time.

So before a test, ask: "How big a change do I expect, and how many clients will I see?" If the honest answer is "small" and "few," the test cannot tell you anything. Decide on cost and common sense instead.

## Randomization and its substitutes

Random assignment is what makes the two groups comparable. Flip a coin per client and the price shoppers, doodle owners and Saturday regulars end up evenly spread. When you cannot randomize per client, you approximate:

- **Random draw in a spreadsheet.** One row per household, a `=RAND()` column, sort, take the first 20%. This is the best option.
- **Last digit of a phone number.** Close to random, not perfectly so, and it can split a family across two groups. Use it only with the fixes in [small-sample testing](small-sample-testing.md#3-holdout-groups).
- **Alternate by time.** Week 1 A, week 2 B, week 3 A, and so on. Time is not random, so you alternate several times to average out good and bad weeks.
- **Compare against a control series.** If the change applied only to new clients, existing-client bookings over the same weeks tell you what the season did.

What does not count as a control: last month (different season), the other groomer's clients (different groomer), clients who chose to use the coupon (self-selected).

## Three kinds of evidence

Ranked from strongest to weakest:

1. **Randomized comparison** (A/B, holdout): strongest, needs volume.
2. **Structured comparison over time** (alternating weeks, on/off/on, before/after with a control series): good when the effect is large.
3. **Observation** (it went up after we changed it): a reason to run a test, not a result.

Attribution reports from ad platforms sit in the third tier: they record who clicked, not what the click caused ([attribution limits](../marketing-analytics-attribution/attribution-models-and-limits.md)).

## What to measure in

Tests should be decided on dollars of contribution, not on clicks or redemptions. A $15-off offer that doubles redemptions can still lose money against a free add-on that costs $3 to deliver ([offer-testing.md](offer-testing.md); margin definitions in [contribution margin](../customer-lifetime-value-unit-economics/contribution-margin.md)). Where the dollar outcome is slow (lifetime value), choose the earliest metric that reliably predicts it: second visit booked, rebook before leaving, add-on accepted ([metrics.md](metrics.md)).

## How a groomer makes money with this

- Write your baselines once: 8-week averages for new clients per week, rebook-before-leaving rate, add-on attach rate, inquiry-to-booking rate. Tape them by the desk. Every future claim gets checked against them.
- Before crediting any change, run the quick check: is the gap bigger than twice the square root of the two counts added together? If not, keep the change only if it is free, and do not repeat the story to staff as a proven win.
- State every goal with both numbers: "from 60% to 70% (+10 points)." It forces a realistic target and makes the sample lookup possible.
- Pick one guardrail for every test. For anything that pushes sales at checkout, the guardrail is complaints and tip size; for any discount, it is average ticket.
