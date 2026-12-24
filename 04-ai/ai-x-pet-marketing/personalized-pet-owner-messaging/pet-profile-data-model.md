---
title: The pet profile data model that makes personalization possible
domain: ai
type: personalized-pet-owner-messaging
angle: pet-profile-data-model
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, playbook.md, breed-specific-content.md, mistakes-and-failure-modes.md, ../ai-pet-owner-behavior-data/_overview.md, ../../data-and-integrations/_overview.md, ../../ai-x-pet-grooming/ai-client-communication-and-records/_overview.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../../01-marketing/email-sms-marketing/segmentation.md, ../../../05-lead-conversion/pet-industry-specifics/grooming-intake-before-quoting/_overview.md, ../../../02-pet-grooming/service-menu/menu-architecture.md, ../../../02-pet-grooming/breed-coat-knowledge/coat-type-system.md, ../../../02-pet-grooming/cat-grooming/scripts-and-forms.md]
sourcing: mixed
last_updated: 2026-12-24
---

# The pet profile data model

Personalization fails on data long before it fails on copy. A model can write a lovely message about a Samoyed's undercoat, but only if the record says "Samoyed" and not "white fluffy, see notes". This file defines the fields, ranks them by revenue value, and gives the collection method and a cleanup prompt.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The model in one picture

Three linked records. Most grooming software already has them; the work is making the fields consistent.

```
HOUSEHOLD (one per paying client)
  owner_first, owner_last, mobile, email, zip
  consent_reminders (Y/N + date), consent_marketing_sms (Y/N + date + source), consent_email (Y/N)
  preferred_channel, preferred_days, quiet_notes
      |
      +-- PET (one per animal)
      |     identity, coat, life stage, behaviour, dates, status
      |
      +-- VISIT (one per appointment)
            date, services, add-ons, groomer, price, condition notes, next_booked (Y/N)
```

## The 24 pet fields, ranked

Tier 1 fields drive the triggers in this folder. Fill them for every active pet. Tier 2 improves copy. Tier 3 is useful only if you already capture it.

| # | Field | Allowed values (keep it a pick-list) | Used for | Tier |
|---|---|---|---|---|
| 1 | pet_name | text, as the owner spells it | every message | 1 |
| 2 | species | dog, cat, other | routing | 1 |
| 3 | breed_primary | pick-list | breed content | 1 |
| 4 | breed_mix | text ("goldendoodle", "lab x") | breed content | 2 |
| 5 | coat_group | clip-curly, clip-silky, double-heavy, double-medium, smooth-short, hairless, wire, corded-specialty, cat-long, cat-short | almost every trigger | 1 |
| 6 | target_interval_weeks | 3 to 16 | rebooking, content timing | 1 |
| 7 | birth_date or birth_month | date or month | birthday | 1 |
| 8 | date_is_estimate | Y/N | wording of birthday message | 2 |
| 9 | gotcha_date | date or month | adoption-day message | 1 (if no birthday) |
| 10 | size_band | under 15 lb, 15-40, 40-70, 70+ | senior age, pricing copy | 2 |
| 11 | status | active, moved, deceased, do-not-contact | suppression | 1 |
| 12 | usual_groomer | staff name | sign-off, slot offer | 1 |
| 13 | usual_style | text ("teddy 1 inch, clean feet") | copy detail | 2 |
| 14 | skin_or_coat_flags | dry, sensitive, allergies, hot spots seen, shedding-heavy | product and add-on fit | 2 |
| 15 | behaviour_flags | dryer-averse, nail-anxious, senior-comfort, muzzle, great-with-everything | tone, service fit | 2 |
| 16 | matting_history | never, once, repeat | interval nudges | 2 |
| 17 | last_add_ons | list | upsell fit | 2 |
| 18 | lifestyle | swims, hikes, daycare, mostly indoor | weather triggers | 2 |
| 19 | vaccination_expiry | date | reminder (transactional) | 2 |
| 20 | photo_consent | Y/N + date | using the pet's photo | 2 |
| 21 | spayed_neutered | Y/N | rarely useful in messaging | 3 |
| 22 | weight_lb | number | size band if missing | 3 |
| 23 | vet_name | text | health-note wording | 3 |
| 24 | nickname | text | only if the owner uses it | 3 |

Derived fields (calculate, do not type): age_years, life_stage (puppy under 12 months, adult, senior), weeks_since_last_groom, weeks_overdue, visits_last_12_months, average_ticket.

Senior is not one age. AAHA defines the senior stage as the last quarter of a dog's expected lifespan, which depends on size and breed ([AAHA](https://www.aaha.org/resources/life-stage-canine-2019/canine-life-stage-definitions/)). A workable shop rule (unsourced estimate): senior from age 10 for dogs under 40 lb, age 8 for 40 to 70 lb, age 6 to 7 for giant breeds.

## Why coat_group beats breed

There are about 200 AKC breeds and endless mixes, but only about ten grooming realities. A message library keyed on breed needs hundreds of variants; one keyed on coat group needs ten, with the breed name dropped in as a merge field. Map every pet to a coat group once. The mapping table is in [breed-specific-content.md](breed-specific-content.md).

## Where the data comes from

| Source | Fields it fills | Effort |
|---|---|---|
| Existing software export | name, breed, birthday (often blank), visit history | 15 minutes |
| AI cleanup of the export | coat_group, interval, flags from free-text notes | 1 to 2 hours including review |
| New-client intake form | everything in tier 1, consent | 30 minutes to rebuild the form once |
| Check-in question for existing clients | birthday month, gotcha day, lifestyle | 20 seconds per client, done over one groom cycle |
| One "help us spoil them" text or email (it leads to offers, so opted-in clients only) | birthday, gotcha day | one send, expect 20% to 35% reply (unsourced estimate) |
| Groomer's post-groom note | condition, flags, usual style | 30 seconds per dog, voice-dictated |

The check-in question that works: "Quick one for our records: when's Milo's birthday, or the day you brought him home? We like to do a little something." Almost nobody refuses, and it reads as care rather than data collection.

Intake form additions:

- Pet's birthday (month and day, year if you know it) or adoption day
- "Is that date a best guess?" (yes / no)
- "Does your pet swim, hike or go to daycare regularly?" (tick boxes)
- The "Offers and news" texting box, unticked, worded as in the [compliance checklist](../../risks-and-compliance/compliance-checklist.md)
- "May we share photos of [pet name] on our social pages?" (unticked box)

Keep reminder consent and marketing consent as two separate fields with a date. Why: [tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).

## AI cleanup prompt (export to structured fields)

Remove phone numbers, emails, street addresses and last names from the file before pasting it into a consumer chatbot; the model does not need them. Scan the note text too; names and phone numbers hide there. Keep a pet ID column so you can join the output back. See [privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md).

```
You are helping a dog grooming salon clean its pet records.
I will paste rows with: pet_id, pet_name, breed_as_typed, weight, birth_date, last 3 groomer notes.

For each row return one CSV line with exactly these columns:
pet_id, breed_primary, breed_mix, coat_group, target_interval_weeks, size_band,
skin_or_coat_flags, behaviour_flags, matting_history, lifestyle, birthday_month, confidence, needs_human_review

Rules:
- coat_group must be one of: clip-curly, clip-silky, double-heavy, double-medium,
  smooth-short, hairless, wire, corded-specialty, cat-long, cat-short.
- target_interval_weeks: clip-curly 4-6, clip-silky 4-8, double-heavy 6-10, double-medium 6-12,
  smooth-short 6-12, hairless 4-6, wire 6-10, cat-long 6-12, cat-short 8-16.
  For corded-specialty leave it blank and set needs_human_review to Y. Pick the low end if notes mention matting.
- Only fill a flag if the notes clearly support it. Never infer a medical condition.
  If notes mention a lump, redness, ear smell or similar, put "vet-note-on-file" in skin_or_coat_flags and nothing more.
- If breed_as_typed is vague ("mix", "white fluffy") set breed_primary to UNKNOWN,
  guess nothing, and set needs_human_review to Y.
- confidence is high, medium or low.
- Output CSV only, no commentary.
```

Then check every row marked low confidence or needs_human_review, plus a random 10% of the rest. In a 900-pet salon expect 80 to 150 rows to review (unsourced estimate), about an hour with the groomers in the room. Language models do misread notes; a wrong coat group sends a de-shed offer to a poodle, which looks careless. This review step is not optional.

## Data hygiene rules

1. **Status first.** Any staff member who learns a pet has died sets status to deceased that day. Every marketing automation filters, at the moment of sending, on status = active, marketing consent = Y and no opt-out since; a STOP sets consent to N for every pet on that number. Other reasons to hold messages (wrong number, open complaint, released client) are in the [suppression list](../../risks-and-compliance/deceased-pet-and-suppression-list.md). This is the single most important rule in the folder; see [mistakes-and-failure-modes.md](mistakes-and-failure-modes.md).
2. **Pick-lists, not free text,** for breed, coat group and flags. Free text is for the groomer's note only.
3. **One pet, one record.** Merge duplicates ("Bella", "Bella R.", "Bela") before any send.
4. **Multi-pet households get one message, not three.** Keep a household-level cap.
5. **Dates carry an estimate flag.** A rescue with an unknown birthday gets a gotcha-day message instead.
6. **Review quarterly.** Sort by last visit; anything over 18 months moves to a lapsed list and out of birthday sends.

## Minimum viable version

A solo groomer with 180 pets does not need 24 fields. Six are enough: pet_name, coat_group, target_interval_weeks, birth or gotcha month, status, consent_marketing_sms. A Google Sheet with those six columns plus the phone number runs everything in [playbook.md](playbook.md).

## Worked example: what completeness is worth

3-groomer salon, 900 active pets, about $78 average ticket.

| Field completeness | Pets reachable by trigger | Example trigger | Messages a year |
|---|---|---|---|
| Birthday known for 25% (typical before cleanup, unsourced estimate) | 225 | birthday | 225 |
| Birthday or gotcha month known for 70% after one cycle of asking | 630 | birthday | 630 |
| Coat group known for 100% | 900 | two seasonal sends | 1,800 |

At a 7% booking-or-upgrade response and about $30 of incremental value per response (unsourced estimates), going from 225 to 630 birthday messages is worth about $850 a year in sales (about $380 kept in a commission salon), and the seasonal sends are worth far more because they reach everyone. Every other file here depends on this data.

Use the categories in the [coat type system](../../../02-pet-grooming/breed-coat-knowledge/coat-type-system.md) for the coat field; cats need extra fields, listed in [cat scripts and forms](../../../02-pet-grooming/cat-grooming/scripts-and-forms.md).

## How a groomer makes money with this

- Today: add the birthday or gotcha-day question and the two consent tick-boxes to the intake form.
- This week: export pets seen in the last 12 months, strip contact details, run the cleanup prompt, and review flagged rows with the groomers.
- For the next 8 weeks: ask the check-in question to every existing client who lacks a date. Put a sticky note on the register that says "Birthday?".
- Add a "deceased / moved" status and train every staff member to set it immediately.
- Then go to [playbook.md](playbook.md) to turn the fields into triggers. The data is worth nothing until a message uses it.
