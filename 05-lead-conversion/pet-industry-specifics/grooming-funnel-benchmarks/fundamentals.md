---
title: The grooming booking funnel and its metrics — fundamentals
domain: lead-conversion
layer: pet-industry-specifics
type: grooming-funnel-benchmarks
angle: fundamentals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [benchmark-table.md, measuring-in-grooming-software.md, ../first-visit-to-standing-appointment/_overview.md, ../grooming-lead-qualification-and-declines/_overview.md, ../../../01-marketing/booking-funnel/_overview.md]
builds_on: [../../general/funnel-metrics-and-benchmarks/fundamentals.md, ../../general/funnel-metrics-and-benchmarks/metric-definitions.md]
sourcing: mixed
last_updated: 2026-12-24
---

# The grooming booking funnel and its metrics

The generic funnel and its definitions are in Layer 1: [funnel metrics fundamentals](../../general/funnel-metrics-and-benchmarks/fundamentals.md) and [metric definitions](../../general/funnel-metrics-and-benchmarks/metric-definitions.md). This file states what has to be defined differently for grooming so that your numbers can be compared with the tables in this folder.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## The grooming funnel, seven stages

| Stage | Count | Rate it produces |
|---|---|---|
| 1. New-client lead | A person not in your client list who calls, texts, DMs, fills a form, starts a booking or walks in | — |
| 2. Reached | You had a two-way exchange (live call, text reply both ways, completed booking request) | **Reach rate** = reached ÷ leads |
| 3. Qualified | You want the dog and can serve it (area, breed, behavior, capacity) | **Fit rate** = qualified ÷ reached |
| 4. Booked | A first appointment exists on the calendar | **Book rate** = booked ÷ reached |
| 5. Kept | Dog arrived and was groomed | **Show rate** = kept ÷ booked |
| 6. Rebooked | A next appointment exists before or within 14 days of the first visit | **First-visit rebook rate** = rebooked ÷ kept |
| 7. Returned | Second visit actually happened within 12 weeks | **Second-visit rate** = returned ÷ kept |

**Lead-to-kept rate** = kept ÷ leads. It is the single number to track. In the [worked models](../groomer-dollar-math/_overview.md) it runs from 35% to 47%, all `(unsourced estimate)`.

## Five grooming-specific rules for counting

**1. Count leads per household, not per message.** One owner who calls, then texts a photo, then books online is one lead.

**2. Separate new-client leads from existing-client contacts.** Most inbound calls and texts to a grooming business are regulars rebooking, running late or asking about pick-up. A working assumption is that 25–30% of inbound calls are new-client inquiries `(unsourced estimate)`; measure yours with a tally for one week. If you mix the two, your "book rate" looks excellent and tells you nothing.

**3. A booking request is not a booking.** In request-to-book systems, count the request at stage 2 and the approved appointment at stage 4. Platform-wide, MoeGo reported about 1.15 million requests and almost 1 million completed bookings in 2024 ([MoeGo](https://www.moego.pet/blog/pawsome-2024)), about 87% (my division).

**4. Declines and out-of-area are not conversion failures.** A mobile groomer who turns away 30% of leads for being outside the zone has a fit problem in marketing, not a selling problem. Report book rate two ways: on all reached leads, and on qualified leads. See [lead qualification and declines](../grooming-lead-qualification-and-declines/_overview.md).

**5. "Rebook rate" has at least three meanings.** Human-salon reports use "rebooked within 24 hours of the visit": Zenoti's 2025 report gives a 10% average for salons and 30% for the top tenth ([Zenoti](https://www.zenoti.com/thecheckin/beauty-wellness-industry-statistics-2025)). Grooming vendors often mean "share of clients who ever come back", as in MoeGo's unsourced "80–90% repeat rates for strong grooming businesses" ([MoeGo blog](https://www.moego.pet/blog/reduce-no-shows-pet-grooming)). These are not comparable. This domain uses stages 6 and 7 above, for **first-time clients only**. Rebook rate across the whole book belongs to [03 rebooking and retention](../../../03-pet-marketing/rebooking-and-retention/_overview.md).

## Why outside benchmarks mislead groomers

- **"Animals & Pets" ad benchmarks mix business types.** LocaliQ counts a lead as a click followed by a call, chat, form or email ([LocaliQ](https://localiq.com/blog/search-advertising-benchmarks/)). A vet emergency call and a "how much for a doodle" call both count.
- **Human-salon data understates no-shows and overstates instant booking.** Zenoti's salon average no-show rate is 3% and online booking share 30% (same report). Grooming vendors quote 5–15% no-shows, without a source.
- **General missed-call data is the best available proxy, not a grooming number.** A study of 38.9 million calls to small businesses found 53% answered live ([Quo, Aug–Oct 2026](https://www.quo.com/blog/business-call-answer-rate/)). A solo groomer with wet hands will be below that; a salon with a receptionist above it.
- **Vendor case studies are the best case.** A 387% rise in appointments or $22,935 recovered in a month are single customers chosen for marketing.
- **Capacity distorts conversion.** A groomer booked four weeks out will show a low book rate that has nothing to do with skill. See [lead times and the next-opening problem](../lead-times-and-next-opening-problem/_overview.md).

## What a good measurement period looks like

Four full weeks, avoiding the two weeks before Christmas and the first hot fortnight of spring, when demand spikes and every rate looks different `(unsourced estimate)`. With fewer than 30 leads in the period, report counts, not percentages: "9 of 14 booked" is honest; "64%" suggests precision you do not have. Small-sample methods are in Layer 1 [small-sample methods](../../general/ab-testing-booking-funnel/small-sample-methods.md) (taxonomy path; may still be in progress).

## How a groomer makes money with this

- Adopt the seven stages exactly, so that your numbers can be set against the [benchmark table](benchmark-table.md) and the [dollar models](../groomer-dollar-math/_overview.md).
- Tally new-client versus existing-client calls for one week. That share is the most useful number most groomers have never measured, and it sets the [cost of a missed call](../groomer-dollar-math/cost-of-a-missed-call.md).
- Report first-visit rebook rate separately from whole-book rebook rate. The gap between them shows whether new clients are being asked to rebook at all; the fix is in [first visit to standing appointment](../first-visit-to-standing-appointment/_overview.md).
