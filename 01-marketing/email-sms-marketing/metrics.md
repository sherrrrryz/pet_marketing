---
title: Email and SMS Metrics and Measurement
domain: marketing
type: email-sms-marketing
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [benchmarks.md, revenue-impact.md, segmentation.md, deliverability-and-10dlc.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../marketing-analytics-attribution/utm-conventions.md, ../marketing-analytics-attribution/attribution-models-and-limits.md, ../experimentation-testing/small-sample-testing.md, ../customer-lifetime-value-unit-economics/cohort-analysis.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Metrics and Measurement

Measure four layers, from bottom to top: **reach** (can you contact people), **delivery** (does it arrive), **response** (do they act), **business outcome** (does the calendar and till change). Owners usually watch only the third, and usually the wrong part of it (opens).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Layer 1: Reach (list health)

| Metric | Formula | Target (unsourced estimates) |
|---|---|---|
| Mobile coverage | Active clients with valid mobile / active clients | 98% |
| Email coverage | Active clients with valid email / active clients | 90% |
| SMS marketing consent rate | Active clients with SMS marketing consent / active clients | 60-75% |
| Intake opt-in rate | New clients ticking SMS marketing / new clients | 70%+ |
| List growth | New consents minus opt-outs, per month | Positive |
| Openings-list size | Members / active clients | 20-30% |

"Active" = visited in the last 12 months. Define once and keep it.

## Layer 2: Delivery

| Metric | Formula | Threshold |
|---|---|---|
| SMS delivery rate | Delivered / sent | Investigate under 95% (unsourced estimate) |
| Email bounce rate | Bounces / sent | Under 2% (unsourced estimate); remove hard bounces |
| Spam complaint rate | Complaints / delivered | Under 0.1%, never 0.3% ([Google](https://support.google.com/a/answer/81126)) |
| Authentication | SPF, DKIM, DMARC pass on a test email | All pass |
| 10DLC status | Brand and campaign approved | Approved |

## Layer 3: Response

| Metric | Formula | Notes |
|---|---|---|
| Email click rate | Unique clicks / delivered | Primary email engagement metric |
| Email reply count | Replies | Underrated; replies book appointments |
| SMS click rate | Unique clicks / delivered | Use only if your tool filters bot clicks |
| SMS reply rate | Replies / delivered | Key metric for openings and "reply YES" messages |
| Unsubscribe rate (email) | Unsubs / delivered, per send | Tripwire 0.5% (unsourced estimate) |
| Opt-out rate (SMS) | STOPs / delivered, per send | Review at 0.5%, stop and fix at 1%; reference points in [benchmarks.md](benchmarks.md) |

**Do not manage by open rate.** Apple Mail Privacy Protection inflates opens ([Litmus](https://www.litmus.com/blog/trends-in-email-marketing)), and SMS opens cannot be measured at all.

## Layer 4: Business outcomes (the ones that matter)

| Metric | Formula | Why |
|---|---|---|
| **Booking rate per message** | Recipients who booked within the window / recipients | The real conversion |
| **Revenue per recipient (RPR)** | Attributed revenue / recipients | Compares flows, campaigns, channels |
| **Rebooking rate** | Clients with a completed visit who have a future appointment within 7 days / clients with a completed visit | Core retention number |
| **On-cycle rate** | Clients whose cycle ratio is under 1.25 / active clients | Shows whether prompts work |
| **First-to-second visit conversion** | New clients with visit 2 within 10 weeks / new clients | Welcome-flow outcome |
| **Slots refilled** | Cancelled slots refilled / cancelled slots | Openings-list outcome |
| **Average visits per active client per year** | Visits / active clients | Frequency |
| **Cost per booking** | Messaging cost / attributed bookings | Sanity check against other channels |

## Attribution: keep it simple and honest

**Windows (suggested, unsourced estimates):** SMS: booking within 3 days of the message. Email: within 7 days. Rebook flow: within 7 days of the first step.

**Ways to attribute, from easiest to most rigorous**

1. **Platform reports:** booking software that shows "booked from campaign".
2. **Tagged links:** add UTM parameters to booking links (`utm_source=sms&utm_campaign=rebook`), conventions in [../marketing-analytics-attribution/utm-conventions.md](../marketing-analytics-attribution/utm-conventions.md).
3. **Reply-based bookings:** staff tag the appointment "from text" when booking off a reply.
4. **Before/after:** compare rebooking rate for the 8 weeks before and after turning a flow on. Watch for seasonality.
5. **Holdout:** withhold the message from a random 10-20% and compare. The only method that separates "caused" from "would have booked anyway".

**The incrementality problem.** A rebook prompt's attributed bookings include clients who were about to book regardless. For a list of regulars this can be most of them. So:

- Judge rebook flows on **on-cycle rate and visits per client per year**, not on attributed bookings.
- Judge openings texts on **slots refilled**, then check whether the taker already had a later visit or was due within two weeks. If so, the visit moved; it was not added.
- **Credit each booking once.** A client who got a rebook text, a newsletter and an openings text in one week shows up in three reports. Credit the last message they answered, and never add the reports together.
- Judge discount campaigns on **incremental margin**: (incremental bookings x margin) minus (discount x all redemptions).

Small-list testing methods: [../experimentation-testing/small-sample-testing.md](../experimentation-testing/small-sample-testing.md). Limits of attribution: [../marketing-analytics-attribution/attribution-models-and-limits.md](../marketing-analytics-attribution/attribution-models-and-limits.md).

## Monthly scorecard (copy into a spreadsheet)

| Row | This month | Last month | Target |
|---|---|---|---|
| Active clients | | | |
| SMS marketing consent rate | | | 65% |
| Email coverage | | | 90% |
| SMS delivery rate | | | 97%+ |
| Email complaint rate (worst send) | | | under 0.1% |
| Marketing texts per consented client | | | 4 or fewer |
| SMS opt-outs (count and worst send %) | | | under 0.5% |
| Newsletter click rate | | | 2-3% |
| Rebooking rate at 7 days | | | 60%+ |
| On-cycle rate | | | 70%+ |
| First-to-second visit conversion | | | 55%+ |
| Cancelled slots / refilled | | | 60%+ refilled |
| Bookings attributed to flows | | | |
| Bookings attributed to campaigns | | | |
| Messaging cost | | | |
| Cost per attributed booking | | | under $3 |

Targets are unsourced estimates; replace with your own baseline plus a realistic step. Fifteen minutes a month. Feeds the overall dashboard in [../marketing-analytics-attribution/kpi-dashboard.md](../marketing-analytics-attribution/kpi-dashboard.md).

## Per-send log

For every campaign and openings blast record: date, segment, size, channel, message text, clicks/replies, bookings in window, opt-outs, notes. After ten rows you will know what your list responds to better than any benchmark report.

## Diagnosing by layer

| Symptom | Likely layer | Check |
|---|---|---|
| "Nobody got the text" | Delivery | 10DLC status, delivery report, number format |
| Low clicks, normal delivery | Response | Message relevance, link, send time, segment |
| Clicks but no bookings | Outcome | Booking page friction, no availability shown ([../booking-funnel/online-booking-ux.md](../booking-funnel/online-booking-ux.md)) |
| Bookings but flat revenue | Incrementality / capacity | Were you already full? Are bookings just moving? |
| Rising opt-outs | Reach erosion | Frequency, segment too broad, discount fatigue |
| Email complaints | Delivery risk | Old contacts, hidden unsubscribe, consent source |

## Cohort view (quarterly)

Group new clients by first-visit month and track the share still active at 3, 6 and 12 months. If messaging works, newer cohorts retain better than older ones did at the same age. Method: [../customer-lifetime-value-unit-economics/cohort-analysis.md](../customer-lifetime-value-unit-economics/cohort-analysis.md).

## How a groomer makes money with this

- Start the scorecard this month with whatever numbers you can get; blanks show you what your software cannot tell you.
- Track slots refilled from openings texts: it is the easiest proof to collect. A groom that would not otherwise have happened adds about $34 after 50% commission, supplies and card fee.
- Watch on-cycle rate rather than attributed bookings to judge the rebook flow; a 5-point rise on 600 clients is 30 clients back on schedule.
- Use the per-send log to kill the bottom third of messages and repeat the top third; lower volume also lowers opt-outs and cost.
