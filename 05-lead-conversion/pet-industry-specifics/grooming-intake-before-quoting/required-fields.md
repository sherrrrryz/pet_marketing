---
title: Required vs optional intake fields and why each changes price or time
domain: lead-conversion
layer: pet-industry-specifics
type: grooming-intake-before-quoting
angle: required-fields
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [fundamentals.md, progressive-intake-playbook.md, form-templates.md, ../grooming-price-ranges-that-convert/range-construction.md, ../breed-and-species-specific-leads/_overview.md, ../vaccination-requirements-as-barrier/_overview.md, ../mobile-groomer-lead-conversion/service-area-and-route-fit.md]
builds_on: [../../general/online-booking-flow/forms-and-fields.md, ../../general/lead-qualification-and-bad-fit/screening-questions.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Required vs optional intake fields

The general rule on form length is in Layer 1 ([forms and fields](../../general/online-booking-flow/forms-and-fields.md)). This file is the grooming-specific field list: every piece of information a groomer might collect, whether it is needed to quote, to book, or only before the visit, and the reason it changes price or time. Time effects are the author's working estimates for a mid-market salon `(unsourced estimate)`; replace them with your own timings.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Stage key

- **Q** = needed to quote a range (ask first)
- **B** = needed to book the slot (ask in the same conversation)
- **P** = needed before the visit (collect by form after booking)
- **V** = verified hands-on at check-in

## Tier 1: required to quote

| Field | Stage | Why it changes price or time | How to ask (owner language) |
|---|---|---|---|
| Breed or mix | Q | Places the dog in a coat group. Published menus price doodles and poodles separately from same-weight dogs: $88 vs $75 at 46–65 lb on one Texas menu ([Dawn's Almost Human](https://square.site/book/XK45DHVTSXMBX/dawn-s-almost-human-pet-)); $140+ under 30 lb on a New Jersey one ([Downtown Woody's](https://downtownwoodysgrooming.squarespace.com/services)) | "What kind of dog is she?" |
| Approximate weight | Q, V | Sets the size tier. Weight bands are the most common pricing axis on published lists; MoeGo lets a salon cap bookable weight and warn the client who exceeds it ([MoeGo help](https://help.moego.pet/en/articles/12642776-online-booking-questions-setting)) | "About how much does she weigh? A guess is fine." |
| Time since last professional groom | Q | Best single predictor of coat condition. A coat-type dog past 10–12 weeks usually needs extra brush-out time or a shorter cut `(unsourced estimate)` | "When was her last professional groom?" Offer choices: under 6 weeks, 6–12 weeks, over 3 months, never. |
| Service wanted | Q | Bath, bath and tidy, and full haircut are different price columns everywhere. Owners say "grooming" for all three | "Are you after a full haircut, or more of a bath and tidy-up?" |

## Tier 2: required to book

| Field | Stage | Why it changes price or time | How to ask |
|---|---|---|---|
| Owner name and mobile number | B | Nothing to do with price; without them the lead cannot be followed up. Fixed required fields in MoeGo and DaySmart Pet | "What's the best number to text the confirmation to?" |
| Pet name | B | Required in every product checked. Using it also raises warmth on the call | "And what's her name?" |
| Coat condition, self-reported or by photo | Q/B, V | Dematting is commonly billed by time: $15+ per 15 minutes at a Colorado Springs salon ([The Furologist](https://petitepooch.neocities.org/services)); $15–$30 per 15 minutes on an Illinois house-call listing ([Thumbtack](https://www.thumbtack.com/il/granite-city/dog-grooming/courtney-h-mobile-pet-stylist/service/388590917653807104)). Unreliable when self-reported; prefer a photo ([photo-request scripts](../photo-based-quoting/photo-request-scripts.md)) | "If you run a comb through behind her ears and under her legs, does it glide or catch?" |
| Handling and behavior (one question) | B, V | Adds handling time, a second person, a muzzle, or a decline. Several menus list a handling fee, for example $25 ([Dawn's Almost Human](https://square.site/book/XK45DHVTSXMBX/dawn-s-almost-human-pet-)) | "Anything she really dislikes, like nails, the dryer, or having her face handled? Has she ever nipped or bitten anyone?" |
| Age band (puppy, adult, senior) | B | Puppies get short introduction appointments, on a date their vet has cleared for shots; seniors need breaks and may not tolerate a full session. Changes the slot length more than the price | "How old is she?" |
| Zip code or neighborhood (mobile only) | Q | Decides whether you can serve them at all and on which route day. See [service area and route fit](../mobile-groomer-lead-conversion/service-area-and-route-fit.md) | "What's your zip code so I can check which day we're in your area?" |
| Number of pets | B | Doubles the slot; affects route time for mobile | "Is it just her, or do you have others?" |

## Tier 3: required before the visit, not before the booking

| Field | Stage | Why it matters | Note |
|---|---|---|---|
| Vaccination status and proof | B (ask if shots are up to date), P (proof) | A gate, not a price factor. MoeGo can require specific vaccines, expiry dates and a document upload; DaySmart Pet alerts staff when a required vaccine is out of date | Own type: [vaccination requirements as barrier](../vaccination-requirements-as-barrier/_overview.md). Rules vary by state and salon |
| Health conditions (skin, ears, seizures, heart, joints, allergies, recent surgery) | B (one question, before you offer a time), then P, V | Changes products, handling, and whether a full groom is safe; rarely changes the quote unless a medicated bath is added | Free-text plus checkboxes. Read before the visit: heart trouble, seizures, recent surgery or open sores need the vet's OK first |
| Vet name and phone | P | Needed in an emergency only | Optional system fields in MoeGo and DaySmart Pet |
| Emergency contact and authorized pick-up | P | Operational | MoeGo intake form default questions ([MoeGo help](https://help.moego.pet/en/articles/11116728-setting-up-your-intake-forms)) |
| Signed service agreement and matting release | P | Protects the price change at check-in. Groomer to Groomer advises a signed matted-pet release every time a matted pet is accepted ([The Matted Pet Matter, July 2019](https://www.groomertogroomer.com/the-matted-pet-matter/)) | Gingr can require a service-specific agreement before a reservation confirms ([Gingr](https://www.gingrapp.com/blog/5-ways-to-streamline-your-pet-care-client-intake-process-gingr)). Wording: [policy wording](../grooming-booking-policies-at-first-contact/policy-wording.md) |
| Card on file or deposit | P (or B for new clients) | No-show protection | See [deposit for new clients](../grooming-booking-policies-at-first-contact/deposit-for-new-clients.md) |
| Spayed or neutered, sex, birthday | P | Minor handling and marketing value (birthday offers) | Low friction, low urgency |

## Tier 4: optional, ask only if it earns its place

| Field | Value | Risk |
|---|---|---|
| Desired style and length, with an inspiration photo | Prevents the most common complaint (too short); a hand-scissored style costs more: one menu lists $115 for a 35–65 lb doodle hand-scissored against $88 clipped ([Dawn's Almost Human](https://square.site/book/XK45DHVTSXMBX/dawn-s-almost-human-pet-)) | Better asked by photo than by text field |
| Previous groomer and reason for leaving | Strong qualification signal. See [switcher leads](../switcher-leads/discovery-questions.md) | Feels intrusive on a form; ask in conversation |
| How they heard about you | Attribution. MoeGo can show this to new clients only | One dropdown at most |
| Preferred day, time, groomer, frequency | Scheduling and rebooking | Available as MoeGo system questions; fine after booking |
| Fleas or ticks seen recently | With the owner's OK, adds a bath and a flea comb-out; you also need a cleaning cycle | Owners rarely admit it; check at the door |
| Coat color | None for pricing | Drop it |
| Home address (salon clients) | None before the visit | Drop it from the pre-booking form |

## Field count by stage

- Stage Q: 4 fields (3 if service is obvious). Target: under one minute.
- Stage B: 5–7 more. Target: under two minutes, same conversation.
- Stage P: everything else, 10–15 fields, on a form the owner completes at home.

If your current web form asks more than about eight things before it shows a price or a time slot, it is doing stage P work at stage Q.

## How a groomer makes money with this

1. Print this table and mark each field on your current form Q, B, P or drop. Most forms lose five or more fields from the pre-booking step.
2. Add the missing price fields. Most forms ask for the vet's phone number but not "when was the last professional groom?".
3. Make coat type a picture choice, not a word choice, and lock weight and coat type for existing clients if your software allows it.
4. Put the matting release and service agreement in the post-booking form so the terms are signed before the dog arrives. It does not replace a clear yes on the day: show the mats and get that yes before you clip.
5. Feed the Tier 1 answers straight into your range table ([range construction](../grooming-price-ranges-that-convert/range-construction.md)).
