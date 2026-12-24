---
title: Grooming software and lead capture — fundamentals
domain: lead-conversion
layer: pet-industry-specifics
type: grooming-software-lead-capture
angle: fundamentals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [feature-comparison.md, gaps-and-workarounds.md, ../grooming-intake-before-quoting/_overview.md, ../vaccination-requirements-as-barrier/_overview.md, ../../../01-marketing/booking-funnel/_overview.md]
builds_on: [../../general/online-booking-flow/fundamentals.md, ../../general/lead-tracking-crm-pipeline/fundamentals.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Grooming software and lead capture: fundamentals

The general case for self-serve booking and for keeping a lead record is made in Layer 1: [online booking flow fundamentals](../../general/online-booking-flow/fundamentals.md) and [lead tracking fundamentals](../../general/lead-tracking-crm-pipeline/fundamentals.md). This file covers only what is different when the software was built for groomers and the customer is booking for a dog.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Why grooming booking is harder than a haircut booking

A human salon can let a stranger book a 45-minute cut at a fixed price. A groomer cannot, for four reasons that the software has to handle:

1. **Time and price depend on the animal.** Breed, weight, coat condition and behavior change a groom from 60 minutes to 3 hours. The booking form needs pet fields, including bites, health, age and vaccines, and service duration and price should change with them. See [grooming intake before quoting](../grooming-intake-before-quoting/_overview.md).
2. **A new dog is a risk the groomer wants to screen.** Aggression, severe matting and giant breeds are reasons many groomers refuse instant booking for strangers.
3. **Vaccine proof is often required before the visit.** That adds an upload step that kills bookings if it sits at the wrong point. See [vaccination requirements as a barrier](../vaccination-requirements-as-barrier/_overview.md).
4. **The person who answers leads is usually holding clippers.** So capture has to work with nobody at the desk.

## The seven lead-capture jobs

Judge any product on whether it does these, not on its feature count.

| # | Job | What "done" looks like |
|---|---|---|
| 1 | Let a new client book or request at any hour | A public booking page open to people with no account. It asks about bites, health, age and vaccines before it shows a time, sends any worrying answer to a person, and tells owners of hurt or unwell pets to call a vet now |
| 2 | Take commitment at booking | Card on file, deposit or prepayment that can apply to new clients only |
| 3 | Collect intake without a phone call | Agreement, pet details, bite history, health, age, vaccine record, photos |
| 4 | Catch the lead who did not finish | Abandoned-booking list with phone number, plus an automatic follow-up text, sent only to people who ticked a consent box (unticked by default) before they left. MoeGo calls these "marketing SMS", so name your business and say how to stop |
| 5 | Catch the lead who called and got no answer | Missed-call text reply that sends hurt or unwell pets to a vet, shared two-way text inbox |
| 6 | Hold demand you cannot serve yet | Waitlist tied to the calendar |
| 7 | Count it | New clients per month by source, booking requests versus completed, rebook rate |

Most grooming products do 1, 2 and 3. Fewer do 4 and 5. Almost none do 7 properly; see [gaps and workarounds](gaps-and-workarounds.md).

## Three families of product

**Grooming-specific platforms** (MoeGo, Gingr, Pawfinity, DaySmart Pet, Groomer.io, PetLinx, Groomsoft, Kennel Connection's Hello-Groom). They have pet profiles, breed-based services, vaccine tracking and, for mobile, routing. Lead features vary widely. MoeGo is the only one in this review that documents a dedicated leads pipeline and an abandoned-booking list in its help centre ([leads management](https://help.moego.pet/en/articles/12086650-leads-management-overview), [abandoned booking](https://help.moego.pet/en/articles/13764433-online-booking-abandoned-booking)).

**General appointment platforms** (Square Appointments, Vagaro). They are cheap and have polished booking pages. Square has true Reserve with Google booking, but we found no pet record in it `(model knowledge)`, so the dog becomes a note on the owner. Vagaro advertises pet profiles with breed, temperament, health notes and shot records ([Vagaro for pet groomers](https://www.vagaro.com/pro/pet-grooming-software)); check them in a trial. Square's free plan costs $0 per month per location ([Square pricing](https://squareup.com/us/en/appointments/pricing)).

**Products often mentioned that are not built mainly for groomers.** PetDesk states that it is built for veterinary practices and points standalone groomers to Gingr, MoeGo or DaySmart Pet ([PetDesk grooming software guide](https://petdesk.com/best-pet-grooming-software)). Otto is also a veterinary platform. Time To Pet's plans centre on pet sitting, walking, boarding and daycare, but it also lists mobile grooming as a use and grooming services in its Facility plan ([Time To Pet pricing](https://www.timetopet.com/pricing)). Test its grooming booking before you pay.

## Request-to-book is the grooming default, and it leaks

The general trade-off is in [request versus instant booking](../../general/online-booking-flow/request-vs-instant-booking.md). Grooming software leans toward requests. In MoeGo, an online booking arrives as a request that staff schedule, decline or waitlist ([booking request article](https://help.moego.pet/en/articles/13764431-online-booking-booking-request)), unless auto-accept is on. Its grooming settings can accept all requests, or only those without profile updates ([automation article](https://help.moego.pet/en/articles/13764673-online-booking-automation)). Check yours under Online Booking > Automation, and keep new pets on manual approval. DaySmart Pet has a "Require Approval" setting that holds requests as ghost appointments until accepted ([DaySmart booking guide](https://help.daysmartpet.com/en/articles/12553378-daysmart-booking-start-guide-new-cloud)). Pawfinity lets you use requests for some services and direct booking for others ([Pawfinity online booking](https://www.pawfinity.com/features/online-booking/)).

A request is a lead, not a booking. It has its own clock: an owner who submitted at 9 pm and has heard nothing by 10 am will call someone else. MoeGo's own totals show the gap: about 1.15 million online booking requests produced "almost 1 million" completed bookings in 2024, so at least one request in eight did not become an appointment ([MoeGo 2024 year in review](https://www.moego.pet/blog/pawsome-2024); the 87% completion figure is my division of the two published numbers).

**Rule:** if you use request-to-book, have a named person read the bite, health, age and vaccine answers, then approve. Aim for 15 minutes in opening hours, with 1 hour as the ceiling, and 9 am for overnight requests. Send an automatic text: "We have your request. It isn't confirmed yet; you'll hear by [time]. If your pet is hurt or unwell, don't wait: call your vet now." Details are in [request-to-book approval speed](request-to-book-approval-speed.md).

## How a groomer makes money with this

- Score your current software against the seven jobs. Each missing job is a named leak you can price with [the dollar models](../groomer-dollar-math/value-of-a-lead.md).
- If you run request-to-book, measure requests received versus requests scheduled for last month. If fewer than 85–90% became appointments `(unsourced estimate, anchored to MoeGo's platform-wide ratio above)`, look at why. Slow approval is one cause; duplicates and dogs you rightly declined are others.
- Do not pay for a vet or pet-sitting tool to run a grooming front desk; the pet-specific booking fields are what make online booking safe for a groomer.
