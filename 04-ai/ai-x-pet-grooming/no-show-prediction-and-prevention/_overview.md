---
title: No-show prediction and prevention — overview
domain: ai
type: no-show-prediction-and-prevention
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./no-show-economics.md, ./risk-scoring-methods.md, ./reminder-sequences.md, ./deposit-and-policy-automation.md, ./backfill-workflow.md, ./tools-and-vendors.md, ./playbook.md, ./prompts-and-templates.md, ./by-business-type.md, ./numbers-and-benchmarks.md, ./metrics-and-mistakes.md, ./examples-and-case-studies.md, ./difficult-cases-and-scripts.md, ./platform-setup-walkthroughs.md, ../ai-booking-and-scheduling/, ../grooming-software-ai-features/, ../ai-receptionist-and-phone/, ../../risks-and-compliance/, ../../ai-x-pet-marketing/ai-rebooking-and-winback/, ../../../02-pet-grooming/no-shows-deposits/, ../../../01-marketing/booking-funnel/fundamentals.md, ../../../02-pet-grooming/no-shows-deposits/policy-design.md, ../../../05-lead-conversion/general/booked-to-show-conversion/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# No-show prediction and prevention — overview

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What this type covers

A no-show is a booked appointment where the dog never arrives (or, for a mobile groomer, nobody answers the door). A late cancel is a cancellation that arrives too late to refill the slot. Both leave a groomer standing at an empty table with the rent, van payment and wages still running.

This folder covers four things, in the order they pay back:

1. **Prevention** — reminders that ask for a confirmation, and a cancellation policy backed by a card on file or a deposit.
2. **Prediction** — a simple risk score that tells you which appointments on next week's calendar are most likely to fail, so the strict measures land on the few clients who need them and not on your regulars.
3. **Backfill** — a waitlist routine that refills a slot within minutes of it opening.
4. **Measurement** — knowing your real rate, by client type and by day, so you can tell whether any of it worked.

## Where AI actually fits (and where it does not)

Most of the result comes from plain automation that grooming software has shipped for years: timed texts, reply-to-confirm, card capture at booking. "AI" adds value in three narrower places:

- **Scoring.** A chatbot with a file-upload feature (ChatGPT, Claude, Gemini) can read an appointment export and compute no-show rates by client type, lead time and day of week in a few minutes, then help turn them into a point score. First delete names, phones, emails and addresses, and keep a client ID. See [risk-scoring-methods.md](./risk-scoring-methods.md).
- **Wording.** An LLM drafts reminder texts, policy language and difficult "we charged your card" replies in your voice. See [prompts-and-templates.md](./prompts-and-templates.md).
- **Backfill matching.** Ranking who to text first when a 2 pm doodle slot opens. Some software does this natively; an LLM can do it from a pasted waitlist with client IDs instead of names and numbers.

As of December 2026 I could not find a published, no-show-specific machine-learning risk score in MoeGo, Gingr, DaySmart Pet, Square Appointments or Vagaro. What those products ship is reminders, card-on-file and deposit rules, and waitlists (details and sources in [tools-and-vendors.md](./tools-and-vendors.md)). Prediction is something a small shop currently builds itself with a spreadsheet, which is realistic because the strongest predictors are simple: a history of no-shows and how far ahead the appointment was booked are the two factors most often found significant across 105 studies of appointment no-shows ([Dantas et al., Health Policy, 2018](https://pubmed.ncbi.nlm.nih.gov/29482948/)).

## Why it matters for revenue

- No measured grooming no-show rate has been published. One software vendor's estimate, with no data shown, is 8-15% for shops without systems and under 5% with reminders and a policy in place ([MoeGo, Apr 2026](https://www.moego.pet/blog/reduce-no-shows-pet-grooming)). Count your own before you use either number.
- For one salon groomer doing about 132 appointments a month at an $80 ticket, each percentage point of no-shows is about $106 a month. Moving from 10% to 4%, backfilling a third of what remains and collecting a fee on half of the rest is worth roughly $850 a month in revenue per chair, of which a commission salon keeps about $370. The full arithmetic is in [no-show-economics.md](./no-show-economics.md).
- For an owner who grooms or pays by the hour, almost none of the cost goes away with an empty slot. In a commission salon the groomer absorbs about half of the loss.

## Map of this folder

| File | What it gives you |
|---|---|
| [no-show-economics.md](./no-show-economics.md) | Dollar math per chair and per van, the cost formula, what a recovered slot is really worth, worked before/after example |
| [numbers-and-benchmarks.md](./numbers-and-benchmarks.md) | Sourced no-show rates for grooming, salons, vets and healthcare; what reminders, wording and deposits have been measured to achieve; how much to trust each number |
| [risk-scoring-methods.md](./risk-scoring-methods.md) | A point score a small shop can run from a CSV export, spreadsheet formulas, how to check it against your own history, what commercial tools do and do not predict |
| [reminder-sequences.md](./reminder-sequences.md) | Timing, reply-to-confirm setup, the escalation path for unconfirmed appointments, wording templates, texting-consent basics |
| [deposit-and-policy-automation.md](./deposit-and-policy-automation.md) | Card on file vs pre-authorization vs deposit vs prepay, who gets which, policy wording, setup paths by software, state-law and chargeback caveats |
| [backfill-workflow.md](./backfill-workflow.md) | Building a short-notice list, the wave-by-wave text blast when a slot opens, scripts, what each platform's waitlist really does |
| [tools-and-vendors.md](./tools-and-vendors.md) | MoeGo, Gingr, DaySmart Pet, Square Appointments, Vagaro: features and prices checked Dec 2026, with what could not be verified |
| [prompts-and-templates.md](./prompts-and-templates.md) | Copy-paste prompts: analyze my export, build my score, write my policy, write reminder variants, rank my waitlist, answer a fee dispute |
| [by-business-type.md](./by-business-type.md) | What changes for a salon, a mobile van, a home-based solo groomer and a multi-location group |
| [playbook.md](./playbook.md) | A 30-day setup plan, week by week |
| [metrics-and-mistakes.md](./metrics-and-mistakes.md) | The seven numbers to track, a monthly review routine, and the failure modes that undo the gains |
| [examples-and-case-studies.md](./examples-and-case-studies.md) | Documented results on deposits, card holds and reminders from grooming, restaurants, salons and vets, each labelled by source type; three worked hypothetical cases with before/after math |
| [difficult-cases-and-scripts.md](./difficult-cases-and-scripts.md) | Waiver matrix plus decision rules, word-for-word scripts and reply prompts for the chronic no-show regular, fee disputes, sick pets, mobile weather days, multi-pet households and clients who do not text |
| [platform-setup-walkthroughs.md](./platform-setup-walkthroughs.md) | Numbered click paths for reminders, card on file and deposits, cancellation policy and waitlist in MoeGo, Square Appointments, Vagaro, Gingr and DaySmart Pet, each step marked verified or not |

## Closest related types

- [`../ai-booking-and-scheduling/`](../ai-booking-and-scheduling/) — waitlists, gap filling, overbooking and buffers from the calendar side.
- [`../grooming-software-ai-features/`](../grooming-software-ai-features/) — full vendor feature matrix; this folder only covers the no-show-related parts.
- [`../ai-receptionist-and-phone/`](../ai-receptionist-and-phone/) — voice agents that can make confirmation calls and take reschedules.
- [`../../ai-x-pet-marketing/ai-rebooking-and-winback/`](../../ai-x-pet-marketing/ai-rebooking-and-winback/) — rebooking cadence; a client on a standing schedule no-shows less and is easier to backfill around.
- [`../../ai-x-marketing/predictive-analytics-and-churn/`](../../ai-x-marketing/predictive-analytics-and-churn/) — the same spreadsheet-and-LLM scoring approach applied to lapse and lifetime value.
- [`../../risks-and-compliance/`](../../risks-and-compliance/) — TCPA and state texting rules that govern reminder texts.
- [`../../no-code-workflows/`](../../no-code-workflows/) — building the reminder and waitlist automations outside your grooming software.
- [`../../../02-pet-grooming/no-shows-deposits/`](../../../02-pet-grooming/no-shows-deposits/) — the trade-side treatment of deposits and policies (non-AI).
- [`../../../01-marketing/booking-funnel/fundamentals.md`](../../../01-marketing/booking-funnel/fundamentals.md) — where booking friction (such as a deposit step) sits in the funnel.

Set the rules before the software: [no-show policy design](../../../02-pet-grooming/no-shows-deposits/policy-design.md). First-time clients need their own handling, covered in [booked-to-show conversion](../../../05-lead-conversion/general/booked-to-show-conversion/_overview.md).

## How a groomer makes money with this

1. Pull last 6-12 months of appointments from your software and count no-shows plus late cancels as a share of booked appointments. That one number tells you how big the prize is ([no-show-economics.md](./no-show-economics.md)).
2. Turn on a two-step reminder with reply-to-confirm this week. It costs nothing extra in most grooming software ([reminder-sequences.md](./reminder-sequences.md)).
3. Require a card on file for every online booking and a deposit for new clients and anyone with a prior no-show. Give existing clients 30 to 60 days' notice and get their written agreement first. In Quebec, charge no fee and keep no deposit ([deposit-and-policy-automation.md](./deposit-and-policy-automation.md)).
4. Score next week's calendar every Friday and call only the high-risk handful; take a deposit only where your published rule already covers that client ([risk-scoring-methods.md](./risk-scoring-methods.md)).
5. Keep a short-notice list of 20-40 flexible clients per groomer. When a slot opens, text it in waves: only clients who agreed to marketing texts and have not opted out, 10am-7pm Monday to Saturday, no legal holidays, with your business name, a question about any health change or bite since last time, and a STOP line; phone the rest ([backfill-workflow.md](./backfill-workflow.md)).
6. Review the rate monthly and adjust ([metrics-and-mistakes.md](./metrics-and-mistakes.md)).
