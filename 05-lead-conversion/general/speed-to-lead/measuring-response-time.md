---
title: Measuring response time
domain: lead-conversion
layer: general
type: speed-to-lead
angle: measuring-response-time
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [by-channel-targets.md, five-minute-playbook.md, ../funnel-metrics-and-benchmarks/metric-definitions.md, ../funnel-metrics-and-benchmarks/scorecard-template.md, ../funnel-leak-diagnosis/mystery-shop-your-own-business.md, ../lead-tracking-crm-pipeline/minimum-viable-tracker.md, ../../pet-industry-specifics/grooming-funnel-benchmarks/measuring-in-grooming-software.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Measuring response time

It is easy to guess your response time and guess low. The 2011 HBR audit of 2,241 US companies is a reminder of how far practice sits from belief: about a quarter of companies never answered a test lead at all ([HBR, March 2011](https://hbr.org/2011/03/the-short-life-of-online-sales-leads); figures as reported in [this analysis](https://www.cience.com/programmable-revenue/issue-01/the-42-hour-problem/)). This file shows how to measure with tools a small business already has. Method and thresholds are from practice (unsourced).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## What to measure

| Metric | Definition | Why this one |
|---|---|---|
| **Live answer rate** | Calls answered by a person ÷ inbound calls during open hours | The phone equivalent of response time |
| **Median first response time** | Middle value of (first human reply time − lead arrival time), per channel, open-hours leads only | Median ignores the one lead that sat for three days |
| **% within 5 minutes / % within 1 hour** | Share of open-hours leads answered inside each limit | Shows how often you hit the target and the floor |
| **Overnight clearance** | Share of closed-hours leads answered by 9:00 am next open day | Separate, so night leads do not distort the open-hours figures |
| **Never answered** | Leads with no human reply after 48 hours | Should be zero; usually is not |

Do not use the mean. Five leads answered in 2, 3, 4, 6 and 600 minutes have a mean of 123 minutes and a median of 4; the median describes your normal day, and the 600 shows up in "never/late answered" where it belongs.

Count response time in **business minutes** for the open-hours metrics (a text at 6:55 pm answered at 8:05 am when you open at 8:00 is a 10-minute response for this purpose, and it is also counted under overnight clearance).

## Where the time stamps come from

| Channel | Arrival time | First reply time |
|---|---|---|
| Phone | Phone system or carrier call log (answered / missed / voicemail, with times) | Next outbound call or text to that number |
| Text | Message thread | First outgoing message that is not an auto-reply |
| Website form | Form tool's submission log or notification email | Your first text/call to that person |
| Facebook / Instagram | Message thread; Meta's inbox also shows a response-time figure for the page | First non-automated reply |
| Local Services Ads | Leads list in the LSA / Google Ads app | Your reply or call back, logged there |
| Booking request | Booking software's request time | Approval / counter-offer time |

Note that Google Business Profile no longer provides a call history (removed July 31, 2024, per [Google](https://support.google.com/business/answer/14919056?hl=en)), so calls from the profile must be counted in your own phone system. Software-specific reports for groomers: [measuring in grooming software](../../pet-industry-specifics/grooming-funnel-benchmarks/measuring-in-grooming-software.md).

## Method A — the one-week manual audit (start here)

Takes about 20 minutes at the end of the week.

1. Pick a normal week.
2. List every **new** lead (not existing clients rebooking) from each source above.
3. For each, record five columns:

| Lead | Channel | Arrived | First human reply | Minutes (business) | Booked? |
|---|---|---|---|---|---|
| Dana R. | Missed call | Tue 10:42 | Tue 1:15 | 153 | N |
| Sam K. | Web form | Tue 8:10 pm | Wed 9:40 | 100 (opened 8:00) | Y |
| J. Ortiz | Text | Wed 11:05 | Wed 11:09 | 4 | Y |
| (unknown) | Missed call, no VM | Thu 3:30 | — | never | N |

4. Sort the minutes column and take the middle value: that is the median. Count how many are ≤ 5 and ≤ 60. Count the "never" rows.
5. From the phone log: inbound calls in open hours, and how many were answered.

Spreadsheet formulas if you prefer: `=MEDIAN(E2:E40)`, `=COUNTIF(E2:E40,"<=5")/COUNT(E2:E40)`.

## Method B — ongoing light tracking

Add two columns, "arrived" and "first reply", to whatever lead log you keep ([minimum viable tracker](../lead-tracking-crm-pipeline/minimum-viable-tracker.md)). Review each Friday. Most business phone apps also report answered and missed calls by day and hour; check that report weekly.

## Method C — test yourself from outside

Measurement from records misses leads that left no trace. Twice a year, have a friend with an unknown number:

- call during a busy hour and let it ring out, without leaving a voicemail;
- send the website form at 2 pm on a weekday and at 8 pm;
- DM the Instagram and Facebook pages;
- text the business number.

They note when each reply arrives and what it says. Full method: [mystery shop your own business](../funnel-leak-diagnosis/mystery-shop-your-own-business.md).

## Reading the results

| Result | Likely cause | Fix |
|---|---|---|
| Live answer rate under 70% | No owner for the phone at peak times | Ring group, backup, text-back ([missed calls](../missed-calls-and-after-hours/_overview.md)) |
| Median fine, but many "never" | A door nobody checks | Routing sweep ([routing playbook](../lead-sources-and-intent/routing-playbook.md)) |
| Slow on one channel only | Notifications off or wrong inbox | Fix the alert |
| Slow at one time of day (say 12–2 or 3–5) | Lunch or pick-up rush | Coverage for that window |
| Fast replies, low booking rate | Speed is fine; the reply is weak | Scripts and offering times ([asking for the booking](../phone-call-handling/asking-for-the-booking.md)) |

Then compare booking rate for fast and slow leads in your own data:

| Group | Leads | Booked | Rate |
|---|---|---|---|
| Answered within 15 min | 22 | 14 | 64% |
| Answered in 15–60 min | 9 | 4 | 44% |
| Over 60 min or never | 12 | 2 | 17% |

(Illustrative figures.) Fast and slow groups differ in other ways too (daytime leads may be better leads), so read this as a strong hint rather than proof; with fewer than about 30 leads per group, do not over-read small gaps ([small-sample methods](../ab-testing-booking-funnel/small-sample-methods.md)).

## A scorecard line to keep

| Week of | New leads | Live answer % | Median reply (min) | % ≤ 5 min | % ≤ 60 min | Never answered | Overnight cleared by 9 |
|---|---|---|---|---|---|---|---|
| Jan 6 | 17 | 58% | 74 | 24% | 47% | 3 | 60% |
| Jan 13 | 19 | 71% | 18 | 42% | 79% | 1 | 100% |

This row belongs on the wider funnel scorecard in [scorecard template](../funnel-metrics-and-benchmarks/scorecard-template.md).

## How a groomer makes money with this

- Do the one-week audit before buying any tool. It costs nothing and tells you which fix matters.
- Call back every "never answered" lead from the audit week today: "Hi, this is [Name] from [Salon]. I'm sorry we missed you last week. Are you still looking for a groom for your dog?" If yes, ask about bites, health, age and vaccines, then offer a time.
- Post the weekly scorecard row where staff can see it and name one number to improve this month.
- Worked example (unsourced estimates): an audit finds 3 never-answered leads a week. If answering them books half, at $322 of first-year revenue per booked new client ([standard assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md)) that is $483 a week, or about $25,100 a year, in revenue (about $10,500 in margin, if you have room).
