---
title: Automation Map — What to Automate at Each Funnel Stage
domain: lead-conversion
layer: general
type: conversion-automation-and-ai
angle: automation-map
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, human-handoff-rules.md, mistakes.md, ../missed-calls-and-after-hours/missed-call-text-back.md, ../speed-to-lead/five-minute-playbook.md, ../follow-up-cadences/cadence-playbook.md, ../booked-to-show-conversion/confirmation-and-reminder-sequence.md, ../lead-tracking-crm-pipeline/pipeline-stages.md, ../waitlists-and-full-book/cancellation-backfill.md, ../calling-texting-compliance/consent-language-templates.md, ../../../04-ai/_taxonomy.md]
builds_on: []
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Automation Map — What to Automate at Each Funnel Stage

A stage-by-stage plan: the trigger, what the machine does, what the person does, and the legal note. Build instructions for specific tools belong to `no-code-workflows` in the [04-ai taxonomy](../../../04-ai/_taxonomy.md); this file decides *what* to build and in what order. Effect sizes are unsourced estimates unless linked.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## The map

Two rules for every row. Each automatic reply to a new contact (rows 1 and 3–6) includes "If your pet is hurt or unwell, call your vet or [emergency clinic] now." Any booking link leads to a form that asks about bites, health, age and vaccines, and a person reads the answers before the visit is confirmed.

| # | Stage | Trigger | Automated action | Human step | Compliance note |
|---|---|---|---|---|---|
| 1 | Missed call | Call unanswered or busy | Text within 1 minute: "Hi, it's [Salon]. Sorry we missed you! Want prices or a time? Text me here. If your pet is hurt or unwell, call your vet now. Reply STOP to opt out." | Call back within 15 minutes or at the next break, at most 1 hour in open hours (2 if you groom alone); ask if it's OK to check back by text and log the yes | Informational, one message, opt-out line; number registered ([10DLC](../calling-texting-compliance/ten-dlc-and-carrier-rules.md)) |
| 2 | After-hours or overflow call | Call outside hours or after N rings | AI receptionist answers: sends a hurt or unwell pet to a vet now and rings you at once; otherwise FAQ, price range from a table, asks about bites, health, age and vaccines, then books standard appointments or takes a structured message | Review messages first thing; call back anything flagged | Disclose AI and recording ([handoff rules](human-handoff-rules.md)) |
| 3 | Web form or quote request | Form submitted | Instant text and email: received, when a person will reply, booking link, price-range link | Personal reply within the target time | Consent checkbox on the form ([templates](../calling-texting-compliance/consent-language-templates.md)); business name and opt-out in the text |
| 4 | Web chat | Visitor opens chat | Bot answers FAQs, collects name, number and need, offers booking link | Take over live when available; otherwise reply by text | Bot disclosure |
| 5 | Instagram / Facebook DM | New message | Instant reply with hours, booking link, "a person will reply by [time]" | Personal reply | Platform messaging-window rules apply (see [instagram-and-facebook-dm](../chat-dm-and-gbp-messaging/instagram-and-facebook-dm.md)) |
| 6 | Inbound text | New text from unknown number | Auto-acknowledge only outside hours; inside hours a person replies | Conversation | Reply is solicited |
| 7 | Lead logged | Any of 1–6 | Create or update a lead record with source, time, need; start a response timer; a field for "OK to check back?" with the date | Check the open-leads list at open, midday and close | — |
| 8 | Not booked after first contact | Day 0, no reply or quoted without booking | Texts of the [grooming track](../follow-up-cadences/cadence-playbook.md): days 1 and 7, and once at day 35–45. Solo: day 1 and day 7 only. 10 a.m.–7 p.m. Monday to Saturday, no legal holidays; stops on any reply, booking or opt-out | Day 3 call or text by hand (salon; solo skips it); take over on reply | Logged OK to check back (required in Pennsylvania past the first-day reply); written consent for automated marketing texts ([TCPA](../calling-texting-compliance/tcpa-and-consent.md)) |
| 9 | Booked | Appointment created | Confirmation with calendar link; new-client tag; intake form link | Personal welcome text | Informational |
| 10 | Pre-visit | T − 3 days, T − 1 day | Reminders with reply-to-confirm that ask about any change in health, or any bite; unconfirmed list at 4:30 p.m. | Call unconfirmed first-timers | No offers in reminders |
| 11 | Cancellation | "R" reply or cancel | Ask first if the pet is hurt or unwell. If so: vet line, no charge, no new date. If not: ask about any change in health, or any bite, and offer two new times. Alert short-notice list | Approve and confirm | Waitlist texts only to people who asked |
| 12 | No-show | Marked no-show | Text at 5–10 minutes asking if all is well, with the vet line and no fee; recovery text next open day from 10 a.m. | Call at 15 minutes; texts on days 3 and 7 by hand ([recovery](../booked-to-show-conversion/no-show-recovery-and-rebooking.md)) | — |
| 13 | After first visit | Checkout | Thank-you with rebooking link; review request a day later | **First, stop both if there was an injury, illness or complaint.** Rebook in person at checkout | Review requests only to clients who agreed to texts, all asked the same way, no reward. Rules: `ftc-reviews-and-endorsements` in [01-marketing/legal-compliance](../../../01-marketing/legal-compliance/_overview.md) |
| 14 | Old unbooked leads who agreed to hear from you | After the day 35–45 message | [Nurture sequence](../lead-nurture-and-reactivation/nurture-sequences.md) by email; texts only to marketing opt-ins | — | Consent expires in Canada after 6 months ([CASL](../calling-texting-compliance/canada-casl.md)) |

## Build order

Build one layer, measure for two to four weeks, then add the next.

### Layer 1 — free and included (week 1)

- 9: booking confirmation.
- 10: two reminders with reply-to-confirm ([sequence](../booked-to-show-conversion/confirmation-and-reminder-sequence.md)).
- 3: form auto-reply.
- 5: DM instant reply.

Cost: usually $0 beyond your booking software. These prevent the losses you can already see.

### Layer 2 — missed-call recovery (week 2)

- 1: missed-call text-back ([playbook](../missed-calls-and-after-hours/missed-call-text-back.md)).
- 7: a single place where every lead lands, even if it is a shared inbox or spreadsheet ([minimum viable tracker](../lead-tracking-crm-pipeline/minimum-viable-tracker.md)).

Prerequisite: 10DLC registration.

### Layer 3 — follow-up (weeks 3–4)

- 8: the unbooked-lead sequence ([cadence](../follow-up-cadences/cadence-playbook.md)).
- 12: no-show recovery.
- 11: short-notice list.

Prerequisite: consent wording on forms; a daily habit of checking replies.

### Layer 4 — conversational AI (month 2 onward, only if the numbers justify it)

- 2: AI receptionist on after-hours and overflow.
- 4: AI chat on the website.
- AI replies to texts and DMs, with handoff.

Prerequisites: a written price table, a list of what the AI must never do, tested handoff ([evaluation](ai-receptionist-evaluation.md), [handoff rules](human-handoff-rules.md)).

## What to give the AI before it goes live

1. **Facts sheet**: hours, address, parking, services, what you do not do, service area for mobile. Put the safety rules from points 3 to 5 in it too, so every draft follows them.
2. **Price table**: standard cases with ranges and the sentence "final price is confirmed at drop-off". Anything outside the table is a handoff. (How to build ranges: [ranges and starting-at](../pricing-disclosure-and-quotes/ranges-and-starting-at.md).)
3. **Booking rules**: which services it may book directly, which slots, minimum notice, new-client rules, deposit link if any. No time until the screening answers are in and clear.
4. **Screening questions** it must ask before giving any time: bites, health, age, vaccines and mats ([screening questions](../lead-qualification-and-bad-fit/screening-questions.md)).
5. **Handoff triggers** and what to say when handing off. A bite or health problem goes to a person, not the calendar. Any hurt or ill pet: "Please call your vet now" (collapsed or struggling to breathe: "go to the nearest open vet now"), no time offered, and an instant alert to you. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no time, and an alert to you.
6. **Never list**: never diagnose, never promise a result, never quote outside the table, never argue, never say it is human.
7. **Message format** for the summary it sends you: name, number, need, what was quoted, what was booked, urgency.

## Routing by time of day

| Time | Phone | Text / DM / chat |
|---|---|---|
| Open, staff free | Person answers | Person replies |
| Open, staff busy | 4 rings, then AI overflow or voicemail + text-back | Auto-acknowledge after 5 minutes of no reply; person replies at next break |
| Closed, evening | AI receptionist or voicemail + text-back | AI chat or auto-reply with booking link and "we reply by 8:30 a.m." |
| Closed, overnight (after 9 p.m.) | Same | Same; reminders wait until 9 a.m., offers and follow-ups until 10 a.m. |

Every automatic message in this table, open hours included, says: "Pet hurt or unwell? Call your vet or [emergency clinic] now." The AI and the booking link ask about bites, health, age and vaccines before any time is confirmed.

## By business type

- **Home-based solo**: Layers 1–2 plus AI on overflow all day is the highest-value setup, because "busy" is the normal state. See [solo-groomer-hands-busy-problem](../../pet-industry-specifics/solo-groomer-hands-busy-problem/_overview.md).
- **Mobile**: add service-area checking to steps 2–4 so out-of-area leads are told immediately and offered a waitlist by zone.
- **Salon with front desk**: person-first during hours; automation covers lunch, close and the Saturday rush.
- **Multi-location**: route by location chosen or ZIP; one shared lead inbox per location; identical price tables only where prices are identical.

## Monthly maintenance

- Call your own number during and after hours; submit your own form; DM yourself. Does everything fire?
- Read ten AI transcripts. Note wrong or missing answers; update the facts sheet.
- Check the price table against current prices.
- Check that opt-outs were honored and reminders still deliver on each carrier.
- Count: leads in, leads answered within target, booked, showed. Compare with last month.

## Worked math

Assumptions (unsourced estimates): 60 new leads a month across channels; before automation, 45% book. Layer 1–3 effects: missed-call text-back +3 bookings, follow-up sequence +4, reminders and no-show recovery +2 kept first visits. Layer 4 on after-hours: +3.

- Before: 27 booked, 23 kept (15% no-show).
- After Layers 1–3: 34 booked; kept at 8% no-show = 31, plus 1 recovered = about 32.
- After Layer 4: 37 booked, about 35 kept.
- Gain, only if you have 12 open slots: 12 kept first appointments a month × $85 = $1,020 in first tickets, or × $365.50 = $4,386 in first-year client revenue per month of leads, about $1,840 of it margin at 42% ([standard assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md); the first visit is included).
- Cost: $0–$60 a month for Layers 1–3 on typical software, $49–$149 for an AI receptionist plan ([Rosie](https://heyrosie.com/pricing)).

## How a groomer makes money with this

- Do Layer 1 this week and Layer 2 next week. Together they are about an afternoon of setup. Check the two rules above the map before you switch anything on.
- Do not skip to Layer 4. An AI receptionist feeding an untracked, unfollowed-up funnel sends more leads into the next leak.
- Put the monthly self-test on the calendar. Automations fail silently; the first sign may be a quiet week.
- Track the four counts (in, answered in time, booked, showed) monthly, so each new layer is judged on bookings added.
