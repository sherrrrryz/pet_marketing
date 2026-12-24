---
title: Metrics — What to Count and How, From Paper Tally to Dashboard
domain: marketing
type: sales-phone-scripts
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [./benchmarks.md, ./call-tracking-and-qa.md, ./revenue-impact.md, ./playbook.md, ../booking-funnel/metrics.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../marketing-analytics-attribution/how-did-you-hear.md, ../marketing-analytics-attribution/call-and-booking-attribution.md, ../customer-lifetime-value-unit-economics/cac-and-payback.md, ../experimentation-testing/small-sample-testing.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Metrics

Whole-funnel metrics (show rate, no-shows, time to first appointment) are in [booking-funnel/metrics](../booking-funnel/metrics.md). This file covers the conversation itself: did we answer well, did we ask, did they book.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The seven numbers

| # | Metric | Formula | Why it matters |
|---|---|---|---|
| 1 | **New-client inquiries** | Count of calls, texts, DMs, forms and walk-ins from people not in your client list | The denominator for everything |
| 2 | **Qualified inquiries** | Inquiries minus not-a-fit (species, size, area, or a health, bite or vaccine answer that means vet first or no), solicitors, wrong numbers. Ask those questions before offering times | Fair basis for judging the desk |
| 3 | **Booking rate** | New-client bookings / qualified inquiries | The headline number |
| 4 | **Ask rate** | Conversations where two times were offered / qualified inquiries | The leading indicator; moves first |
| 5 | **Contact capture rate** | Unbooked inquiries with a mobile number / unbooked inquiries | Decides whether follow-up is possible. A number is not permission: send booking offers by text only with written consent, and note that yes on the tally |
| 6 | **Lost-reason mix** | Share of unbooked by code: P price, T timing, F fit, I info only, N never asked, O other | Tells you what to fix |
| 7 | **QA score** | Average of the 10-point card across scored calls | Quality of handling, per person |

Supporting numbers:

- **First-visit completion rate** = new-client first visits completed / new-client bookings (also in booking-funnel metrics).
- **Follow-up recovery rate** = bookings from follow-up messages / unbooked inquiries followed up.
- **First reply time** for texts and DMs (median, open hours).
- **Checkout rebook rate** = clients leaving with a next appointment / clients checked out. The in-person conversion number; detail in [rebooking-systems](../retention-loyalty-memberships/rebooking-systems.md).
- **Cost per booked new client** = marketing spend / new-client bookings, by source ([cac-and-payback](../customer-lifetime-value-unit-economics/cac-and-payback.md)).

## The paper tally

One line per new-client inquiry. Print 30 rows to a page and keep it at the phone.

```
Date | Channel | Source     | Dog / breed   | 2 times  | Booked | Mobile | Lost   | Who
     | C/T/D/W | (asked)    |               | offered? | Y / N  | Y / N  | reason |
-----+---------+------------+---------------+----------+--------+--------+--------+----
3/4  | C       | Google     | Biscuit doodle| Y        | Y      | Y      |        | MA
3/4  | T       | Neighbor   | Luna aussie   | Y        | N      | Y      | T      | MA
3/5  | C       | Drove by   | ? lab         | N        | N      | N      | N      | JO
```

Channel: C call, T text, D DM, W walk-in or web form. Source comes from asking "How did you hear about us?"; method in [how-did-you-hear](../marketing-analytics-attribution/how-did-you-hear.md).

Returning-client calls are not logged here. If the phone is too busy to log them all, log every new-client inquiry on two fixed days a week instead; a consistent sample beats an incomplete census.

## Worked example (hypothetical month, three-groomer salon)

| | Count |
|---|---|
| New-client inquiries | 64 |
| Not a fit / junk | 8 |
| **Qualified** | **56** |
| Two times offered | 42 |
| Booked | 27 |
| Unbooked | 29 |
| Unbooked with mobile number | 11 |
| Lost reasons | N 14, P 7, T 5, I 3 |

- Booking rate = 27 / 56 = **48%**
- Ask rate = 42 / 56 = **75%**
- Booking rate when asked = 27 / 42 = **64%** (all bookings came from asked conversations)
- Contact capture = 11 / 29 = **38%**
- "Never asked" = 14 of 29 losses = **48% of losses**

Reading it: when this desk asks, it books about two in three. The problem is the 14 conversations where nobody asked, and the 18 unbooked callers with no number to follow up. If those 14 had been asked and booked at the same 64%, that is 9 more bookings and a booking rate of 64% instead of 48%. The fix is behaviour, not marketing spend.

## Targets

Working targets (unsourced estimates; sourcing notes in [benchmarks.md](./benchmarks.md)):

| Metric | Target |
|---|---|
| Booking rate, phone | 60%+ |
| Booking rate, text/DM | 50%+ |
| Ask rate | 90%+ |
| Contact capture on unbooked | 70%+ |
| "Never asked" share of losses | under 10% |
| QA score | 8+ |
| First reply time, open hours | under 15 minutes |

## Cutting the data

- **By channel.** Phone vs text vs DM. If text converts far worse, look at reply time first.
- **By person.** Compare only people with at least 20 inquiries each; smaller counts are noise.
- **By source.** Referrals usually book at a higher rate than ad clicks (unsourced observation). A weak booking rate on one ad source can be a targeting problem, not a desk problem; see [call-and-booking-attribution](../marketing-analytics-attribution/call-and-booking-attribution.md).
- **By breed group or service.** If doodles book at half the rate of other dogs, your doodle price answer needs work, or your doodle price is out of line with the market.
- **By time of day.** Late-afternoon calls often score worse (unsourced observation): tired staff, loud dryers.

## Small-number discipline

A solo groomer with 15 qualified inquiries a month should not react to one month's booking rate: one call moves it nearly 7 points. Use a rolling three-month total, and judge changes by ask rate and QA score, which respond faster. More in [small-sample-testing](../experimentation-testing/small-sample-testing.md).

## From paper to software

- **Phone system logs** give call counts, missed calls and new vs known numbers automatically.
- **Call tracking** (turn on the recorded-line announcement before any recording or transcription: [consent rules](./call-recording-consent.md)) adds source per call and, at higher tiers, automatic tagging of booked calls ([tools-and-vendors.md](./tools-and-vendors.md)).
- **Booking software** reports new clients created per month and their source field. New clients created divided by tallied inquiries is a rough booking rate you can get with almost no effort.
- A simple spreadsheet with the tally columns and a pivot by week is enough for most single-location shops. Dashboard design: [kpi-dashboard](../marketing-analytics-attribution/kpi-dashboard.md).

## Metrics to ignore

- **Total call volume.** Mostly existing clients and logistics.
- **Average call length** as a target. Long calls are not better; the Offer beat is what counts.
- **Number of scripts written.** Only behaviour on live calls matters.

## Review rhythm

| When | Look at | Decide |
|---|---|---|
| Weekly | Inquiries, booking rate, ask rate, three calls | One behaviour to change |
| Monthly | By person, by channel, lost-reason mix, cost per booked new client | Training focus; which marketing source to cut or grow |
| Quarterly | Trend vs targets; utilisation | Whether the constraint is conversion, capacity or price ([by-stage.md](./by-stage.md)) |

## How a groomer makes money with this

- Print the tally tonight and log every new-client inquiry for two weeks.
- Calculate ask rate first. If it is under 80%, you have found your cheapest growth lever.
- Use the lost-reason mix to choose one fix per month: N means train the close, P means rework the price answer, T means waitlist and weak-slot offers.
- Divide ad spend by booked new clients per source and compare cost per kept first visit before moving budget to a cheaper source. Do not judge by the number of calls.
- Share the numbers with the team weekly; people improve what they can see.
