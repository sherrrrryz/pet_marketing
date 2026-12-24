---
title: New-client intake and vaccine capture with an AI assistant
domain: ai
type: ai-booking-and-scheduling
angle: new-client-intake-and-vaccine-capture
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, smart-online-booking.md, prompts-and-templates.md, appointment-duration-estimation.md, duration-analysis-worked-example.md, ../computer-vision-coat-breed-style/coat-and-matting-assessment.md, ../grooming-software-ai-features/what-is-missing-product-gaps.md, ../../no-code-workflows/vaccine-expiry-reminder.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../../01-marketing/booking-funnel/new-client-intake.md, ../../../02-pet-grooming/client-policies-forms/vaccination-policy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# New-client intake and vaccine capture

Which questions to ask is settled elsewhere: the eight that change the booking are in [smart online booking](smart-online-booking.md), and the full form is in [new client intake](../../../01-marketing/booking-funnel/new-client-intake.md). This file starts when the answers arrive. It covers two jobs a general assistant does well with a person checking: sorting requests by photo and answers, and reading vaccine certificates.

As of Dec 2026 no grooming-first platform was found doing either automatically ([product gaps](../grooming-software-ai-features/what-is-missing-product-gaps.md)).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The flow

| Step | Who | When |
|---|---|---|
| 1. Client requests a visit, answers the questions, uploads photos and certificate | Client | Any time; request mode, not instant booking |
| 2. Assistant sorts requests and flags unknowns | Assistant | Twice a day, 5 minutes |
| 3. Person reads the flags, picks service and minutes, confirms or calls | You | Same sitting |
| 4. Assistant reads certificates into a table | Assistant | Weekly batch, or daily for visits inside 48 hours |
| 5. Person checks each date against the image and types it into the pet record | You | Same sitting |
| 6. Anything missing is chased | Text or call | At booking, then 48 hours before |

## Job 1: photo and answers triage

### Ask for the right photos

> "Two quick photos help us book enough time: one of [PET] standing, from the side, and one close-up with the hair parted behind an ear. Taken today is best. No judgment, we just want the time to be right. If [PET] is hurt or unwell, has sore, swollen or smelly skin, or has a mat tight round a leg, tail, ear or neck, please call your vet now, don't wait for us."

The second photo matters more. Mats sit under a fluffy top coat, so a side view of a doodle can look fine when the coat is felted at the skin.

### The prompt

```
You help a dog groomer sort new-client requests. You give a second opinion to
the person who approves the booking. You never quote a price or talk to the
client.

My rules:
- Standard new-client slots: [small smooth 60 / small coated 90 / medium
  coated 120 / large or doodle 180] minutes.
- CALL FIRST if: a puppy; vaccines missing, out of date or not stated; any
  safety answer missing; last professional groom over [12] weeks on a coated breed;
  owner says matted or "not sure"; any bite history; age [10]+ or a health
  issue; weight within 10 lb of my [80] lb limit; photo and answers disagree.
- VET FIRST, no slot, listed at the top, if: the pet is hurt or ill now; a new
  lump, a limp or not eating; sores, swelling, a bad smell or maggots; or a mat tight
  round a leg, tail, ear or neck.

For each request return one row:
Pet | Stated breed and weight | What the photos show (coat length, visible
tangles, anything hiding the coat) | What the photos CANNOT show | Disagreements
| Suggested slot | VET FIRST, CONFIRM or CALL FIRST | One question to ask the owner

Do not say a dog is "not matted". Say "no matting visible in this photo".
Do not name skin conditions. If a photo is dark, blurred or old, say so and
choose CALL FIRST. If an answer is missing, write "not given".
[PASTE ANSWERS WITHOUT NAMES, PHONES OR ADDRESSES; ATTACH PHOTOS]
```

Use the pet's name only; leave out the owner's name, phone and address. The text-only version is prompt 4 in [prompts and templates](prompts-and-templates.md).

### Limits

- **Use it to catch, not to clear.** "Call first" from the assistant is useful. "Looks fine" is not evidence; the owner's last-groom date outranks the photo.
- **Vet first, no clipping,** if a photo or answer suggests a mat circling a leg, tail, ear or neck, or open sores, swelling, a bad smell or maggots.
- **Never forward its output to the client.** The person confirming gives a range that depends on coat condition at check-in.
- **Score it.** For the first 20 dogs, write the assistant's suggested slot next to the actual minutes. If it misses more than 1 in 5 by over 30 minutes, tighten the rules or stop using photos. More on what vision models can see: [coat and matting assessment](../computer-vision-coat-breed-style/coat-and-matting-assessment.md).

### The call-first script

> "Hi, it's [NAME] at [BUSINESS]. I'm looking at [PET]'s request and want to book enough time. First, is [PET] hurt or unwell, or is any mat tight round a leg, tail, ear or neck, or any skin sore, swollen or smelly? If so, please call your vet now and we'll book once they're happy. ... Any bites or snapping, health problems or medicines? How old is [PET], and are vaccines up to date? ... When you run a comb from the skin out behind the ears and under the legs, does it go through? ... [Only if every answer is clear:] Thanks. I'll book [150] minutes. The range is [$X to $Y], and I'll confirm it with you at drop-off before I start."

## Job 2: reading vaccine certificates

### What to look for

The standard US rabies form (NASPHV Form 51) carries the owner's name and address, the pet, the tag number, the date vaccinated, the vaccine product and lot number, the next-due date and the veterinarian ([Oregon Health Authority copy](https://www.oregon.gov:443/oha/PH/DISEASESCONDITIONS/COMMUNICABLEDISEASE/VETERINARIANS/Documents/nasphv_fillable.pdf), read through a search summary). Clinics also issue their own layouts, invoices and app screenshots. Decide whether you accept those before the first argument at the door.

Three traps:

1. **Date given is not the expiry.** Vaccines run for one or three years. Record the due date printed by the vet; never work it out.
2. **A brand-new first shot.** CDC says an animal is considered immunized 28 days after its first rabies vaccination ([CDC](https://cdc.gov/rabies/hcp/veterinarians/)). Your policy should say whether puppies wait.
3. **Right paper, wrong pet.** Multi-dog homes upload the sibling's certificate.

### The batch prompt

First crop or cover the owner's name, address and phone on each image, and check that training is turned off in the account. Then attach up to ten images, named by booking ("Milo-Jan14").

```
These are pet vaccination records. For each file return one table row:
File name | Pet name on document | Species and breed on document | Vaccine |
Date given | Expiry or next-due date EXACTLY as printed | Clinic or vet name |
Document type (rabies certificate / clinic summary / invoice / reminder / other)
| Flags

Rules:
- Copy dates character for character. Never calculate, convert or guess a date.
- One row per vaccine. If a field is unclear write UNREADABLE; if it is not on
  the document write NOT SHOWN.
- Flag: pet name differs from the file name; only a date given is shown; due
  date before [TODAY'S DATE]; due date before the visit date in this list:
  [PET - VISIT DATE]; document appears cropped or edited.
- Do not output the owner's address or phone number.
- Do not tell me whether the pet is protected or legal.
```

### Then the person's part

Open each image beside the table and compare pet name and due date. Type the date in only after looking. About 30 seconds each. An assistant can misread a 3 as an 8 with complete confidence, and this is the record you would produce after a bite.

Store the image on the pet's record, and delete it from the assistant chat ([privacy and client data](../../risks-and-compliance/privacy-and-client-data.md)). Renewals are handled by the [vaccine expiry workflow](../../no-code-workflows/vaccine-expiry-reminder.md).

### Messages

At booking, nothing uploaded:

> "Thanks for booking [PET] with [SALON] for [DAY]. We need a photo of the current rabies certificate before the visit. You can reply here with it, or ask your vet to email it to [EMAIL]. Any bites, health problems or recent changes we should know about? We'll confirm once we have both. If [PET] is hurt or unwell, please call your vet now."

48 hours before:

> "Hi [NAME], it's [SALON]. We still need [PET]'s rabies certificate for [DAY] at [TIME]. Can you send a photo by [TIME] tomorrow? If it's hard to find, your vet's office can usually email it the same day. We can't go ahead until we've seen it. Any change in health, or any bite, since you booked? If [PET] is unwell, please call your vet and let us know; there's no charge."

Mismatch or expired (call rather than text if the visit is tomorrow):

> "Thanks for sending this. The record shows [Bella], due [DATE], and we have [Milo] booked. Could you send Milo's?"

What you require and what happens when it is missing is a policy decision that depends on state, county and insurer: see the [vaccination policy template](../../../02-pet-grooming/client-policies-forms/vaccination-policy.md) and check locally.

## By business type

| Type | Adjust |
|---|---|
| Home-based | Do both jobs in one 10-minute evening sitting |
| Mobile | Certificate and photos before the route is fixed. Arriving to a dog you cannot groom wastes the slot and the drive |
| Salon | One named person owns the queue; a second checks 1 in 10 dates |
| Multi-location | One rule sheet for all sites; compare "call first" and wrong-slot rates by site |

## What it is worth

Assumptions (unsourced estimates): a mobile groomer takes 8 new clients a month. One a month is lost at the door because the record is missing or the dog needs twice the time. Catching it 48 hours earlier lets the slot be fixed or refilled: 12 slots a year x $109 = **$1,308**. A salon losing two a month at $34 saves $816 a year. Reading certificates by hand is cheap at this volume, so below about five new clients a week the triage is the part worth doing.

## How a groomer makes money with this

1. **Add the behind-the-ear photo to your request form this week.** It costs nothing and prevents the worst first visits.
2. **Switch new clients to request mode** and run the triage prompt twice a day.
3. **Chase certificates at booking and at 48 hours,** never at the door.
4. **Log suggested against actual minutes for 20 dogs,** then feed the misses into your [duration table](appointment-duration-estimation.md).
