---
title: 14-day setup playbook — AI notes, report cards, hard-message templates and FAQ
domain: ai
type: ai-client-communication-and-records
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, voice-notes-to-records.md, report-cards-and-post-groom-messages.md, client-faq-knowledge-base.md, revenue-impact-and-metrics.md, ../../adoption-roadmap/_overview.md, ../../prompt-library/_overview.md, ../ai-staff-training-and-sops/_overview.md, ../../../03-pet-marketing/rebooking-and-retention/metrics.md, ../../../02-pet-grooming/hiring-training-retention/_overview.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# 14-day setup playbook

This is the order to do things in. Each step links to the file with the detail. Total owner time: about 6 hours over two weeks, plus 1-2 minutes per dog once running (unsourced estimate). Cost: $0-$20.

The plan is written for a small salon. Solo groomers: do the steps marked **S** and skip the rest.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Before you start: baseline (30 minutes) — S

You cannot tell whether this worked without three numbers from the last 4 weeks. Pull them from your calendar or software:

| Number | How to count | Yours |
|---|---|---|
| Rebook-at-pickup rate | Grooms where the next appointment was booked within 48 hours ÷ total grooms | ___% |
| Notes completed | Open 20 random recent appointments. How many have a note with a style and a next-time line? | ___ of 20 |
| Complaints, refunds, redo grooms | Count them, with dollars refunded | ___ / $___ |

Definitions and more metrics: [revenue-impact-and-metrics.md](revenue-impact-and-metrics.md).

## Days 1-2: build the assistant project (60 minutes) — S

1. Choose one assistant ([tools-and-vendors.md](tools-and-vendors.md)). Turn off model training in privacy settings.
2. Create a project or custom instruction called "Groom notes and messages".
3. Paste in:
   - Your business facts: name, your first name, hours, how clients rebook (link or reply).
   - Your voice: paste 5 real texts you sent that you liked, client names and numbers removed, and say "match this tone".
   - The note prompt from [voice-notes-to-records.md](voice-notes-to-records.md).
   - The report card prompt from [report-cards-and-post-groom-messages.md](report-cards-and-post-groom-messages.md).
   - Your vocabulary and any abbreviations you use.
4. Test on 5 real dogs from last week, from memory. Fix the prompt wherever the output adds something you did not say or sounds unlike you. Typical fixes: "shorter", "no exclamation marks", "never say 'pampered'".

Done when: 5 of 5 test outputs need no more than one small edit.

## Days 3-5: dictate every dog, yourself only (1-2 minutes per dog) — S

1. The owner or lead groomer goes first, alone. Do not roll out to staff until you have done 30 dogs.
2. After each dog: dictate in the seven-field order, paste the note into the pet record, send the report card with a photo. Offer a specific next slot: in the card if the client opted in to marketing texts, in person at pickup if not ([rule](report-cards-and-post-groom-messages.md#when-the-card-may-offer-a-slot)).
3. Keep a tally on paper: dogs groomed, notes done, cards sent, rebooked.
4. Each evening, note what was awkward: noise, greasy phone, no slot to offer. Solve one per day. Common fixes: a phone mount by the table, a waterproof pouch, dictating at the tub instead of the table, printing tomorrow's open slots each morning.

Done when: 9 of 10 dogs get a note and a card without it feeling like a chore.

## Day 6: write the three hard-message templates (45 minutes) — S

From [difficult-conversation-scripts.md](difficult-conversation-scripts.md), adapt and save:

1. Matted coat call and confirming text, with your real dematting fee.
2. Injury call script, with your vet's name and what your insurer lets you say about costs. Promise no payment before the insurer agrees.
3. "Too short" response, with your make-good offer.

Save them in your phone's notes and in the project. Print one copy for the desk. Check that your matted-coat release form exists and is current.

## Days 7-8: harvest and draft the FAQ (2 hours)

Follow steps 1-3 of [client-faq-knowledge-base.md](client-faq-knowledge-base.md):

1. Pull 60 days of client messages, strip surnames, phone numbers and addresses, have the assistant list the questions and your inconsistencies.
2. Decide the inconsistent ones. This is the real work and only the owner can do it.
3. Write 30 entries in the fixed shape. Upload the document to the project.
4. Load the 10 most-used SHORT answers as saved replies in your grooming software or phone.

**S** version: 10 entries, saved as phone text replacements. One hour.

## Day 9: staff rollout meeting (30 minutes)

Agenda:

1. Why (5 min): show two report cards you sent and the replies you got. Show your tally.
2. The seven fields (5 min): hand out a card with the field order to tape by each table.
3. Live demo (5 min): dictate a real dog in front of them.
4. Each groomer does one (10 min).
5. Rules (5 min):
   - Use only what happened. Never let a card claim a service that was not done.
   - Describe, do not diagnose.
   - A hurt or unwell pet gets care first, and a vet at once if it is serious. Clip a matted coat short only after the owner says yes in writing (a text reply is enough).
   - Anything with blood, skin damage or a big change in look: tell the manager and call the owner before any text goes out.
   - No client names, phone numbers, addresses, gate codes or card details into the assistant.

Decide who sends. Two workable models:

| Model | Who dictates | Who drafts and sends | Fits |
|---|---|---|---|
| Groomer-sends | Groomer | Groomer, from the salon's texting app on a phone or tablet (own business number for booth renters) | Booth renters, commission groomers who own client relationships, mobile |
| Desk-sends | Groomer (voice memo or straight into a shared device) | Front desk batches at midday and close; groomer skims | Salons with a receptionist |

If groomers are paid commission, say plainly that notes are part of the groom. Before you rely on that, or add a bonus for rebook rate, ask your payroll provider or an employment lawyer: some states require separate pay for time outside the groom, and a promised bonus can change the overtime rate. Pay structures: [staffing and compensation](../../../02-pet-grooming/staffing-compensation/_overview.md).

## Days 10-13: run it and inspect (10 minutes a day)

Each day the owner or manager:

1. Opens 5 of today's pet records at random. Is the note there, with style, time and next-time?
2. Reads 5 report cards that went out. Any invented detail, diagnosis word or missing rebook slot?
3. Gives one specific piece of feedback to one person.

A simple scoreboard for the shop, per day: share of dogs with a note, a card and a next date. Do not post dogs per groomer; it rewards rushing. What gets counted gets done.

## Day 14: review against baseline (30 minutes) — S

| Number | Baseline | Now | Target by day 45 |
|---|---|---|---|
| Notes complete | | | 90%+ |
| Report cards sent | 0 | | 90%+ of grooms |
| Rebook-at-pickup rate | | | Baseline + 5 points or more |
| Complaints / refunds | | | No worse |
| Minutes per dog on notes and messages | | | Under 2 |

Two weeks is too short to judge rebooking on a 6-week cycle. Judge habit now and rebooking at day 45 and day 90.

Then choose the next step:

- A clear language need: [multilingual-communication.md](multilingual-communication.md).
- Notes show dogs running over time: reprice using script 4 in [difficult-conversation-scripts.md](difficult-conversation-scripts.md).
- FAQ is solid and you miss calls or DMs: connect it to an agent via [ai-receptionist-and-phone](../ai-receptionist-and-phone/_overview.md) or [ai-lead-capture-chat-and-dm](../../ai-x-marketing/ai-lead-capture-chat-and-dm/_overview.md).

## The minimum version (solo, one afternoon)

1. Free assistant, training off, one saved instruction with the two prompts (30 min).
2. Dictate a note and send a card for every dog starting tomorrow; offer a specific slot in the card (only to clients who opted in to marketing texts) or at pickup.
3. Save the matted-coat call script and the injury call script in your phone (20 min).
4. Ten FAQ answers as text replacements (40 min).
5. Count rebooks for 6 weeks.

## What usually goes wrong in rollout

| Symptom | Cause | Fix |
|---|---|---|
| Notes stop by Thursday | Phone is across the room or wet | Mount at the table, pouch, or switch to voice memos processed by the desk |
| Cards all sound the same | Notes are thin ("good boy, #5") | Require one specific observation per dog; show examples |
| Groomers resist | Feels like unpaid admin, or fear of being monitored | Count it as groom time; show the rebook numbers per groomer; share the upside |
| Owner is the bottleneck | Owner insists on approving every card | Approve for two weeks, then spot-check 5 a day |
| Clients reply at 9 pm expecting answers | Cards sent from a personal number | Send from the business line or software; set an auto-reply with hours and the nearest emergency vet's number |
| Card promises a slot that is gone | Slot offered from memory | Print or pin the day's open slots; hold the offered slot for 24 hours |

More in [mistakes-and-failure-modes.md](mistakes-and-failure-modes.md).

## How a groomer makes money with this

- Take the baseline first. Without it you will not know whether to keep going.
- Do it yourself for 30 dogs before asking staff. You will fix the prompt and the physical setup, and you will have real replies to show them.
- Offer a specific slot to every client from day 3, in the card if they opted in to marketing texts, at pickup if not. That offer is where most of the modelled gain comes from.
- Inspect 5 records a day for two weeks. The habit holds only if someone looks.
- Reassess at day 45 and day 90 against rebook rate, and stop paying for anything that has not moved a number.
