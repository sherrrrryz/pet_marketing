---
title: Grooming intake form templates — quote request, new-client form, check-in sheet
domain: lead-conversion
layer: pet-industry-specifics
type: grooming-intake-before-quoting
angle: form-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [required-fields.md, progressive-intake-playbook.md, intake-by-channel.md, ../grooming-booking-policies-at-first-contact/policy-wording.md, ../vaccination-requirements-as-barrier/collecting-records-playbook.md, ../grooming-price-ranges-that-convert/final-price-at-check-in.md, ../grooming-software-lead-capture/online-booking-setup.md]
builds_on: [../../general/online-booking-flow/forms-and-fields.md, ../../general/lead-qualification-and-bad-fit/screening-questions.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Form templates

Three forms, one per stage. General form design (labels, mobile layout, error handling) is Layer 1: [forms and fields](../../general/online-booking-flow/forms-and-fields.md). The field choices here follow [required fields](required-fields.md). Wording is the author's; adapt names and prices. Legal text (releases, deposit terms) should be reviewed for your state; this is not legal advice.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Template 1: quote or booking request (stage 1–2)

Goal: a price range and a held slot. Six inputs, about 45 seconds on a phone.

```
GET A PRICE FOR YOUR DOG
(Hurt or unwell? Please call your vet now. Don't wait for us.)

1. Breed or mix *            [ text, e.g. "mini goldendoodle" ]

2. Size *                    ( ) Under 15 lb   ( ) 15–30 lb   ( ) 31–50 lb
                             ( ) 51–80 lb      ( ) Over 80 lb  ( ) Not sure

3. Last professional groom * ( ) Within 6 weeks   ( ) 6–12 weeks ago
                             ( ) Over 3 months    ( ) Never / puppy

4. What would you like? *    ( ) Full haircut   ( ) Bath & tidy   ( ) Bath only
                             ( ) Not sure, please advise

5. Photo (optional, helps us price accurately)   [ upload ]
   Side-on, standing, taken this week.

      --> [ SHOW MY PRICE RANGE ]

Your range: $140–$180 for a full groom.
Includes bath, blow-dry, haircut, nails and ears. We confirm the exact
price with you at drop-off, before we start.

6. Hold a time: your name *, mobile number *, dog's name *
   Preferred days  [ ] Mon [ ] Tue [ ] Wed [ ] Thu [ ] Fri [ ] Sat

      --> [ REQUEST MY APPOINTMENT ]

We text you within 1 business hour with a few health questions,
then times.
By submitting you agree to receive texts about this appointment.
```

Notes:

- Do not confirm a time until the owner has answered on bites, health, age and vaccines ([wording](intake-by-channel.md)). If the tool books instantly, make those four questions required on this form.
- If your tool cannot calculate a range on screen, replace the result box with "We text your price range within 1 business hour" and keep the contact fields. The one-hour lines on this form are public promises, set looser than your own target of 15 minutes with a front desk. If you groom alone, write "within 2 hours".
- The last line covers appointment texts only. Promotional texting needs its own consent wording: [consent language templates](../../general/calling-texting-compliance/consent-language-templates.md).
- In MoeGo, items 1–2 map to the fixed breed field and the optional weight question; coat type can be shown with reference images; item 3 must be built as a custom dropdown, whose answer is saved to pet notes ([MoeGo help](https://help.moego.pet/en/articles/12642776-online-booking-questions-setting)).

## Template 2: new-client form (stage 3, sent after booking)

Goal: everything the salon needs before the dog arrives. Sent by text link with the confirmation. About three minutes.

**Read every form before the visit.** Heart condition, seizures, recent surgery or injury, or open sores: call the owner and get their vet's OK first. A bite that broke skin: do not groom; refer to a vet clinic that grooms ([red-flag list](../grooming-lead-qualification-and-declines/red-flag-list.md)).

```
WELCOME! A FEW DETAILS ABOUT [DOG NAME] BEFORE [DAY]
(Hurt or unwell now? Please call your vet, then let us know.)

YOU
- Name *, mobile *, email
- Emergency contact (name, phone) *
- Anyone else allowed to pick up?

YOUR DOG
- Name *, breed *, birthday or age *, sex, spayed/neutered
- Weight at last vet visit
- Vet clinic name and phone *

HEALTH (tick any that apply) *
[ ] Skin problems or allergies   [ ] Ear infections   [ ] Hip, back or joint pain
[ ] Heart condition              [ ] Seizures          [ ] Recent surgery or injury
[ ] Lumps or warts to avoid      [ ] Hearing or sight loss   [ ] None
Details: ____________

BEHAVIOR (tick any that apply) *
[ ] Nervous with nail trims      [ ] Dislikes the dryer    [ ] Sensitive about face or feet
[ ] Anxious away from you        [ ] Reactive to other dogs
[ ] Has snapped at or bitten anyone   [ ] None of these
Details: ____________

COAT
- How often is the coat brushed at home?  ( ) Daily ( ) Weekly ( ) Rarely
- Any tangles or mats you know of?  ( ) No ( ) A few ( ) Yes, quite a lot ( ) Not sure
- Any sores, swelling, bad smell, or a mat circling a leg, tail, ear or neck?
  ( ) No ( ) Yes: please see your vet first, and tell us
- The look you want: upload a photo or describe it

VACCINES *
- Rabies expiry date  [ date ]   Upload record  [ file ]
  (other vaccines as your salon requires)

AGREEMENTS *
[ ] I accept the grooming policies: free to cancel up to __ hours before,
    then half the price of the visit (first time waived); late pick-up
    $__. (Quebec: no fixed fees)
[ ] Price: I understand my quote is a range and the exact price is confirmed
    with me at drop-off, based on coat condition, size and behavior.
[ ] Matting: if the coat is matted, the groomer will show me and offer
    options (extra brushing time at $__ per 15 minutes, or a shorter cut).
    Nothing is cut shorter or charged extra without my OK.
[ ] Photos: you may photograph my dog for records and social media. ( ) Yes ( ) Records only

Signature ____________   Date ______
```

Notes:

- The health and behavior lists use "tick any that apply" with a "none" box so owners must respond; a blank free-text box gets skipped.
- Vaccine requirements differ by state and by salon; see [state and salon rules](../vaccination-requirements-as-barrier/state-and-salon-rules.md).
- MoeGo's default intake form already contains most of these as show-or-hide questions: address, referral source, emergency contact, authorized pick-up, service agreement, card submission, and pet weight, coat type, behavior, vet details, vaccine and document, pet image, health issues ([MoeGo help](https://help.moego.pet/en/articles/11116728-setting-up-your-intake-forms)). DaySmart Pet stores grooming difficulty, coat length and texture, personality and medical conditions on the pet record ([DaySmart Pet](https://help.daysmartpet.com/en/articles/9312213-quick-start-guide-for-daysmart-pet)). Gingr can require a grooming-specific agreement before a reservation confirms ([Gingr](https://www.gingrapp.com/blog/5-ways-to-streamline-your-pet-care-client-intake-process-gingr)).
- Policy wording belongs to [policy wording](../grooming-booking-policies-at-first-contact/policy-wording.md); keep the form's version to one line each and link to the full text.

## Template 3: check-in sheet (stage 4, filled by the groomer with the owner present)

Goal: verify the intake answers, set the final price, and capture the owner's agreement. Open sores, swelling, a bad smell, maggots, a mat circling a leg, tail, ear or neck, limping, hard breathing or a pet that seems unwell: do not groom; send them to a vet. Paper, tablet, or a note in the appointment.

```
CHECK-IN: [DOG]  [DATE]  Groomer: ______

Quoted range: $____ to $____

HANDS-ON (2 minutes, owner watching)
Size / weight tier:      as quoted / different: ______
Comb to skin: ears __  armpits __  legs __  tail __  body __   (G = glides, C = catches, M = matted to skin)
Skin, lumps, sores, fleas:  ______
Any change in health, or any bite, since we spoke?  ______
STOP, VET FIRST, NO CLIPPING: open sores, swelling, bad smell, maggots, a mat circling
a leg, tail, ear or neck, limping, hard breathing, or a pet that seems unwell
Nails / ears / eyes:        ______
On the table:  calm / wiggly / fearful / needs second handler

STYLE AGREED
Body length: ____   Legs: ____   Face: ____   Ears: ____   Tail: ____
Reference photo shown: yes / no

PRICE CONFIRMED
Base: $____   Extra brushing: __ x 15 min at $__ = $____   Other: $____
TODAY'S PRICE: $____      If more is needed we call and wait for your YES: (___) ___-____

Pick-up time: ____      Owner initials: ____
```

Notes:

- The comb grid is the important part. Groomer to Groomer advises that the comb should reach the skin and suggests letting the owner try it themselves ([The Matted Pet Matter, July 2019](https://www.groomertogroomer.com/the-matted-pet-matter/)).
- How to say the price at this moment is in [final price at check-in](../grooming-price-ranges-that-convert/final-price-at-check-in.md).
- Copy the verified weight tier, coat notes and final time into the pet record; they make visit two an exact quote.

## Template 4: the send-out texts

After booking (only once the bite, health, age and vaccine answers are clear):

> "You're booked: [Dog], [day] [time] at [salon]. Please fill in this 3-minute new-client form before [deadline day] so drop-off takes 2 minutes: [link]. Any change in health, or any bite, before then? Please tell us. If [Dog] is unwell, call your vet."

Reminder, 48 hours before, form not done:

> "Looking forward to meeting [Dog] on [day]! Please fill in the short health form today: [link], and text me a photo of the rabies certificate. Any heart trouble, seizures, recent surgery or past bites? Tell me now so we can plan. If [Dog] is unwell, please call your vet and let me know."

## How a groomer makes money with this

1. Build Template 1 as your website's "Get a price" button target. It replaces the long form that currently asks for the vet's address before giving any information.
2. Build Template 2 in your grooming software's intake-form tool, or in any form builder, and attach the link to your booking confirmation text.
3. Print 50 check-in sheets or build it as an appointment note template; use it for every new dog for a month.
4. Count how many check-ins end with a price outside the quoted range. If it is more than roughly 1 in 7 `(unsourced estimate)`, your stage 1 questions or your ranges need adjusting ([range construction](../grooming-price-ranges-that-convert/range-construction.md)).
