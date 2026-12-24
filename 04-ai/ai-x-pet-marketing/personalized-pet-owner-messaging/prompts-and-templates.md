---
title: Prompts and templates for personalized pet-owner messages
domain: ai
type: personalized-pet-owner-messaging
angle: prompts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, tone-for-pet-parents.md, breed-specific-content.md, birthday-and-gotcha-day.md, seasonal-and-weather-triggers.md, ../ai-rebooking-and-winback/message-templates.md, ../../prompt-library/_overview.md, ../../ai-x-marketing/generative-copywriting/_overview.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../../03-pet-marketing/reminders-email-sms-winback/rebook-nudge-templates.md, ../../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/_overview.md, ../../../06-skills/email-and-sms/]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Prompts and templates

Seven prompts that cover the whole job, then a merge-field reference and a starter set of finished templates. The prompts work in any current general-purpose assistant (ChatGPT, Claude, Gemini). The broader collection is in [prompt-library](../../prompt-library/_overview.md); rebooking and win-back wording is in [ai-rebooking-and-winback/message-templates.md](../ai-rebooking-and-winback/message-templates.md).

Two standing rules:

- **Keep client contact details out of consumer chatbots.** The model needs pet name, coat group, age and visit history. It does not need phone numbers, emails, surnames or addresses. See [privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md).
- **Do arithmetic outside the model.** Ages, weeks since last groom and suggested dates are calculated in the spreadsheet or the software and passed in as values.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Prompt 1: build the voice card

```
I run [shop name], a [salon / mobile / home-based] dog grooming business in [city].
Below are 8 text messages I wrote to clients myself, and 3 marketing messages I dislike.

Write a voice card I can paste into future requests. Include:
- 3 sentences describing how we sound
- sentence-length and message-length limits
- 10 words or phrases we use
- 15 words or phrases we never use
- how we open and how we sign off
- 3 of my own messages as reference examples (pick the best three)
Keep it under 200 words. Do not add traits that are not visible in my messages.

MESSAGES I WROTE:
[paste, client names and numbers removed]
MESSAGES I DISLIKE:
[paste]
```

## Prompt 2: template variant generator

```
[paste VOICE CARD]

Write 6 versions of a [text / email] for this trigger.

TRIGGER: [e.g. spring de-shed, 3 weeks before peak shedding]
SEGMENT: coat group [double-heavy]; life stage [adult]
APPROVED FACTS (use only these, add no others):
- [the undercoat releases in spring and fall]
- [a de-shed blow-out removes most loose undercoat in one visit]
OFFER OR ASK: [book a de-shed package; two open weeks: Mar 9, Mar 16]
MERGE FIELDS AVAILABLE: {{owner_first}} {{pet_name}} {{breed}} {{groomer}} {{interval_weeks}} {{slot_1}} {{slot_2}}

Rules:
- If it invites a booking, ask "Any health change or bite since last time?"
- Text: under 280 characters before the opt-out line. Email: under 110 words plus a subject line under 45 characters,
  ending with [POSTAL ADDRESS] and [UNSUBSCRIBE LINK].
- Use {{pet_name}} once or twice. Use {{breed}} at most once, and write the sentence so it still reads
  correctly if {{breed}} is blank.
- One specific observation, one ask. End with a question the client can answer with yes or a time.
- No health claims, no blame, no fake urgency.
- Name the shop in every text. End each text with: Reply STOP to opt out.
- Make the 6 versions different in opening and angle, not just word swaps.
- 2 versions in "plain" register, 3 "warm", 1 "playful".
```

## Prompt 3: QA checker

Run every draft through this before it enters the library. A second model (or a fresh chat) catches more than the one that wrote it.

```
You are reviewing marketing messages for a dog groomer before they are sent to clients.
For each message below, answer in a table with columns:
message #, pass/fail, problem, suggested fix.

Fail a message if it:
1. states or implies a medical fact, diagnosis, prevention or treatment
2. blames the owner (matting, lateness, brushing)
3. contains urgency that is not a verifiable fact
4. would read wrongly if a merge field were blank, or if the pet's name were 2 letters or 25 letters
5. could hurt if the pet were elderly, ill or recently deceased
6. uses more than one exclamation mark or more than one emoji
7. is a text over 300 characters, or lacks the business name or the opt-out line; or is an email
   without a postal address and unsubscribe link
8. mentions a detail the client might not expect us to know or use
9. contains a fact that is not in the APPROVED FACTS list below
10. sounds like an advertisement rather than a person
11. offers a visit, a time or a booking link without asking "Any health change or bite since last time?"

APPROVED FACTS: [paste]
MESSAGES: [paste]
```

## Prompt 4: batch writer for a small segment

For the rare case where a short personal line per pet is worth it, such as a 30-dog "we miss you" list or a senior check-in. The output is a draft for the groomer to read, not an auto-send.

```
[paste VOICE CARD]

Below is a CSV: pet_id, pet_name, breed, coat_group, age_years, weeks_since_last_groom,
usual_groomer, last_groomer_note, tone.
For each row write ONE text under 260 characters that:
- opens with the owner greeting placeholder {{owner_first}}
- includes one detail drawn only from that row
- asks to book, offering {{slot_1}} or {{slot_2}}
- asks "Any health change or bite since last time?"
- matches the row's tone (plain / warm / playful)
- names [Shop] and ends with "Reply STOP to opt out" (not counted in the 260)
Apart from that question, never mention health, weight, behaviour problems or anything negative from the note.
If the note contains nothing usable, write a simple friendly message with no detail.
Return CSV: pet_id, message, detail_used.

[paste rows without contact details]
```

The `detail_used` column lets you scan what the model picked. Before you paste, keep only pets with status = active and owners who agreed to marketing texts and have not opted out; check again just before sending. Delete any row where the detail is something the client would not want repeated ("bit the dryer hose").

## Prompt 5: tone register from inbound texts

```
For each client below I list their last 5 texts to us.
Classify the client as playful, warm or plain for how they like to be written to.
playful = uses emoji, pet-voice, jokes. plain = very short, no pleasantries. warm = everything else.
If unsure, say warm. Return: client_id, register, one-phrase reason.
[paste client_id + texts, no names or numbers]
```

## Prompt 6: seasonal angle from this week's weather

```
[paste VOICE CARD]
Location: [city, state]. Forecast for the next 7 days: [paste].
My open capacity next week: [e.g. Tue and Wed afternoons].
Coat groups on my books and counts: [clip-curly 310, clip-silky 190, double-medium 180, ...]

Suggest the single best segment to message this week and why, in two sentences.
Then write 3 text versions for that segment using only general coat-care facts a groomer
would be comfortable saying to a client's face. No medical claims. If a text invites a booking, ask
"Any health change or bite since last time?" Under 280 characters, naming
[Shop], then "Reply STOP to opt out".
If nothing in the forecast is a real reason to message, say so and suggest nothing.
```

The last line matters. Without it the model will always invent a reason.

## Prompt 7: turn a groomer's voice note into a client note and profile update

```
Groomer's dictated note after today's groom: "[paste transcript]"
If the note mentions an injury, bleeding, a squinting or injured eye, trouble breathing,
collapse, a seizure, being unable to stand, pale or blue gums, a swollen belly, overheating or sudden lameness,
return only: "STOP. CARE AND A VET FIRST, THEN PHONE THE OWNER." Write no text.
Otherwise return two things.
A) A 2-3 sentence pickup text to the owner in our voice: what we did, one nice observation,
   and anything they should watch, phrased as "we noticed... worth showing your vet" if it is health-related.
   Use only what the note says; add no observation or cause of your own.
B) Profile updates as field: value pairs, only for these fields: usual_style, skin_or_coat_flags,
   behaviour_flags, matting_history, lifestyle. Only include a field if the note clearly supports it.
[paste VOICE CARD]
```

Any sign in that list means care and a vet at once, then phoning the owner, before opening this prompt. The groomer reads both parts before the text goes out or the record changes. This is where most profile data should come from over time. Records and client-communication detail: [ai-client-communication-and-records](../../ai-x-pet-grooming/ai-client-communication-and-records/_overview.md).

## Merge-field reference

| Field | Source | Fallback if blank |
|---|---|---|
| {{owner_first}} | household | "Hi there" (rewrite the opener; never "Hi ,") |
| {{pet_name}} | pet | none: do not send |
| {{breed}} | pet | drop the clause; use "{{pet_name}}'s coat" |
| {{groomer}} | pet.usual_groomer | "the team at [shop]" |
| {{age}} / {{age_months}} | calculated | use the no-age version |
| {{interval_weeks}} | pet | use the no-interval version |
| {{weeks_since}}, {{actual_weeks}} | calculated | none: skip trigger |
| {{slot_1}}, {{slot_2}} | calendar, set at send time | "this week or next" |
| {{birthday_short}} | pet, formatted "March 14" | "this month" |
| {{years_home}} | calculated from gotcha date | drop the number |

Test every template with the worst record you have before it goes live.

## Starter templates

Bracketed shop name; edit to your voice. Marketing texts go only to clients with written opt-in who have not opted out, 10 am to 7 pm, Monday to Saturday, no legal holidays. Marketing emails also need your postal address and an unsubscribe link.

**Summer length (clip coats, text)**
> Hi {{owner_first}}, {{groomer}} at [Shop]. Warm weather's coming and {{pet_name}}'s next groom is the one that sets her summer length. Short and cool, or keep some fluff? Tell me and I'll note it. I have {{slot_1}} or {{slot_2}}. Any health change or bite since last time? Reply STOP to opt out.

**Winter matting (clip-curly, text)**
> Hi {{owner_first}}, it's {{groomer}} at [Shop]. Sweater and harness season is when {{pet_name}}'s coat mats fastest, right where they rub. A brush-out bath at the halfway mark keeps the length. Want me to add one on {{slot_1}}? Any health change or bite since last time? Reply STOP to opt out.

**Interval check (text)**
> Hi {{owner_first}}, {{groomer}} at [Shop]. {{pet_name}}'s last few visits have been about {{actual_weeks}} weeks apart. Every {{interval_weeks}} weeks would mean easier grooms and more length. Shall I set up the next two? Any health change or bite since last time? Reply STOP to opt out.

**Senior comfort (email)**
> Subject: A gentler groom for {{pet_name}}
>
> Hi {{owner_first}},
>
> {{pet_name}} has been coming to us for a while now, and at this stage we like to adjust a few things: a morning slot when it's quiet, a non-slip mat, warm towel drying instead of the loud dryer where we can, and breaks whenever needed. It takes a little longer and there's no rush.
>
> If there's anything new we should know, such as stiffness or a change in hearing or sight, just reply and tell us.
>
> {{groomer}}, [Shop] | [POSTAL ADDRESS] | [UNSUBSCRIBE LINK]

**Swimmer (lifestyle = swims, text)**
> Hi {{owner_first}}, [Shop] here. Lake season. A rinse-and-dry bath after a few swims keeps {{pet_name}}'s coat from going dull and gets the ears properly dry. Quick 40-minute visit. Want {{slot_1}}? Any health change or bite since last time? Reply STOP to opt out.

**Storm reschedule (transactional, text)**
> Hi {{owner_first}}, [Shop] here. With tomorrow's storm we're moving {{pet_name}}'s groom so nobody is driving in it. {{groomer}} can do {{slot_1}} or {{slot_2}}. Which works, and any health change or bite since last time?

**New-client first-visit follow-up (transactional plus one question)**
> Hi {{owner_first}}, {{groomer}} at [Shop]. Thanks for bringing {{pet_name}} in today. One thing for our notes: when's the birthday, or the day you brought {{pet_name}} home? We like to do a little something.

Birthday, gotcha-day, de-shed, holiday pre-book and puppy coat-change scripts are in their own files: [birthday-and-gotcha-day.md](birthday-and-gotcha-day.md), [seasonal-and-weather-triggers.md](seasonal-and-weather-triggers.md), [breed-specific-content.md](breed-specific-content.md).

## Email subject lines that use the pet

A first name on its own does little for opens, according to Klaviyo's guidance on subject-line testing; richer, relevant variables do more ([Klaviyo](https://www.klaviyo.com/blog/subject-line-tests-with-emojis-and-personalization)). For a groomer the richer variable is the pet.

- "{{pet_name}}'s summer cut"
- "Before {{pet_name}}'s undercoat lands on the couch"
- "{{pet_name}} turns {{age}} next week"
- "Two holiday dates for {{pet_name}}"
- "What we noticed about {{pet_name}}'s coat"

## How a groomer makes money with this

- Build the voice card with Prompt 1 from eight of your own texts. Ten minutes.
- Generate six versions of your next seasonal message with Prompt 2, run Prompt 3 on them, keep the two best.
- Use Prompt 7 on dictated groomer notes from tomorrow. It produces the pickup text and fills the profile at the same time.
- Use Prompt 4 only for small, high-value lists, and read every line before sending.
- Test each template against a blank-breed record, a long pet name and a two-pet household before it goes live.
- Keep the approved-facts list short and groomer-checked; it is what stops the model inventing breed advice.
