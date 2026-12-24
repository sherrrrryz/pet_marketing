---
title: Collecting vaccine records without losing the booking — playbook
domain: lead-conversion
layer: pet-industry-specifics
type: vaccination-requirements-as-barrier
angle: collecting-records-playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [scripts-and-templates.md, mistakes.md, ../grooming-software-lead-capture/online-booking-setup.md, ../grooming-intake-before-quoting/progressive-intake-playbook.md]
builds_on: [../../general/booked-to-show-conversion/pre-visit-onboarding.md, ../../general/booked-to-show-conversion/confirmation-and-reminder-sequence.md, ../../general/online-booking-flow/forms-and-fields.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Collecting vaccine records without losing the booking — playbook

The general pre-visit sequence is in [pre-visit onboarding](../../general/booked-to-show-conversion/pre-visit-onboarding.md) and [confirmation and reminder sequence](../../general/booked-to-show-conversion/confirmation-and-reminder-sequence.md). This file adds the vaccine-record step to that sequence. The rule: ask about bites, health, age and whether vaccines are current, confirm the appointment, then collect proof on a timeline, with the least effort possible for the owner. Message wording is in [scripts-and-templates.md](scripts-and-templates.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Ways to get the record, ranked by owner effort

| Method | Owner effort | Staff effort | Notes |
|---|---|---|---|
| **Photo by text** to the salon's number | Lowest if the paper or vet-portal screen is at hand | 1–2 minutes to read dates and attach to the profile | Best default. Works for solo and mobile groomers. Needs a textable business number |
| **Upload link** in the confirmation message | Low | Review and approve | Several grooming systems send a link with the reminder; Groomsoft, for example, lets the client upload documents and update expiry dates from the reminder, then alerts the owner to approve ([Groomsoft](https://www.groomsoft.com/features/vaccination-reminders/)) |
| **Vet emails the salon** | One call or portal message by the owner | Low | Slowest (hours to days); most reliable document. Give the owner a sentence to read to the vet |
| **Salon calls or emails the vet** with the owner's permission | None | 5–10 minutes, often on hold | Use as a rescue for a valuable booking or for owners who struggle with phones. Clinics will usually confirm rabies status for a named pet; some want the owner's consent first |
| **Vet or pet-records app** (PetDesk-style clinic apps, record-sharing services) | Low if already set up | Low | Owners whose clinic uses an app can often email or show records from it. Reviews of these apps are mixed on how easy it is to produce a groomer-ready document, so do not make an app the only route. Clinic-to-facility verification services also exist; availability depends on the vet |
| **Paper at check-in** | Must remember to bring it | Photograph and file | Keep as a fallback, never as the plan |
| **Fax** | High for most owners | Low | Some vet clinics still default to fax. An e-fax number costs a few dollars a month (unsourced estimate) and avoids "we can only fax it" delays |

Do not accept a collar tag as the record. A tag shows a number, not a date you can verify, and PetSmart refuses tags as proof ([PetSmart](https://services.petsmart.com/content/vaccination-policy)).

## The timeline

Day numbers count back from the appointment (A).

| When | Action | Channel |
|---|---|---|
| At booking | Once the bite, health, age and vaccine answers are clear, confirm the appointment. Say what is needed and the easy way to send it. Do not block the booking | Phone, booking page, auto-confirmation |
| Within 5 minutes of booking | Confirmation text with the appointment details and one line asking for a photo of the rabies certificate | Text |
| A − 5 days (or 24 hours after booking, whichever is later) | If nothing on file: reminder with the "have your vet email us" alternative | Text or email |
| A − 2 days | If nothing on file: personal text or call. Offer to contact the vet yourself. State plainly that the dog cannot be groomed without it and offer to move the appointment | Text, then call |
| A − 1 day | Standard appointment reminder, asking about any change in health or any bite, with "hurt or unwell: call your vet"; include "bring the paper copy" only for those still missing | Text |
| Check-in | Fallback options below | In person |

For bookings made less than 48 hours out, get the rabies photo before you confirm. Do not hold the slot while they ask their vet for it; offer times again once you have seen it.

## What to capture

One record per pet, in the pet profile, so nobody is asked twice:

- Vaccine name (rabies; DHPP/DAPP and Bordetella if you require them).
- Date given and **expiry date**. Rabies is a 1-year or 3-year product; the certificate states which. Record the date printed on the certificate, not an assumed year.
- Clinic name and phone.
- Image or PDF of the document.
- For exemptions: the vet letter (see [titer-and-exemption-cases.md](titer-and-exemption-cases.md)).

Most grooming software has vaccine fields with expiry dates and document attachment; some send expiry reminders at 30 days and on the day. Check whether your system can also block or flag check-in when a record is missing, and whether the client can upload from their own phone. Vendor comparison is in [grooming software lead capture](../grooming-software-lead-capture/feature-comparison.md).

## Check-in fallbacks when proof is still missing

Decide these in advance and write them down. Options, from most to least conservative:

1. **Reschedule** without penalty the first time, and offer new dates once you have seen the proof. Ask then about any change in health, or any bite.
2. **Call the vet on the spot** while the owner waits. Works when the clinic is open; takes 5–10 minutes.
3. **Owner pulls it up on a phone** (vet portal, email from the clinic, photo from home sent by a family member).
4. **Signed owner statement, never for rabies,** that the dog has had the other vaccines you ask for, with proof due within a set number of days. Only where your law allows it. New York City's rule lets grooming-only shops take a sworn owner statement for the non-rabies vaccines, but not for rabies ([Hemopet summary](https://hemopet.org/boarding-kennels-and-grooming-vaccination-laws-and-issues/)); Colorado and Iowa require the record itself. Ask your insurer before adopting this.

In jurisdictions with a facility record rule (see [state-and-salon-rules.md](state-and-salon-rules.md)), options 1 to 3 are the only safe ones.

## Returning clients: expiry is the hidden leak

New-client collection is a one-time job. Expiry is ongoing, and an expired record discovered at the door of a standing appointment costs a loyal client's slot. Run a monthly report of records expiring in the next 45 days and message those owners before their next visit. Bordetella, if you require it at 6-month intervals, will generate the most expiries; that is a cost of requiring it.

## By business type

- **Solo salon or home-based:** photo by text plus a weekly five-minute check of next week's new clients. No extra tools needed.
- **Mobile:** collect before the day of service, always. A turn-away in a driveway costs drive time as well as the slot. Add the proof check to the route-confirmation text the day before.
- **Multi-location:** one policy, one script, the record visible across locations, and a weekly per-location count of "new clients without proof 48 hours out".

## Worked example

A salon with 30 new clients a month had been asking owners to "bring records". Suppose 4 a month arrived without them (unsourced estimate of a common pattern) and 2 of those were sent home.

- Lost slots: 2 × $85 = $170 a month, plus about half of those owners never rebooking.
- After switching to the timeline above, assume door turn-aways fall to 1 every two months.
- Recovered: about 1.5 first visits a month. Each turn-away costs a salon about $225 of year-one revenue ([by business type](by-business-type.md)), so 1.5 × $225 = about $340 a month, or $4,050 a year, for perhaps 30 minutes of staff time a week.

## How a groomer makes money with this

- Add one sentence to your booking confirmation today asking for a photo of the rabies certificate by text.
- Set two automated follow-ups (5 days and 2 days before) that fire only when the vaccine field is empty; if your software cannot do conditional sends, do a manual check each Friday for the following week.
- Get an e-fax number or a dedicated records email address and put it on your website so vet clinics can send directly.
- Write the check-in fallback order on a card at the front desk.
- Run the 45-day expiry report on the first of each month.
