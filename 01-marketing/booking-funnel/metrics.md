---
title: Booking Funnel Metrics and How to Measure Them
domain: marketing
type: booking-funnel
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./benchmarks.md, ./funnel-map-and-leak-audit.md, ./revenue-impact.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../marketing-analytics-attribution/call-and-booking-attribution.md, ../marketing-analytics-attribution/tracking-stack-setup.md, ../sales-phone-scripts/call-tracking-and-qa.md, ../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md, ../experimentation-testing/small-sample-testing.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Booking Funnel Metrics and How to Measure Them

Eight numbers describe the whole funnel. A solo groomer can track them on paper in 15 minutes a week. Targets referenced here are in [benchmarks.md](./benchmarks.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The eight core metrics

| # | Metric | Formula | Source of data | Cadence |
|---|---|---|---|---|
| 1 | **Answer rate** | Calls answered live ÷ inbound calls in open hours | Carrier/VoIP log or call tracking | Weekly |
| 2 | **Missed-call recovery rate** | Missed calls that got a text/call back within 5 min and reached a conversation ÷ missed calls | Text-back report, call log | Weekly |
| 3 | **Median first-response time** (text, DM, form) | Median minutes from inquiry to first human reply | Inbox timestamps; sample 10 a week | Weekly |
| 4 | **Online booking completion** | Completed online bookings ÷ booking-page sessions that started | Booking software or [GA4](../marketing-analytics-attribution/ga4-basics.md) | Monthly |
| 5 | **New-inquiry booking rate** | New-client appointments booked ÷ new-client inquiries (all channels) | Tally sheet + booking software | Weekly |
| 6 | **Lost-slot rate** (new and existing, separately) | (No-shows + late cancels) ÷ appointments scheduled | Booking software statuses | Weekly |
| 7 | **Confirmation rate** | Appointments confirmed by client reply ÷ appointments scheduled | Messaging report | Weekly |
| 8 | **Refill rate** | Cancelled or released slots rebooked ÷ slots cancelled or released | Calendar history / manual log | Weekly |

Two outcome metrics sit on top:

- **End-to-end conversion** = contact rate × booking rate × kept rate (new clients).
- **Utilization** = booked and kept table hours ÷ available table hours ([capacity-and-utilization-economics](../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md)).

## Definitions that keep the numbers honest

- **Inquiry**: a distinct new prospect per day per channel. Three calls from the same number in an hour are one inquiry.
- **New vs existing**: by client record. A lapsed client returning after 12+ months can be counted as new for funnel purposes; pick a rule and keep it.
- **No-show**: no arrival and no notice before the appointment time. **Late cancel**: notice inside the policy window. **Cancel with notice**: outside the window — not a lost slot unless it goes unfilled; it feeds the refill-rate denominator.
- **Reschedule**: not a cancellation if moved within the same conversation; the vacated slot still counts in the refill denominator.
- **Scheduled appointments** (denominator for metric 6): every appointment that was on the calendar at the start of its policy window.
- **Open hours**: your published hours. Track after-hours missed calls separately; they measure demand for online booking rather than answering discipline.

## Getting the data with minimal tools

**Level 0 — paper (solo, home-based)**
A tally sheet by the phone with five columns: new inquiries, booked, no-show, late cancel, refilled. Add missed calls from the phone's call log each Friday.

**Level 1 — what you already have**
- Phone: carrier or VoIP call log export (answered/missed, time).
- Booking software: appointment status report; new-client report; booking-source report.
- Messaging: confirmation and delivery reports.

**Level 2 — instrumented**
- Call tracking numbers per source with recordings ([call-tracking-and-qa](../sales-phone-scripts/call-tracking-and-qa.md)).
- GA4 events on the booking flow: `booking_start`, `service_selected`, `time_selected`, `booking_complete` ([tracking-stack-setup](../marketing-analytics-attribution/tracking-stack-setup.md)). Many embedded booking widgets limit this; at minimum track clicks on the booking link.
- UTM-tagged booking links for Google Business Profile, Instagram and ads, since Google gives no performance data for custom booking links ([Google help](https://support.google.com/business/answer/7475773); [utm-conventions](../marketing-analytics-attribution/utm-conventions.md)).

## Weekly scorecard template

| Metric | Target | Wk 1 | Wk 2 | Wk 3 | Wk 4 | Trend |
|---|---|---|---|---|---|---|
| Inbound calls (open hours) | — | | | | | |
| Answer rate | 85% | | | | | |
| Missed-call recovery | 80% | | | | | |
| Median first reply (min) | 15 | | | | | |
| New inquiries | — | | | | | |
| New-inquiry booking rate | 60% | | | | | |
| Appointments scheduled | — | | | | | |
| Lost-slot rate — existing | 4% | | | | | |
| Lost-slot rate — new | 8% | | | | | |
| Confirmation rate | 80% | | | | | |
| Slots cancelled / refilled | 40% | | | | | |
| Dollars lost to empty slots | ↓ | | | | | |

"Dollars lost" = unfilled lost slots × average ticket. It is revenue, not profit: with commission groomers the owner's share is about 42% of it ([revenue-impact.md](./revenue-impact.md)). It is the single figure staff understand instantly.

## Diagnostic cuts

When a headline number is off, slice it:

- **Lost slots by**: new vs existing; day of week; time of day; groomer; booking channel (online vs phone); lead time (booked more than 3 weeks ahead?); confirmed vs unconfirmed; deposit vs none. Compare online bookings with a card against phone bookings without one: the card may matter more than the channel.
- **Missed calls by**: hour and weekday. A cluster at 8-9 am Monday or at lunch tells you where to put a message block or a person.
- **Booking rate by**: who handled it; channel; whether a price range was given in the first reply.
- **Online completion by**: step where people drop (service, time, card).
- **No-show reasons**: forgot / schedule conflict / pet or owner ill / went elsewhere / price / unknown. Ask in the follow-up text; ten responses reveal the pattern. If the pet is ill, ask them to see a vet, charge nothing and offer no date.

## Reading small numbers

A solo groomer may have 70 appointments a month; two no-shows instead of four is not proof of anything. Rules of thumb ([small-sample-testing](../experimentation-testing/small-sample-testing.md)):

- Use rolling four-week or thirteen-week totals rather than single weeks.
- Compare the same season year on year where possible.
- Act on large, sustained shifts (a rate that halves and stays there for two months), not single-point moves.
- Change one thing at a time so you know what worked.

## Leading vs lagging indicators

| Leading (act today) | Lagging (review monthly) |
|---|---|
| Unconfirmed appointments for tomorrow | Lost-slot rate |
| Unanswered messages older than 15 minutes | Booking rate |
| Missed calls not yet returned | New clients per month |
| Waitlist size by day/zone | Refill rate |
| New clients with incomplete intake | First-visit no-show rate |

Put the leading list on a daily checklist; put the lagging list in the monthly [KPI dashboard](../marketing-analytics-attribution/kpi-dashboard.md).

## Multi-location additions

- Every metric by site and by groomer, ranked.
- Variance: best site minus worst site on each metric.
- Central overflow: share of calls rolled to the central team and their booking rate.
- Policy compliance: share of bookings with a card on file; share of fees waived, by manager.

## How a groomer makes money with this

- Start Level 0 today: a tally sheet with five columns. Measurement alone tends to improve answering behaviour because the number becomes visible.
- Separate new from existing clients in the lost-slot rate; apply stricter commitment only where the data says the risk is.
- Convert rates into the "dollars lost to empty slots" line every week and show the team. Hypothetical: 6 unfilled slots × $85 = $510 this week — a figure that gets a waitlist text sent.
- Use the diagnostic cuts once a quarter: if most no-shows are appointments booked 6+ weeks ahead, add the 7-day heads-up; if they are Saturday new clients, add a Saturday deposit.
- Feed the numbers into [revenue-impact.md](./revenue-impact.md) to decide what the next fix is worth.
