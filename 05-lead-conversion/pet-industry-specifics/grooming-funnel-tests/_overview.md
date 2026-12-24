---
title: Grooming funnel tests — overview
domain: lead-conversion
layer: pet-industry-specifics
type: grooming-funnel-tests
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [../grooming-funnel-benchmarks/_overview.md, ../groomer-dollar-math/_overview.md, ../grooming-price-ranges-that-convert/_overview.md, ../lead-times-and-next-opening-problem/_overview.md, ../../../01-marketing/experimentation-testing/_overview.md]
builds_on: [../../general/ab-testing-booking-funnel/_overview.md, ../../general/ab-testing-booking-funnel/fundamentals.md, ../../general/ab-testing-booking-funnel/small-sample-methods.md, ../../general/ab-testing-booking-funnel/test-log-template.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Grooming funnel tests

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## What this type covers

Which changes to a groomer's booking process are worth testing, in what order, and how to do it with 20 to 90 new leads a month. The statistics are owned by the Layer 1 type [A/B testing the booking funnel](../../general/ab-testing-booking-funnel/_overview.md) and not repeated here: [why small samples mislead](../../general/ab-testing-booking-funnel/fundamentals.md), [designs and decision thresholds](../../general/ab-testing-booking-funnel/small-sample-methods.md), [the log template](../../general/ab-testing-booking-funnel/test-log-template.md) and [common mistakes](../../general/ab-testing-booking-funnel/mistakes.md). Layer 1 also has a [general backlog](../../general/ab-testing-booking-funnel/test-backlog.md) of sixteen tests that suit any appointment business, such as the two-slot offer and missed-call text-back. Run those as well; this type adds the ones that exist only because the customer is a dog.

## What is different about testing in grooming

1. **The dogs differ more than the owners do.** A week with six doodles and a week with six Labs will book at different rates whatever you say on the phone. Every test here logs dog type.
2. **The wait moves the result.** If version B runs while you are booked three weeks out, it will look bad. Every test logs days offered ([wait time versus conversion](../grooming-funnel-benchmarks/wait-time-vs-conversion-data.md)).
3. **The final price comes after the booking.** A script that wins bookings by sounding cheap loses at check-in, so price tests carry a "finished inside the quoted range" guardrail.
4. **Most of the value comes after visit one.** Tests at first pick-up can beat tests on the phone, and they do not need more leads.
5. **A full book makes the test pointless.** If you already have more leads than slots, a better booking rate adds no visits. Check [capacity-constrained conversion](../groomer-dollar-math/capacity-constrained-conversion.md) before starting.

## Why it matters for revenue

In the salon model, ten more points of book rate are worth about $26,700 of year-one revenue on a year of leads ([sensitivity table](../groomer-dollar-math/sensitivity-table.md)), given open slots. No published source says which grooming script or policy delivers them. Your own test is the only evidence available, which is why it is worth doing properly.

## Files in this type

| File | What it gives you |
|---|---|
| [test-backlog.md](test-backlog.md) | Seventeen grooming tests, ranked, each with a hypothesis, metric, minimum sample and estimated effect |
| [how-to-run-with-30-leads-a-month.md](how-to-run-with-30-leads-a-month.md) | The routine for a solo or small shop: one test a quarter, a count card, a grooming calendar |
| [worked-example.md](worked-example.md) | One test from start to finish, including an uneven dog mix and a 90-day check |

## Tests you should not run

- **Safety and health rules.** Rabies requirements, handling limits and matting humaneness are not variables. You can test *when* you ask for vaccine proof, never *whether*.
- **Different prices for the same dog in the same week.** Neighbors compare. Change the wording of a price, or change the price for everyone.
- **Consent wording for texts and calls.**
- **Anything on a website with a few hundred visits a month.**

## Related types

- Numbers to beat: [grooming funnel benchmarks](../grooming-funnel-benchmarks/_overview.md)
- Scripts to test: [grooming scripts and templates](../grooming-scripts-and-templates/_overview.md)
- General experimentation: [01 experimentation and testing](../../../01-marketing/experimentation-testing/_overview.md)

## How a groomer makes money with this

1. Check you have open slots. If not, work on price first.
2. Find your weakest stage on the [scorecard](../grooming-funnel-benchmarks/scorecard.md).
3. Take the highest-ranked test at that stage from the [backlog](test-backlog.md).
4. Run one test at a time and keep what wins. Two or three keepers a year is a good result.
