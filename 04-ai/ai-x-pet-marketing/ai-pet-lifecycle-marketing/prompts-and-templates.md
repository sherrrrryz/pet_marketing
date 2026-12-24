---
title: Lifecycle marketing prompts and templates — copy-paste set
domain: ai
type: ai-pet-lifecycle-marketing
angle: prompts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, fundamentals.md, puppy-first-groom-funnel.md, senior-pet-care.md, partner-referrals.md, lifecycle-content-calendar.md, ../../prompt-library/marketing-prompts.md, ../../prompt-library/client-communication-prompts.md, ../personalized-pet-owner-messaging/prompts-and-templates.md, ../../../05-lead-conversion/pet-industry-specifics/new-puppy-and-new-mover-triggers/scripts-and-offers.md, ../../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/, ../../../06-skills/email-and-sms/_overview.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Lifecycle marketing prompts and templates

These prompts work in any current general assistant (ChatGPT, Claude, Gemini). They were written for this knowledge base and have not been benchmarked across models; test each on your own data and edit the output. The master collection is in [prompt-library](../../prompt-library/marketing-prompts.md); phone and text scripts for puppy and mover leads are in [scripts-and-offers.md](../../../05-lead-conversion/pet-industry-specifics/new-puppy-and-new-mover-triggers/scripts-and-offers.md).

**Before pasting client data anywhere:** remove surnames, phone numbers, emails and street addresses. Keep a client ID, pet name, breed, weight, birth date, visit dates and notes. See [privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## 0. Business context block (paste at the top of every prompt)

```
BUSINESS CONTEXT
Name and type: [Fetch & Fluff Grooming — 3-groomer salon / solo mobile van / home studio]
Town and service area: [..]
Voice: warm, plain, a little funny, never cutesy. Short sentences. No exclamation marks
in a row. We say "dog", "groom", "visit". We never say "pawsome", "fur baby", "pamper".
Puppy rule: [intro visits from 10 weeks with the vaccines the puppy's own vet advises and
the vet's go-ahead; full groom from 16 weeks with rabies as required by our state/county]
Services and prices: [puppy intro series 3 visits $128; senior comfort groom +$12; ...]
Hard rules: Never give veterinary or medical advice. Never name a disease. Never promise
a dog will be calm or "stress-free". Never invent prices, dates or policies not listed
here. If information is missing, write [NEEDS: ...] instead of guessing.
Any message that invites a booking asks "Any change in health, or any bite, since last
time?" and says we confirm after the answer. A hurt or ill pet, or a mat circling a leg,
tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, never a slot.
Booking link: [..]   Phone: [..]
```

## 1. Tag a client export by life stage

```
[BUSINESS CONTEXT]
Attached is a CSV of pets: client_id, pet_name, breed, weight_lb, birth_date,
first_visit, last_visit, next_booking, status, notes. Today is [date].
Leave out every row whose status is deceased or inactive.

For each row add these columns:
- age_months (blank if no birth_date)
- stage: puppy (<5 mo), adolescent (5 to <14 mo), adult, senior (>=7 yr if under 50 lb,
  >=6 yr if 50-90 lb, >=5 yr if over 90 lb), unknown (no birth_date)
- stage_hint: only when stage is unknown — read notes and write "likely senior",
  "likely puppy", "possibly deceased" or blank, and quote the exact words that made
  you think so
- coat_group: curly, drop, double, short, wire, hairless, or unknown, inferred from breed
- next_stage_date: the date the dog moves to the next stage

Do not change any existing value. Do not fill in birth dates. Return the full table as
CSV, then a summary: count per stage, count unknown, and the 20 rows you are least
sure about with the reason.
```

Check: sort by age and read the 10 youngest and 10 oldest rows; a birth date of 2002 or 2027 shows up at once.

## 2. Puppy sequence generator (messages P1-P8)

```
[BUSINESS CONTEXT]
Write the eight-message puppy sequence below for coat group: [curly].
For each message give: internal name, trigger, channel, subject line (email only), body.
SMS under 300 characters, with the business name; every SMS from P4 to P8 also ends
"Reply STOP to opt out". Emails 80-140 words, ending with my postal address and an unsubscribe link. One clear next step each. Use merge
fields {owner_first}, {pet}, {intro1_date}, {next_date}, {groomer}.

P1 lead created — ask about age, health, any bites and the vaccine record, ask for a photo;
   say we confirm the intro visit once we have read the answers
P2 lead + 2 days — five 2-minute handling games before the first visit
P3 intro visit minus 2 days — reminder and what to bring; ask about any change in health, or
   any bite; if the puppy is unwell, call the vet and let us know, no charge
P4 intro visit + 2 hours (never after an injury or complaint) — how it went, next visit date
P5 birth date + 16 weeks — brushing and combing for this coat; book visit 3 or first
   full groom
P6 birth date + 5 months — coat change: what it is, why mats appear, move to 4-week
   visits until the first birthday
P7 birth date + 7 months and no visit in 6 weeks — short nudge with two open times;
   ask "Any change in health, or any bite, since last time?" and confirm after the answer
P8 birth date + 12 months — first birthday, standing appointment offer, referral ask

Then write a short-coat variant of P5 and P6 that replaces coat-change content with
nails, shedding and a bath schedule. List every factual claim about dog health or
vaccines you made so I can check each one.
```

## 3. Senior milestone email

```
[BUSINESS CONTEXT]
Write an email sent when a dog reaches senior age. 120-150 words. Subject line options x3.
Tone: affectionate and matter-of-fact, not sad, not alarming. Do not use the words
"old", "elderly", "decline" or "final". Explain three things we now do differently for
{pet}: [shorter visits or split visits; padded low table; towel and low-heat drying;
first or last slot of the day; written notes on anything new we see]. Mention the
comfort groom option and that the owner can ask for it any time. No discount.
End with the next appointment date {next_date} or the booking link, ask the owner to tell
us first about any change in health or any bite (if unwell, the vet comes first), then my postal address
and an unsubscribe link.
```

## 4. Fading-senior personal text

Before sending, check that the pet is still living, there is no open complaint, and the client agreed to marketing texts and has not opted out. If the notes hint that the pet is ill or may have died, phone instead.

```
[BUSINESS CONTEXT]
Write three versions of a text the dog's own groomer sends to an owner whose senior dog
is {weeks_since} weeks since the last visit (usual gap {usual_weeks}). Under 320
characters. First person, signed with the groomer's first name and the business name,
ending "Reply STOP to opt out". Mention one true, non-medical detail from the notes: [..]. Offer a 40-minute comfort visit and two specific times, and ask about any change in
health, or any bite, since last time (if ill, their vet comes first). No guilt,
no discount, no emoji. It must read like a person typed it.
```

## 5. Senior wellness note from groomer bullets

```
[BUSINESS CONTEXT]
Turn these groomer bullets into a note for the owner using exactly this structure:
What we did / How {pet} did / What we noticed / Suggested next step / Next visit.
Bullets: [..]
Rules: describe only what was seen (location, size compared to a coin or grape, colour,
new or seen before). Do not name any condition, do not reassure, do not suggest
treatment. The suggested next step must be one of: "Worth mentioning to your vet at
your next visit" or "We'd suggest calling your vet this week" — use the one I mark: [..].
If a bullet mentions an injured, squinting or bulging eye, trouble breathing, collapse,
seizure, unable to stand, pale or blue gums, swollen belly, overheating, bleeding or sudden lameness, do
not write a note. Reply only: "URGENT: phone a vet now, then the owner."
If a bullet mentions a mat circling a leg, tail, ear or neck, open sores, swelling, a bad
smell or maggots, reply only: "VET FIRST: phone the owner today, no clipping."
Under 110 words.
```

## 6. Mine notes for senior and risk signals

```
Attached: client_id, pet_name, notes (free text, several visits). Return only rows whose
notes mention mobility, pain, hearing, vision, heart, seizures, confusion, lumps, or
that a dog has died or been rehomed. Columns: client_id, pet_name, signal category,
exact quote, visit date if present. Do not interpret or diagnose. If nothing is found
for a row, leave it out.
```

## 7. New-mover postcard

```
[BUSINESS CONTEXT]
Write copy for a 6x9 postcard mailed to households that recently moved into [ZIPs].
We do not know if they have a dog. Front: headline (max 7 words) x5 options, one line
of subtext. Back: 45 words max, three bullets on why us (use only these facts: [years
open; groomers' certifications; reviews count and rating; next opening typically within
X days]), offer: [free nail grind with first groom, book by {date}], QR to
[link]?src=mover, phone, address, hours. Do not say "we know you just moved".
Suggest one photo to use (a real dog we groomed, with the owner's written yes), not an illustration.
```

## 8. Shelter adoption-packet insert

```
[BUSINESS CONTEXT]
Write a half-page insert titled "Your rescue dog's first 30 days of coat care".
Five short tips an adopter can do at home (let the dog settle a week before a full
groom; brush for one minute with treats; check ears, nails and collar area; do not
cut mats with scissors; note what the dog fears). Then our Fresh Start offer:
[$25 bath, nails and tidy within 30 days of adoption, with proof of vaccines, code RESCUE]. Add one line:
"Tight mat round a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots? Go to
a vet first. Other mats, or a frightened dog? Call us and we'll plan a gentle visit." 150 words max.
```

## 9. Partner outreach letters

```
[BUSINESS CONTEXT]
Write a first-contact letter to [practice manager / adoption coordinator / trainer /
breeder] at [partner name], which I have confirmed is [X miles away, no in-house
grooming]. Under 150 words. Structure: who I am in one sentence; the question their
clients ask them that I can answer; what I offer their clients; one thing I offer the
partner's own team (a handout / a 10-minute talk at puppy class; for a vet clinic,
nothing of value such as a free groom or gift); a specific, small ask (5 minutes on [day]). No flattery, no "synergy",
no referral fee. Then write a 40-word voicemail version and a one-week follow-up note.
```

For vets, add: "State that we observe and report changes to owners in writing and never diagnose."

## 10. Breeder coat-care sheet

```
[BUSINESS CONTEXT]
Write a one-page go-home sheet for new owners of [mini goldendoodle] puppies from
[breeder name]. Sections: the first 8 weeks at home (handling games); first salon visit
(our puppy rule); coat change at about 6-12 months; tools to buy (slicker brush, metal
comb — no brand names); a grooming schedule table from 8 weeks to 14 months.
Plain language, 300 words. Footer: our intro series offer and QR. Mark any statement
about health or vaccines with [CHECK].
```

## 11. Monthly content batch

```
[BUSINESS CONTEXT]
[MONTHLY BRIEF — from lifecycle-content-calendar.md]
For each of the four topics produce: (1) a 350-word web page with a question-style H1
and a direct answer in the first two sentences; (2) a 90-word Google Business Profile
post; (3) a 20-second reel script: hook line, three shots of a real dog (owner's written yes), on-screen
text, caption; (4) a 5-slide carousel outline; (5) a 60-word email paragraph for owners
at that stage; (6) a 120-word partner handout version.
Use the three real moments from the brief, one per piece at most. Write differently
for each format; do not paste the same sentences. After the drafts, list every sentence
that makes a health, safety or legal claim.
```

## 12. Source and partner tracking (monthly)

```
Attached: new clients for the last 12 months: client_id, first_visit, source, source_code,
visits_to_date, revenue_to_date, next_booking (blank if none). Build a table by source:
new clients, first-visit revenue, % with a second visit, % with a future booking,
revenue per client to date. Then: which two sources have the best revenue per client,
which have fewer than 20 clients (too few to judge), and which codes appear that are not
in my source list: [list]. Show the arithmetic. Do not estimate missing values.
```

## Quick templates (no AI needed)

If you send the birthday, mover or adopter line as a text, send it only to people who opted in to marketing texts and add "Reply STOP to opt out". By email, add your postal address and an unsubscribe link. Except for the sympathy card, send none of these after an injury or complaint, or once a pet has died.

| Use | Text |
|---|---|
| Puppy lead, too young | "It's {shop}. Congratulations on {pet}. We start with a 20-minute intro visit from 10 weeks, once she's had the vaccines your vet advises and your vet says she's ready. Any health problems or nipping we should know about? Tell us and we'll offer you a time. If {pet} is hurt or unwell, please call your vet now, don't wait for us." |
| After intro visit 1 | "It's {groomer} at {shop}. {pet} was brave today. She let us handle all four paws and heard the dryer from across the room. Bath visit is {date}. Any health change or bite before then, please tell us first." |
| First birthday | "It's {shop}. {pet} is one. She's officially on the grown-up schedule: every {n} weeks. Want the same day and time held for the year? Any change in health, or any bite, since last time?" |
| Mover welcome | "Welcome to {town} from {shop}. Send us {pet}'s age, last groom date, vaccine dates, and any health problems or bites, and we'll offer you a time." |
| Adopter | "Thank you for adopting, from all of us at {shop}. Give {pet} a week to settle, then tell us {pet}'s age, vaccines, and any health problems or bites, and we'll set up a Fresh Start bath. Code RESCUE, good for 30 days." |
| Sympathy card (handwritten) | "We loved grooming {pet} for {n} years. {One true memory}. Thinking of you. — {groomer} and everyone at {shop}" |

## Using the output safely

- Read every message aloud once. If you would not say it at the front desk, cut it.
- Promotional texts need written consent; puppy and senior offers are promotional. See [tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).
- Ask the assistant to list its factual claims, then check each. Models state vaccine ages and coat facts with confidence whether or not they are right.
- Save approved versions in one document. Regenerating each month produces drift in voice and in facts.

## How a groomer makes money with this

1. Fill in the business context block once; it is the single biggest quality lever.
2. Run prompt 1 on your export today to size your puppy, senior and unknown counts.
3. Run prompts 2 and 3, edit, and load the messages into your software's automations. Send marketing texts only to clients who opted in, and test that STOP, the deceased flag, and an injury or complaint stop them all.
4. Run prompt 9 for five verified partners and deliver the letters in person.
5. Run prompt 12 monthly and move time and money to the sources with the best revenue per client.
