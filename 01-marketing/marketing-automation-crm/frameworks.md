---
title: Marketing Automation and CRM — Frameworks and Mental Models
domain: marketing
type: marketing-automation-crm
angle: frameworks
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [./fundamentals.md, ./automation-map.md, ./data-hygiene-and-fields.md, ./integrations-and-zapier.md, ./mistakes.md, ../email-sms-marketing/frameworks.md, ../booking-funnel/frameworks.md, ../lapsed-customer-reactivation/frameworks.md, ../retention-loyalty-memberships/frameworks.md, ../growth-strategy-frameworks/theory-of-constraints.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Frameworks and Mental Models

Seven models for deciding what to store, what to automate and what to leave to a person. None needs software to apply. Channel and lifecycle models (lifecycle map, frequency budget, the interval clock, the commitment ladder) are in the sibling types listed in the frontmatter; these are the ones specific to the database and automation layer.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## 1. One system of record per fact

Every fact has exactly one home; all other copies are read-only. When two tools can both edit a phone number, you have two phone numbers within a month.

**Apply it:** fill in the table in [crm-fundamentals.md](./crm-fundamentals.md). Then for each integration ask "which side is allowed to write?" If the answer is "both", redesign.

## 2. Trigger – Condition – Action – Exit (TCAE)

Write every automation as four lines before touching software:

```
TRIGGER:   last_visit_date + target_interval_weeks − 10 days
CONDITION: next_appt_date is blank AND consent_sms_marketing = yes
           AND no opt-out AND pet_status = active AND no open complaint
           AND it is 10am-7pm, Mon-Sat, not a legal holiday (client's time)
ACTION:    send rebook text with two openings, asking about any change in health or any bite
EXIT:      appointment booked OR any request to stop OR pet marked
           deceased OR 2 messages sent
```

If you cannot write the condition or the exit, the automation is not ready. If the software cannot express the condition, the automation should be a staff task, not a message. A fill-in spec sheet is in [scripts-and-templates.md](./scripts-and-templates.md).

## 3. The Automate / Task / Manual matrix

| | **Low cost of a wrong or cold message** | **High cost of a wrong or cold message** |
|---|---|---|
| **High volume** | **Automate fully**: confirmations, reminders, ready-for-pickup, review request, due-date prompt | **Automate the detection, human sends**: overdue top-tier clients, complaint replies, failed membership payment after the second try |
| **Low volume** | **Template + manual send**: price-increase notice, holiday booking window | **Personal, by hand**: pet death, injury during a groom, firing a client |

The rule: automate the *noticing* for everything, and the *sending* only where a generic message cannot do damage. A task in someone's list ("Call Dana, Mochi is 3 weeks overdue, A-tier") is still automation.

## 4. Suppression first

Design who must **not** get a message before designing the message. The five universal suppressions: has a future appointment · opted out · pet deceased or inactive · do-not-contact / open complaint · received a marketing message in the last N days. Most automation damage comes from a missing suppression, not from bad copy. Global rules are listed in the [automation map](./automation-map.md).

## 5. The data value ladder

Not all fields are equal. Rank by what they unlock:

1. **Reachability**: mobile, email. Without it, nothing.
2. **Permission**: consent per channel. Without it, only transactional messages.
3. **Timing**: last visit, next appointment, interval per pet. Unlocks every retention trigger.
4. **Value**: visits and spend. Unlocks call-versus-automate and VIP treatment.
5. **Relevance**: coat type, add-ons, preferences. Unlocks better content and upsell targeting.
6. **Origin**: source, referrer. Unlocks budget decisions.

Fill the ladder from the bottom rung up for every active client before adding any field higher up. Schema: [data-hygiene-and-fields.md](./data-hygiene-and-fields.md).

## 6. Minimum viable stack

Add a tool only when a named row of the automation map cannot be done with what you have, and the row is worth more than the tool.

| Level | Stack | Typical monthly cost | Move up when |
|---|---|---|---|
| 0 | Paper book + phone | $0 | Immediately; reminders alone justify software |
| 1 | Booking software, entry tier + lead sheet | $29-$79 (vendor list prices in [booking-software-as-crm.md](./booking-software-as-crm.md)) | The Monday due-list takes over 30 minutes a week |
| 2 | Booking software tier with rebook / review automation | $100-$240 | Email design, multi-channel leads or several inboxes become the bottleneck |
| 3 | Level 2 + email platform + Zapier/Make for leads | +$20-$60 | Multiple locations, a marketing hire |
| 4 | Level 3 + shared inbox / all-in-one CRM or API work | +$100s | Rarely needed under 3 locations |

The test at each step: *which map row does this unlock, and how many extra grooms a month must it produce to cover its cost, at what you keep per groom?*

## 7. Automation debt

Every automation is a small machine that needs upkeep: templates quote old prices, a holiday-hours message is still running in February, the employee whose account owns the Zap has left. Debt grows with the number of automations, not their usefulness.

Controls:

- An **inventory** (one page: map ID, tool, owner account, last tested).
- A **monthly self-test** with your own phone as a fake client.
- A **kill rule**: any automation nobody can explain gets switched off.
- **Fewer, broader flows**: six that run correctly beat twenty-five that overlap.

## Applying the constraint view

A capacity-bound shop should point automation at its current constraint ([../growth-strategy-frameworks/theory-of-constraints.md](../growth-strategy-frameworks/theory-of-constraints.md)):

- **Empty slots** → lead pipeline, rebook prompt, win-back, last-minute list.
- **Full book** → waitlist, deposits, frequency upsell, membership; turn *down* acquisition automations.
- **Owner's time** → confirmations, intake, review requests, weekly digest.

## How a groomer makes money with this

- Write the TCAE four-liner for the rebook prompt and the overdue nudge tonight; the exercise exposes which fields are missing and which plan tier you need.
- Use the matrix to move your top 20% of clients from robot messages to call tasks; those households matter most, and a call shows it.
- Add the five suppressions before adding any new flow; each one prevents a message that costs a client.
- Apply the minimum-viable-stack test to every software pitch: name the map row and the grooms per month, or do not buy.
- Keep the inventory. The first time a number is deregistered or a template quotes last year's price, the page pays for itself.
