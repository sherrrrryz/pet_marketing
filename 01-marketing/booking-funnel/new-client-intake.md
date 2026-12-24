---
title: New Client Intake
domain: marketing
type: booking-funnel
angle: new-client-intake
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [./online-booking-ux.md, ./scripts-and-templates.md, ./deposits-and-card-on-file.md, ../customer-experience-service-recovery/first-visit-experience.md, ../sales-phone-scripts/consult-and-check-in.md, ../marketing-automation-crm/data-hygiene-and-fields.md, ../marketing-analytics-attribution/how-did-you-hear.md, ../creative-production-photo-video/photo-release-and-consent.md, ../legal-compliance/privacy-laws-by-state.md, ../../02-pet-grooming/, ../../03-pet-marketing/]
sourcing: mixed
last_updated: 2026-12-24
---

# New Client Intake

Intake is everything between "the first appointment is booked" and "the dog is handed over." Done well it does four jobs at once: reduces first-visit no-shows, removes price surprises, protects the business, and collects the data that powers every later marketing message.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The principle: book first, form second

Do not make the form a condition of getting a slot. Secure the booking with the minimum plus four safety questions: bites, health, age, vaccines ([online-booking-ux.md](./online-booking-ux.md)). Then send the intake form in the confirmation message with a deadline: "Please complete Milo's profile before Monday so we can prepare — takes 3 minutes."

Completing the form is itself a commitment step: a client who has uploaded vaccine records and described their dog's quirks is much less likely to forget the appointment (reasoned from the [commitment ladder](./frameworks.md); no grooming study exists).

A named person reads every form the day it arrives. Any bite, health problem or missing vaccine is settled by phone before the visit, and a hurt or ill pet goes to a vet first.

## What to collect

**Owner**
- Name, mobile, email, address (required for mobile; useful for direct mail later)
- Preferred contact channel; consent to appointment texts; separate optional consent to marketing texts/emails
- Emergency contact and who else may drop off or pick up
- How did you hear about us? (single-select list, including "referred by: ___") — see [how-did-you-hear](../marketing-analytics-attribution/how-did-you-hear.md)

**Pet**
- Name, breed, sex, spayed/neutered, date of birth or age, weight
- Coat: last professional groom date; brushing at home; any matting
- Health: allergies, skin issues, ear problems, arthritis, heart conditions, breathing trouble, seizures, collapse, trouble standing, recent surgery, medications. Any of these happening now: vet at once, no booking
- Behaviour: bite history (with people, with groomers), fear of dryers/clippers/nail trims, reactive to other dogs, separation anxiety
- Vet clinic name and phone
- Vaccination proof upload (photo of the certificate)
- A photo of the dog today, and a photo of the look the owner wants

**Agreements (each a separate checkbox, not one blanket tick)**
- Cancellation / no-show policy and card-on-file authorization ([deposits-and-card-on-file.md](./deposits-and-card-on-file.md))
- Matted-coat policy: shave-down may be necessary, possible skin irritation revealed, additional fee. This tick is not a yes to clip; get a clear written yes each time. A mat circling a leg, tail, ear or neck, or with open sores, swelling, a bad smell or maggots, goes to a vet first
- Veterinary-emergency authorization and responsibility for cost
- Senior / health-condition acknowledgment
- Photo and social-media consent (optional, default unchecked) — see [photo-release-and-consent](../creative-production-photo-video/photo-release-and-consent.md)

The trade-specific content of waivers and handling policies belongs to [02-pet-grooming](../../02-pet-grooming/); have a local attorney review release wording, because enforceability of liability waivers varies by state.

## Vaccination proof

Requirements are a patchwork. Rabies vaccination law is set at state level with local variation; summary tables are kept by the Animal Legal & Historical Center at Michigan State ([state rabies law table](https://www.animallaw.info/topic/table-rabies-vaccination-laws)). Some jurisdictions go further and put the duty on the facility: Colorado adopted rules requiring groomers, boarders and shelters to collect proof of vaccination before accepting animals ([KOAA News](https://www.koaa.com/colorado-culture/colorado-enacts-stricter-vaccination-rules-for-pets-entering-shelters-groomers-and-boarding-facilities)). Check your state agriculture or health department and your city/county code; your insurer may also require it.

Funnel implications:

- Say what you need *before* the visit, in the confirmation text, so no one is turned away at the door.
- Accept a phone photo upload or offer to call the vet for records.
- Decide your policy for puppies not yet fully vaccinated and for titer/medical exemptions, and publish it.

## The intake sequence

| When | Touch | Content |
|---|---|---|
| At booking | Confirmation text + email | Appointment details, policy line, intake link, what to bring |
| +24 hours if form incomplete | Nudge text | "Two minutes to finish Milo's profile: [link]" |
| 3-5 days before | Welcome message from the groomer | A face and a name, what the first visit is like, how long it takes, where to park |
| 48 hours before | Two-way confirmation ([reminders-and-confirmations.md](./reminders-and-confirmations.md)) | Plus "still need vaccine record" if missing |
| Day before, if unconfirmed or form missing | Personal call | New clients get a call, not just an automated text |
| Arrival | 5-minute consult | Confirm the look, quote the final price, flag matting ([consult-and-check-in](../sales-phone-scripts/consult-and-check-in.md)) |
| Pickup | Report card + rebook | See [first-visit-experience](../customer-experience-service-recovery/first-visit-experience.md) |

## The pre-visit photo: the cheapest quote tool

Ask every new client to text a photo of the dog. In thirty seconds you learn real size, coat length and condition — the three things that make a phone quote wrong. Reply with a firm range: "Thanks! For Milo it'll be $95-$110 depending on tangles; about 3 hours. We confirm the price when we see the coat. Is any mat wrapped round a leg, tail, ear or neck, or any sore, swelling or bad smell? If so, please see your vet first." That prevents the most damaging first-visit event, a surprise at checkout.

## New-client slot rules

- Book first visits into a designated slot (often first of the day) with extra time; unknown dogs run long.
- Take the new-client deposit.
- Limit the number of new clients per groomer per day so regulars are not delayed.
- For anxious or senior dogs and puppies, offer a short "meet and greet" or intro groom as the first step.

## Turning intake data into revenue

Each field should feed something:

| Field | Used for |
|---|---|
| Breed, coat type | Recommended interval for rebooking; breed-specific campaigns ([segmentation](../email-sms-marketing/segmentation.md)) |
| Date of birth | Birthday message; senior-care services at age 8+ |
| Last groom date | Set the first rebooking interval |
| Skin/allergy notes | Products to avoid; hypoallergenic add-on. Medicated products only on the pet's own vet's advice |
| Referral source | Thank the referrer; credit them only if they are a client, never a vet or clinic staff ([tracking-referrals](../referrals-word-of-mouth/tracking-referrals.md)) |
| Address | Mobile routing; neighbourhood-level marketing |
| Photo consent | Before/after content ([before-after-content](../creative-production-photo-video/before-after-content.md)) |

Keep fields clean and consistent ([data-hygiene-and-fields](../marketing-automation-crm/data-hygiene-and-fields.md)). Store only what you need and keep it in your booking system rather than paper; several US states have consumer privacy laws that can apply as you grow ([privacy-laws-by-state](../legal-compliance/privacy-laws-by-state.md)).

## How a groomer makes money with this

- Move your paper form online and send it automatically in the booking confirmation.
- Add the pre-visit photo request to your new-client reply; quote a firm range from it.
- Add "how did you hear about us" and a referral name field, and review the tallies monthly to see which marketing produces clients.
- Call every new client who has not confirmed or finished the form the day before. Hypothetical: 40 new clients a month at 15% no-show loses 6 first visits; getting to 5% saves 4 clients a month. At $365.50 of year-one revenue each, first visit included, that is about $1,460 from each month's saved clients, of which the owner keeps about $610 after groomer pay ([standard assumptions](../../05-lead-conversion/general/funnel-metrics-and-benchmarks/standard-assumptions.md)). Forty new clients a month is a large shop; scale it to yours.
- Use the breed and last-groom fields to propose the next appointment at pickup with a specific date.
