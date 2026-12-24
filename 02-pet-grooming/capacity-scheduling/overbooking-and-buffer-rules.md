---
title: Overbooking and Buffer Rules
domain: pet-grooming
type: capacity-scheduling
angle: overbooking-and-buffer-rules
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [capacity-math-dogs-per-day.md, scheduling-models.md, waitlists-and-fill-the-gaps.md, time-standards-by-breed.md, ../no-shows-deposits/cost-of-no-shows-math.md, ../no-shows-deposits/deposits-and-card-on-file.md, ../safety-animal-handling/common-injuries-and-prevention.md, ../pricing/surcharges-and-fees.md, ../customer-service-experience/pickup-and-report-card.md, ../groomer-health-career/burnout-and-compassion-fatigue.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Overbooking and Buffer Rules

Two opposite errors drain a grooming day. Book too tight and one matted doodle makes every later dog late, quality drops and someone gets hurt. Book too loose and you donate an hour a day. This file sets rules for both.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Should a groomer overbook?

Airlines overbook because a seat is identical for every passenger and a bumped passenger can be paid off. A grooming slot is neither: dogs differ in size, the work cannot be rushed safely, and the "bumped" customer is a regular standing in your lobby with a dog.

The probability math, at three example rates. The 5% to 15% range is a vendor's estimate, no data shown ([MoeGo, May 2026](https://www.moego.pet/blog/does-rebooking-reduce-no-shows-pet-grooming)), so count your own last 90 days and use that row:

| Your no-show rate | Chance all 6 booked dogs show | Chance all 7 show if you book a 7th |
|---|---|---|
| 5% | 74% | 70% |
| 10% | 53% | 48% |
| 15% | 38% | 32% |

(Each cell is `(1 - rate)^n`, assuming independent no-shows.)

At a 10% no-show rate, adding a seventh full groom to a six-dog day means that on about half of your days all seven arrive and the day runs 60 to 90 minutes over (one small groom). On the other half you gain one ticket. You trade a $75 gain for overtime (paid, if you have employees who qualify), a rushed finish and late pickups every second day. For full grooms, that is a bad trade.

**Rule 1: never overbook full grooms.** Reduce no-shows at the source (deposits, card on file, reminders: [`../no-shows-deposits/`](../no-shows-deposits/policy-design.md)) and refill holes from a list ([`waitlists-and-fill-the-gaps.md`](waitlists-and-fill-the-gaps.md)).

**Rule 2: "soft" overbooking is fine.** These add revenue when someone no-shows and cost little when nobody does:

- One short, elastic service per day beyond the unit cap: a 1-unit bath or a nail trim that can slide to any gap.
- A flexible regular who has agreed to "drop off any time before 10, pick up after 3".
- In shops with a bather, one extra bath-only dog on the bather's column, not the groomer's.

**Rule 3: if your no-show rate is above 10%, fix the policy, not the booking density.** Overbooking to compensate hides the problem and punishes the clients who do show.

## How much buffer

A buffer is unbooked time that exists on purpose. Three kinds:

| Buffer | Size | Where |
|---|---|---|
| **Changeover** | 5-10 min per dog | Built into each service's units, not added separately: table wipe-down, tool swap, notes, a photo |
| **Daily float** | 1 unit (30 min) per groomer per day, roughly 7% of a 15-unit day | Mid-afternoon; released at 1 pm to a nail trim or add-on if unused |
| **Risk buffer** | +1 unit on specific dogs | First visits, coats overdue by 8+ weeks, seniors, known difficult dogs ([`time-standards-by-breed.md`](time-standards-by-breed.md)) |

Sizes are unsourced estimates from trade practice; the sourced fragments are a 15 to 20 minute buffer on each new mobile client's first appointment, tightened once the client is known ([MoeGo x Paragon, Oct 2025](https://www.moego.pet/blog/paragon-guide)), and the advice to build breaks and cleaning time between appointments ([Groomer to Groomer, Aug 2025](https://digital.groomertogroomer.com/issue/august-2025/boost-grooming-efficiency-client-satisfaction-by-scheduling-smarter/)).

Target utilisation therefore lands at 85% to 92% of table minutes. A vendor claim worth knowing but not trusting blindly: MoeGo's marketing says better workload balance can free 1 to 2 appointments a day and that groomers commonly lose about an hour a day to poor scheduling ([MoeGo](https://www.moego.pet/staff-management-roi); no data source given). The direction is right; measure your own.

## Buffer placement rules

1. **Put risk at the end of a block, not the start.** Matted, unknown or reactive dogs go last in the bather's sequence and late in the day, so an overrun eats the float rather than four other clients' pickup times. In hot weather, book senior, flat-faced, overweight or unwell pets in the cool early morning instead. ([Groomer to Groomer, March 2020](https://www.groomertogroomer.com/bather-blunders/); [July 2023](https://digital.groomertogroomer.com/issue/july-2023/make-scheduling-work-for-you/)).
2. **Never stack two dogs of 5 or more units back to back** on one groomer without support.
3. **Protect lunch.** A 30-minute break is not a buffer. Groomers who work through it are slower and less safe by 3 pm ([`../groomer-health-career/burnout-and-compassion-fatigue.md`](../groomer-health-career/burnout-and-compassion-fatigue.md)). Meal and rest break law varies by state and province: check locally ([`../legal-structure-employment-law/employment-law-basics.md`](../legal-structure-employment-law/employment-law-basics.md)).
4. **First slot is sacred.** A late first dog delays the whole day. Give the 8:00 slot to your most reliable standing clients.
5. **Last slot is short.** End the day on a 1- or 2-unit dog, never a first-time doodle.
6. **Mobile: buffer the legs, not just the stops.** Quote arrival windows of 30 minutes; add weather and school-run time to the affected legs ([`route-planning-for-mobile.md`](route-planning-for-mobile.md)).

## Late arrivals: the grace rule

**Charge a late-cancel or late-pickup fee only to clients who agreed to it in writing.** Waive the first miss, then 50% at most. A person checks each charge. Quebec bars these fixed and percentage fees. Ask before you change the groom, and wait for a yes.

A client who arrives 25 minutes late has consumed your float and part of the next dog's time. Decide in advance:

| Lateness | Action |
|---|---|
| 0-10 min | Proceed |
| 10-15 min | Proceed, but offer a simpler groom to fit (for example bath and tidy instead of full scissor finish) and do it only if the client says yes to the change and the price. If not, rebook |
| Over 15 min | Slot is released to the short-notice list; treated under your signed late-cancel policy, first miss waived |

Two published policies use 15 minutes: Barkbus gives a 15-minute grace period ([Barkbus](https://www.barkbus.com/grooming-policy)) and Harvey's may rebook and charge a client over 15 minutes late ([Harvey's](https://cdn.shopify.com/s/files/1/0604/7160/7492/files/Additional_Charges_Harvey_s_Pet_Grooming.pdf)). The fee side is in [`../no-shows-deposits/policy-design.md`](../no-shows-deposits/policy-design.md). Whatever you choose, print it on the confirmation text.

## Late pickups are a capacity problem too

In block and all-day models a dog not collected occupies a kennel the next block needs. Give a pickup window at drop-off, text when the dog is 20 minutes from done, and charge a late-pickup fee after a stated grace period, if the client agreed to it in writing ([`../client-policies-forms/late-pickup-and-abandonment.md`](../client-policies-forms/late-pickup-and-abandonment.md)).

## When the day blows up anyway: triage order

1. Safety first. If a pet is hurt or unwell, stop: give care, go to a vet if needed, call the owner, then the insurer. The rest of the day waits. Otherwise slow down on the dog in front of you. Rushed work is where nicks and clipper burn come from ([`../safety-animal-handling/common-injuries-and-prevention.md`](../safety-animal-handling/common-injuries-and-prevention.md)).
2. Tell every affected client now, with a new time ([`scripts-and-templates.md`](scripts-and-templates.md)). Early notice is consistently recommended in the trade press ([Groomer to Groomer, Nov 2024](https://digital.groomertogroomer.com/issue/november-2024/the-mobile-grooming-model-what-to-consider-before-you-hit-the-road/)).
3. Simplify, with consent: offer a shorter trim today and a free tidy in two weeks rather than a rushed full style.
4. Move the most flexible remaining dog (a standing client with a good relationship) to tomorrow's float, with a small thank-you.
5. Afterwards, log the cause. If the same dog or the same booking pattern caused it twice, change its units.

## Seasonal adjustment

In peak weeks (the two weeks before Thanksgiving and Christmas, late spring shed-out) coats arrive in worse shape and no-shows tend to fall (unsourced observation), so overbooking is riskiest exactly when it is most tempting. Extend hours or add a bather shift rather than cutting buffers ([`../seasonality/holiday-rush-playbook.md`](../seasonality/holiday-rush-playbook.md)). In slow weeks, shrink the float and sell add-ons into the spare time.

## Rules card (copy this)

- Hurt or ill now: "Call a vet now." No slot. Everyone else: ask about bites, health, age and vaccines before offering one.
- Daily cap: ___ units per groomer (85-92% of table minutes).
- One float unit at ___ pm, released at 1 pm.
- First visit, overdue coat, senior, difficult: +1 unit and booked after noon (in hot weather, at-risk pets go in the cool early morning).
- Max one dog of 5+ units per groomer per day without a bather.
- No overbooking of full grooms. One elastic 1-unit service allowed beyond cap.
- Late 15+ minutes: slot released. Fee only if agreed in writing, first miss waived.
- Running 20+ minutes behind: text every later client immediately.

## How a groomer makes money with this

1. Calculate your no-show rate for the last 90 days. Under 5%: do nothing here. Over 10%: go to [`../no-shows-deposits/`](../no-shows-deposits/policy-design.md) before touching the schedule.
2. Add the daily float and release rule. Most groomers find they finish on time and sell the float four days out of five (unsourced estimate), which is a net gain over chronic overtime.
3. Tag every client record with risk flags so the +1 unit is automatic at booking. Charge for it only when the client has heard and accepted the price before the groom.
4. Add one elastic service per day beyond the cap: at $25 to $50 each, 200 days a year, that is $5,000 to $10,000 in sales, before pay and supplies.
5. Review overrun causes monthly and adjust the unit table.
