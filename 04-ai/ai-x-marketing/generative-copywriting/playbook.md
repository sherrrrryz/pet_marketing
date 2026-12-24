---
title: Generative copywriting playbook — one evening of setup, then 45 minutes a week
domain: ai
type: generative-copywriting
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, brand-voice-setup.md, channel-by-channel-prompts.md, editing-ai-copy-to-sound-human.md, metrics-and-revenue-impact.md, ../../adoption-roadmap/_overview.md, ../../no-code-workflows/_overview.md, ../ai-crm-and-marketing-automation/_overview.md, ../../../03-pet-marketing/rebooking-and-retention/, ../../../03-pet-marketing/reminders-email-sms-winback/win-back-campaigns.md, ../../../01-marketing/lapsed-customer-reactivation/, ../../../02-pet-grooming/add-ons-upsells/_overview.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Generative copywriting playbook

A routine for an owner who grooms all day. Time figures are estimates from the steps involved, not measured data (unsourced estimate throughout). The plan front-loads copy that reaches existing clients, because a text to someone who already trusts you converts far better than anything aimed at strangers.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Fundamentals in six lines

1. The model predicts plausible text. It does not know your prices, hours or policies unless you paste them.
2. Output quality follows input quality: facts, audience, goal, length, examples.
3. One piece, one goal, one action.
4. Ask for three options when the piece is short; pick, do not blend.
5. You are the editor and the publisher. Whatever goes out is your statement.
6. Short and specific beats long and polished on every channel a groomer uses.

## Evening one: setup (about 2 hours)

| Step | Time | Output |
|---|---|---|
| 1. Voice interview, voice card, facts sheet ([brand-voice-setup.md](brand-voice-setup.md)) | 40 min | Two one-page documents in a ChatGPT or Claude project |
| 2. Pull three lists from your grooming software: overdue 8+ weeks, new clients in the last 60 days, clients with no add-on in the last 3 visits | 20 min | Three CSVs or screens |
| 3. Draft and edit the "core six" messages below | 45 min | Six saved templates |
| 4. Load the templates into your grooming or SMS/email software as saved replies or automations | 15 min | Ready to send |

### The core six

Write these once; they then run for months.

| # | Message | Channel | Trigger | Prompt in |
|---|---|---|---|---|
| 1 | Rebook nudge, with two slots | Text | Client passes their cycle by 1 week | [channel prompts §1](channel-by-channel-prompts.md) |
| 2 | Overdue win-back | Text, then email | 8+ weeks past cycle | §1 and §2 |
| 3 | New-client welcome with what to expect and policies | Email | After first booking | §2 |
| 4 | After-first-visit thank-you plus rebook | Text | Day after first groom | §1 |
| 5 | Add-on offer the day before the appointment | Text | Day before, 10am-7pm, to clients with no add-on booked | §1 |
| 6 | Price or policy change notice | Email + sign + text | 30 to 60 days before it starts | [frameworks: plain notice](copy-frameworks-with-ai.md) |

Texts 1, 2, 4 and 5 all invite a booking or a purchase, so all four are marketing: send them only to clients with a written marketing-text opt-in, with your business name and "Reply STOP to opt out", and "Any health change or bite since?" in any that offers a time, 10am-7pm Monday to Saturday and never on a legal holiday. Skip deceased pets and any client with an open injury or complaint. Everyone else gets an email. A reminder that only confirms a booked appointment is not marketing. Details: [tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).

## Weekly routine: 45 minutes

Pick a fixed slot, for example Monday before the first dog.

| Minutes | Task |
|---|---|
| 0-5 | Open the project. Update the facts sheet if anything changed: openings this week, offer dates, a staff day off |
| 5-20 | **Fill the book.** Paste this week's open slots and the overdue list (first names and dog names only, clients who opted in to marketing texts). Generate personalized nudges, edit, schedule for 10am or later |
| 20-30 | **One public post.** A GBP post about a real thing from last week: an open slot, a seasonal service, a question a client asked |
| 30-40 | **One improvement.** Rotate weekly: one menu line, one website section, one ad variation, one FAQ answer |
| 40-45 | Log what you sent and last week's results in a simple sheet ([metrics](metrics-and-revenue-impact.md)) |

Weekly fill-the-book prompt:

```text
Open slots this week: [LIST WITH GROOMER NAMES].
Overdue clients who agreed to marketing texts (first name, dog, breed, weeks since last groom, usual groomer):
[PASTE 10-20 ROWS]
For each client write one text under 200 characters that names [BUSINESS NAME],
asks "Any health change or bite since?",
ends "Reply STOP to opt out" and offers the best-fit slot with their usual groomer where possible. Use the dog's name and the
number of weeks. No discounts. Number them to match my list.
If two clients fit the same slot, offer it to the one who is more overdue
and give the other the next slot.
```

Before sending, drop anyone who has opted out, lost the pet or has an open complaint, and check every slot assignment. The model can double-book a slot in a long list; ten to twenty rows at a time keeps errors visible. Before you confirm a yes, ask "any change in health, or any bite, since last time?"

## Monthly batch: 60 minutes

| Task | Time |
|---|---|
| 4 GBP posts for the month ([prompt §3](channel-by-channel-prompts.md)) | 15 min |
| One email to everyone who has not unsubscribed (in Canada, only those with consent): one seasonal topic, one offer or opening, one link, your postal address and an unsubscribe link | 20 min |
| Review the numbers: which text got the most replies, which email got the most clicks and bookings | 10 min |
| Paste the two best-performing pieces into the project as new examples; add any word you kept deleting to the never-use list | 5 min |
| Check the facts sheet against the real price list and hours | 10 min |

## Seasonal calendar to feed the prompts

| When | Copy to prepare 3-4 weeks ahead |
|---|---|
| Jan-Feb | Winter coat and paw care, "book spring now" for shedding breeds |
| Mar-May | De-shed season, new-puppy first groom, summer cut expectations (what a short clip does and does not do) |
| Jun-Aug | Mid-cycle bath offers, travel and boarding prep, mobile heat-day rescheduling notices |
| Sep-Oct | Back-to-routine rebooking push, holiday booking opens (announce the date) |
| Nov-Dec | Holiday slots and waitlist, gift cards, annual price-change notice for January (send it 30 to 60 days ahead, so by December 1 for January 1) |

Ask the model: "Using this calendar and my facts sheet, list 8 message ideas for next month, each tied to a service I actually offer and a reason a client would care this month."

## 30-60-90 day plan

| Period | Do | Done when |
|---|---|---|
| Days 1-30 | Setup evening, core six live, weekly routine started | 4 weekly sessions logged; overdue list contacted once |
| Days 31-60 | Rewrite service menu and the three highest-traffic website sections (home hero, services, pricing/policies); first whole-list email | Menu reprinted; site updated; one email sent |
| Days 61-90 | Add one acquisition piece: Google ad assets, a new-mover flyer or a Nextdoor intro post; run one A/B test on the rebook text | One test read out; one acquisition piece live |

After day 90, hold at 45 minutes a week. Resist adding a blog, a newsletter series and daily posts all at once. For a single-location groomer the returns are in the first few hours a month (unsourced estimate).

## Handing it to staff

If a front-desk person or a bather runs the weekly session:

- They use the shared project, never a personal blank chat.
- They may send anything built from core templates 1-5 without approval, texts 1, 2, 4 and 5 to opted-in clients only. Number 6 (price or policy change) always goes to the owner.
- Anything with a price, a policy, an apology or a new offer gets the owner's eyes first.
- They never paste client phone numbers, addresses or card details into the assistant.

## When to automate, and when not to

Once the weekly nudge has run by hand for a month and the wording is settled, the trigger-based messages (1, 3, 4) can move into your grooming software's automations or a workflow tool, if it checks consent and opt-outs at the moment of sending and you can pause it after an injury, a complaint or a pet's death; see [ai-crm-and-marketing-automation](../ai-crm-and-marketing-automation/_overview.md) and [no-code-workflows](../../no-code-workflows/_overview.md). Do not automate free-form AI writing straight to clients with no human check. A fixed template with merge fields is safer than a fresh generation per client, and at a few hundred clients the quality gain from per-message generation is small.

## How a groomer makes money with this

- The weekly fill-the-book step is the earner. For a 3-groomer salon with 12 open slots in a week, filling 2 of them from the overdue list at $75 is $150 a week, about $650 a month in revenue and $280 kept (unsourced estimate; depends on how deep your overdue list is).
- The day-before add-on text (message 5) is the second earner: 100 texts a month at an 8% yes rate and $15 is $120 a month in sales, about half kept, for a message written once (unsourced estimate).
- The setup evening costs about 2 hours. At those rates it pays back within the first month.
- Keep the routine at 45 minutes. The point is that it happens every week; a perfect plan that runs twice earns less than a plain one that runs fifty times.
