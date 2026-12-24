---
title: Four-week playbook to launch personalized pet-owner messaging
domain: ai
type: personalized-pet-owner-messaging
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, pet-profile-data-model.md, prompts-and-templates.md, tools-and-vendors.md, numbers-and-benchmarks.md, ../ai-rebooking-and-winback/playbook.md, ../../adoption-roadmap/_overview.md, ../../no-code-workflows/rebooking-reminder.md, ../../risks-and-compliance/compliance-checklist.md, ../../../01-marketing/email-sms-marketing/list-building-and-consent.md, ../../../03-pet-marketing/reminders-email-sms-winback/list-building.md, ../../../02-pet-grooming/capacity-scheduling/]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Four-week playbook

This is the setup order for a shop that today sends appointment reminders and little else. Total owner time: 8 to 10 hours over four weeks, then 20 minutes a week. Tool cost: usually $0 to $40 a month beyond what the shop already pays (see [tools-and-vendors.md](tools-and-vendors.md)). Time and cost figures in this file are unsourced estimates from typical setups.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Before you start: three checks

| Check | Pass condition | If it fails |
|---|---|---|
| Consent | You can tell, per client, who has opted in to marketing texts and when | Run reminders-only until you collect opt-ins; start with email. See [compliance-checklist.md](../../risks-and-compliance/compliance-checklist.md) |
| Export | Your software can export clients, pets and appointment history to CSV | Ask support; if truly impossible, build the list from the calendar by hand for active pets only |
| Capacity | You have open slots in the next four weeks, or a waitlist process | If the book is full for 6+ weeks, aim messages at add-ons, pre-booking and interval discipline, not extra visits |

## Week 1: data (3 hours)

1. Export pets with a visit in the last 12 months. Remove contact columns and keep a pet_id.
2. Run the cleanup prompt from [pet-profile-data-model.md](pet-profile-data-model.md) to fill coat_group, target_interval_weeks and flags.
3. Review every low-confidence row and a random 10% with the groomers.
4. Load the fields back: as custom fields or tags in the grooming software if it supports them, otherwise in a Google Sheet keyed on pet_id.
5. Add the birthday / gotcha-day question and the two consent boxes to the intake form.
6. Start asking existing clients for the date at check-in.
7. Add a pet status with values active, moved, deceased, do-not-contact, and make sure every list filters on active. The full list of statuses and the same-day routine are in the [deceased-pet and suppression file](../../risks-and-compliance/deceased-pet-and-suppression-list.md).

Done when: every active pet has coat_group, interval, status and a consent value; the birthday column is filling.

## Week 2: voice and templates (2 to 3 hours)

1. Write the voice card ([tone-for-pet-parents.md](tone-for-pet-parents.md)).
2. Have the lead groomer approve the content block for your top three coat groups ([breed-specific-content.md](breed-specific-content.md)).
3. Generate drafts with the variant prompt in [prompts-and-templates.md](prompts-and-templates.md). First library, 12 templates:

| # | Template | Segment |
|---|---|---|
| 1-2 | Birthday (adult, senior) | by life stage |
| 3 | Gotcha day / first-groom anniversary | fallback |
| 4-5 | Spring and fall de-shed | double coats |
| 6 | Summer length | clip coats |
| 7 | Holiday pre-book with two dates | clip coats |
| 8 | Puppy coat change | clip coats, 6 to 7 months |
| 9 | Senior comfort | senior |
| 10 | Interval check ("coming every 9, coat wants 6") | 3+ weeks over target twice |
| 11 | Winter matting / paws | clip coats; snow-belt |
| 12 | Storm reschedule | that day's appointments |

4. Run each draft through the QA prompt, then read each aloud. Cut anything the groomer would not say at pickup.
5. Check merge fields against odd records: a pet with no breed, a pet named "Mr. Fluffington III", a two-pet household, an owner with no first name.

Done when: 12 approved templates with tested merge fields, each under 300 characters for text or 120 words for email.

## Week 3: turn on the always-on triggers (2 hours)

Start with the ones that fire a few messages a day, so mistakes are small.

All four are marketing: send only to clients who agreed to marketing texts and have not opted out, with the guardrails below switched on first.

1. **Birthday / anniversary.** Use the software's built-in birthday message if it has one. Otherwise schedule a monthly batch on the 15th for next month's dates ([birthday-and-gotcha-day.md](birthday-and-gotcha-day.md)).
2. **Puppy coat change.** A saved filter: coat_group is clip, age between 6 and 7 months, not yet sent. Check it weekly.
3. **Senior comfort.** Saved filter on the senior threshold, sent once.
4. **Interval check.** Saved filter, sent at most once every six months per pet.

Guardrails to set now:

- Checked again at the moment of sending: marketing consent = Y, no opt-out since, pet status = active, no open complaint. A blank cell means do not send.
- Household cap: two marketing messages a month, never two in the same week.
- Send window: 10 am to 7 pm, Monday to Saturday, client's local time, no legal holidays. Some states restrict hours by law; see [tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).
- Suppress anyone with an appointment in the next 5 days from offers; they get the reminder instead.
- Every marketing text carries the business name and "Reply STOP to opt out".
- Send each new template to yourself and one staff member first.

Done when: the four triggers are live and the first week's sends have been read by a human after sending.

## Week 4: first seasonal send and measurement (2 hours)

1. Pick the next seasonal send from the calendar in [seasonal-and-weather-triggers.md](seasonal-and-weather-triggers.md).
2. Build the segment. Split it in two waves two days apart so the phone and the book can absorb the response.
3. Hold back a random 10% to 15% of the segment as a no-message comparison group when the segment is over about 150 pets. Under that, compare with the same weeks last year instead ([numbers-and-benchmarks.md](numbers-and-benchmarks.md)).
4. Decide who answers replies and within how long. A reply left for a day wastes the send. If the front desk is busy, a text-back agent can hold the conversation: [ai-lead-capture-chat-and-dm](../../ai-x-marketing/ai-lead-capture-chat-and-dm/_overview.md).
5. Record in a simple log: date, template, segment size, replies, bookings within 14 days, add-ons sold, opt-outs.

Done when: one seasonal send is out, logged, and reviewed.

## The weekly 20-minute routine

Every Monday:

| Minutes | Task |
|---|---|
| 5 | Open the trigger filters (birthday next two weeks, coat change, senior, interval check). Send or approve |
| 5 | Read last week's replies and opt-outs. Any complaint or odd reply means that template gets fixed today |
| 5 | Update statuses: moved, deceased, do-not-contact. Ask the groomers if they heard anything |
| 5 | Look at next week's book. If a day is under 70% full, send one fill message to opted-in owners of overdue pets in one coat group (not on a holiday) |

Monthly, add 20 minutes: review the log, retire the worst template, write one new one, check the 10-day forecast and the seasonal calendar.

## Decision rules

- **Text or email?** Text for anything needing a reply or a booking this week, and only to opted-in clients. Email for anything educational, longer than three sentences, or sent to people without SMS marketing consent (never to anyone who unsubscribed; Canada needs consent for email too).
- **Template or AI-written one-off?** Template, unless the groomer is writing a personal note and wants help with wording.
- **Automate or approve by hand?** Auto-send only messages with no judgement in them (birthday greeting, appointment-linked notes). Anything triggered by weather, lateness or an inference about the pet gets a human look first.
- **One pet or the household?** One message per household per send; name both pets if both qualify.
- **When to stop a template?** Two sends with opt-out rate above 0.5%, any complaint about tone, or no bookings after about 150 sends.

## Scaling the plan by business type

| Type | Adjust |
|---|---|
| Home-based solo, about 180 pets | Skip custom fields; run everything from one Google Sheet and your phone's texting or the software's messaging. Six templates, not twelve. Monthly batch instead of daily triggers |
| Mobile van, about 220 pets | Add ZIP or route day to the segment so offers match the days you are in that area. Storm-reschedule and route-fill messages matter most |
| Salon, 3 groomers, about 900 pets | The full plan as written. Assign one front-desk person as owner of the weekly routine |
| Multi-location | One central voice card and library; per-location groomer names, slots and weather. Central review of every new template. See [ai-multi-location-and-franchise-ops](../../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/_overview.md) |

## What "working" looks like after 90 days

Targets are unsourced estimates for a shop that started from reminders only.

| Measure | Start | 90-day target |
|---|---|---|
| Active pets with coat group + interval | under 30% | 100% |
| Active pets with a birthday or anniversary date | about 25% | 70%+ |
| Clients opted in to marketing texts | varies | 60%+ of active |
| Average weeks between visits, clip coats | 8 to 9 | down 0.5 to 1 week |
| Bookings within 14 days per 100 seasonal messages | n/a | 8 to 15 |
| Opt-outs per send | n/a | under 0.5% |
| Add-on attach rate | baseline | up 3 to 5 points |

## How a groomer makes money with this

- Block three hours this week for the data step. Everything else depends on it.
- Launch the birthday and puppy coat-change triggers for opted-in clients in week 3; they are low volume and low risk.
- Send one seasonal message to opted-in clients in week 4, in two waves, and log bookings within 14 days.
- Protect the Monday 20 minutes. The program decays within two months without it.
- If the book is already full, point every message at pre-booking the next two visits and at add-ons, and do not create demand you cannot serve.
- Review at 90 days against the table above, then go to [revenue-impact.md](revenue-impact.md) to decide what to add.
