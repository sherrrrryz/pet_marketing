---
title: 30-day route optimization playbook for a mobile groomer
domain: ai
type: mobile-route-optimization
angle: playbook
applies_to: [mobile, multi-location]
revenue_lever: capacity
related: [_overview.md, routing-fundamentals.md, zone-day-scheduling.md, ai-assisted-territory-planning.md, tools-and-vendors.md, prompts-and-templates.md, metrics.md, ../../adoption-roadmap/_overview.md, ../../no-code-workflows/_overview.md, ../../../02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md, ../../../02-pet-grooming/capacity-scheduling/scripts-and-templates.md, ../../../03-pet-marketing/rebooking-and-retention/standing-appointments.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# 30-day route optimization playbook

A sequenced plan for a solo van or small fleet. Total effort is about 8 hours across four weeks, plus the conversations at each rebooking. Cost is $0 to $50 a month. The order matters: measure, design, enforce, then optimize the daily order. Most groomers start at the last step and get little from it.

This playbook is my recommended sequence (model knowledge); the facts it relies on are sourced in the linked files.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Before you start: the decision

Write down how you will spend the time you free up. Pick one:

- **A.** Shorter days (same six dogs).
- **B.** A seventh dog on your densest days.
- **C.** Six dogs in fewer miles now, a seventh once the waitlist supports it.

The booking rules in week 3 differ by choice. Dollar values for each are in [drive-time-economics.md](drive-time-economics.md).

## Week 1: measure (about 90 minutes)

| Day | Task | Output |
|---|---|---|
| Mon-Fri | Log every leg: start time, arrive time, odometer. A notes app or voice memo is fine. If your software displays drive time between appointments, screenshot each day instead | 5 days of legs |
| Fri | Fill in the baseline sheet from [metrics.md](metrics.md): average between-stop leg, total drive minutes, miles, revenue per route hour, miles per dog | Baseline |
| Sat | Run the four-question self-test from [routing-fundamentals.md](routing-fundamentals.md) on each day. List clients who caused a long leg | Problem-client list |
| Sat | Export your client list; strip it per [ai-assisted-territory-planning.md](ai-assisted-territory-planning.md) | Clean CSV |

**Stop rule:** if your average between-stop leg is already under 12 minutes and no day exceeds 110 drive minutes, you are done. Skip to the "keep zones full" section of [zone-day-scheduling.md](zone-day-scheduling.md); routing software will not earn its fee.

## Week 2: design (about 2 hours)

1. Run the zone-table prompt. Get weekly demand by zip.
2. Group into 4-5 zones near 6.0 weekly demand, plus a half-day flex block.
3. Pin clients on Google My Maps, colour by zone, fix boundary mistakes.
4. Assign days. Adjacent zones on adjacent days; furthest zone midweek.
5. Run the outlier scoring. Decide for each outlier: keep, fee, alternate weeks, release.
6. Build the travel-fee table from your own per-minute and per-mile figures.
7. Sort every active client into one of four lists:

| List | Meaning | Typical share (unsourced estimate) |
|---|---|---|
| Green | Already on the right day | 40-55% |
| Yellow | Right zone, wrong day; ask to move | 30-40% |
| Orange | Outlier with fee or alternate-week offer | 5-15% |
| Red | Release with a referral | 0-5% |

## Week 3: enforce (about 2 hours, then ongoing)

**Booking rules**

- In grooming software with area-by-day or drive-limit settings, switch them on. MoeGo includes Smart Schedule on every plan; route optimization starts at Growth ([MoeGo deep dive](../grooming-software-ai-features/moego-deep-dive.md)). For choice B or C, start at a 15-minute / 6-mile maximum between stops; for A, 20 minutes is enough. If the calendar is thin, enforce zones only and add the drive limit later.
- No such software: print the zone table, tape it by the phone and in the van, and add the zone to each client's record name ("Bella Ruiz — N/Mon").
- Update anything that books for you: online booking questions (ask zip first), AI receptionist or chat agent instructions, voicemail greeting, website service-area page. An AI agent with stale zone rules will rebuild the scattered calendar in a week.

**Client moves**

- Green list: at the next visit, convert to a standing appointment on that day.
- Yellow list: use the move script at rebooking, in person at the van door where possible. Offer the same time of day. Do not text the whole list at once.
- Orange list: send the fee or alternate-week message two visits ahead of when it takes effect.
- Red list: personal call or text with a named referral.

Scripts: [prompts-and-templates.md](prompts-and-templates.md). A message about a visit already on the calendar is generally informational. An offer, an open slot or an invitation to book a visit that is not booked yet is marketing: written marketing consent, your business name, "Reply STOP to opt out", 10 am to 7 pm, Monday to Saturday, no legal holidays. Two-line rule and state detail: [`risks-and-compliance/tcpa-and-ai-calls-texts.md`](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).

**Arrival windows**

Switch confirmations from exact times to windows ("between 10:00 and 10:45"). This is what gives an optimizer room to reorder later.

## Week 4: optimize the daily order and close the loop (about 90 minutes)

**Evening-before routine, 5 minutes**

1. Open tomorrow. If your software has route optimization, run it with your start and end locations; otherwise enter the stops in Google Maps and drag until the total stops falling.
2. Check each moved stop against the window the client was given. Undo any move that breaks a promise.
3. Add the dump/refill stop and lunch.
4. Check the two risk dogs (new client, known matting) have buffer after them.
5. Send arrival-window reminders.

Run it in the evening, not after midnight; MoeGo's help page notes that generating a route around midnight can misfire ([MoeGo help](https://help.moego.pet/en/articles/11116742-mobile-grooming-route-optimization)).

**Same-day changes**

| Event | Response |
|---|---|
| Cancellation before 8 am | Phone the two or three nearest waitlist clients (slot-offer texts wait until 10 am) and ask "any change in health, or any bite, since last time?" before you confirm; if filled, re-run the order |
| Cancellation mid-route | Offer the slot to the nearest waitlist client or pull forward a neighbour due next week, asking about any health change or bite before you confirm; if neither, take the time back, do not drive across town for a fill |
| Running 30+ minutes late | Text the remaining clients a new window now; do not reorder unless it saves 15+ minutes |
| Dog runs an hour over | Charge a matting or handling fee only if the client said yes to it in writing (a text is enough) before the extra work; otherwise absorb it and re-quote the next visit; see [`../ai-dynamic-pricing-and-quoting/_overview.md`](../ai-dynamic-pricing-and-quoting/_overview.md) |

**Friday review, 15 minutes**

Refill the metrics sheet. Compare with week 1. Paste both weeks into the route-audit prompt and ask for the three worst legs and what caused them.

## Day-30 scorecard

| Metric | Baseline (example) | Day-30 target | Day-90 target |
|---|---|---|---|
| Average between-stop leg | 22 min | 16 min | 12 min |
| Drive minutes a day | 170 | 130 | 105 |
| Miles a day | 71 | 54 | 44 |
| Clients on their zone day | 45% | 65% | 90% |
| Revenue per route hour | $59 | $63 | $67+ |
| Days with a 7th dog (choice B) | 0 | 0-1 a week | 3 a week |

Targets are illustrative for the reference van (unsourced). Migration takes a full rebooking cycle, so most of the gain arrives between day 30 and day 90, not in the first month.

## Fleet add-on (2+ vans)

Add these steps:

- Week 2: give each van a home territory of whole zones. Vans do not share a zone on the same day.
- Week 3: set per-van start and end locations. In MoeGo multi-van management sits on the Growth and Ultimate plans ([MoeGo help](https://help.moego.pet/en/articles/11116740-mobile-grooming-setting-up-smart-scheduling)).
- Week 4: one person owns the evening routine for all vans. Publish each groomer's metrics weekly; use them to fix zones and service times, never for a bonus on speed, stops, on-time arrival or revenue per hour, which rewards rushing a dog. Pay design: [`02-pet-grooming/staffing-compensation/`](../../../02-pet-grooming/staffing-compensation/).
- Trial a fleet optimizer only if cross-van reassignment happens more than twice a week ([tools-and-vendors.md](tools-and-vendors.md)).

## What to automate later, not now

| Automation | When it is worth it |
|---|---|
| Zone-tagged waitlist texts when a slot opens, to opted-in clients only, 10 am to 7 pm Monday to Saturday, no legal holidays, with a STOP line | Once zones are stable; see [`no-code-workflows`](../../no-code-workflows/_overview.md) |
| "On my way" texts with live ETA | When late arrivals generate complaints |
| Weekly route report drafted by an LLM from your log | When logging is a habit |
| AI agent quoting travel fees by zip | After the fee table has been stable for a quarter |

## How a groomer makes money with this

1. Week 1 costs nothing and tells you whether there is money here at all. Do it before buying software.
2. Weeks 2-3 capture the large gain: on the reference van, moving from 185 to about 100 drive minutes a day.
3. Convert the freed block into a seventh dog three days a week (about $14,400 a year net) or 340 hours a year back.
4. Collect travel fees from orange-list clients from the second visit after notice: five clients at $25 on a 6-week cycle is about $1,080 a year.
5. Keep the Friday review. Routes decay as new clients are squeezed in "just this once"; the scorecard is what catches it.
