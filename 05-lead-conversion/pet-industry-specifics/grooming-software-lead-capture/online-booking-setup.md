---
title: Setting up grooming online booking for new clients
domain: lead-conversion
layer: pet-industry-specifics
type: grooming-software-lead-capture
angle: online-booking-setup
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [feature-comparison.md, ../grooming-intake-before-quoting/_overview.md, ../vaccination-requirements-as-barrier/_overview.md, ../grooming-booking-policies-at-first-contact/_overview.md, ../../../02-pet-grooming/no-shows-deposits/deposits-and-card-on-file.md]
builds_on: [../../general/online-booking-flow/request-vs-instant-booking.md, ../../general/online-booking-flow/forms-and-fields.md, ../../general/online-booking-flow/deposits-and-card-on-file.md, ../../general/online-booking-flow/friction-audit.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Setting up grooming online booking for new clients

The general rules (fewer fields, guest checkout, show the next available slot) are in Layer 1: [forms and fields](../../general/online-booking-flow/forms-and-fields.md), [request versus instant booking](../../general/online-booking-flow/request-vs-instant-booking.md) and [deposits and card on file](../../general/online-booking-flow/deposits-and-card-on-file.md). This file gives the grooming-specific settings. Menu names are from the vendors' help pages as of 24 December 2026 and may have moved.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Decision 1: are strangers allowed to book at all?

Many groomers switch online booking to "existing clients only" because of one bad stranger booking. That turns the booking page into a rebooking tool and sends every new lead back to a phone nobody answers.

Keep it open to new clients and control the risk with rules instead:

- **MoeGo:** the acceptable-client setting lets new visitors, existing clients or both book; unchecking "new visitors" shuts strangers out ([MoeGo help](http://help.moego.pet/en/articles/13603643-online-booking-grooming-availability-setting)).
- **Pawfinity:** each service can be limited to new clients, existing clients or a selected group ([online booking page](https://www.pawfinity.com/features/online-booking/)). Use that to publish a "New client first groom" service.
- **Any product:** create one service called "New client groom (we confirm time and price by text)" with a long default duration, and hide your short services from strangers.

## Decision 2: request or instant, by client type

| Lead | Recommended mode | Why |
|---|---|---|
| Existing client, same dog, same service, no bite, health or no-show flag | Instant, if the form asks "Any change in health, or any bite, since last time?" A yes goes to a person first | You know the dog; any delay only loses rebooks |
| New client, small or medium adult dog, bath or standard groom, no bite, health or matting box ticked | Instant into "new client" slots only if your software can limit it to this group and a card is on file; otherwise request with a 1-hour approval target | Lower risk; speed wins the booking |
| New client, doodle, double coat, giant breed, cat, "matted" ticked | Request | Time and price need a human; see [breed-specific leads](../breed-and-species-specific-leads/_overview.md) |
| Any new dog with the bite box ticked, a health problem, or a puppy under about 16 weeks | Request, never instant | Broke skin: refer to a vet clinic that grooms. Fainting, seizures, heart or breathing trouble: vet's OK first. Puppy: check your vaccine rule |
| Mobile, address outside zone | Request or waitlist by zone | See [mobile lead conversion](../mobile-groomer-lead-conversion/_overview.md) |

How products support this: Pawfinity mixes requests and direct booking by service. DaySmart Pet has one "Require Approval" switch for the booking site ([guide](https://help.daysmartpet.com/en/articles/12553378-daysmart-booking-start-guide-new-cloud)). MoeGo treats online bookings as requests that staff schedule, decline or waitlist ([booking request article](https://help.moego.pet/en/articles/13764431-online-booking-booking-request)), unless you switch on auto-accept for grooming ([automation article](https://help.moego.pet/en/articles/13764673-online-booking-automation)). Square auto-accepts every booking that comes through Reserve with Google, so you cannot hold a Google booking for review ([Square help](https://squareup.com/help/us/en/article/6567-reserve-with-google)).

If you choose requests, write the auto-reply now:

> "Thanks, we have your request for [Pet] on [day]. A groomer checks every new-client request by hand. You will get a text from this number by [time] confirming the slot and a price range. Reply here if anything about [Pet]'s coat or behavior would help us. If [Pet] is hurt or unwell, please call your vet now; don't wait for us."

## Decision 3: what to ask before "submit"

Ask only what changes the slot length or whether you take the dog. Everything else comes after the booking is made.

**Before submit (7 fields):** owner name; mobile number; pet name; breed (pick list with "mix/other"); weight band; last professional groom (under 8 weeks / 2–6 months / longer or never); one tick box, "Has bitten or snapped, been turned away by a groomer, has a health problem, has sores or tight mats, is a puppy or senior, or is not up to date on rabies". Optional photo upload. Put one line at the top of the form: "Pet hurt or unwell? Please call your vet now."

**After submit, by text link:** vaccine record, vet name, full agreement, medical notes, address detail for mobile. Read the medical notes the day they arrive; if they name fainting, seizures, or heart or breathing trouble, get the vet's OK before the visit.

Put the phone number early. MoeGo's abandoned-booking record stores the contact number, the step where the person left and the pet if entered ([help article](https://help.moego.pet/en/articles/13764433-online-booking-abandoned-booking)); a lead who drops at the payment step is only recoverable if the number was collected before it.

## Decision 4: vaccines

Do not make a vaccine upload a required field before the slot is held. An owner booking on a phone at night rarely has the certificate to hand. Once a person has read the answers and they are clear, hold the slot, then send:

> "We are holding [date] for [Pet]. One thing we need before the visit: a photo of [Pet]'s rabies certificate or vet record. Just reply to this text with the photo. If it is easier, tell us your vet's name and we will call them. If [Pet]'s health changes or there is any bite before then, tell us. If [Pet] is hurt or unwell, call your vet first."

The rules themselves (which vaccines, which states) are in [vaccination requirements as a barrier](../vaccination-requirements-as-barrier/_overview.md).

## Decision 5: money at booking, for new clients only

New clients no-show more than regulars `(unsourced estimate; see` [grooming funnel benchmarks](../grooming-funnel-benchmarks/benchmark-table.md)`)`, so apply the commitment rule to them and leave regulars alone.

MoeGo's payment settings show what a full option set looks like ([payment settings](https://help.moego.pet/en/articles/13779228-online-booking-setting-payment)):

| Option | What happens | Use for |
|---|---|---|
| No payment | Request submitted with no card | Existing clients in good standing |
| Card on file | Card saved, nothing charged | New clients, default recommendation |
| Pre-authorisation | Full ticket held 24 hours before the visit | New clients on long or premium slots, mobile |
| Prepay or deposit | Full, fixed amount or percentage paid at booking | Clients with a no-show history; peak dates |

MoeGo lets you set one rule for "new visitors" and one custom rule for a filtered group (for example, clients with past no-shows). All options except "no payment" need MoeGo Pay. DaySmart Pet's "Require Card to Book" needs DaySmart Payments and client online accounts switched on. Pawfinity and PetLinx list deposits at booking ([Pawfinity](https://www.pawfinity.com/features/online-booking/), [PetLinx](https://www.petlinx.com/pricing)).

**Recommended start:** card on file for new clients, no charge, with one plain sentence above the card field: "We save a card to hold your slot. Nothing is charged today. Cancel free up to 48 hours before; after that, or if you miss the visit, the fee is half the price of the groom, unless your pet is ill or has died." Add a box the client ticks to agree. A person checks each charge: waive a client's first miss, a sick pet or a refilled slot, and never charge more than half the visit price. (Quebec: no fixed fee; use reminders instead.) Move to a $25 deposit ($40–$50 for mobile) if new-client no-shows stay above 15% or you are booked two or more weeks out `(unsourced thresholds)`. Policy wording lives in [booking policies at first contact](../grooming-booking-policies-at-first-contact/_overview.md) and the operations side in [deposits and card on file](../../../02-pet-grooming/no-shows-deposits/deposits-and-card-on-file.md).

**Reserve with Google caveat:** on Square, bookings that come from Google cannot require prepayment or carry no-show protection ([Square help](https://squareup.com/help/us/en/article/6567-reserve-with-google)). On MoeGo the Google button opens your own booking page, so your card rule still applies ([MoeGo help](https://help.moego.pet/en/articles/11328064-moego-integration-google-reservation)). MoeGo also warns not to paste your booking link into the Google profile by hand, because that can stop the official button from appearing.

## Decision 6: where the booking link lives

Google Business Profile (via Reserve with Google where supported), website header button, Instagram and Facebook profile buttons, the missed-call reply text, the voicemail greeting, and a QR code on the door for walk-ups after hours.

## Ten-minute test

Book as a stranger on your own phone with a made-up doodle. Time it. Note every field. If it takes more than 3 minutes or asks for the vaccine record before holding the slot, fix it using the [friction audit](../../general/online-booking-flow/friction-audit.md).

## How a groomer makes money with this

- Re-open online booking to new clients with a "new client" service and a card-on-file rule. In the salon model, each kept new client is worth about $795 over three years ([model](../groomer-dollar-math/model-salon.md)); two extra a month from after-hours bookings is about $19,000 a year of lifetime revenue (2 × 12 × $795), or about $8,000 after groomer pay and other direct costs, if you have open slots.
- Move vaccine upload and the long agreement to after the slot is held. Keep the safety tick box, the fee sentence and its agreement box before it.
- If you use requests, staff the approval queue: answer within 15 minutes in opening hours with a front desk, or between dogs and within 2 hours if you groom alone, and let the auto-reply above cover the gap.
