---
title: Testing Frameworks — ICE, PIE and Decision Rules for Tiny Samples
domain: marketing
type: experimentation-testing
angle: frameworks
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [test-ideas-backlog.md, small-sample-testing.md, playbook.md, benchmarks.md, ../growth-strategy-frameworks/growth-levers-equation.md, ../growth-strategy-frameworks/theory-of-constraints.md, ../growth-strategy-frameworks/capacity-vs-demand-diagnosis.md, ../marketing-budgeting-planning/roi-and-payback-rules.md, ../booking-funnel/funnel-map-and-leak-audit.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Testing Frameworks

Six mental models. The first two rank ideas; the other four decide whether to test at all and how to act on a fuzzy result.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## 1. ICE scoring

Score each idea 1 to 10 on three questions and average them:

- **Impact:** if it works, how much does the decision metric move, in dollars per month?
- **Confidence:** how strong is the evidence that it will work (your own data, a sourced benchmark, another shop's result, a hunch)?
- **Ease:** how little time, money and staff retraining does it need?

ICE is credited to Sean Ellis and the growth team practice described in *Hacking Growth*; some teams multiply the three scores instead of averaging ([Growth Method's ICE guide](https://growthmethod.com/ice-framework/)). Averaging keeps scores on a 1-10 scale and is used in [test-ideas-backlog.md](test-ideas-backlog.md).

Anchors so scores mean the same thing every time (author's scale, hypothetical dollar bands for a shop around $25,000 to $30,000 a month):

| Score | Impact (monthly contribution if it works) | Confidence | Ease |
|---|---|---|---|
| 9-10 | $1,500+ | Your own past test, or a holdout result | Under 1 hour, no cost, no training |
| 7-8 | $700 to $1,500 | Sourced benchmark or a peer shop's numbers | Half a day, under $50 |
| 5-6 | $300 to $700 | Common practitioner advice | A weekend, or staff retraining |
| 3-4 | $100 to $300 | Plausible reasoning only | New software or vendor |
| 1-2 | Under $100 | A hunch | Weeks of work or a rebuild |

## 2. PIE scoring

PIE comes from conversion-rate optimization, developed by Chris Goward at WiderFunnel: **Potential** (how much room for improvement), **Importance** (how valuable the traffic or audience is), **Ease** ([Growth Method's PIE guide](https://growthmethod.com/pie-framework/)).

Use PIE to rank **places** to test and ICE to rank **ideas** within a place:

| Touchpoint (hypothetical shop) | Potential | Importance | Ease | PIE |
|---|---|---|---|---|
| Checkout conversation (320 a month, 60% rebook) | 7 | 10 | 9 | 8.7 |
| Missed calls (about 30% unanswered) | 9 | 9 | 6 | 8.0 |
| Reminder and rebook texts | 6 | 8 | 8 | 7.3 |
| Lapsed-client list | 7 | 6 | 7 | 6.7 |
| Website booking page (600 visits) | 6 | 6 | 5 | 5.7 |
| Instagram bio link | 4 | 3 | 9 | 5.3 |

Find your own leaks first with the [funnel leak audit](../booking-funnel/funnel-map-and-leak-audit.md).

## 3. The testability triangle

A test is feasible only when three things line up:

- **Volume:** how many times a month the touchpoint happens.
- **Effect size:** how big a change you can reasonably expect.
- **Time:** how long you are willing to wait (cap it at 8 to 12 weeks; beyond that, seasons and staffing change under you).

Given any two, the third is fixed by arithmetic ([benchmarks.md](benchmarks.md)). If the answer is "14 months," raise the effect size (a bigger swing), move to a higher-volume touchpoint, or do not test.

## 4. The cost-of-being-wrong rule

Match the standard of proof to the stakes:

| Decision type | Example | Proof needed |
|---|---|---|
| Free and reversible | Checkout wording, reminder timing, photo order | Leaning one way after the planned run is enough (about 80% confidence, or 4 of 4 pairs won). A 3-of-4 win happens 31% of the time by luck, so treat it as a tie |
| Costs money monthly | Keeping an ad channel, a paid tool, a standing discount | A holdout or A-B-A result that clears the two-counts check |
| Hard to reverse or touches trust | Price list, deposit policy, membership terms | Survey evidence plus a staged rollout with a written tripwire ([price-testing.md](price-testing.md)) |

The reasoning: a false win on wording costs nothing, because the two versions cost the same to run. A false win on a $400-a-month channel costs $4,800 a year.

## 5. Default-to-cheaper

Small tests often end in "cannot tell." Decide beforehand which arm wins a tie:

- Two offers convert about the same: keep the one with the lower cost per booking.
- A message shows no lift over the holdout: turn it off; fewer messages protect deliverability and goodwill.
- A longer script and a shorter one tie: keep the shorter.

This turns an inconclusive test into a decision. It does not prove the two are equal. It says you saw no clear reason to pay more.

## 6. Test where the constraint is

A test is worth running only if a win would change revenue. If the book is full three weeks out, tests that add leads are wasted; test price, mix, add-ons and no-show reduction instead. If chairs sit empty on weekdays, test acquisition and reactivation. Diagnose first with [capacity versus demand](../growth-strategy-frameworks/capacity-vs-demand-diagnosis.md) and the [growth levers equation](../growth-strategy-frameworks/growth-levers-equation.md).

## Putting them together

1. PIE the touchpoints once a year; pick the top two.
2. List ideas for those touchpoints; ICE them.
3. Run the testability triangle on the top five; drop what cannot finish in 12 weeks.
4. Set the proof standard and the tie-break before starting.
5. Log the result ([test-log-template.md](test-log-template.md)); re-score remaining ideas with what you learned.

## How a groomer makes money with this

- Spend 30 minutes scoring your own touchpoints with PIE using last month's counts. The top row is where this quarter's test goes; for most shops it is the checkout conversation.
- Use the anchor table when scoring ICE so "impact 8" always means at least $700 a month. Re-score after each test; confidence should rise for ideas related to a win and fall for cousins of a loss.
- Write the tie-break on every test card. It prevents the common outcome where an inconclusive test leaves an expensive offer running by default.
- When the book is full, move every test to price, add-ons and mix. A $5 price increase across 320 grooms is $1,600 a month in revenue. After 50% groomer commission, payroll tax and card fees, the salon keeps about $700 (hypothetical, no lost clients).
