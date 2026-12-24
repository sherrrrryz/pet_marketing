---
title: Online booking flow — overview
domain: lead-conversion
layer: general
type: online-booking-flow
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [../website-and-landing-page-conversion/_overview.md, ../pricing-disclosure-and-quotes/_overview.md, ../booked-to-show-conversion/fundamentals.md, ../../pet-industry-specifics/grooming-intake-before-quoting/fundamentals.md, ../../pet-industry-specifics/grooming-software-lead-capture/online-booking-setup.md, ../../../01-marketing/booking-funnel/_overview.md]
builds_on: []
sourcing: mixed
last_updated: 2026-12-24
---

# Online booking flow — overview

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## What this type covers

The self-serve path from "Book now" to a confirmed appointment: the steps, the fields, the login wall, the payment step, and whether the customer gets a confirmed time or only a request. It starts when a visitor taps the booking button and ends at the confirmation screen. Getting people to the button is [website and landing page conversion](../website-and-landing-page-conversion/_overview.md); getting them to show up is [booked-to-show conversion](../booked-to-show-conversion/fundamentals.md).

## Why it matters for grooming revenue

- **A large share of booking happens when nobody answers the phone.** Vendor datasets from appointment businesses put the share of bookings made outside opening hours at roughly 30–48%: Zenoti 32% ([Zenoti](https://www.zenoti.com/thecheckin/3-surprising-benefits-of-online-booking-for-salons-and-spas-when-it-039-s-done-right)), Phorest 46% across 5,000+ salons in 2019 ([Salon Today](https://www.salontoday.com/603348/data-confirms-demand-for-online-booking)), Zocdoc 48% for medical appointments in 2023 ([TechTarget](https://www.techtarget.com/patientengagement/news/366584263/Zocdoc-Sheds-Light-on-User-Appointment-Scheduling-Trends)). A groomer who is hands-on with a dog all day has the same problem during opening hours.
- **Friction makes people give up, not call.** In Zenoti's 2025 consumer survey, 69% of salon and spa customers said they had skipped booking because it was too hard to reach someone or book online ([Zenoti](https://www.zenoti.com/thecheckin/salon-spa-booking-communication-trends)). Vendor survey, sample size not published.
- **Each step you add is a cut.** Checkout research on e-commerce is the best-documented analog: 18% of shoppers who abandoned did so because the site required an account and 17% because the process was too long ([Baymard Institute](https://baymard.com/lists/cart-abandonment-rate)).

Grooming adds a real complication that hair salons do not have: price and duration depend on breed, size and coat condition, so a fully instant flow can book the wrong slot. That trade-off is handled in Layer 2: [grooming intake before quoting](../../pet-industry-specifics/grooming-intake-before-quoting/fundamentals.md).

## Files in this type

| File | What it gives you |
|---|---|
| [fundamentals.md](fundamentals.md) | The five stages of a booking flow, the after-hours evidence, and the basic dollar math |
| [friction-audit.md](friction-audit.md) | A 30-minute self-audit with a scored checklist and a tap count |
| [forms-and-fields.md](forms-and-fields.md) | Which fields to ask before the booking, which after, and field-level design rules |
| [account-creation-and-guest-checkout.md](account-creation-and-guest-checkout.md) | The login wall problem and how to book new clients without a password |
| [deposits-and-card-on-file.md](deposits-and-card-on-file.md) | What deposits and card capture do to no-shows and to completion, with a break-even formula |
| [request-vs-instant-booking.md](request-vs-instant-booking.md) | When to confirm instantly, when to take requests, and how to run a hybrid |
| [benchmarks.md](benchmarks.md) | Sourced numbers on online booking share, after-hours share, abandonment and no-shows |
| [mistakes.md](mistakes.md) | The twelve most common booking-flow errors and the fix for each |
| [abandoned-booking-recovery](abandoned-booking-recovery.md) | Abandoned booking recovery |

## Related types

- Layer 1: [website-and-landing-page-conversion](../website-and-landing-page-conversion/_overview.md), [pricing-disclosure-and-quotes](../pricing-disclosure-and-quotes/_overview.md), [booked-to-show-conversion](../booked-to-show-conversion/fundamentals.md), [missed-calls-and-after-hours](../missed-calls-and-after-hours/fundamentals.md), [ab-testing-booking-funnel](../ab-testing-booking-funnel/fundamentals.md), [funnel-metrics-and-benchmarks](../funnel-metrics-and-benchmarks/benchmarks.md).
- Layer 2: [grooming-intake-before-quoting](../../pet-industry-specifics/grooming-intake-before-quoting/fundamentals.md), [vaccination-requirements-as-barrier](../../pet-industry-specifics/vaccination-requirements-as-barrier/fundamentals.md), [grooming-software-lead-capture](../../pet-industry-specifics/grooming-software-lead-capture/online-booking-setup.md), [grooming-booking-policies-at-first-contact](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/fundamentals.md).
- Other domains: [01-marketing booking funnel](../../../01-marketing/booking-funnel/_overview.md), [01-marketing website conversion optimization](../../../01-marketing/website-conversion-optimization/_overview.md), [02-pet-grooming taxonomy](../../../02-pet-grooming/_taxonomy.md) (software, no-shows and deposits), [04-ai taxonomy](../../../04-ai/_taxonomy.md) (AI booking and scheduling).

## How a groomer makes money with this

1. Turn online booking on for new clients, even if it is request-only at first, with questions on bites, health, age and vaccines before any time is shown. In the vendor data above, 30–48% of bookings were made outside opening hours, when a phone-only business cannot take them.
2. Run the [friction audit](friction-audit.md) on your own phone this week and remove every field and step that is not needed to hold the slot. Keep the questions on bites, health, age and vaccines. A worrying answer goes to a named person before any time is given, and the form says "Hurt or unwell? Call your vet now."
3. Let new clients book without creating a password ([guest booking](account-creation-and-guest-checkout.md)).
4. Decide the deposit question with the [break-even formula](deposits-and-card-on-file.md), not by feel.
5. Track two numbers monthly: booking starts and booking completions. Part of that gap is money you can recover without buying one more lead.
