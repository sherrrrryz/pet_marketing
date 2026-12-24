---
title: Marketing Automation and CRM — Mistakes and Failure Modes
domain: marketing
type: marketing-automation-crm
angle: mistakes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [./automation-map.md, ./data-hygiene-and-fields.md, ./frameworks.md, ./integrations-and-zapier.md, ./booking-software-as-crm.md, ./lead-pipeline.md, ../email-sms-marketing/mistakes.md, ../booking-funnel/mistakes.md, ../lapsed-customer-reactivation/mistakes.md, ../legal-compliance/tcpa-sms-and-calls.md, ../legal-compliance/mistakes.md, ../reviews-reputation/review-request-system.md, ../../04-ai/ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Mistakes and Failure Modes

Sixteen ways the database and automation layer goes wrong, grouped by cause, each with the symptom you will actually see and the fix. Messaging-content mistakes are in [../email-sms-marketing/mistakes.md](../email-sms-marketing/mistakes.md); funnel mistakes in [../booking-funnel/mistakes.md](../booking-funnel/mistakes.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Data mistakes

**1. Interval stored on nobody.** *Symptom:* the rebook feature exists but sends everyone a message at a flat 6 or 8 weeks, or sends nothing. *Fix:* `target_interval_weeks` per pet, set at checkout; backfill from visit history ([data-hygiene-and-fields.md](./data-hygiene-and-fields.md)).

**2. Consent as a vibe.** *Symptom:* "They gave us their number, so we can text them." No field, no date. *Fix:* separate marketing-consent field with date, source and wording; ticked by the client; never pre-ticked; never bulk-ticked for old clients. A spoken yes at the counter is not written consent. Marketing texts without proper consent create real legal exposure in the US; see [../legal-compliance/tcpa-sms-and-calls.md](../legal-compliance/tcpa-sms-and-calls.md). Not legal advice.

**3. Free text where a pick list belongs.** *Symptom:* 31 distinct values in "How did you hear about us". *Fix:* fixed list of 8-10; quarterly cleanup.

**4. Duplicates.** *Symptom:* a client gets two reminders, or a "we miss you" while a second record shows a booking. *Fix:* search by mobile before creating; monthly merge.

**5. Dead pets and moved clients left active.** *Symptom:* a birthday message for a dog that died in March. The owner posts the screenshot. *Fix:* `pet_status` field and the [hard stop](./automation-map.md#hard-stop-when-a-pet-has-died): mark the pet at once, clear queued messages, cancel future visits and billing, and check every other tool that sends.

**6. The owner's head as the database.** *Symptom:* preferences, quirks and promises exist only in memory; everything breaks the first week the owner is sick. *Fix:* if it changes what you do for the client, it gets a field or a dated note.

## Automation mistakes

**7. No suppression for a future appointment.** *Symptom:* your most loyal, pre-booked clients receive "time to book!" texts and reply, irritated, "I'm in on the 14th." *Fix:* condition `next_appt_date is blank` on every rebook, overdue and win-back row. If the software cannot do this, do not automate that row.

**8. Set and forget.** *Symptom:* a template still quotes last year's price or the old address; a flow was silently disabled by a plan change. *Fix:* monthly self-test from your own phone; automation inventory ([frameworks.md](./frameworks.md), automation debt).

**9. Automating the personal moments.** *Symptom:* a robot text after an injury, a complaint, a death, or to a ten-year client who has gone quiet. *Fix:* the automate/task/manual matrix: automate the noticing, hand the sending to a person.

**10. Review request with no circuit-breaker.** *Symptom:* the client who complained at pickup gets "How did we do? Leave us a review!" two hours later. *Fix:* complaint flag pauses the request (map row P3). Do not "fix" this with a rating gate that only sends happy clients to Google; that can conflict with Google policy and FTC rules ([review-request-system](../reviews-reputation/review-request-system.md), [ftc-reviews-and-endorsements](../legal-compliance/ftc-reviews-and-endorsements.md)).

**11. Stacked messages.** *Symptom:* reminder, review request, newsletter and overdue nudge for the second dog land within 24 hours. *Fix:* one marketing message per household per day and a weekly cap; household-level, not pet-level, throttling.

**12. Texting from a number nobody reads.** *Symptom:* clients reply "Can we do 2 pm instead?" into a void and no-show. *Fix:* replies route to a monitored inbox; say so in the message.

## Tool and integration mistakes

**13. Two tools, two truths.** *Symptom:* the email platform's "lapsed" segment includes people who were in last week, because it never receives visit dates. *Fix:* one system of record; one-way sync; no retention messages from a tool that cannot see the calendar ([crm-fundamentals.md](./crm-fundamentals.md)).

**14. Opt-outs that do not travel.** A STOP to a marketing text ends marketing texts *and calls* from the whole business. *Symptom:* a client unsubscribes in the email tool and keeps getting marketing texts from the booking tool, or re-appears after a re-import. *Fix:* integration recipe 5; keep opt-out records forever; apply the suppression list after every import.

**15. Buying the tier and not using it; or renting the list.** Two forms of the same error. *Symptom A:* paying for the plan with rebook and review automation while both are switched off. *Symptom B:* no export in two years, texting number owned by the vendor, and a vendor price rise you cannot walk away from. *Fix:* map audit after every plan change; monthly export; written answers on number ownership and export ([switching-and-data-export](../../04-ai/ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md)).

## Timing mistake

**16. Texts at the wrong hour.** *Symptom:* the rebook prompt fires at 8 pm or on Sunday because the trigger counts days, not hours. *Fix:* a send window of 10am-7pm in the client's time zone, Monday to Saturday, no legal holidays. If the software cannot hold a message, set the send time to late morning and pause the flow on Sundays and holidays, or send by hand. Rules: [texting law](../legal-compliance/tcpa-sms-and-calls.md).

## Pipeline mistakes (short list)

- **Counting bookings, not inquiries,** so the conversion rate is unknowable.
- **One reply and done:** no +4 hour or day-2 follow-up, or following up without asking first.
- **Treating "no availability" as lost** instead of waitlist.
- **Adding leads to the marketing list** without consent because they once asked a question.

Detail: [lead-pipeline.md](./lead-pipeline.md).

## A ten-minute self-check

| Question | If "no" |
|---|---|
| Can I list every automated message my business sends? | Do the map audit |
| Did I receive each of them on my own phone in the last 30 days? | Self-test |
| Can I filter "due, nothing booked, consented" in one step? | Mistakes 1, 2, 7 |
| Do STOP and unsubscribe update the client record? | Mistake 14 |
| Do I have an export dated within the last month? | Mistake 15 |
| Do I know how many inquiries came in last week? | Start the tracker |

## How a groomer makes money with this

- Fix 2, 5, 14 and 16 first: they are the ones that hurt people or break the law. Then fix 7, which stops annoying your most loyal clients.
- Fix 1 next: it decides whether the rebook engine can run at all.
- Fix 10 to protect your reputation.
- Fix 15 to stop paying for unused software and to keep the option of walking away. Every item here is free to fix; together they are the difference between owning automation and merely subscribing to it.
