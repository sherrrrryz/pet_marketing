---
title: AI rebooking and win-back — overview
domain: ai
type: ai-rebooking-and-winback
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [fundamentals.md, rebooking-cadence-by-coat-type.md, ai-timed-triggers.md, tools-and-vendors.md, playbook.md, winback-sequences.md, offer-strategy.md, message-templates.md, revenue-model.md, metrics-and-benchmarks.md, mistakes-and-failure-modes.md, by-business-type.md, groomer-departure-handover.md, standing-appointments-and-closed-books.md, midpoint-and-maintenance-visits.md, examples-and-case-studies.md, ../personalized-pet-owner-messaging/_overview.md, ../../ai-x-pet-grooming/grooming-software-ai-features/_overview.md, ../../ai-x-pet-grooming/no-show-prediction-and-prevention/_overview.md, ../../ai-x-marketing/predictive-analytics-and-churn/_overview.md, ../../no-code-workflows/rebooking-reminder.md, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../../01-marketing/email-sms-marketing/, ../../../01-marketing/customer-lifetime-value-unit-economics/, ../../../03-pet-marketing/rebooking-and-retention/_overview.md, ../../../03-pet-marketing/reminders-email-sms-winback/win-back-campaigns.md]
sourcing: mixed
last_updated: 2026-12-24
---

# AI rebooking and win-back — overview

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What this type covers

Getting every pet back on the right cycle, and recovering the ones that slipped off it. Three layers, in order of payback:

1. **Pre-book at checkout** — the next appointment is on the calendar before the dog leaves.
2. **Due reminders** — a message timed to each pet's own interval when no next appointment exists.
3. **Win-back** — a short, escalating sequence for clients who are 8, 12 and 26 weeks past their last groom.

"AI" here means two practical things, not a robot: (a) timing each message from that pet's coat type and its own visit history instead of one blanket "it's been 6 weeks" rule, and (b) using an LLM assistant (ChatGPT, Claude, Gemini) to find overdue pets in a CSV export and draft the messages when your grooming software cannot do it.

## Why it matters for grooming revenue

Grooming is a repeat-purchase business with a biological clock: hair grows, coats mat, nails lengthen. A dog on a 6-week cycle is worth 8.7 visits a year; the same dog drifting to 8.5 weeks is worth 6.1. At an $80 ticket that drift costs about $204 a year per dog in sales, or about $87 kept in a commission salon (math in [revenue-model.md](revenue-model.md)). Nothing new has to be sold and no ad has to be bought to get that money back; it only takes a date on the calendar and a well-timed text.

The software side is uneven. As of Dec 2026, MoeGo documents a true interval-based rebook reminder, but it stops sending once a client becomes "lapsed" ([MoeGo help](https://help.moego.pet/en/articles/11403266-communication-rebook-reminders)). Square's lapsed-booker automation fires at a fixed 3 months ([Square Community, Mar 2025](https://community.squareup.com/t5/Square-Marketing/Lapsed-booker-automation-timing/m-p/780880)). For DaySmart Pet, Gingr and Pawfinity I could not verify an interval-based rebook trigger in public documentation. That gap is exactly where a spreadsheet plus an LLM earns its keep.

## Map of this folder

| File | What it gives you |
|---|---|
| [fundamentals.md](fundamentals.md) | Definitions (prebook rate, due date, overdue ratio, lapsed, lost), the three-layer system, what "AI-timed" really means |
| [rebooking-cadence-by-coat-type.md](rebooking-cadence-by-coat-type.md) | Interval table by coat type and breed, how to recommend and record it, multi-pet households |
| [ai-timed-triggers.md](ai-timed-triggers.md) | Each pet's own interval, the overdue ratio, spreadsheet formulas and LLM prompts to detect overdue pets from a CSV |
| [tools-and-vendors.md](tools-and-vendors.md) | What MoeGo, Gingr, DaySmart Pet, Pawfinity, Square and others actually offer, with dated prices and "not verified" flags |
| [playbook.md](playbook.md) | 14-day setup, then a 20-minute weekly routine |
| [winback-sequences.md](winback-sequences.md) | The 8 / 12 / 26-week sequences: timing, channel, stop rules, what happens on reply |
| [offer-strategy.md](offer-strategy.md) | The offer ladder that avoids training clients to wait for discounts |
| [message-templates.md](message-templates.md) | Copy-paste SMS and email templates, plus prompts to generate personalized versions |
| [revenue-model.md](revenue-model.md) | Visits per year x ticket, worked for a salon, a mobile van and a home groomer |
| [metrics-and-benchmarks.md](metrics-and-benchmarks.md) | What to measure, published benchmarks with sources and their limits |
| [mistakes-and-failure-modes.md](mistakes-and-failure-modes.md) | The ways this goes wrong and how to prevent each |
| [by-business-type.md](by-business-type.md) | Salon, mobile, home-based, multi-location variations |
| [groomer-departure-handover.md](groomer-departure-handover.md) | When a groomer leaves: finding her clients in an export, reassignment rules, the 90-day outreach sequence, notes-based personalization prompts, non-solicit caveats by state, save-rate math |
| [standing-appointments-and-closed-books.md](standing-appointments-and-closed-books.md) | When capacity is the limit: scoring who gets standing slots by revenue per table hour, three kinds of waitlist, when to switch win-back off and raise prices |
| [midpoint-and-maintenance-visits.md](midpoint-and-maintenance-visits.md) | Bath-and-tidy, face-feet-fanny and nail visits between full grooms: who to offer by coat type, timing formulas, templates, contribution math and the cannibalization check |
| [examples-and-case-studies.md](examples-and-case-studies.md) | Every documented rebooking or win-back result found (grooming, salons, vets, dental) labelled by source type, plus four worked hypothetical cases including a holdout test |

## Closest related types

- SMS and email consent law (TCPA, state mini-TCPAs, CAN-SPAM): [../../risks-and-compliance/tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md). Rebook nudges and win-back texts are marketing messages; read that file before sending any. Nothing in this folder is legal advice.
- What each grooming platform ships: [../../ai-x-pet-grooming/grooming-software-ai-features/](../../ai-x-pet-grooming/grooming-software-ai-features/_overview.md)
- Appointment reminders, deposits and no-shows (a different job from rebooking): [../../ai-x-pet-grooming/no-show-prediction-and-prevention/](../../ai-x-pet-grooming/no-show-prediction-and-prevention/_overview.md)
- Personalizing by breed, birthday and season: [../personalized-pet-owner-messaging/](../personalized-pet-owner-messaging/_overview.md)
- Scoring churn risk more formally: [../../ai-x-marketing/predictive-analytics-and-churn/](../../ai-x-marketing/predictive-analytics-and-churn/_overview.md)
- Building the automation without code: [../../no-code-workflows/rebooking-reminder.md](../../no-code-workflows/rebooking-reminder.md)
- Add-ons to pair with the rebook: [../ai-upsell-and-add-on-recommendations/](../ai-upsell-and-add-on-recommendations/_overview.md)
- General (non-AI) marketing background: [../../../01-marketing/email-sms-marketing/](../../../01-marketing/email-sms-marketing/) and [../../../01-marketing/customer-lifetime-value-unit-economics/](../../../01-marketing/customer-lifetime-value-unit-economics/)

The routine this supports is in [rebooking and retention](../../../03-pet-marketing/rebooking-and-retention/_overview.md), and the campaign side is in [win-back campaigns](../../../03-pet-marketing/reminders-email-sms-winback/win-back-campaigns.md).

- [ai-seasonal-peak-planning](../../ai-x-pet-grooming/ai-seasonal-peak-planning/_overview.md): placing regulars before the holidays and filling January and February.

## How a groomer makes money with this

1. This week: start asking every client to pre-book at pickup using the script in [playbook.md](playbook.md). It costs nothing and is the largest lever.
2. This week: record a recommended interval for every active pet using [rebooking-cadence-by-coat-type.md](rebooking-cadence-by-coat-type.md).
3. Within 14 days: turn on your software's rebook reminder if it has one ([tools-and-vendors.md](tools-and-vendors.md)). It is marketing: send it only to clients who agreed to marketing texts and have not opted out, 10am-7pm Monday to Saturday, no legal holidays, with your business name, a STOP line and "Any change in health, or any bite, since last time? We'll confirm once you reply." Make sure it skips pets that have died and open complaints. If your software has none, run the weekly CSV check in [ai-timed-triggers.md](ai-timed-triggers.md).
4. Within 30 days, if you have open slots: send the one-time database win-back to opted-in clients whose last groom was 8+ weeks ago and who are past their own due date, using [winback-sequences.md](winback-sequences.md) and [message-templates.md](message-templates.md). Check opt-outs, deceased pets and open complaints again just before each send.
5. Monthly: track the five numbers in [metrics-and-benchmarks.md](metrics-and-benchmarks.md) and compare recovered revenue with the model in [revenue-model.md](revenue-model.md).
