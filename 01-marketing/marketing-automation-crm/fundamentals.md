---
title: Marketing Automation and CRM — Fundamentals and Definitions
domain: marketing
type: marketing-automation-crm
angle: fundamentals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [./crm-fundamentals.md, ./frameworks.md, ./automation-map.md, ./data-hygiene-and-fields.md, ../email-sms-marketing/fundamentals.md, ../booking-funnel/fundamentals.md, ../legal-compliance/tcpa-sms-and-calls.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Fundamentals and Definitions

Plain-language vocabulary for everything in this folder. Sales reps for software use these words loosely; knowing the precise meaning is how you find out what a product really does.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The database words

| Term | Meaning | Grooming example |
|---|---|---|
| **CRM** (customer relationship management) | A database of people plus the history of every interaction with them, and tools to act on it | Your booking software's client list, if you use it that way |
| **Record** | One row: one client, one pet, one appointment, one lead | "Dana Ruiz" is a client record; "Mochi" is a pet record linked to her |
| **Field** (property, attribute) | One piece of information on a record | `mobile`, `coat_type`, `target_interval_weeks` |
| **Custom field** | A field you add because the software does not have it | `flexible_short_notice` (yes/no) |
| **Tag** (label, group) | A free-form marker on a record | `doodle`, `senior`, `prefers-Tuesday` |
| **Segment** (smart list, filter) | A saved rule that returns matching records and updates itself | "Last visit more than 9 weeks ago AND no future appointment AND marketing consent = yes" |
| **System of record** | The one place where a given fact is true; every other copy is downstream | Booking software for appointments; payment processor for saved cards |
| **Duplicate** | Two records for one real person or pet | "Dana Ruiz" and "D. Ruiz" with the same phone |
| **Suppression** | A rule that stops a message for some people | Do not send the rebook prompt to anyone with a future appointment |
| **Hard stop** | A suppression that overrides every flow, at once | [A pet has died](./automation-map.md#hard-stop-when-a-pet-has-died); the client asked you to stop |
| **Send window** | The hours a message may go out | Marketing texts: 10am-7pm client's time, Monday to Saturday, no legal holidays |

## The automation words

An automation is always three parts:

1. **Trigger** — the event that starts it. Two kinds: an *event* trigger (appointment booked, form submitted, call missed, payment failed) and a *date* trigger (48 hours before an appointment, 6 weeks after the last visit, 30 days before a vaccine expires).
2. **Condition** (filter) — who qualifies. "Only if no future appointment." "Only if marketing consent is yes."
3. **Action** — what happens: send a text, send an email, create a task for a person, add a tag, update a field, notify the owner.

Other terms:

| Term | Meaning |
|---|---|
| **Flow / sequence / journey / drip** | Several actions with waits between them, started by one trigger |
| **Exit condition** | The event that removes someone mid-flow (they booked; they replied STOP) |
| **Broadcast / campaign / blast** | A one-time send to a segment, started by a person, not a trigger |
| **Transactional message** | Information about a transaction the client already made: confirmation, reminder, receipt, ready for pickup |
| **Marketing message** | Anything that promotes a purchase: rebook prompts, win-back, offers. Needs a higher level of consent for texts; see [../legal-compliance/tcpa-sms-and-calls.md](../legal-compliance/tcpa-sms-and-calls.md) (US; not legal advice) |
| **Task** | An automation whose action is "tell a human to do something", used where a personal call beats a robot |
| **Merge field / token** | A placeholder filled from the record: `{pet_name}` becomes "Mochi" |

## The integration words

| Term | Meaning |
|---|---|
| **Native integration** | A connection the vendor built and supports (e.g. booking software to QuickBooks) |
| **API** | A documented way for other software to read and write your data. Some grooming platforms restrict it to their top plan; see [booking-software-as-crm.md](./booking-software-as-crm.md) |
| **Webhook** | The software pushes a notice to another tool the instant something happens |
| **Zapier / Make** | Middleman services that connect tools without code: "when X happens in app A, do Y in app B" |
| **Task / credit / operation** | The billing unit of those services; each action step that runs uses one |
| **Sync (one-way / two-way)** | Whether changes flow in one direction or both. Two-way sync between two contact lists is where duplicates and overwritten data come from |
| **Export / import** | A CSV or Excel file out of one tool and into another. The lowest-tech integration and always the fallback |

## The pipeline words

| Term | Meaning |
|---|---|
| **Lead** | Someone who asked about grooming and has not booked |
| **Pipeline** | The ordered stages a lead moves through: new, contacted, quoted, booked, showed |
| **Speed to lead** | Time from inquiry to first human or automatic reply |
| **Lost reason** | Why a lead did not book: price, no availability, no reply, bad fit |

Full pipeline design: [lead-pipeline.md](./lead-pipeline.md).

## Four facts that surprise owners

1. **Your booking software is already a CRM.** Buying a second one usually creates two lists that disagree. Add a general CRM only for what the booking tool cannot hold, typically leads. See [crm-fundamentals.md](./crm-fundamentals.md).
2. **The client and the pet are different records.** One owner, three dogs, three coat types, three intervals. A system that stores the interval on the owner cannot time messages correctly.
3. **Consent is data, not paperwork.** If "agreed to marketing texts on 3 March 2026 via intake form" is not a field on the record, you cannot filter on it and cannot prove it.
4. **An automation that is switched on is not the same as one that works.** Templates go stale, numbers get deregistered, a plan downgrade silently removes a flow. Test monthly; see [metrics.md](./metrics.md).

## How a groomer makes money with this

- Use the vocabulary to interrogate vendors: ask "what is the trigger, what conditions can I add, and what are the exit conditions?" for the rebook reminder. A product that cannot suppress on "has future appointment" will annoy your best clients.
- Decide the system of record for each fact once (appointments, cards, consent, leads) so staff stop maintaining two lists.
- Classify every message as transactional or marketing before turning it on; it determines which clients may receive it and keeps the texting number in good standing.
- Replace "I should text the people who haven't been in" with a saved segment and a trigger; that is the whole difference between a calendar and a CRM.
