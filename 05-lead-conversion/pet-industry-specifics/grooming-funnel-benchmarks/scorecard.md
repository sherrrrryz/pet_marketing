---
title: Grooming lead-conversion scorecard (weekly and monthly)
domain: lead-conversion
layer: pet-industry-specifics
type: grooming-funnel-benchmarks
angle: scorecard
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [benchmark-table.md, measuring-in-grooming-software.md, ../groomer-dollar-math/sensitivity-table.md, ../multi-location-grooming-lead-handling/_overview.md, new-vs-existing-call-mix.md]
builds_on: [../../general/funnel-metrics-and-benchmarks/scorecard-template.md, ../../general/funnel-leak-diagnosis/leak-symptoms-and-fixes.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Grooming lead-conversion scorecard

The generic template is in Layer 1 [scorecard template](../../general/funnel-metrics-and-benchmarks/scorecard-template.md). This is the grooming version: fewer lines, grooming definitions from [fundamentals.md](fundamentals.md), targets from the [benchmark table](benchmark-table.md), and for each line the action a miss should trigger. All targets are `(unsourced estimate)` working figures; replace them with your own after two months.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Weekly scorecard (10 minutes, Friday)

Counts only. Do not compute percentages on a week of data.

| Line | This week | Last week | Note |
|---|---|---|---|
| New-client leads (all channels) | | | |
| …of which calls missed in opening hours | | | |
| …missed calls answered by a person in time (15 minutes with a front desk, 2 hours if you groom alone) | | | |
| Online booking requests waiting over 4 working hours at any point | | | Should be 0 |
| First appointments booked | | | |
| First appointments kept | | | |
| First-timers who left with a next appointment | | | |
| Leads still open (quoted, waiting on owner) | | | Follow up Monday |
| Leads added to waitlist | | | |

Three weekly questions:

1. Which lead did we lose that we should have won, and why?
2. Is anyone waiting on us right now?
3. Did every first-timer get asked for the next appointment at pick-up?

## Monthly scorecard

Fill in from the four-week tally and the appointment export ([how](measuring-in-grooming-software.md)).

| # | Metric | Formula | Yours | Target: solo / mobile | Target: salon / multi | Red flag |
|---|---|---|---|---|---|---|
| 1 | New-client leads | count | | — | — | Falling 2 months running |
| 2 | Live answer rate (new-client calls, open hours) | answered ÷ calls | | 40% | 75% | <30% / <60% |
| 3 | Missed-call recovery in time (15 minutes with a desk, 2 hours solo) | returned in time ÷ missed | | 80% | 90% | <50% |
| 4 | Median first reply to text, DM, web lead (open hours) | minutes | | 30 min | 10 min | >2 hours |
| 5 | Reach rate | reached ÷ leads | | 80% | 80% | <65% |
| 6 | Book rate | booked ÷ reached | | 60% (mobile: 50% all, 70% in-zone) | 60% | <45% |
| 7 | Show rate, first visits | kept ÷ booked | | 93% | 90% | <85% |
| 8 | **Lead-to-kept** | kept ÷ leads | | 40–45% | 40–45% | <30% |
| 9 | First-visit rebook rate | rebooked ≤14 days ÷ kept | | 60% | 50% | <30% |
| 10 | Second-visit rate (cohort 3–6 months ago) | returned ≤12 wk ÷ kept | | 65% | 55% | <50% |
| 11 | Cost per kept new client (paid sources) | spend ÷ kept from paid | | under year-one margin per client | same | above three-year margin |
| 12 | Online requests approved within 1 working hour | share | | 90% | 90% | <70% |

Line 10 is a stretch goal. Rebooking and follow-up exactly on target give about 58% (solo or mobile) and 52.5% (salon); [first-visit KPIs](../first-visit-to-standing-appointment/first-visit-kpis.md) shows the sum.

Year-one and three-year margin per client come from your own version of the [dollar model](../groomer-dollar-math/fundamentals.md); in the salon model they are about $154 and $334.

## What each miss triggers

| Line missed | First action | Where the method is |
|---|---|---|
| 2 or 3, answer and recovery | Missed-call reply text (with "if your pet is hurt or unwell, please call your vet now"); a named person owns callbacks at fixed times | [Layer 1 missed-call text-back](../../general/missed-calls-and-after-hours/missed-call-text-back.md), [solo hands-busy](../solo-groomer-hands-busy-problem/_overview.md) |
| 4, reply time | Saved replies; check inbox between every dog | [Software lead handling](../grooming-software-lead-capture/lead-and-inquiry-handling.md) |
| 5, reach | Text unknown callers instead of leaving voicemail; first reply, then, if they agreed to follow-up, up to three nudges in about a week (solo: three attempts in all) | [Layer 1 cadence playbook](../../general/follow-up-cadences/cadence-playbook.md) |
| 6, book rate | Listen to five calls (recorded only if every caller is told first) or read five threads; check whether a price range was given, then the bite, health, age and vaccine questions asked, then a specific slot offered | [Price ranges that convert](../grooming-price-ranges-that-convert/_overview.md), [next-opening problem](../lead-times-and-next-opening-problem/_overview.md) |
| 7, show rate | Card on file for new clients, on terms they accept in writing (no fixed fee in Quebec); confirmation text with address, drop-off window and what to bring | [Online booking setup](../grooming-software-lead-capture/online-booking-setup.md), [booking policies at first contact](../grooming-booking-policies-at-first-contact/_overview.md) |
| 9 or 10, rebook | Groomer recommends a date at pick-up; day-two check-in text | [First visit to standing appointment](../first-visit-to-standing-appointment/_overview.md) |
| 11, cost per client | Cap the spend now, fix conversion on that source, and cut it if the next 60 days are still red | [By lead source](by-lead-source.md) |
| 12, request approval | Scheduled checks of the request queue; auto-accept only when no bite, health or young-puppy answer needs a person | [Online booking setup](../grooming-software-lead-capture/online-booking-setup.md) |

If more than one line is red, fix the one highest in the funnel first only when it is in the red-flag column; otherwise fix the one with the largest dollar gain per ten points in the [sensitivity table](../groomer-dollar-math/sensitivity-table.md). General triage is in Layer 1 [leak symptoms and fixes](../../general/funnel-leak-diagnosis/leak-symptoms-and-fixes.md).

## Filled example: a three-groomer salon

Numbers match the [salon model](../groomer-dollar-math/model-salon.md).

| Metric | Value | Reading |
|---|---|---|
| New-client leads | 90 (60 calls, 30 digital) | — |
| Live answer rate | 39 of 60 = 65% | Below 75% target |
| Missed calls recovered | 6 of 21 = 30% | **Red flag** |
| Reach rate | 69 of 90 = 77% | Just under target |
| Book rate | 42 of 69 = 60% | On target |
| Show rate | 37 of 42 = 88% | Slightly under |
| Lead-to-kept | 37 of 90 = 41% | In range |
| First-timers becoming regulars | 20 of 37 = 55% | Room to gain |

Reading: the red flag is missed-call recovery. Fifteen new-client callers a month never get a conversation. The action is line 2–3: a reply text and a fixed callback time. Recovering half of them instead of 30% adds about 4 reached leads, 2.2 kept clients and roughly $1,760 a month of three-year revenue (4.2 × 60% × 88% × $795).

## Multi-location layout

One row per location, same columns, sorted by lead-to-kept. Add a column for "calls overflowed to central or another site". Review in the monthly managers' meeting; the worst location presents its plan. See [multi-location lead handling](../multi-location-grooming-lead-handling/_overview.md).

## How a groomer makes money with this

- Copy the weekly table onto one sheet of paper and fill it every Friday for a month. The act of counting usually lifts recovery and rebooking before any other change.
- Use the monthly table to choose one action from the trigger list. One line, one action, 60 days.
- Share the three weekly questions with everyone who touches the phone; the scorecard works when the bather knows what "a lead we should have won" looks like.
