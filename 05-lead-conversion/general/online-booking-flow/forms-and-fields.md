---
title: Booking forms and fields — what to ask, when, and how
domain: lead-conversion
layer: general
type: online-booking-flow
angle: forms-and-fields
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [friction-audit.md, account-creation-and-guest-checkout.md, ../lead-qualification-and-bad-fit/screening-questions.md, ../booked-to-show-conversion/pre-visit-onboarding.md, ../../pet-industry-specifics/grooming-intake-before-quoting/required-fields.md, ../calling-texting-compliance/consent-language-templates.md]
builds_on: []
sourcing: mixed
last_updated: 2026-12-24
---

# Booking forms and fields — what to ask, when, and how

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## The rule

Before confirmation, ask only for what you need to **hold the right slot, groom safely (bites, health, age, vaccines) and reach the person**. Everything else is collected after the booking exists, when the customer has a reason to finish.

## What the research says

- **Field count.** Baymard's checkout benchmark finds the average US checkout shows about 23 form elements (about 15 actual fields) by default, while a well-designed one needs 12–14 elements (7–8 fields). 17% of abandoning shoppers cite a checkout that was too long or complicated ([Baymard Institute](https://baymard.com/lists/cart-abandonment-rate)). This is e-commerce, not appointments, but it is the largest body of usability testing on forms that take personal details.
- **Field type matters more than raw count.** A widely cited HubSpot analysis of about 40,000 landing pages (Dan Zarrella, around 2010) reported that conversion fell only slightly with more single-line fields but more with multiple text areas and multiple drop-downs. The original post is no longer online, and the study is old and correlational; treat it as direction only.
- **Mobile.** In Unbounce's 2024 dataset 83% of landing-page visits were on mobile and desktop still converted about 8% better ([Unbounce](https://unbounce.com/conversion-benchmark-report/)). Typing on a phone is the cost you are asking customers to pay.

No controlled study isolating "one more field" in a service booking flow was found. Do not quote a "each field costs X%" figure; it does not exist in a trustworthy form.

## Sort every field into one of four bins

| Bin | When asked | Test |
|---|---|---|
| A. Hold the slot | Before confirmation, required | Without it, would you book the wrong slot or be unable to contact them? |
| B. Qualify | Before confirmation, only if it changes price, duration or acceptance | Would the answer make you decline or change the slot? |
| C. Prepare | After confirmation, by text or email link | Needed before the visit, not before the booking |
| D. Nice to know | At the first visit, or never | Marketing curiosity |

### Generic service business

| Field | Bin |
|---|---|
| First name, mobile number | A |
| Email | A if confirmations go by email, otherwise C |
| Service and time | A (selected, not typed) |
| One qualifying question | B |
| Address | A for mobile and home services only; otherwise D |
| Last name, birthday, "how did you hear about us" | C or D |
| Full medical or intake questionnaire, document uploads | C |
| OK to follow up about this booking | Unticked box beside the mobile field: "It's OK to text me about this request." Save the yes and its date ([state laws](../calling-texting-compliance/state-laws.md)) |
| Marketing opt-in | Optional checkbox, unticked, wording per [consent language templates](../calling-texting-compliance/consent-language-templates.md) |

### Worked example: a grooming salon

The minimum that lets a groomer hold the right slot is: owner first name, mobile, dog's name, breed (or approximate size), and one coat-condition question. Add one safety question before the time is confirmed: "Any bites, health problems, or vaccines not up to date? How old is your dog?" Put one line beside it: "Hurt or unwell right now? Call your vet first." Any yes, or a puppy or senior, becomes a request that a person answers. That is six typed or tapped inputs plus service and time. Vaccination records, vet details, fuller behaviour history and the liability waiver go into a post-booking link. Read the answers before the visit, and do not groom without them: for a bite that broke skin, refer to a vet clinic that grooms; for an injury or health problem, get the vet's OK first. The full field-by-field reasoning for grooming is in [required fields](../../pet-industry-specifics/grooming-intake-before-quoting/required-fields.md) and the vaccine question in [vaccination requirements as barrier](../../pet-industry-specifics/vaccination-requirements-as-barrier/collecting-records-playbook.md); they are not repeated here.

## Field-level design rules

1. **Select, do not type.** Breed or size from a searchable list or three buttons beats a text box. Buttons beat drop-downs for five or fewer options.
2. **One column.** Side-by-side fields get skipped on phones.
3. **Right keyboard.** `type="tel"` for phone, `type="email"` for email. If your booking tool gets this wrong, report it to the vendor.
4. **Let autofill work.** Standard field names (name, email, tel, street-address) so the phone can fill them in one tap.
5. **Label above the field,** not inside it as placeholder text that disappears.
6. **Mark optional fields "optional"** and delete as many as you can instead.
7. **Explain any field that feels intrusive** in six words: "Mobile — for your appointment reminder".
8. **Validate gently.** Accept phone numbers with or without spaces and dashes. Never clear the form on an error.
9. **No CAPTCHA** on a booking form unless you have an actual spam problem; use the invisible kind if you do.
10. **Free-text "notes" box: one, optional, at the end.** People who want to explain will; nobody is forced to.

## Two patterns that let you ask more without losing people

**Progressive intake.** Confirm the booking with the bin-A fields and the safety question, then send a text: "You're booked for Tue 10:00. One quick form before your visit: [link]." The completed booking is the reward; the form is now part of preparing for something they already own. Chase incomplete forms in the reminder sequence ([confirmation and reminder sequence](../booked-to-show-conversion/confirmation-and-reminder-sequence.md)).

**Conditional questions.** Show a follow-up only when the first answer needs it: "Any matting or tangles?" → if yes, "Roughly how much?" with three picture options, and "Any around a leg, tail, ear or neck, or any sores, swelling, bad smell or maggots?" A yes to that shows "Please see your vet first" and no times. Most people see one question.

## Count it: before and after

| | Before | After |
|---|---|---|
| Required fields pre-confirmation | 16 | 6 |
| Text areas | 3 | 1 (optional) |
| Uploads | 1 (vaccine record) | 0 (moved to post-booking link) |
| Screens | 4 form screens | 1 |
| Typing time on a phone (timed) | about 4 min | about 45 s |

Illustrative effect (unsourced estimate): on 100 booking starts a month, completion moving from 40% to 52% is 12 extra bookings; at $85 that is $1,020 a month of first-visit revenue, and if 80% of those clients complete the post-booking form within a day you have lost no information, only moved it.

## What not to cut

- A working mobile number. It is the reminder channel and the rescue channel.
- The one question that changes the slot length. Booking a two-hour job into a one-hour slot costs more than a lost lead.
- The question on bites, health, age and vaccines, answered before a new pet's time is confirmed.
- Consent language where the law requires it for texts beyond the appointment itself ([TCPA and consent](../calling-texting-compliance/tcpa-and-consent.md)). This is not legal advice.

## How a groomer makes money with this

- Print your booking form, write A, B, C or D next to every field, and move every C and D out of the pre-booking flow today. Keep the question on bites, health, age and vaccines before the time is confirmed, and have a named person act on the answers.
- Replace typed breed and weight fields with a size picker and a searchable breed list.
- Build one post-booking form link and put it in the confirmation text.
- Re-time the form on your phone. The target is under one minute of typing for a new client.
