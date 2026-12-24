---
title: Groomer-dog matching — assigning by skill, size limits, behavior and speed
domain: ai
type: ai-booking-and-scheduling
angle: groomer-dog-matching
applies_to: [salon, multi-location, mobile]
revenue_lever: capacity
related: [_overview.md, appointment-duration-estimation.md, smart-online-booking.md, overbooking-and-buffers.md, capacity-math.md, prompts-and-templates.md, ../ai-hiring-and-staffing/staff-scheduling.md, ../ai-staff-training-and-sops/_overview.md, ../ai-client-communication-and-records/voice-notes-to-records.md, ../ai-multi-location-and-franchise-ops/_overview.md, ../../../02-pet-grooming/staffing-compensation/commission-rates-and-math.md, ../../../02-pet-grooming/safety-animal-handling/bite-prevention-and-dog-body-language.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Groomer-dog matching

In a shop with more than one groomer, *who* gets the dog changes the minutes it takes, the quality of the result, the risk of an injury, and whether the client rebooks. Matching is the assignment layer of scheduling. For a solo groomer the same logic becomes "which dogs do I accept at all, and when in my day".

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What matching has to respect

| Constraint | Type | Example |
|---|---|---|
| **Safety and physical limits** | Hard | Table and tub weight rating; no solo lift over 30 lb (working alone, use a ramp, steps or a lift table; if the dog cannot use them safely, get a second person or decline the visit); limits a staff member has asked for or a doctor has set (never assume them, and never paste the medical reason into an AI tool) |
| **Species and service skills** | Hard | Cats; hand stripping; Asian fusion; show trims; creative color |
| **Behavior handling** | Hard-ish | Bite history goes only to experienced staff with a second person available |
| **Client preference** | Strong | "Only Maria" — honoring it protects retention |
| **Dog history** | Strong | A dog that did well with one groomer stays there |
| **Speed fit** | Soft | Route long curly coats to the person fastest at them |
| **Fair workload and pay** | Soft | On commission, who gets the $130 doodles is a pay decision; rotate fairly |
| **Development** | Soft | Give a junior groomer one stretch dog a day, not five |

Hard constraints are rules. Soft ones are where judgment — and a little optimization — pays.

## What the software does

- **Staff per service.** In MoeGo each service has an **Available staff** list, and a staff member can have a custom price and duration for a service ([MoeGo help: grooming services](http://help.moego.pet/en/articles/11116749-how-to-set-up-grooming-services)). That enforces hard skills (only two people can be booked for "Cat groom").
- **Skill matching claim.** MoeGo's scheduling page says Smart Schedule will "automatically match staff skills to each pet's needs" ([MoeGo scheduling](https://moego.pet/scheduling)). The public page does not say what data defines a skill or a need, and it does not call this AI. Not verified beyond the vendor's description; in practice assume it works from the service-to-staff settings you enter.
- **Auto-assign.** With **Staff Selection** turned off in online booking, the system assigns staff and does not tell the client who ([MoeGo help: availability](https://help.moego.pet/en/articles/13603643-online-booking-grooming-availability-setting)).
- **General schedulers** (Square, Vagaro, Acuity) assign by which staff offer the service and who is free. They know nothing about the dog.

No grooming system was found (Dec 2026) that documents learning from outcomes — rebooking rate, incident notes, actual minutes — to recommend an assignment. That part is yours to build, and it is small.

## Build a skills matrix (30 minutes)

One row per groomer or bather, one column per capability. Use a simple 0-3 scale: 0 = does not do, 1 = with supervision, 2 = competent, 3 = shop expert.

| | Max dog weight (two people lift over 30 lb) | Cats | Doodles/curly | Double-coat deshed | Hand strip | Scissor finish | Puppies | Seniors | Reactive dogs | Speed factor |
|---|---|---|---|---|---|---|---|---|---|---|
| Maria | 60 lb | 3 | 3 | 2 | 1 | 3 | 2 | 3 | 2 | 0.90 |
| Devon | 110 lb | 0 | 2 | 3 | 0 | 2 | 3 | 2 | 3 | 1.00 |
| Jess (junior) | 40 lb | 0 | 1 | 2 | 0 | 1 | 2 | 1 | 0 | 1.25 |

Speed factor comes from your duration analysis ([appointment-duration-estimation.md](appointment-duration-estimation.md)): the groomer's median minutes divided by the shop median for the same kind of dog.

Then turn it into software settings:

1. Create services that encode the skill ("Cat groom", "Hand strip", "XL dog full groom") and attach only qualified staff.
2. Set the online weight cap to what your shop can take, and restrict XL services to staff who can handle them.
3. Add a pet-profile flag for behavior ("two-person", "muzzle, owner agreed in writing [date]", "senior — no crate dryer") that the front desk sees when booking.
4. Set per-staff durations where the speed factor is beyond +/-15%.

## Use an AI assistant for the soft part

**Daily assignment check.** Each afternoon, export tomorrow's appointments (pet ID, breed, weight, service, flags, assigned groomer, start, booked minutes) and paste with the matrix:

```
Here is my staff skills matrix and tomorrow's schedule for a dog
grooming salon.
Rules (never break): respect each groomer's maximum dog weight; any dog over
30 lb needs a second person for lifts, or a ramp, steps or lift table it can
use safely; if neither is possible, flag it for me; cats
only to groomers with cat skill 2+; any dog flagged "reactive" only to
reactive skill 2+ and never when the second person is at lunch; a
client's requested groomer stays unless a hard rule is broken.
Goals (balance): minimise total minutes using each groomer's speed
factor; keep each groomer's booked minutes within [30] minutes of the
others; give [JUNIOR NAME] no more than one dog rated above their
skill level, and only when [SENIOR NAME] is free to help.

1. List any hard-rule violations in tomorrow's schedule.
2. Suggest up to 5 swaps that improve the goals, with minutes saved
   and the reason. Do not suggest swaps that change a client's
   requested groomer or the drop-off time by more than 15 minutes.
3. Show each groomer's total booked minutes and expected revenue
   before and after.
[PASTE MATRIX]
[PASTE SCHEDULE]
```

Treat the answer as a suggestion list. Check each swap against what you know (the model does not know Devon's back is sore today). Never let it move appointments by itself.

**Learning from history.** Quarterly, export a year of appointments with groomer, pet ID, minutes and whether the client rebooked, and ask:

```
From this appointment history, for each groomer and each coat class /
size bucket, report: number of dogs, median minutes vs shop median,
and the share of clients who rebooked within [10] weeks. Flag
combinations with at least [15] appointments where a groomer is more
than 15% faster or slower than the shop, or where rebooking differs
from the shop average by more than 10 points. Use code; show counts so
I can judge whether the difference is real.
```

With small numbers, differences are often chance. Under about 15-20 appointments per combination, do not draw conclusions.

**Voice notes feed matching.** A groomer dictating "Rocky, snapped at nail trim, fine with Devon, needs muzzle for nails only, owner said yes by phone at 2:10" into the pet record is the data that makes the next assignment right. No owner's yes, no muzzle. See [voice notes to records](../ai-client-communication-and-records/voice-notes-to-records.md).

## Matching inside the day: sequence matters

- **Hard dogs early.** Reactive, senior and first-visit dogs go in the first slots, when staff are fresh and the shop is quiet, ideally just before the mid-morning buffer so an overrun has somewhere to go. In the booking page, offer those services only morning start times.
- **Never two two-person dogs at the same time.**
- **Alternate heavy and light** for each groomer to manage physical load.
- **Pair bather and groomer by rhythm:** the bather's output has to arrive when the groomer's table frees. If dogs queue wet, the bather is ahead; if groomers wait, add bather minutes or stagger drop-offs ([overbooking-and-buffers.md](overbooking-and-buffers.md)).

## The money side: commission fairness

Commission structures themselves are in [commission rates and math](../../../02-pet-grooming/staffing-compensation/commission-rates-and-math.md).

On commission, assignment is compensation. If the system or the front desk hands one groomer the high-ticket dogs, expect resentment and turnover, which costs far more than any efficiency gain. Two safeguards:

1. Track **revenue per booked minute by groomer** monthly. If the gap exceeds about 10% without a skill reason, rebalance.
2. Publish the matching rules to the team. People accept rules they can read.

Staff scheduling and retention are covered in [../ai-hiring-and-staffing/](../ai-hiring-and-staffing/_overview.md).

## Solo and mobile groomers

Matching becomes acceptance policy. Decide your limits (weight, breeds, behavior, cats) and encode them in the booking page so you never have to decline in the driveway. A mobile groomer working alone should set a firm weight cap and require the behavior question; a second person is not available in a van. Multi-van operators match vans as well as people: tub size, table lift capacity and generator limits belong in the matrix.

## How a groomer makes money with this

- **Write the skills matrix this week** and encode hard limits as service-to-staff settings. This prevents the costly errors: injuries, bites, and a junior groomer spending three hours on a doodle.
- **Run the daily assignment check prompt for two weeks.** If it finds 20 minutes a day of savings per groomer, that is time for about three small baths a week: $7,500 a year of revenue per groomer at $50, about $3,200 kept after 50% commission, if clients are waiting for the slots.
- **Route by speed fit, not just availability.** Sending curly coats to the groomer who is 10% faster at them saves 10-15 minutes per dog.
- **Protect requested-groomer relationships.** A client who asks for a groomer by name is your most loyal revenue; never let auto-assign override it.
- **Monitor revenue per booked minute per groomer** so commission stays fair and your best people stay.
