---
title: First-week playbook - from never used AI to five working habits in seven days
domain: ai
type: foundations
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, prompting-basics.md, context-and-memory.md, privacy-basics.md, limits-and-hallucination.md, revenue-impact.md, by-business-type.md, ../adoption-roadmap/_overview.md, ../no-code-workflows/rebooking-reminder.md, ../no-code-workflows/review-request-and-reply.md, ../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md, ../../01-marketing/lapsed-customer-reactivation/_overview.md, ../../03-pet-marketing/reviews-and-reputation/_overview.md, ../../03-pet-marketing/rebooking-and-retention/_overview.md, ../../02-pet-grooming/capacity-scheduling/_overview.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# First-week playbook

A seven-day plan for an owner who has never used an AI assistant for the business, or has tried it twice and got generic answers. Total time: about 3 hours 10 minutes across the week; day 2 is the longest. It ends with five habits that keep paying. The longer staged rollout (phone, automations, staff) is in [../adoption-roadmap/_overview.md](../adoption-roadmap/_overview.md). Its [first-week plan](../adoption-roadmap/first-week-quick-wins.md) overlaps this one: use this week if assistants are new to you, that one if you already use one.

Time and result figures here are the author's estimates from practice, not measured benchmarks (unsourced estimates).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Before you start

- One assistant installed on your phone and logged in. Free tier is fine for this week. Choosing one: [model-families-and-assistants.md](model-families-and-assistants.md).
- Your price list and policies, in any form (photo of the wall sign is fine).
- Ten minutes of export access to your booking software, or your paper book.

## The week at a glance

| Day | Task | Time | Output |
|---|---|---|---|
| 1 | Settings and first real job | 20 min | Training off; 5 review replies posted |
| 2 | Build the fact sheet and workspace | 45 min | A "shop brain" that knows prices and policies |
| 3 | Rebooking texts | 30 min | Texts sent to clients 8+ weeks out who agreed to them |
| 4 | Voice notes to client messages | 15 min | Pickup-note habit |
| 5 | Numbers | 30 min | First weekly scorecard |
| 6 | One piece of marketing | 30 min | A week of posts, or a price-increase draft |
| 7 | Review and decide | 20 min | Keep / drop list; decision on paying $20 |

## Day 1: settings, then a real job (20 minutes)

1. Turn off model training and switch on two-factor login. Steps in [privacy-basics.md](privacy-basics.md). (5 minutes)
2. Open your Google Business Profile reviews. Pick the five most recent without an owner reply.
3. For each, paste the review and use this:

```text
I own [shop], a [salon / mobile / home-based] dog grooming business in [city].
Reply to this Google review in under 70 words. Thank them by first name,
mention the dog if they named it, sound like a real person, no emojis, no
discounts, and do not add any detail about the visit that is not in the review.
If the review alleges an injury or illness, do not draft a reply: say
"OWNER MUST WRITE THIS ONE".
Review: [paste]
```

4. Read each reply aloud, change anything you would not say, post it.

Why this first: it is low risk, publicly visible, and you see the time saving immediately. Five replies that would have taken 25 minutes take about 6.

## Day 2: build the shop brain (45 minutes)

Follow the four steps in [context-and-memory.md](context-and-memory.md): dictate the fact sheet, create a project (or, in Gemini, a skill), upload the menu and policies, run the five test questions. The trick question about a service you do not offer is the pass/fail test. Do not go on to day 3 until it answers "I don't have that" instead of inventing a price.

Shortcut for the fact sheet: photograph your price board and policy sign, upload both, and say:

```text
Turn these photos into a typed business fact sheet with sections for services
and prices, add-ons, and policies. Copy numbers exactly. Mark anything you
could not read clearly with [CHECK]. Then ask me the questions you need to
fill in hours, service area, what we do not take, and booking rules.
```

Then check every number against the photo. Vision models misread handwriting and glare.

## Day 3: rebooking texts (30 minutes)

This is the day that makes money.

1. From your booking software, list clients whose last visit was 8 or more weeks ago and who have no future appointment. Keep only those who agreed in writing to marketing texts; email or call the others. Export first name, pet name, last visit date. Delete other columns.
2. In your shop-brain workspace:

```text
Attached: clients who agreed to marketing texts, with no visit in 8+ weeks
and nothing booked. Write one
short text per client (under 300 characters) using their first name and dog's
name, and my business name. Mention it has been about [n] weeks. Offer two real openings: [day/time]
and [day/time]. No discount. Ask "Any health change or bite since last time?" Vary the wording so they do
not all read the same. End each with "Reply STOP to opt out."
```

3. Read them. Remove anyone who should not be contacted (moved, pet passed away, open complaint, asked not to be texted at any time).
4. Send from your business number or booking software, 10am to 7pm Monday to Saturday, never on a legal holiday. An invitation to book is marketing even when you send texts one at a time; the rules are in [../risks-and-compliance/tcpa-and-ai-calls-texts.md](../risks-and-compliance/tcpa-and-ai-calls-texts.md).
5. Read replies as they arrive. Hurt or ill pet: phone, send them to a vet, offer no time. A yes: ask "any change in health, or any bite, since last time?" before you book. Log it in a note: sent, replied, booked.

To make this automatic later: [../no-code-workflows/rebooking-reminder.md](../no-code-workflows/rebooking-reminder.md).

## Day 4: voice notes to client messages (15 minutes)

Pick three dogs today. After each, hold the mic button and talk for 30 seconds: what you did, one thing you noticed, when they should come back. Then:

```text
Turn that into a pickup text for the owner: 3-4 sentences, warm, specific,
ends with the recommended rebooking interval. Do not offer a booking.
If I mentioned skin, ears, eyes, teeth or lumps, say we recommend their vet
take a look. Do not diagnose. If I mentioned a cut, any injury or a pet in
trouble, write nothing: tell me to phone a vet if needed, then the owner, now.
```

If you saw anything urgent (bleeding, collapse, a seizure, cannot stand, trouble breathing, a hurt or squinting eye), skip the note: phone a vet and the owner now. Otherwise read it, then send at pickup. Ask "want me to hold a spot?" in person: in the text it would turn the note into marketing. A specific note plus that question is a cheap retention habit. If three feels easy, make it every dog.

## Day 5: numbers (30 minutes)

Export last week's appointments (date, groomer, service, price, add-ons, status, whether a next appointment exists). Remove client contact columns. Upload and ask:

```text
From this export calculate, showing your working:
1. Total revenue and number of completed grooms
2. Average ticket
3. Add-on attach rate (grooms with at least one add-on / all grooms)
4. No-shows and late cancels, count and lost revenue at average ticket
5. Rebooking rate (completed grooms where the client has a next appointment)
6. Revenue per groomer per day worked
Then name the single weakest number and three specific things to try.
```

Check total revenue against your software's own report. If they match, trust the rest more; if they do not, ask it to show the rows it counted. Save the output; next Monday you compare. What good looks like for these numbers: [../../02-pet-grooming/unit-economics/fundamentals-and-key-ratios.md](../../02-pet-grooming/unit-economics/fundamentals-and-key-ratios.md) and [../../03-pet-marketing/rebooking-and-retention/_overview.md](../../03-pet-marketing/rebooking-and-retention/_overview.md).

## Day 6: one piece of marketing (30 minutes)

Choose one, based on your situation.

| If you... | Do this | Prompt source |
|---|---|---|
| Have open slots | A week of social posts from six real photos | Prompt 7 in [prompting-basics.md](prompting-basics.md) |
| Are fully booked | A price-increase notice, sent 30 to 60 days ahead, email + text + front-desk script | Prompt 3 in [prompting-basics.md](prompting-basics.md) |
| Are hiring | A job ad that tells the truth | Prompt 8 in [prompting-basics.md](prompting-basics.md) |
| Have fewer than 50 Google reviews | A review-request text and a pickup-counter script, same link for every client, no reward | [../no-code-workflows/review-request-and-reply.md](../no-code-workflows/review-request-and-reply.md) |

## Day 7: review and decide (20 minutes)

Fill in this table honestly.

| Habit | Minutes saved this week | Money result | Keep? |
|---|---|---|---|
| Review replies | | | |
| Rebooking texts | | bookings x what you keep per groom = | |
| Pickup notes | | rebooked at pickup: | |
| Weekly numbers | | one decision made: | |
| Marketing piece | | | |

Decision rules:

- If you hit a usage cap twice, pay for the $20 plan.
- If rebooking texts produced even one booking, do it weekly for the clients who have newly passed 8 weeks. Do not re-text the whole list; later follow-ups are in [winback-sequences.md](../ai-x-pet-marketing/ai-rebooking-and-winback/winback-sequences.md).
- If a habit saved under 10 minutes and made nothing, drop it. Not every use fits every shop.
- If missed calls are your real problem (count them this week), the next step is not more chat prompts but the phone: [../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md](../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md).

## The five habits after week one

| Habit | When | Time |
|---|---|---|
| Review replies | Daily, with coffee | 3 min |
| Pickup notes by voice | After each dog | 1 min each |
| Rebooking list | Every Tuesday | 20 min |
| Weekly numbers | Every Monday | 15 min |
| One marketing piece | Every Thursday | 20 min |

About 2 hours a week in total, replacing roughly 4 to 5 hours of the same work done by hand, or work that was not being done at all.

## What to leave for later

Do not start in week one with: an AI phone agent, auto-replies with no human review, AI-generated images of dogs, agents that act inside your booking system, or any automation that texts your whole list. Each can be worthwhile; each needs the fact sheet and the checking habits first. Failure modes: [limits-and-hallucination.md](limits-and-hallucination.md).

## Worked example: solo mobile groomer

Assumptions: $110 a groom, 6 dogs a day, 5 days a week, 310 active clients, 46 of them 8+ weeks out with nothing booked and marketing-text consent on file.

- Day 3: 46 texts sent in 30 minutes. 7 reply yes, 5 book. 5 x $110 = $550 this week, about $470 after fuel, supplies and card fees.
- Of those 5, 3 return to a six-week cycle: 3 x 8 more visits a year x $110 = $2,640 a year in sales, about $2,250 kept, if those stops would otherwise sit open.
- Day 4 habit: rebooking at pickup moves from "sometimes" to asked every time. If that lifts rebook-on-the-spot by 5 points on about 130 grooms a month, that is 6 or 7 more pre-booked visits a month, which mostly shows up as fewer gaps in the route.
- Cost: $0 to $20.

The response and rebooking rates are illustrative assumptions, not benchmarks. Track your own in the day 7 table.

## How a groomer makes money with this

1. **Do day 3 first if you only do one thing** (switch off model training first, and text only clients who agreed to marketing texts). Lapsed clients who already know you are the cheapest revenue available. What you keep from 3 bookings covers about four months of the paid plan in a commission salon and about a year in a van.
2. **Make the pickup note the default.** The rebooking question at pickup, asked every time, costs nothing and fills future weeks. AI removes the excuse of not having time to write it.
3. **Look at six numbers every Monday.** A no-show rate or rebooking rate that slips is visible in a week instead of at tax time.
4. **Protect the gains.** Put the five habits on the calendar. The typical failure is not that AI stops working; it is that week three gets busy and nobody opens it.
5. **Then move to the phone and automations** using [../adoption-roadmap/_overview.md](../adoption-roadmap/_overview.md).
