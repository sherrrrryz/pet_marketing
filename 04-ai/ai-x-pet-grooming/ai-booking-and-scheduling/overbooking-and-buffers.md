---
title: Overbooking and buffers — where to put slack in a grooming day
domain: ai
type: ai-booking-and-scheduling
angle: overbooking-and-buffers
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, appointment-duration-estimation.md, waitlist-and-gap-filling.md, capacity-math.md, groomer-dog-matching.md, metrics.md, ../no-show-prediction-and-prevention/_overview.md, ../no-show-prediction-and-prevention/risk-scoring-methods.md, ../mobile-route-optimization/drive-time-economics.md, ../../../02-pet-grooming/capacity-scheduling/overbooking-and-buffer-rules.md, ../../../02-pet-grooming/capacity-scheduling/scheduling-models.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Overbooking and buffers

Two opposite risks sit in every grooming day. Too little slack and one matted doodle makes five owners wait and a groomer skip lunch. Too much slack and you pay for minutes nobody bought. Buffers are slack you add on purpose; overbooking is slack you remove on purpose, betting that someone will not show. Both should be decided with numbers, not habit.

Predicting *who* will not show, deposits and reminders belong to [no-show-prediction-and-prevention](../no-show-prediction-and-prevention/_overview.md). This file covers what to do with the calendar.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## First, know your variability

Non-AI buffer and overbooking rules of thumb from the trade side are in [overbooking and buffer rules](../../../02-pet-grooming/capacity-scheduling/overbooking-and-buffer-rules.md).

From your duration log ([appointment-duration-estimation.md](appointment-duration-estimation.md)) take two numbers per kind of dog: the median and the 80th percentile (P80). The gap between them is that dog's uncertainty.

- Small smooth-coat bath: median 25, P80 35 — gap 10 minutes. Predictable.
- Standard doodle full groom: median 120, P80 160 — gap 40 minutes. A gamble.

(Illustrative, unsourced estimates; use your own.)

Slack should go where the gap is large. A flat "15 minutes after every appointment" wastes time behind predictable dogs and still is not enough behind the gamble.

## Buffers: four rules

**1. Pool the slack; do not sprinkle it.** Overruns partly cancel out across a day: one dog runs long, another finishes early. Six appointments each padded 15 minutes cost 90 minutes. Two shared 20-minute buffers — one mid-morning, one mid-afternoon — cost 40 and absorb most days. Block them in the calendar as a named, non-bookable item ("Flex") so online booking cannot take them.

**2. Size the pool from your own data.** A simple method: for a typical day's dog mix, add up (P80 minus median) for each dog, then take roughly half. Example day: gaps of 10, 15, 15, 20, 30, 40 = 130 minutes; half is 65. Because your lunch break and end-of-day cleanup absorb some of that, 40-45 minutes of explicit buffer is a reasonable start (unsourced rule of thumb; tune it with the on-time metric in [metrics.md](metrics.md)).

**3. Put risky dogs next to buffers.** First-visit, matted-suspect and behavior-flagged dogs go in the slot just before a Flex block or before lunch. Predictable regulars go back to back.

**4. Make buffers productive.** A Flex block that is not needed is not wasted if you have a use ready: an add-on for a dog in the building, a standby nail trim, callbacks, cleaning, a photo for social (only with the owner's written permission). Keep a short "if Flex is free" list at the desk.

**Buffers that are not minutes:**
- **Pickup windows instead of pickup times.** Promise "ready between 1:00 and 1:30, we'll text you" rather than "1:00". The text when the dog is on the table for finishing is an easy automation in most grooming software.
- **Arrival windows.** MoeGo's online booking can show **Arrival Windows** rather than exact times ([MoeGo help](https://help.moego.pet/en/articles/13603643-online-booking-grooming-availability-setting)); essential for mobile, useful for salons.
- **Matting clause.** A pre-agreed "if matted, we add time and a fee or reschedule the finish" converts an overrun into a paid service. You still need the owner's written yes on the day, by text, before clipping or charging ([ai-dynamic-pricing-and-quoting](../ai-dynamic-pricing-and-quoting/_overview.md)).

## Staggered drop-offs: grooming's natural flexibility

A grooming appointment has two clocks: **hands-on minutes** (scarce) and **elapsed time in the building** (flexible, within the dog's welfare limits). Salons that take several drop-offs in a window and work through them are already using the difference.

- **Book by time** (each dog has a start time tied to a groomer's sequence) is precise, gives short stays and suits anxious and senior dogs, home-based and mobile.
- **Book by slots** (capacity buckets such as "8:00-8:30 drop-off, 6 dogs") gives the team freedom to reorder dogs when one runs long and keeps tables full, at the cost of longer stays and more kennel space. MoeGo supports both, slots for salons only, with per-day and per-slot pet caps ([MoeGo help](https://help.moego.pet/en/articles/13603643-online-booking-grooming-availability-setting)).

A hybrid works well: two drop-off waves (8:00 and 11:30) with caps set from your capacity math ([capacity-math.md](capacity-math.md)), plus exact times for seniors, puppies and reactive dogs. Set the cap in minutes, not dogs: six small dogs is not six doodles. If your software caps by count only, set limits by size or breed (MoeGo's **Booking limits**) so the count cannot be filled with XL dogs.

Welfare limit: long kennel stays are stressful, and a few states and localities regulate grooming facilities' handling and drying practices; check locally. Tell owners the expected stay at booking.

## Overbooking: do the arithmetic first

Overbooking means accepting more work than fits if everyone shows. Airlines and clinics do it because no-shows are common and predictable. In grooming it is riskier: the "bumped passenger" is a dog in a crate and a groomer missing lunch.

**The arithmetic.** If each of *n* booked dogs independently fails to show with probability *p*:

- Chance that at least one of them no-shows = 1 − (1 − p)^n

| No-show + late-cancel rate per appointment | Chance of at least one gap among 6 dogs | Chance all 6 show |
|---|---|---|
| 5% | 26% | 74% |
| 8% | 39% | 61% |
| 15% | 62% | 38% |
| 20% | 74% | 26% |

**Worked example.** A groomer's day is full with 6 dogs. You add a seventh: a 45-minute, $45 bath.

- At an 8% rate, with hourly groomers: the bath shows 92% of the time, so expected income is $41, or about $38 after supplies and card fees. On about 56% of days all seven show (0.61 x 0.92) and someone works 45 minutes over. At $25/hour and time-and-a-half that is about $28, so expected overtime cost is about $16 a day. On paper you net roughly $23 a day — and run late more than half the time.
- At a 15% rate: expected income about $36 after supplies and fees; all seven show on about 32% of days; expected overtime about $9; net about $27, late one day in three.
- On 50% commission the shop keeps only about $19 of a $45 bath, so the most it can net is $16 to $18 a day, before any overtime owed.

The paper profit is real but thin, and it leaves out what matters most: a tired groomer, rushed finishes, late pickups and the review that follows. A rule that holds up:

- **Under about 10% no-show/late-cancel rate: do not overbook hands-on time.** Use a standby list instead ([waitlist-and-gap-filling.md](waitlist-and-gap-filling.md)); it captures most of the same revenue with none of the overtime.
- **Above about 15%: fix the no-show rate first** (deposits, reminders, card on file — the sibling type). If it stays high, overbook only with short, flexible services.
- **Only ever overbook with a "flex bath":** a short-coat bath or nail-and-tidy where the owner has agreed to an all-day window ("drop off any time before 10, ready by 4"). You are overbooking elapsed time, which is flexible, not table time, which is not.
- **Overbook selectively, not uniformly.** If your no-show data or a risk score says a particular appointment is shaky (new client, no card on file, has no-showed before), that is the slot to shadow with a standby client. Scoring methods are in [risk-scoring-methods](../no-show-prediction-and-prevention/risk-scoring-methods.md).

Published scheduling research supports the caution: studies of clinic overbooking find it reduces idle time and raises utilization but causes crowding and overtime when the policy is not matched to individual no-show risk (for example a study proposing a dynamic overbooking policy driven by per-patient no-show predictions, [available on PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC4187098); abstract-level reading only). Those are human clinics, not salons; the direction of the finding is what carries over.

## Mobile: buffers are drive-time buffers

For a van, variability comes from traffic, parking, the client not being ready and water or power hiccups as well as the dog. Use arrival windows of 30-60 minutes, put one Flex block mid-day, and never overbook: an extra stop cannot be absorbed by a colleague. Drive-time economics are in [mobile-route-optimization](../mobile-route-optimization/drive-time-economics.md).

## Ask an assistant to size your slack

```
I run a dog grooming [SALON / MOBILE VAN] with [N] groomers.
Attached: [N] weeks of appointments with booked minutes, actual
minutes, groomer, service type, start time, and whether the client
no-showed or cancelled within 24 hours.
Using code:
1. For each service type, report median and 80th percentile of
   (actual minus booked) minutes.
2. For each day and groomer, compute total overrun, and how many days
   ended more than 20 minutes late.
3. Simulate three policies on my real days: (a) 10 min after every
   appointment, (b) two shared 20-minute buffers at 10:30 and 2:30,
   (c) no buffers but risky dogs booked at 80th percentile length.
   Report for each: idle minutes per day and share of days ending late.
4. Report my no-show plus late-cancel rate overall and by new vs
   returning clients, and the chance of at least one gap per
   groomer-day.
5. Recommend a buffer plan and say whether overbooking is justified.
State every assumption.
```

## How a groomer makes money with this

- **Replace per-appointment padding with two shared Flex blocks.** In the example above that frees about 50 minutes per groomer per day — room for one more small dog. Sold every day, that is $12,500 to $17,500 a year in revenue at a $50-$70 ticket, $5,400 to $7,500 kept after 50% commission. [Revenue impact](revenue-impact.md) plans on a quarter of a dog.
- **Seat risky dogs before buffers and lunch**, predictable regulars back to back.
- **Switch to pickup windows with a "ready" text**; it costs nothing and removes most lateness complaints.
- **Do not overbook table time below a 10% no-show rate.** Build a standby list and a flex-bath offer instead.
- **Cap drop-off waves by minutes or by size**, not by head count.
- **Track the share of days ending more than 20 minutes late.** Above one day in five, add buffer or lengthen the worst service; below one in twenty, you are carrying too much slack and can sell some.
