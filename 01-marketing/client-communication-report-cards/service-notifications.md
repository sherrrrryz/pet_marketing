---
title: Service Notifications — Ready, Late, On My Way, Approval
domain: marketing
type: client-communication-report-cards
angle: service-notifications
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [frameworks.md, fundamentals.md, scripts-and-templates.md, ../booking-funnel/reminders-and-confirmations.md, ../upsell-cross-sell-average-ticket/pre-authorization-and-consent.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Service Notifications

Reminders before the day are in [reminders and confirmations](../booking-funnel/reminders-and-confirmations.md). This file covers the day itself.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The set

| Trigger | Message | Send |
|---|---|---|
| Drop-off | "[Pet] is checked in. Expected ready about [time]." | Within 15 minutes |
| Time moves 20+ minutes | "[Pet] needs a bit longer ([reason]). New time [time]." | As soon as known |
| 30 minutes before done | "[Pet] will be ready at [time]." | Optional |
| Done | "[Pet] is ready. Total $[x]. Pay here: [link]." | At finish |
| Not collected | "[Pet] is waiting for you. We close at [time]; late pickup is $[fee] after [time]." | Per posted policy |
| Mobile: en route | "On my way, about [n] minutes. Please have [pet] pottied and the driveway clear." | At departure |
| Mobile: delayed | "Running [n] minutes behind. Keep the slot or move it?" | Before the window starts |
| Approval needed | Call first, then "As discussed: [work], $[x]. Reply YES to confirm." | Before proceeding |

## What your software will send for you

DaySmart Pet has a checkbox in the appointment that texts "ready for pickup"; Gingr texts owners when the dog is ready; MoeGo lists its automatic pickup message under the top plan. Details and prices are in [tools-and-vendors.md](tools-and-vendors.md). On any other setup, save the messages above as snippets.

## Setting a ready time you can keep

Quote a window, then narrow it. At drop-off say "between 1:30 and 2:30, and I'll text you the exact time". When the dog goes under the dryer you know the finish to within about 20 minutes (unsourced estimate); send the time then. Owners forgive a late estimate and resent a missed promise.

A worked Saturday, six drop-offs at 8:30: quote ready times of 11:00, 11:45, 12:30, 1:15, 2:00 and 2:45 instead of "early afternoon" for all six. Each pickup gets its own few minutes for the handover and the rebook question.

## Late pickup sequence

| When | Message |
|---|---|
| At finish | "[Pet] is ready. We're open until [time]." |
| +60 minutes | "[Pet] is ready and waiting for you. What time should I expect you?" |
| 30 minutes before the fee starts | "A reminder that late pickup is $[fee] after [time], as in our policy." |
| Fee time | Call. Do not send a third text |

Only charge a fee the client agreed to at booking or intake.

## Approval requests

A decision is not a status ([fundamentals.md](fundamentals.md)). If the client does not answer:

1. Call, leave a voicemail, text at once, and call again 15 minutes later. Wording is in [tone-and-difficult-messages.md](tone-and-difficult-messages.md).
2. Do only the work and small fees already agreed in writing for today. Do not shave down or add anything else without a clear yes; no reply is not a yes. Pause and keep calling.
3. Note times of attempts in the record.

See [pre-authorization and consent](../upsell-cross-sell-average-ticket/pre-authorization-and-consent.md) for limits to set at intake: "Approve up to $20 of condition fees without a call."

## Timing and pickup flow

- Stagger ready times so pickups do not bunch.
- A firm ready text with total and pay link shortens the counter line and frees time for the rebook conversation.
- Kennel time is stress; faster pickup is also a welfare point.

## Automate or type

Automate: check-in, ready, en route. Type by hand: delays with a reason, anything about condition. An automatic "[Pet] had a great time!" after a hard session damages trust.

## Consent

These are informational texts; see [fundamentals.md](fundamentals.md) and [TCPA](../legal-compliance/tcpa-sms-and-calls.md). Keep promotions out of them so they stay informational.

## How a groomer makes money with this

- State a ready time at every drop-off and send one ready text with a pay link.
- Set a pre-approval dollar limit for small condition fees on the intake form to avoid stalled tables. It never covers a shave-down or short clip; that needs a clear yes each time.
- Mobile: an en-route text reduces waiting at the door; 5 minutes saved on 6 stops is 30 minutes a day, a large share of one more groom (hypothetical).
