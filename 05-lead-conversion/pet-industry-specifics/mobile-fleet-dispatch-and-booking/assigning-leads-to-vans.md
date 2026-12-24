---
title: Assigning new leads to vans
domain: lead-conversion
layer: pet-industry-specifics
type: mobile-fleet-dispatch-and-booking
angle: assigning-leads-to-vans
applies_to: [mobile, multi-location]
revenue_lever: capacity
related: [fundamentals.md, dispatcher-role-and-scripts.md, ../mobile-groomer-lead-conversion/service-area-and-route-fit.md, ../mobile-groomer-lead-conversion/waitlist-by-zone.md, ../mobile-groomer-lead-conversion/benchmarks-and-math.md]
builds_on: [../../general/lead-qualification-and-bad-fit/qualification-criteria.md, ../../general/waitlists-and-full-book/fundamentals.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Assigning leads to vans

A single-van operator asks "do I want this address?" ([service area and route fit](../mobile-groomer-lead-conversion/service-area-and-route-fit.md)). A fleet asks a second question: "whose is it?" Written [qualification criteria](../../general/lead-qualification-and-bad-fit/qualification-criteria.md) from Layer 1 settle the first. This file settles the second, in an order a dispatcher can follow while the caller is on the line.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## The five tests, in order

Stop at the first test that leaves one van.

| # | Test | Rule |
|---|---|---|
| 1 | **Can this groomer do this pet safely?** | Ask about bites, health, age and vaccines first. Hurt or sick: vet now, no slot. Remove any van whose card excludes the species, weight, coat or behavior. Never overridden by distance. A bite that broke skin: no van; refer to a vet clinic that grooms |
| 2 | **Whose zone and day is the address in?** | Keep only vans that work that zone |
| 3 | **Which van adds the fewest drive minutes?** | Compare against stops already booked that day |
| 4 | **Which van has the most open time on this cycle?** | Prefer the emptier van if test 3 is within 10 minutes |
| 5 | **Which start date will the owner accept?** | Offer the winner's first two dates; fall to the second van only if both are refused |

Test 1 comes first because an unfinished or unsafe groom loses the client and the slot. Test 5 comes last because "soonest" is what the caller asks for and the thing most likely to break the route. The first visit happens once. The cycle repeats eight or nine times a year.

## Count added minutes, not distance

Added minutes = (previous stop to new address) + (new address to next stop) − (previous stop to next stop).

Example, Tuesday, a new lead at Oak Street:

| | Van 1 | Van 2 |
|---|---|---|
| Previous stop to Oak Street | 7 min | 18 min |
| Oak Street to next stop | 6 min | 17 min |
| Previous to next, as now | 7 min | 7 min |
| **Added** | **6 min** | **28 min** |
| Cost at $1.50 a van-minute | $9 | $42 |

The per-minute figure comes from [mobile benchmarks and math](../mobile-groomer-lead-conversion/benchmarks-and-math.md) ($750 ÷ 510 minutes, rounded). At eight visits a year, choosing Van 2 costs $336 a year against $72. If Van 2 is free two weeks sooner, that is the price of the two weeks. Sometimes it is worth paying once: book the first visit with Van 2 and place the client permanently with Van 1. Tell the owner so at booking.

## Permanent home, not just a first slot

Every new client gets three fields before the call ends:

- **Home van** (Maria)
- **Home day and cycle** (Tuesday, every six weeks)
- **Backup van** (Devon)

The home van is a promise about who comes. The backup is what lets you keep a visit when a van breaks down or a groomer is sick. Without the field, the desk makes it up at 7 a.m.

MoeGo can hold this as an area per groomer per weekday, and its Smart Scheduling will then suggest only times inside the assigned area ([MoeGo help](https://help.moego.pet/en/articles/13908861-mobile-grooming-certain-area-for-certain-days)). The recurring weekly pattern is set on desktop; the phone app sets it by date only.

## When a lead fits no van

| Situation | Do this |
|---|---|
| In zone, right van full, second van in the same zone has room | Book the second van and make it the home van |
| In zone, all vans full | [Zone waitlist](../mobile-groomer-lead-conversion/waitlist-by-zone.md), tagged with the home van it should have |
| Between two zones | Give it to the van that passes it on the way to or from its start point |
| Outside every zone | Expansion list or a named referral; never "we'll see if someone is out that way" |
| Fits by address, but no groomer takes the pet | Refer the same minute, and log it: five in a quarter is a training or hiring signal (unsourced threshold) |

## Filling a new van

A new van is the one time assignment should be deliberately unfair. In the [canonical mobile model](../groomer-dollar-math/model-mobile.md) one van is full at about 160 regular dogs, and 40 leads a month produce about 9.7 new regulars. On its own leads, a van takes about 16 months to fill (160 ÷ 9.7, ignoring churn). If it also gets the equivalent of another 40 leads a month from full vans in neighboring zones, it takes about eight.

1. **Before launch,** get your insurer's written yes for the van and its groomer, and finish the groomer's training. Then pull every zone waitlist and count households near the new van's planned days. Open where the list is longest.
2. **For the first 90 days,** the new van wins test 4 automatically. A lead goes to a full van only for a safety reason.
3. **Offer volunteers a move.** Regulars who sit badly on an old route can switch for a better day. Ask; do not reassign by text.
4. **Do not discount because the groomer is new to you.** Once the bite, health, age and vaccine answers are clear, sell the earlier date: "Devon has just joined us and has a Thursday next week."
5. **End the preference** at about 80% of target regulars, or the older vans' churn will not be replaced.

## Named-groomer requests

Requests are good news and a trap. A fleet where half the leads want one person has one busy van and several idle ones.

- Honor a referral's request if the wait is under about three weeks (unsourced threshold); otherwise offer both, as in [script 3](dispatcher-role-and-scripts.md).
- Spread the proof. Post work and reviews by every groomer, by name.
- If one groomer stays over-requested for a quarter, consider a higher price for that groomer: [tiered groomer pricing](../lead-times-and-next-opening-problem/tiered-groomer-pricing.md).

## Fairness between groomers

Commissioned groomers watch assignment closely. If "good" stops seem to go to a favorite, they start booking privately.

- Publish the five tests and show the reason on the booking note: "T3: 6 min vs 28".
- Report new clients, average ticket and difficult dogs per van each month.
- Rotate matted and first-time dogs among qualified groomers when tests 2 to 4 tie.

Do not let groomers trade leads by text. A swap goes through dispatch so the client record and home van change with it.

## Monthly audit (30 minutes)

- [ ] Pull 20 new clients. How many went to the van the tests would have picked?
- [ ] List the ten stops with the most added minutes. Move, charge or refer them at the next cycle.
- [ ] Do any two vans work the same zip on the same day? Fix it unless both are full there.
- [ ] Do any clients have no backup van?
- [ ] Are leads refused for skill reasons rising?

A good first target is 16 of 20 on the right van (unsourced).

## How a groomer makes money with this

- Print the five tests and keep them beside the calendar. Put the "Safety first" rule from the top of this page at the top of the sheet.
- Calculate added minutes on every new address; a wrong van at 22 extra minutes costs about $264 a year per client in this example ($33 × 8).
- Fill in home van, home day and backup van before ending each booking call.
- Give a new van, once insured, first claim for 90 days on nearby leads that pass test 1, and shorten its ramp by months.
- Audit 20 bookings a month and move the worst ten stops.
