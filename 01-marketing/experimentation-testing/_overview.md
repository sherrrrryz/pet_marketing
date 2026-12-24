---
title: Experimentation and Testing — Overview
domain: marketing
type: experimentation-testing
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [small-sample-testing.md, test-ideas-backlog.md, offer-testing.md, price-testing.md, test-log-template.md, ../marketing-analytics-attribution/_overview.md, ../offers-pricing-psychology/_overview.md, ../website-conversion-optimization/fundamentals.md, ../email-sms-marketing/metrics.md, ../paid-search/landing-pages.md, ../paid-social/budget-and-testing.md, ../legal-compliance/pricing-and-fee-disclosure.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Experimentation and Testing

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What this type is

Testing means changing one thing on purpose, deciding in advance what you will measure, and comparing the result against what would have happened otherwise. The textbook form is the A/B test: split the audience at random, show each half a different version, wait for enough data.

A single grooming shop almost never has "enough data" for the textbook form. A site with 600 visitors a month would need more than two years to confirm a 20% improvement in its booking rate (math in [small-sample-testing.md](small-sample-testing.md)). This folder is therefore about **testing when the numbers are tiny**: which designs still give a trustworthy answer, which questions are not worth asking, and how to keep a written record so the shop learns instead of guessing again next year.

## Why it matters for grooming revenue

- **Most ideas do not work.** Microsoft's Bing team reported that fewer than a third of tested ideas moved the metric they were built to move ([Bing blog](https://blogs.bing.com/search-quality-insights/2013/08/08/large-scale-experimentation-at-bing)). An owner who rolls out every idea untested keeps the losers along with the winners.
- **Small numbers lie.** A shop that averages 25 new clients a month will see anything from 15 to 35 by chance alone. Without a method, a lucky month gets credited to whatever changed last.
- **The high-volume touchpoints are testable.** A two-groomer salon runs roughly 320 checkouts a month (unsourced estimate). Rebooking scripts, add-on offers and reminder timing touch every one of them, so they can be tested in weeks. Website headlines cannot.
- **Price and offer mistakes are expensive and sticky.** A structured test with a written stop rule limits the damage of a bad discount or a mispriced service.

## Map of this folder

| File | What it gives you |
|---|---|
| [fundamentals.md](fundamentals.md) | Vocabulary in plain English: control, lift, noise, significance, power, incrementality |
| [small-sample-testing.md](small-sample-testing.md) | Why classic A/B fails at one shop, with sample-size math, and the five designs that replace it |
| [frameworks.md](frameworks.md) | ICE and PIE scoring, the testability triangle, the cost-of-being-wrong rule, default-to-cheaper |
| [playbook.md](playbook.md) | Seven steps from idea to decision, plus a 90-day starter calendar |
| [test-ideas-backlog.md](test-ideas-backlog.md) | 24 ranked test ideas with ICE scores, design and metric |
| [offer-testing.md](offer-testing.md) | How to test first-visit, rebooking, win-back and add-on offers on margin, not redemptions |
| [price-testing.md](price-testing.md) | Safe ways to learn about price; ethics and legal cautions on charging different prices |
| [test-log-template.md](test-log-template.md) | Test card, running log, tally sheet and staff scripts |
| [benchmarks.md](benchmarks.md) | Lookup tables: sample needed per lift, smallest detectable lift per volume, month-to-month noise |
| [tools-and-vendors.md](tools-and-vendors.md) | What the testing features in email, SMS and ad tools need in volume; what to skip |
| [by-business-type.md](by-business-type.md) | Home-based, mobile, salon, multi-location, plus what to test at each growth stage |
| [mistakes.md](mistakes.md) | Fourteen ways small-shop tests go wrong and the fix for each |
| [examples.md](examples.md) | Three published experiments (none from grooming) and five hypothetical grooming tests |
| [metrics.md](metrics.md) | Choosing the decision metric and guardrails; measuring the testing habit itself |
| [revenue-impact.md](revenue-impact.md) | What a testing habit is worth in dollars for a typical shop |

**Angles merged or skipped.** Scripts live inside [test-log-template.md](test-log-template.md). There is no separate `by-stage.md`: the stage guidance is a single table and lives at the end of [by-business-type.md](by-business-type.md). Channel-specific test mechanics are not repeated here; they stay in [paid-social budget and testing](../paid-social/budget-and-testing.md), [paid-search landing pages](../paid-search/landing-pages.md), [email and SMS metrics](../email-sms-marketing/metrics.md) and [website CRO fundamentals](../website-conversion-optimization/fundamentals.md). Tracking setup lives in [marketing analytics and attribution](../marketing-analytics-attribution/_overview.md); this folder assumes you can already count new clients, rebooks and revenue.

## The five highest-leverage actions

1. **Stop running tests you cannot finish.** Before any test, look up the required sample in [benchmarks.md](benchmarks.md). If it takes longer than 8 weeks, pick a bigger change or a busier touchpoint.
2. **Test at checkout first.** Rebooking ask, add-on offer and prepaid-package pitch happen hundreds of times a month. Alternate scripts by week and you have an answer in 8 to 10 weeks, if the difference is large.
3. **Keep a holdout.** When you launch any automated message (rebook prompt, win-back, review ask), withhold it from a random 20% of households for 8 to 12 weeks, then compare. Text these only to clients with written consent to marketing texts, with a STOP line. It is the cleanest way to see what the message caused. Never hold back appointment reminders or anything else a client is owed ([how to split fairly](small-sample-testing.md#3-holdout-groups)).
4. **Write the test card before you start.** One change, one metric, a planned end date and a decision rule ([test-log-template.md](test-log-template.md)). A test without a written stop rule becomes an argument.
5. **Never randomize price between existing clients.** Learn about price with cohorts by date, new services, tiers and surveys ([price-testing.md](price-testing.md)).

## How a groomer makes money with this

- This week: write down last month's counts for five numbers: new clients, checkouts, rebooked-before-leaving, add-ons sold, lapsed clients texted. These are your test volumes, and they tell you which questions you can answer.
- Pick the top idea from [test-ideas-backlog.md](test-ideas-backlog.md) that fits your volume and start it on Monday with a test card.
- Run one test at a time per touchpoint, about six a year. Expect about two to win. In the hypothetical model in [revenue-impact.md](revenue-impact.md), a year of testing is worth about $7,000 a year in contribution once every change is in place, and about $2,000 in the first year after the owner's time. That counts only decisions the tests changed, with groomer pay taken off.
- Every finished test, win or lose, goes in the log. The log is the asset: it stops the shop from re-running last year's failed discount.
