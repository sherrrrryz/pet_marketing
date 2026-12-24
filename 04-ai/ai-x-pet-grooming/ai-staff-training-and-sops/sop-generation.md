---
title: Generating grooming SOPs with AI - the 25-minute method
domain: ai
type: ai-staff-training-and-sops
angle: sop-generation
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, fundamentals.md, custom-gpt-or-project-as-salon-brain.md, training-plans-and-quizzes.md, safety-and-incident-procedures.md, tools-and-vendors.md, ../../prompt-library/operations-prompts.md, ../../foundations/prompting-basics.md, ../../../02-pet-grooming/hiring-training-retention/onboarding-and-sops.md, ../../../03-pet-marketing/rebooking-and-retention/_overview.md, ../../../06-skills/ops-and-bookkeeping/anthropic-operations--process-doc.md, ../../../02-pet-grooming/daily-operations-sops/groom-workflow-step-by-step.md, ../../../02-pet-grooming/daily-operations-sops/sanitation-sops.md, ../../../06-skills/ops-and-bookkeeping/owner-rx--sop-creator.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Generating SOPs with AI

The slow part of writing a procedure is not knowing what to do. You know that. The slow part is getting it out of your head and into a clean, numbered page. AI does that step well. This file is the method, the prompts and a worked example.

Which SOPs to write and how carefully to verify each: [fundamentals.md](fundamentals.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The method: dictate, structure, pressure-test, sign off

| Step | What you do | Tool | Minutes |
|---|---|---|---|
| 1. Dictate | Talk through the task as if training a new hire standing next to you. Include the "never" items and the things that go wrong | Voice input in the ChatGPT, Claude or Gemini phone app, or your phone's dictation into a note | 5-8 |
| 2. Structure | Paste the transcript with the master prompt below | Any assistant | 2 |
| 3. Pressure-test | Ask the AI to find gaps and ask you questions; answer them | Same chat | 5 |
| 4. Verify | Read every line. Red-tier SOPs go to the outside authority listed in the tier table | You, senior groomer, vet or insurer | 5-20 |
| 5. Sign off and file | Add version and date, save as PDF or doc in the shared folder, upload to the salon brain | Google Drive or similar | 2 |

About 25 minutes for a green or amber SOP, against 2-3 hours writing it cold (unsourced estimate). Twelve SOPs is a 5-6 hour weekend.

**Dictate on the job.** The best transcripts come from narrating the task while doing it, or straight after. Owners who sit at a desk and try to remember the bath sequence leave out the small things ("cotton in the ears for the droopy ones", "check the drain cover first").

**Record the real thing.** For screen-based tasks (booking a new client in your software, running end-of-day), a capture tool such as Scribe records clicks and produces a step-by-step guide with screenshots; prices in [tools-and-vendors.md](tools-and-vendors.md). For hands tasks, a 2-minute phone video linked from the SOP beats three paragraphs of description.

## Master prompt: transcript to SOP

```
You are helping me write a standard operating procedure for my dog grooming
business. I am the owner and the expert; you are the editor.

Business: [3-groomer salon / mobile van / home-based solo], [city, state].
Role this SOP is for: [bather / groomer / front desk].
Reader: a new employee in their first month, reading on a phone.

Below is my spoken description of how we do [TASK]. Turn it into an SOP with
exactly these sections:
1. Purpose (one sentence)
2. Applies to
3. Never (hard rules, max 5 bullets)
4. Steps (numbered, one action per line, start each with a verb)
5. If something goes wrong (most likely problems and what to do)
6. Stop and get the owner when (escalation triggers)
7. Footer: Owner: [name]. Version 1.0. Date: [today]. Next review: [+6 months].

Rules:
- Use only what I said. Do not add steps, temperatures, times, product names,
  dilution ratios or medical advice from your own knowledge.
- Where my description is unclear or a step seems missing, do NOT fill the gap.
  List it under "Questions for the owner" at the end.
- Plain words, grade-6 reading level, no jargon I did not use.
- Keep it to one page.

Transcript:
[PASTE]
```

The "do not add" rule is the important line. Without it, assistants helpfully insert plausible numbers (a dryer time, a shampoo dilution) that you never said and that may be wrong for your equipment.

## Pressure-test prompt

Run this in the same chat after the first draft.

```
Now act as a brand-new bather on day 3 who wants to follow this exactly and
is afraid of making a mistake. List:
a) every point where you would have to stop and ask someone,
b) every step that assumes knowledge you might not have,
c) situations the SOP does not cover (dog type, equipment failure, client
   request) that are likely in a normal week.
Ask me your top 5 questions one at a time. After my answers, update the SOP
and show only what changed.
```

A second useful pass for amber and red SOPs:

```
Act as an insurance claims adjuster reading this SOP after an injury.
Which lines would you say were vague, unenforceable or missing? Do not
invent regulations; just point at the weak lines.
```

## Worked example: checkout SOP

**Owner's dictation (about 90 seconds, lightly cleaned):**

> When the dog's done the groomer texts the owner from the software that the dog's ready. Before pickup the groomer fills in the report card, any skin stuff or lumps we noticed, we don't diagnose, we just say we noticed it and suggest the vet. At the desk whoever's up front pulls the dog's card, tells them one nice thing about the dog, goes over the report card, then asks to book the next one, we say "she's on a six-week schedule so that puts us at the week of the 14th, does Tuesday or Thursday work better", not "do you want to rebook". If they say they'll call, we offer to pencil it in and text a reminder. If the dog was matted we show the comb-out photo and talk about four-week visits or a brush-out add-on. Then take payment, tip screen is on, never comment on the tip. Never hand over the leash until the door's shut. Never discuss price disputes in front of other clients, get me.

**AI output after the master prompt (abridged):**

> **Purpose.** Send every dog home safely with the owner informed and the next visit booked.
> **Never.** Hand over the leash before the front door is closed. Diagnose a health issue. Comment on a tip. Argue about price in front of other clients.
> **Steps.** 1. Groomer sends the "ready" text from the booking software. 2. Groomer completes the report card, including anything noticed on skin or coat. 3. Front desk opens the pet's record. 4. Greet the owner and share one specific positive about the dog. 5. Review the report card. If something was noticed, say "we noticed X; we suggest your vet takes a look." 6. Offer the next appointment with two specific options: "She's on a [N]-week schedule, so that's the week of [date]. Does Tuesday or Thursday work better?" 7. If the owner says they will call: offer to pencil in a slot and text a reminder. 8. If the dog was matted: show the comb-out photo and offer a 4-week schedule or the brush-out add-on. 9. Take payment with the tip screen on. 10. Confirm the door is shut, then hand over the leash.
> **Stop and get the owner when.** A client disputes the price. A client is upset about the groom. An injury or health concern: vet first if needed, and phone the client before the "ready" text, never first at pickup.
> **Questions for the owner.** Who asks about any change in health, or any bite, before the next visit is confirmed? What if the owner sends someone else to pick up? What is the N-week default for each coat type? Who fills in the report card when the groomer has already started the next dog?

Each of the three questions at the end is a gap a new front-desk hire would hit in week one. One more to settle: a text confirming a held slot is a reminder, but a text inviting a client to book is marketing and needs their consent ([when the card may offer a slot](../ai-client-communication-and-records/report-cards-and-post-groom-messages.md#when-the-card-may-offer-a-slot)).

**What this one SOP is worth.** Assumptions: a 3-groomer salon at about $35,000 a month, roughly 440 grooms at an $80 average ticket; 55% of clients currently leave with the next visit booked. If scripting the two-option ask moves that to 65%, 44 more clients a month leave pre-booked. If one in four of those would otherwise have stretched their interval or drifted, that is 11 retained visits a month, about $880 a month or $10,500 a year of revenue, of which the salon keeps about $4,300 (all unsourced estimates; rebooking mechanics and benchmarks are in [rebooking and retention](../../../03-pet-marketing/rebooking-and-retention/_overview.md)). The SOP took 25 minutes.

## Converting what you already have

| Source material | Prompt |
|---|---|
| A long text thread where you explained something to an employee | "Extract the procedure I was describing in these messages. Use the SOP format. List contradictions between messages as questions." |
| An old handbook or a previous owner's binder | "Split this document into separate SOPs, one per task. Do not rewrite the content yet. Give me a table: SOP title, page it came from, anything that looks outdated or contradictory." |
| Equipment manual (dryer, tub, clipper, van generator) | "From this manufacturer manual only, write a daily and weekly maintenance checklist. Quote the page number for each item. Do not add maintenance steps that are not in the manual." |
| Booking software help articles | "From these help pages, write our check-in steps for [software]. Mark any step where I must choose a setting." |

## Version control (the part owners skip)

A wrong SOP is worse than none, because staff will follow it.

- One master copy per SOP in a single shared folder. File name: `SOP-07-handling-and-restraint-v1.2-2026-12.pdf`.
- A one-tab spreadsheet index: number, title, tier, version, last review date, next review date, who verified.
- Review red-tier SOPs every 6 months and after any incident. Review the rest yearly or when the software, pricing or equipment changes.
- When an SOP changes, replace the file in the salon brain the same day and delete the old one there. Keep the old version, with its dates, in an archive folder: after an incident you may need to show which one was in force. Stale copies in the knowledge base are the main cause of wrong answers. See [custom-gpt-or-project-as-salon-brain.md](custom-gpt-or-project-as-salon-brain.md).
- Staff re-initial the sign-off sheet for any red-tier change.

Review prompt for the six-month pass:

```
Here is our SOP [paste] and here is what changed in the last 6 months
[new dryer model / new deposit policy / incident on date]. List every line
that may now be wrong or incomplete. Do not rewrite; just flag.
```

## Translation and reading level

Many grooming teams are bilingual. Assistants translate SOPs into Spanish and other major languages well enough for training use (unsourced judgment), but have a fluent staff member read any red-tier translation before it is posted. Ask for a side-by-side two-column version so the owner can still audit it. More in [multilingual communication](../ai-client-communication-and-records/multilingual-communication.md).

Start from the trade versions and have the AI fit them to your shop: [groom workflow step by step](../../../02-pet-grooming/daily-operations-sops/groom-workflow-step-by-step.md) and [sanitation SOPs](../../../02-pet-grooming/daily-operations-sops/sanitation-sops.md). A packaged [SOP creator skill](../../../06-skills/ops-and-bookkeeping/owner-rx--sop-creator.md) is also reviewed.

## How a groomer makes money with this

- Start with the checkout SOP. It scripts the rebooking ask and the matted-dog add-on conversation, and the worked example puts it near $10,500 a year of revenue, $4,300 kept, for a 3-groomer shop under stated assumptions.
- Use the "do not add steps from your own knowledge" line in every SOP prompt. It prevents invented numbers that create liability.
- Dictate while working. Twelve SOPs in one weekend is realistic; twelve SOPs written at a desk from memory rarely gets finished.
- Keep the index spreadsheet. The day an insurer or a state inspector asks how staff are trained, a dated, versioned set of procedures with sign-offs is the answer.
