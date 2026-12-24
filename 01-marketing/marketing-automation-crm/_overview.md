---
title: Marketing Automation and CRM — Overview
domain: marketing
type: marketing-automation-crm
angle: _overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [./automation-map.md, ./data-hygiene-and-fields.md, ./booking-software-as-crm.md, ./lead-pipeline.md, ../email-sms-marketing/core-automated-flows.md, ../booking-funnel/reminders-and-confirmations.md, ../lapsed-customer-reactivation/win-back-sequences.md, ../retention-loyalty-memberships/rebooking-systems.md, ../legal-compliance/tcpa-sms-and-calls.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../../04-ai/ai-x-marketing/ai-crm-and-marketing-automation/, ../../05-lead-conversion/general/lead-tracking-crm-pipeline/]
sourcing: mixed
last_updated: 2026-12-24
---

# Marketing Automation and CRM — Overview

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What this type is

This type is the **plumbing** under every other retention and conversion topic in this domain: the customer database (who the clients and pets are, what they bought, what they agreed to receive), the rules that send the right message when something happens (automations), the connections between tools (integrations), and the list of people who asked about grooming and have not booked yet (the lead pipeline).

It does **not** contain message copy or channel strategy. Those live where the message belongs:

| Topic | Lives in |
|---|---|
| What each text and email says; flow timing | [../email-sms-marketing/core-automated-flows.md](../email-sms-marketing/core-automated-flows.md) |
| Reminders, confirmations, missed-call text-back, waitlist, intake | [../booking-funnel/](../booking-funnel/_overview.md) |
| Rebooking, memberships, loyalty | [../retention-loyalty-memberships/](../retention-loyalty-memberships/_overview.md) |
| Win-back of overdue and lost clients | [../lapsed-customer-reactivation/](../lapsed-customer-reactivation/_overview.md) |
| Consent law (TCPA, CAN-SPAM, state privacy) | [../legal-compliance/](../legal-compliance/_overview.md) |
| AI agents, AI receptionists, AI features inside grooming software | [../../04-ai/](../../04-ai/) |

This folder answers four questions those files assume are already solved: *Is the data good enough to trigger on? Which automations exist and which are switched on? Which tool does each one? What happens to an inquiry that does not book?*

## Why it matters for grooming revenue

- **Grooming is a date-driven repeat purchase.** Every client has a next-due date. A business that stores a per-pet interval and a consent flag can prompt every client on time at near-zero cost; one that does not relies on the owner's memory.
- **Most small businesses still run without a CRM.** In a 2023 survey of 1,500+ US small businesses commissioned by Zoho's Bigin with SMB Group, 56% did not use a CRM, and nearly half of those said they were too small to need one; 42% of users reported saving 5-10 hours a week ([Bigin / SMB Group](https://www.bigin.com/lp/state-of-customer-operations-2023.html) — vendor-sponsored). A groomer already has one: the booking software. The gap is usually that it is used as a calendar, not as a database.
- **Automations are only as good as three fields.** Mobile number, marketing consent and target interval decide whether the rebook prompt, the overdue nudge and the win-back can fire at all. See [data-hygiene-and-fields.md](./data-hygiene-and-fields.md).
- **Unbooked inquiries are invisible.** No booking tool shows the caller who was quoted and never called back unless someone writes it down. See [lead-pipeline.md](./lead-pipeline.md).

**What it is worth.** This layer makes other gains possible; it earns little by itself. In a [hypothetical commission salon](./revenue-impact.md), following up unbooked inquiries and saving time leave between -$700 and +$2,400 in the first year after costs, about $500 in the middle case. The larger gains from rebooking, reminders and win-back are counted in their own files. An earlier $11,000-$43,000 figure was revenue before groomer pay and counted many of those gains again.

## Map of this folder

| File | What it gives you |
|---|---|
| [fundamentals.md](./fundamentals.md) | Vocabulary: CRM, record, field, trigger, condition, action, system of record, sync |
| [crm-fundamentals.md](./crm-fundamentals.md) | What a CRM must do for a groomer, the two-record model (client + pet), build-or-buy decision |
| [data-hygiene-and-fields.md](./data-hygiene-and-fields.md) | A concrete field schema for client, pet, consent and lead records; cleaning routine |
| [client-list-cleanup-afternoon.md](./client-list-cleanup-afternoon.md) | **One afternoon, one spreadsheet:** clean the client list by hand, in the order that prevents harm first |
| [first-five-automations.md](./first-five-automations.md) | **The first five automations,** with settings, stop rules and a test script for each |
| [automation-map.md](./automation-map.md) | **Master table: every trigger and the message it sends, across the lifecycle, linking to the file that owns each flow** |
| [booking-software-as-crm.md](./booking-software-as-crm.md) | MoeGo, Gingr, Square Appointments, DaySmart Pet, Pawfinity, PetLinx, Vagaro: marketing features and prices, verified 24 Dec 2026, with what could not be verified |
| [integrations-and-zapier.md](./integrations-and-zapier.md) | Native integrations vs Zapier / Make; seven recipes; cost and failure handling |
| [lead-pipeline.md](./lead-pipeline.md) | Stages, response standards and a tracker for inquiries that have not booked |
| [frameworks.md](./frameworks.md) | Mental models: system of record, trigger-condition-action, automate-or-task, the suppression-first rule |
| [playbook.md](./playbook.md) | 30-day build from "calendar only" to a working CRM with six automations |
| [benchmarks.md](./benchmarks.md) | Sourced figures on CRM use, software cost, automation tooling cost; what has no benchmark |
| [tools-and-vendors.md](./tools-and-vendors.md) | The non-booking tools: general CRMs, automation platforms, forms, spreadsheets, with prices |
| [by-business-type.md](./by-business-type.md) | Salon, mobile, home-based, multi-location differences |
| [by-stage.md](./by-stage.md) | Launch, fill the book, raise prices, scale |
| [mistakes.md](./mistakes.md) | Sixteen failure modes and the fix for each |
| [examples.md](./examples.md) | Labeled hypothetical walk-throughs and what vendors publish |
| [scripts-and-templates.md](./scripts-and-templates.md) | Field dictionary to paste, automation spec sheet, lead tracker columns, vendor questions, weekly checklist |
| [metrics.md](./metrics.md) | Data-health, automation-health and pipeline numbers; a monthly scorecard |
| [revenue-impact.md](./revenue-impact.md) | Dollar model for a hypothetical 400-client salon |

No standard angle was skipped.

## The five highest-leverage actions

1. **Fill three fields for every active client: mobile number, marketing consent (with date), target interval per pet.** Nothing else in this folder works without them. Start with the [one-afternoon cleanup](./client-list-cleanup-afternoon.md).
2. **Print the [automation map](./automation-map.md) and mark each row On / Off / Manual.** Most shops find the reminder is on and the rebook prompt, overdue nudge and review request are off.
3. **Check which plan tier your booking software puts rebook reminders on.** Vendors gate this differently. Repaying a $90-$160 step takes about 3 to 5 extra grooms a month in a commission salon, or 1 to 2 if you groom yourself. [booking-software-as-crm.md](./booking-software-as-crm.md)
4. **Start a lead list today,** even on paper: name, phone, dog, date, next step. Follow up twice. [lead-pipeline.md](./lead-pipeline.md)
5. **Export the full client list monthly** and keep it outside the booking software. The database is the asset; see [../../04-ai/ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md](../../04-ai/ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md).

## How a groomer makes money with this

- Use the automations you already pay for, in this order. First test that STOP, a new booking and a pet's death each end the messages. Then turn on the due-date rebook prompt, only for clients with dated written consent to marketing texts, 10am to 7pm Monday to Saturday. It can bring back visits that were drifting later. The gain is modeled in [email-sms-marketing](../email-sms-marketing/revenue-impact.md).
- Keep the data clean enough that those messages reach people: every record with a wrong mobile number is a client who gets no reminder, no rebook prompt and no win-back.
- Work the unbooked inquiries: ask "OK if I check back by text?", then follow up twice. It costs a few minutes and helps only if you have open slots.
- Own the list: a monthly export means a software change, a vendor outage or a sale of the business does not cost you the client base.
