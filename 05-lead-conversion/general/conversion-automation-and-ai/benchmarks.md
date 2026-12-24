---
title: Conversion Automation and AI — Benchmarks and How to Measure Your Own
domain: lead-conversion
layer: general
type: conversion-automation-and-ai
angle: benchmarks
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, ai-receptionist-evaluation.md, mistakes.md, ../funnel-metrics-and-benchmarks/benchmarks.md, ../funnel-metrics-and-benchmarks/cost-per-booked-appointment.md, ../missed-calls-and-after-hours/missed-call-data.md, ../speed-to-lead/response-time-data.md, ../booked-to-show-conversion/no-show-data.md, ../ab-testing-booking-funnel/small-sample-methods.md, ../../pet-industry-specifics/grooming-funnel-benchmarks/benchmark-table.md]
builds_on: []
sourcing: web-researched
last_updated: 2026-12-24
---

# Conversion Automation and AI — Benchmarks and How to Measure Your Own

The honest state of the evidence, as of 2026-12-24: there is solid independent data on what reminders do, reasonable survey data on how consumers feel about AI, and almost no independent data on how often an AI receptionist or chatbot turns a lead into a booking. Nearly every booking-rate figure in circulation was published by a company selling the product. This file lists what exists, labels it, and shows how to produce the only benchmark that matters: your own before and after.

## Evidence table

| Claim | Number | Source | Who produced it | How far to trust it |
|---|---|---|---|---|
| Customers who would prefer companies not use AI in customer service | 64% | [Gartner, July 2024](https://www.gartner.com/en/newsroom/press-releases/2024-07-09-gartner-survey-finds-64-percent-of-customers-would-prefer-that-companies-didnt-use-ai-for-customer-service) | Analyst firm; survey of 5,728 customers, December 2023 | Reasonable for attitudes at the time; not about local services or voice agents specifically |
| Customers who would consider switching to a competitor over AI customer service | 53% | Same | Same | Stated intention, not behavior |
| Missed-call rate before and after adopting an AI receptionist | Median 21% of inbound calls → 2% | [RingCentral, 2026](https://www.ringcentral.com/us/en/blog/ai-receptionist-roi-g2-study/) | G2 Custom Research for a vendor; 28 interviews with that vendor's customers; self-estimated | **Vendor claim.** Direction is believable (a machine that always answers reduces missed calls); the size is self-reported by a self-selected group |
| Staff time recovered | 89% said they got time back; median 6.5 hours a week among those who estimated | Same | Same | **Vendor claim** |
| Text reminders vs none | Attendance RR 1.14 | [Cochrane, 2013](https://www.cochrane.org/CD007458) | Independent systematic review | High (details in [no-show-data](../booked-to-show-conversion/no-show-data.md)) |
| Two automated reminders vs one | 4.4% missed vs 5.3–5.8% | [AJMC, 2018](https://www.ajmc.com/view/optimizing-number-and-timing-of-appointment-reminders-a-randomized-trial) | Randomized trial, 54,066 visits | High |

What I searched for and did not find: an independent study of AI receptionist booking rates in any appointment-based local service; data on how many callers hang up on hearing an AI greeting; a controlled test of AI chat versus a plain contact form for local-service lead capture.

## How to read a vendor number

Ask four questions of any claim:

1. **Percent of what?** All calls, answered calls, calls from new leads, or calls where the caller asked to book? "Booked 80% of booking requests" and "booked 80% of calls" are very different.
2. **Compared with what?** Voicemail, a busy owner, or a trained receptionist? Improvement over voicemail is easy.
3. **Who is in the sample?** Case studies are the vendor's best customers.
4. **Booked, or kept?** A booking that no-shows is not revenue.

## Planning ranges

Use these to plan, then replace them with your own figures within 60 days. All are unsourced estimates from operator experience and the limited evidence above; they are not measured benchmarks.

| Metric | Weak | Typical | Good |
|---|---|---|---|
| Missed-call text-back: share of missed callers who reply | under 15% | 20–35% | 40%+ |
| Of those who reply, share who book | under 30% | 40–60% | 70%+ |
| AI receptionist: share of new-lead calls that end in a booking or a complete callback request | under 40% | 50–70% | 80%+ |
| AI receptionist: share of new-lead calls booked directly, no human | under 15% | 20–40% | 45%+ |
| Hang-ups within 10 seconds of the AI greeting | over 25% | 10–20% | under 10% |
| Handoff rate (conversations passed to a human) | under 5% (it is probably over-containing) or over 50% | 15–35% | 15–35% with all promises kept |
| Web chat: share of chats that capture a phone number | under 20% | 30–50% | 60%+ |
| Follow-up sequence: share of unbooked leads who book | under 5% | 8–15% | 20%+ |
| Wrong or invented answers per 100 conversations | 3+ | 1–2 | 0 |

Note the handoff row: a very low handoff rate is a warning sign, not a success. It usually means complicated leads are being pushed through or dropped.

## Measuring your own

### Baseline (two weeks before any change)

Tally by hand or from your phone log:

| | Count |
|---|---|
| New-lead contacts, by channel (call, text, form, DM, chat) | |
| Answered live or replied within 5 minutes | |
| Missed / slow | |
| Booked | |
| Showed | |

### After (four weeks)

Same tally, plus from the tool's log:

| | Count |
|---|---|
| Conversations handled by automation or AI | |
| Of those, new leads | |
| Booked directly by the automation | |
| Handed off; of those, reached by a human on time; of those, booked | |
| Hang-ups in first 10 seconds | |
| Complaints mentioning the bot | |
| Wrong answers found in transcript review | |

### The three numbers to report

1. **Lead-to-kept-appointment rate**, before and after.
2. **Incremental kept appointments per month** = (after rate − before rate) × monthly leads.
3. **Cost per incremental kept appointment** = monthly tool cost ÷ number 2.

### Worked example

Before: 60 leads a month, 27 booked, 23 kept (38%). After adding text-back and an after-hours AI receptionist at $149 a month ([Rosie's mid plan](https://heyrosie.com/pricing)): 60 leads, 33 booked, 29 kept (48%).

- Incremental kept appointments: 6 a month.
- Cost per incremental appointment: $149 ÷ 6 = $24.83.
- First-ticket return: 6 × $85 = $510 a month in revenue, about $214 of margin at 42%, or 1.4 times the cost.
- First-year revenue: 6 × $365.50 = $2,193 per month of leads, first visit included ([standard assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md), unsourced).

### Small-sample caution

Sixty leads a month is a small sample. A swing from 27 to 33 bookings can happen by chance or season. Protect yourself:

- Compare the same weeks year over year if you have history.
- Run at least four weeks each side, eight if you can.
- Look at the mechanism, not just the total: count bookings that demonstrably came through the new tool (after-hours AI bookings, text-back threads). If the tool's own log shows six bookings from calls that previously went to voicemail, the gain is real even if the monthly total is noisy.
- See [small-sample methods](../ab-testing-booking-funnel/small-sample-methods.md).

## Cost benchmarks (published prices, retrieved 2026-12-24)

| Product type | Price | Source |
|---|---|---|
| AI receptionist, 250 minutes | $49/month | [Rosie](https://heyrosie.com/pricing) |
| AI receptionist, 1,000 minutes with calendar booking and transfers | $149/month | [Rosie](https://heyrosie.com/pricing) |
| AI receptionist, 100 unique callers | $79/month | [Goodcall](https://www.goodcall.com/pricing) |
| AI receptionist with human escalation, 25 calls | $50/month, then $3.00 per call | [Smith.ai](https://smith.ai/pricing/ai-receptionist) |
| Live human receptionists, 100 minutes | $405/month | [Ruby](https://www.ruby.com/plans-and-pricing/) |
| 10DLC registration for the texts these tools send | about $22.50 one time, $1.50–$10/month | [HighLevel fee table](https://help.gohighlevel.com/support/solutions/articles/155000005200-a2p-10dlc-messaging-fees-registration-monthly-and-carr) |

At these prices the break-even is low: one extra kept new client a month brings about $154 of first-year margin ($365.50 × 42%), which covers any of the AI plans above. The bigger risk is leads lost to a badly configured bot, which no invoice shows.

## How a groomer makes money with this

- Ignore headline vendor percentages. Ask "percent of what, compared with what" and then run your own two-week baseline.
- Set a target in advance: for example, "after-hours AI must add four kept first appointments a month within 60 days or we cancel." Month-to-month plans make this cheap to enforce.
- Watch hang-ups in the first ten seconds and the wrong-answer count weekly. These are the hidden costs that cancel out the gains.
- Report the three numbers monthly alongside your other [funnel metrics](../funnel-metrics-and-benchmarks/benchmarks.md), and keep whichever automation layers show a cost per incremental appointment under about $40 (roughly half a first ticket; unsourced rule of thumb).
