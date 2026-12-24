---
title: Rebooking and win-back fundamentals for groomers
domain: ai
type: ai-rebooking-and-winback
angle: fundamentals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, rebooking-cadence-by-coat-type.md, ai-timed-triggers.md, winback-sequences.md, metrics-and-benchmarks.md, ../../foundations/ai-in-plain-english.md, ../../ai-x-marketing/predictive-analytics-and-churn/churn-and-lapse-scoring.md, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Rebooking and win-back fundamentals

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The core idea

Every pet has a correct grooming interval. Revenue leaks when the real interval is longer than the correct one, and it leaks completely when the pet stops coming. Rebooking work is the set of habits and messages that hold the real interval close to the correct one. Win-back is what you do after that has failed.

## Vocabulary (used the same way in every file in this folder)

| Term | Meaning |
|---|---|
| **Recommended interval** | The number of weeks you, the professional, say this pet should go between grooms. Set by coat type, haircut length, lifestyle. See [rebooking-cadence-by-coat-type.md](rebooking-cadence-by-coat-type.md) |
| **Personal interval** | What this pet has actually done: the average gap between its last several visits |
| **Target interval** | The interval you time messages from. Usually the recommended interval; for clients with a stable history, their personal interval if it is shorter |
| **Due date** | Last completed visit + target interval |
| **Pre-book (prebook)** | The next appointment is scheduled before the client leaves, or within 24 hours of the visit |
| **Rebook reminder / due reminder** | A message sent around the due date to a client with no future appointment |
| **Overdue ratio** | Days since last visit divided by target interval in days. 1.0 = due today. 1.5 = half a cycle late |
| **Overdue** | Past the due date, no appointment booked |
| **Lapsed** | Far enough past due that a normal reminder has failed. In this folder: 8+ weeks since last groom for a dog on a 4-6 week cycle, or an overdue ratio of 1.6 or more |
| **Lost** | 26+ weeks since last groom, or an overdue ratio of 5, whichever comes first. Assume they have another groomer or no longer have the pet until proven otherwise |
| **Win-back** | A deliberate short sequence to bring a lapsed or lost client back |
| **Reactivation rate** | Share of clients messaged in a win-back who complete a visit within a set window (use 30 days) |

## The three layers

**Layer 1: pre-book at checkout.** A human habit, supported by software. The groomer or front desk proposes a specific date at pickup. Trade guidance has said this for years; Groomer to Groomer's position is that every pet should leave with its next appointment already made ([Groomer to Groomer](https://www.groomertogroomer.com/pre-booking/)). AI adds little here except choosing the date (recommended interval) and catching clients who walked out without one.

**Layer 2: due reminders.** An automated message to anyone who has no future appointment as their due date approaches. This is where timing by pet matters most. A reminder at week 6 is late for a 4-week Shih Tzu and pointless for a 12-week Labrador.

**Layer 3: win-back.** A sequence at roughly 8, 12 and 26 weeks. Fewer messages, more personal, and an offer only late in the sequence. See [winback-sequences.md](winback-sequences.md) and [offer-strategy.md](offer-strategy.md).

Each layer catches what the one before missed. Most of the money is in layers 1 and 2; layer 3 is cleanup. Owners tend to do it backwards, sending a big discount blast to the whole list twice a year and never fixing checkout.

## What "AI-timed" actually means

Three levels, from simple to sophisticated. Use the lowest level that your tools support well.

1. **Rule by coat type.** Doodles get a reminder at 5 weeks, double coats at 8. A lookup table, no AI. Already far better than one blanket rule.
2. **Each pet's own interval.** The reminder date comes from that pet's recommended interval and its own history. MoeGo does this natively: expected date = last completed appointment + the client's grooming frequency, and it also displays a frequency calculated from visit history ([MoeGo help, grooming frequency](https://help.moego.pet/en/articles/12833982-client-grooming-frequency)). If your software does not, a spreadsheet does it with two formulas ([ai-timed-triggers.md](ai-timed-triggers.md)).
3. **Predictive scoring.** A model flags a client as at risk before they are overdue, from signals such as stretching intervals, a cancelled appointment not rescheduled, dropped add-ons, or a complaint. This exists in human-salon software: Zenoti markets an "AI Retention Manager" that scores each guest against their own booking rhythm ([Zenoti](https://www.zenoti.com/ai-workforce/ai-retention-manager)), and Phorest's "Client Reconnect" learns each client's routine per service ([Phorest support](https://support.phorest.com/hc/en-us/articles/360017457179)). As of Dec 2026 I could not verify an equivalent shipped inside a grooming-specific platform. A groomer can approximate it by handing a visit-history CSV (client IDs only: no surnames, phones, emails or addresses) to an LLM and asking it to list clients whose gaps are widening.

A second, separate use of AI is **writing**: an LLM turns one template into a message that mentions the pet by name, the coat issue that matters for that breed, and a specific open slot. That is covered in [message-templates.md](message-templates.md) and in [../personalized-pet-owner-messaging/](../personalized-pet-owner-messaging/_overview.md).

## Why a fixed-weeks rule misfires

Take three dogs last groomed 8 weeks ago:

| Dog | Target interval | Overdue ratio | Correct action |
|---|---|---|---|
| Goldendoodle in a fluffy trim | 5 weeks | 1.6 | Lapsed. Coat is likely matting. Personal message now |
| Schnauzer | 7 weeks | 1.14 | Slightly overdue. Standard reminder |
| Labrador, bath and deshed | 12 weeks | 0.67 | Not due. Say nothing |

A "you haven't been in for 8 weeks" blast sends the same text to all three. The doodle owner needed it three weeks ago, and the Lab owner learns to ignore you. The overdue ratio fixes that with one division.

## Rebooking versus reminding versus retention

These get mixed up, and the metrics differ:

- **Appointment reminders** go to people who already have an appointment, to stop no-shows. They are transactional. See [../../ai-x-pet-grooming/no-show-prediction-and-prevention/](../../ai-x-pet-grooming/no-show-prediction-and-prevention/_overview.md).
- **Rebook reminders and win-back messages** go to people with no appointment, to create one. They promote a purchase, so treat them as marketing messages that need the right consent. See [../../risks-and-compliance/tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md). Rules vary by state; check locally. Not legal advice.
- **Prebook rate** measures whether the next visit was scheduled at checkout. **Retention rate** measures whether the client actually came back within a window. A high prebook rate with many later cancellations is not retention. Zenoti's 2025 platform data for hair salons found that 72% of first-time rebooks were later cancelled, falling to 4% for guests rebooked two or more times ([Zenoti](https://www.zenoti.com/en-uk/thecheckin/salon-revenue-management-guide)); that is human hair, not dogs, but the lesson transfers: a first prebook needs a reminder and a reason, a habit holds itself.

## What you need before any of this works

- A **completed-visit date** for every pet (every platform has this).
- A **recommended interval** per pet or at least per client. Most shops have never recorded it.
- A **coat group** or breed field that is filled in.
- **Marketing consent and opt-out status** for text and for email, per client. A later STOP overrides an earlier yes.
- A **"do not contact / moved / pet deceased"** flag. Messaging a client about a dog that died is the single most damaging mistake in this whole area ([mistakes-and-failure-modes.md](mistakes-and-failure-modes.md)).

## How a groomer makes money with this

1. Write a recommended interval on every active pet's record this week. It is the input to everything else.
2. Stop using "weeks since last visit" alone. Sort your client list by overdue ratio and work from the top.
3. Fix layer 1 first: propose a specific date at every pickup. Then layer 2: one automatic due reminder, only to clients who agreed to marketing texts and have not opted out (10am-7pm Monday to Saturday, no legal holidays, business name and STOP line). Only then spend time on win-back, to the same opted-in clients.
4. Keep appointment reminders (transactional) and rebook or win-back messages (marketing) in separate templates with separate consent checks.
5. Add a deceased / moved / complaint / do-not-contact flag before sending a single win-back message, and check it and the opt-out list again just before every send.
