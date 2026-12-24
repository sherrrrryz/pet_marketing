---
title: Reviews and Reputation — Metrics and Measurement
domain: marketing
type: reviews-reputation
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [benchmarks.md, revenue-impact.md, review-request-system.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../marketing-analytics-attribution/call-and-booking-attribution.md, ../marketing-analytics-attribution/how-did-you-hear.md, ../customer-experience-service-recovery/nps-csat-feedback.md, ../local-seo-google-business-profile/metrics.md, ../experimentation-testing/small-sample-testing.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Reviews and Reputation — Metrics and Measurement

Track a few numbers that you can act on. Inputs (did we ask, did we reply) are under your control and predict the outputs (rating, count, recency), which in turn feed the outcomes (calls, bookings, new clients).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The scorecard

| Layer | Metric | Formula / where to find it | Target (planning figures, unsourced) | Cadence |
|---|---|---|---|---|
| Input | **Ask rate** | Asks sent ÷ completed appointments with a client who has not yet reviewed | 90%+ | Weekly |
| Input | **Reply rate** | Reviews with an owner reply ÷ all reviews (last 12 months) | 100% | Weekly |
| Input | **Reply time** | Median hours from review to reply | Under 24 h | Weekly |
| Output | **Request conversion** | New reviews ÷ asks sent (allow a 7-day lag) | 10-25% | Monthly |
| Output | **Review count** | Google profile | 20 → 50 → above local competitors | Monthly |
| Output | **Average rating** | Google profile (shown to one decimal) | 4.6-4.9 | Monthly |
| Output | **Review velocity** | New reviews in the last 30 days | New clients × 90% × 15%; e.g. salon 2-6, mobile about 1 ([`review-velocity-plan.md`](review-velocity-plan.md)) | Monthly |
| Output | **Recency** | Days since newest review | Salon under 14; solo and mobile under 60, never over 90 | Weekly |
| Output | **Negative share** | 1-2 star reviews ÷ new reviews (last 90 days) | Under 5% | Monthly |
| Output | **Recovery rate** | Negative reviews later updated upward ÷ negative reviews from real clients | 25%+ | Quarterly |
| Outcome | **Profile actions** | Calls, website clicks, direction requests, bookings from the Google Business Profile performance report | Rising vs same month last year | Monthly |
| Outcome | **New clients citing Google / reviews** | "How did you hear about us?" at intake | Rising | Monthly |

Why these targets: consumer thresholds of 4.5 stars, 20 reviews, and reviews within two weeks to three months, and the expectation of a reply by the next day, all from [BrightLocal 2026](https://www.brightlocal.com/research/local-consumer-review-survey/). Full list in [`benchmarks.md`](benchmarks.md).

## Notes on specific metrics

**Ask rate** is the one to manage. If it is high and conversion is low, fix the message or timing; if it is low, fix the routine. Count an ask only when the client received the direct link.

**Request conversion** needs a lag and patience: Google's checks can delay a review appearing by a few days ([Google](https://support.google.com/business/answer/10313341)), and with 30 asks a week a swing from 4 to 7 reviews is noise, not a trend. Judge on four-week totals ([`../experimentation-testing/small-sample-testing.md`](../experimentation-testing/small-sample-testing.md)).

**Average rating** moves slowly once volume is high; watch the **last-90-days average** alongside it, because that is what recent readers see and it is the early warning. Compute it by hand from the newest reviews.

**Negative share** matters more than any single bad review. One in 40 is normal for a busy shop (unsourced estimate); three in 40 with a shared cause is an operations alarm.

**Competitor gap**: record rating, count and newest-review date for the three groomers that appear beside you for "dog groomer near me", once a month. The goal is relative, not absolute ([`../competitive-analysis/competitor-audit.md`](../competitive-analysis/competitor-audit.md)).

**Other platforms**: quarterly, note Yelp rating and count (and how many reviews sit in "not currently recommended"), Facebook recommendation percentage, Nextdoor recommendations, and what appears on Apple Maps.

**Private satisfaction (CSAT / NPS)** is a complement, not a gate: you may survey everyone privately and use the answers to improve, but the review link must not depend on the score ([`review-platform-policies.md`](review-platform-policies.md); survey design in [`../customer-experience-service-recovery/nps-csat-feedback.md`](../customer-experience-service-recovery/nps-csat-feedback.md)).

## Connecting reviews to money

Reviews influence bookings through two paths you can partly observe:

1. **More visibility** → more profile views and searches. See [`../local-seo-google-business-profile/metrics.md`](../local-seo-google-business-profile/metrics.md).
2. **Better conversion** of those views into calls, clicks and bookings.

Monthly, record from the Google Business Profile performance report: interactions (calls, bookings, direction requests, website clicks). Then compute:

- **New clients from Google** = new clients answering "Google / Maps / reviews" at intake ([`../marketing-analytics-attribution/how-did-you-hear.md`](../marketing-analytics-attribution/how-did-you-hear.md)).
- **Review-attributed revenue (rough)** = change in monthly new clients from Google since the system started × first-year revenue per kept client ($365.50 in the example salon). For what the owner keeps before fixed costs, use first-year contribution ($146). For money arriving inside the same 12 months, use $225 and $90 ([`revenue-impact.md`](revenue-impact.md)).

This is a before / after comparison, not proof: seasonality, ads and other changes also move the numbers. Compare with the same months last year and be honest about what else changed ([`../marketing-analytics-attribution/attribution-models-and-limits.md`](../marketing-analytics-attribution/attribution-models-and-limits.md)).

## A minimal log

One spreadsheet tab, one row per week:

| Week of | Completed appts | Eligible (not yet reviewed) | Asks sent | Ask rate | New Google reviews | 5★ | 4★ | 3★ | 1-2★ | Replies outstanding | Newest review (days) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Example | 62 | 41 | 38 | 93% | 7 | 6 | 1 | 0 | 0 | 0 | 2 |

Plus a second tab for negative reviews and complaints:

| Date | Platform | Client / pet | Stars | Cause category | Contacted (date) | Remedy | Reply posted | Flagged? | Outcome |
|---|---|---|---|---|---|---|---|---|---|

Cause categories to start with: haircut expectation, price vs estimate, wait / communication, injury or skin irritation, policy (no-show, matting, vaccines), staff manner, not a client.

And a monthly summary row: rating, count, 30-day velocity, last-90-days average, reply rate, median reply time, profile interactions, new clients from Google, top compliment theme, top complaint theme, action taken.

## Multi-location view

Same metrics per location, ranked, with conditional formatting: red for rating under 4.3, newest review older than 30 days, or reply rate under 90%. The spread between best and worst location is itself a metric; aim to shrink it ([`by-business-type.md`](by-business-type.md)).

## Vanity and trap metrics

- **Total review count alone** — 300 reviews with the newest from 2024 loses to 80 with one from last week.
- **Share of 5-star reviews as a staff target** — invites gating and pressure on clients.
- **Reviews per staff member as a quota or contest** — Google bars asking staff to solicit a certain number of reviews ([Google](https://support.google.com/contributionpolicy/answer/7400114)). Use ask rate.
- **"Reviews removed"** — a count that rewards time spent arguing instead of asking.

## How a groomer makes money with this

- Start the weekly log this Friday; it takes five minutes and makes the ask rate visible, which is what keeps the routine alive.
- Each month, write down the three outcome numbers (profile interactions, new clients from Google, rating / count vs competitors) and multiply the change in new clients by your first-year contribution per client to estimate the dollar effect.
- Use the complaint tab to pick one operational fix a month; a falling negative share is worth more than any removal.
- If you run several locations, rank them monthly and put management time into the bottom one.
