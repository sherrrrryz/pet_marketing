---
title: Personalization tokens vs AI-generated copy — three levels and when each pays
domain: ai
type: ai-personalization-and-segmentation
angle: personalization-tokens-vs-generated-copy
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, offer-matching.md, mistakes-and-failure-modes.md, ../../ai-x-pet-marketing/personalized-pet-owner-messaging/_overview.md, ../generative-copywriting/_overview.md, ../ai-crm-and-marketing-automation/prompts-and-templates.md, ../../risks-and-compliance/hallucination-and-brand-risk.md, ../../../01-marketing/email-sms-marketing/scripts-and-templates.md, ../../../03-pet-marketing/reminders-email-sms-winback/rebook-nudge-templates.md, ../../../01-marketing/copywriting-persuasion/]
sourcing: mixed
last_updated: 2026-12-24
---

# Personalization tokens vs AI-generated copy

There are three ways to make a message feel written for one client. They differ in cost, in risk, and in how much data they need. Most grooming businesses should run level 2 and reserve level 3 for a short list of clients where a human reads every message before it goes.

| Level | What it is | Example | Who writes it | Risk |
|---|---|---|---|---|
| 1. Tokens | One template, merge fields filled from the database | "Hi {first_name}, {pet_name} is due for a groom" | You, once | Blank or wrong fields |
| 2. Segment variants | A different template per segment, each with tokens | Doodle owners at 6 weeks get a matting message; lab owners at 10 weeks get a de-shed message | AI drafts, you edit, once per segment | Wrong segment assignment |
| 3. Generated per recipient | An LLM writes a unique message per client from their record | "Moose was a champ for his first sanitary trim last month. His coat is at the length where the armpits start to knot..." | AI, every send | Invented facts, tone drift, no review at scale |

Message content that depends on the pet itself (breed facts, birthdays, tone for pet parents) is covered in [personalized-pet-owner-messaging](../../ai-x-pet-marketing/personalized-pet-owner-messaging/_overview.md). This file is about choosing the level.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Level 1: tokens

Tokens are free, built into nearly every grooming and email system, and safe when the data is clean. The pet's name is the one token that matters; owners respond to their dog's name more than to their own (unsourced estimate from practice).

Token failure modes and fixes:

| Failure | Looks like | Fix |
|---|---|---|
| Empty field | "Hi , is due" | Set a fallback in the template ("Hi there", "your pup") |
| Data-entry casing | "Hi SARAH, bella is due" | Clean the export once: proper case on names |
| Multi-pet household | Two texts five minutes apart | One message per household: "Bella and Max are due" |
| Deceased pet | "We miss Daisy!" | A `deceased` flag that suppresses every automated send. Train staff to set it the day they hear |
| Nickname in the name field | "Hi Mrs. Chen (pays cash)" | Notes go in notes; audit the name column |

Cleaning prompt. The stripped export in [llm-segmentation-from-a-csv.md](llm-segmentation-from-a-csv.md) has no names, so make a separate small file with four columns only (`client_id`, `first_name`, `pet_name`, `breed`) and use only an assistant you have approved for client data, with model training off. For a list under about 200, sort each column in the spreadsheet and look down it instead.

```
Using your code tool, audit these columns for merge-field problems:
first_name, pet_name, breed. List rows that are empty, all caps,
contain digits or brackets, contain two names in one field, or look
like notes. Return a corrected CSV plus a list of rows that need a
human decision. Do not guess a missing name.
```

## Level 2: segment variants

This is where AI adds the most for the least risk. You write (or have the model draft) a handful of templates, one per segment in the [offer matrix](offer-matching.md), read each one once, and the system fills tokens at send time. Every recipient gets words a human approved.

How many variants: one per segment you are acting on, times at most two coat groups. For a typical salon that is 4 segments x 2 coat groups = 8 templates. Beyond about 12 you will stop maintaining them.

Drafting prompt:

```
Write SMS templates for a dog grooming [salon / mobile groomer]
called [name]. Voice: [warm, plain, no exclamation marks, signs
off as "- Dana at Wag House"].

For each segment below write one SMS under 300 characters using
only these tokens: {first_name}, {pet_name}, {slot_1}, {slot_2},
{photo_url}.
Include the business name. Any message offering a slot asks "Any health change
or bite since last time?" Marketing messages end with
"Reply STOP to opt out".

Segments:
1. Stretcher, continuously growing coat, about 8 weeks since last
   visit. Angle: coat is reaching the length where mats start.
   No discount.
2. Stretcher, double coat, about 13 weeks. Angle: undercoat
   build-up and shedding at home. No discount.
3. New client, 2 days after first visit. Angle: thanks, photo link
   {photo_url}, how to keep the look, when to come back.
4. Lapsing, step 1. Angle: we have their notes on file and know how
   {pet_name} likes to be handled; two open slots. No discount.
5. Lapsing, step 2. Angle: $10 off if booked within 7 days.

Rules: no health claims, no "we miss you", no emojis, nothing that
implies we have been watching them. Give two versions of each.
```

Example output worth keeping (segment 1):

> Hi {first_name}, it's Dana at Wag House. {pet_name} is at about 8 weeks, and that coat tends to knot behind the ears by now. I have {slot_1} or {slot_2}. Want one? Any health change or bite since last visit? We'll confirm once you reply. Reply STOP to opt out

At roughly 260 characters this is two SMS segments on most carriers (unsourced estimate; a standard GSM segment is 160 characters, 153 when joined).

## Level 3: generated per recipient

An LLM writes each message from the client's row: last service, groomer note, coat, time since visit. It reads as hand-written when it works. When it fails, it fails in ways that damage trust: it states something the notes did not say, mentions a behavior issue the owner finds insulting, or congratulates a puppy that is nine years old.

Where it pays:

- **Top 20 to 50 clients** by 12-month spend: a personal year-end note, read and edited by the groomer. Allow about 30 minutes for 30 notes, a minute each to read and edit.
- **The "early warning" list** from the monthly refresh (regulars who slipped to Stretcher): five to fifteen names.
- **One-off service recovery** after a complaint, once you have spoken to the client. If the pet may be hurt or unwell, phone at once and send them to a vet; no text admits fault or promises money before you have checked the facts and, for an injury, called your insurer.

Where it does not pay: any send above about 50 recipients that nobody reads first. The gain over a good segment variant is small and unmeasurable on a grooming-sized list (see [small-list-limits.md](small-list-limits.md)), and one bad message costs more than the lift.

Per-recipient drafting prompt, for review, not auto-send:

```
For each row, draft a text of under 320 characters from me
(the groomer) to the owner. Use only facts in the row: pet_name,
last_service, last_visit_date, owner_preference, weeks_since.
If a field is blank, leave that topic out. Do not mention
behavior, health, weight or age. Do not invent any detail.
No discount. End with my first name and business name:
[NAME at BUSINESS]. If the text invites a booking, give no time,
ask "Any health change or bite since last visit?" and add
"Reply STOP to opt out".
Return a table: client_id, draft, and a "facts_used" column
listing which fields each sentence came from.
```

The `facts_used` column is the review tool: any sentence with no field behind it is invented and gets deleted.

## Cost and effort compared

For a 650-client salon sending about 900 marketing messages a month (unsourced estimates):

| | Tokens | Segment variants | Generated per recipient |
|---|---|---|---|
| Setup time | 30 minutes | 2 to 3 hours | 1 hour plus workflow build |
| Monthly time | 0 | 20 minutes to review results | 1 minute per message reviewed: 15 hours for 900 |
| Tool cost | Included in grooming software | $20 a month for a chat assistant | Chat assistant, or API cost of well under a cent per short message plus an automation tool |
| Data needed | Clean names | Segments | Clean notes, consistent service names |
| Realistic lift over the level below | Baseline | Meaningful: relevance and timing | Small, and only visible on hand-picked lists |

## Does personalization lift results at all?

Large-company evidence says yes, with caveats. McKinsey reports that personalization most often produces a 10 to 15% revenue lift, with a range of 5 to 25% by company ([McKinsey](https://www.mckinsey.com/capabilities/growth-marketing-and-sales/our-insights/the-value-of-getting-personalization-right-or-wrong-is-multiplying)); those are large retailers with millions of customers, not a grooming shop. Mailchimp's older analysis of its own users found segmented campaigns had about 101% higher click rates than the same senders' unsegmented ones ([Mailchimp](https://mailchimp.com/en/resources/effects-of-list-segmentation-on-email-marketing-stats/)); it is a comparison, not an experiment.

The counter-evidence is as important. A 2025 Gartner survey of 1,464 buyers and consumers found personalized marketing produced a negative experience for 53% of them ([Gartner](https://www.gartner.com/en/newsroom/press-releases/2025-06-03-gartner-survey-reveals-personalization-can-triple-the-likelihood-of-customer-regret-at-key-journey-points)). The practical reading for a groomer: use what the client told you or what happened in your salon (their dog, their last cut), and stay away from anything inferred (income, neighborhood, health).

## A simple rule for what to mention

| Safe to use | Use with care | Do not use in automated copy |
|---|---|---|
| Pet name, breed, last service, weeks since visit, preferred groomer, stated style preference | Pet age, birthday, multi-pet household, matting history (frame as comfort) | Behavior flags, medical notes, weight, payment history, no-show history, inferred income, anything from social media |

## Disclosure

Messages that a person reviews and sends under their own name do not generally trigger AI-disclosure rules; fully automated conversational agents can, depending on the state. Two-line summary only: check [ai-disclosure-laws-by-state.md](../../risks-and-compliance/ai-disclosure-laws-by-state.md) before running unreviewed generated messages.

## How a groomer makes money with this

1. Fix level 1 first: fallbacks, a deceased flag, one message per household. It prevents the errors that cost clients.
2. Build eight segment-variant templates with the drafting prompt, read them aloud, and load them into your software. This is the whole personalization program for most shops.
3. Use per-recipient generation only for the top 30 clients and the monthly early-warning list, and read every draft.
4. Keep copy to facts from your own records. Delete any generated sentence the `facts_used` column cannot support.
5. Do not pay for a tool whose selling point is "unique AI message for every client" until segment variants are running and measured.
