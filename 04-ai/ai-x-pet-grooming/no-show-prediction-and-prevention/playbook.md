---
title: 30-day playbook — from unknown no-show rate to a running system
domain: ai
type: no-show-prediction-and-prevention
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./_overview.md, ./no-show-economics.md, ./risk-scoring-methods.md, ./reminder-sequences.md, ./deposit-and-policy-automation.md, ./backfill-workflow.md, ./prompts-and-templates.md, ./metrics-and-mistakes.md, ./by-business-type.md, ../../adoption-roadmap/, ../../no-code-workflows/, ../../../02-pet-grooming/no-shows-deposits/]
sourcing: mixed
last_updated: 2026-12-24
---

# 30-day playbook

A week-by-week plan that takes about six to eight hours of owner time in total, then roughly 45 minutes a week to run. Each step points to the file with the detail. Menu names are given where they were verified in December 2026; otherwise look for the equivalent setting in your software. Time estimates are unsourced judgments.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Before you start: what you need

- Admin login to your booking software, and its payments feature switched on (card capture depends on it in every product reviewed in [tools-and-vendors.md](./tools-and-vendors.md)).
- A spreadsheet (Google Sheets or Excel).
- Optional: a paid chat assistant with file upload.
- One hour with no dogs on the table.

## Week 1 — Measure and stop the easy losses

**Day 1 (60 min): get the baseline.**
1. Export 12 months of appointments to CSV: client ID, appointment date/time, date booked, status, service, price, groomer.
2. Remove names, phones, emails and addresses if you will use an AI assistant.
3. Count booked, no-show, and cancelled within your window. Do it with a pivot table or with prompt 1 in [prompts-and-templates.md](./prompts-and-templates.md).
4. Compute failed-slot rate and monthly dollars lost ([no-show-economics.md](./no-show-economics.md)). Write both down with today's date.

**Day 2 (45 min): fix the reminders.**
1. Open reminder settings. Make sure there is a booking confirmation, a main reminder that asks for a Y/N reply, and a follow-up to unconfirmed appointments.
2. Set the main reminder to fire one day before your cancellation window closes (72 hours for a 48-hour window).
3. In MoeGo, add `{ReplyYConfirm}` and `{ReplyNCancel}` to the template; in other systems find the confirm/cancel-by-reply option or add a reschedule link.
4. Replace the text with the templates in [reminder-sequences.md](./reminder-sequences.md).
5. Set send times between 9 am and 7 pm.
6. Book a fake appointment for your own phone and watch the sequence arrive. Reply Y. Reply N on a second test. Confirm the calendar updates.

**Day 3 (30 min): status discipline.**
Agree with staff on exactly how to record outcomes: "No-show" only for no notice; cancellations get the real cancel time; refilled slots get a note or tag ("refilled"). Bad status data is the main reason the later steps fail.

**Mobile only:** add the "on my way" text and start collecting access instructions.

## Week 2 — Policy and commitment

**Day 8 (60 min): write the policy.**
1. Choose window, fees, deposit amount, exceptions, and how collected fees are shared with groomers ([deposit-and-policy-automation.md](./deposit-and-policy-automation.md)).
2. Generate the three versions (full, booking page, text) with prompt 4.
3. If you can, have a local attorney read it. At minimum check that the fee is 50% of the service, never the full price (in Quebec, no fee and no kept deposit), and that the deposit's refund terms are explicit.

**Day 9 (45 min): install it.**
1. Online booking: require a card on file. MoeGo: Online Booking > Settings > Payment > Payment requirement > "Require card on file (No-show protection)". Square (Plus plan): set the cancellation policy and a fee for each service. Vagaro: enable card capture or deposits in the Online Shopping Cart settings.
2. Add a deposit for new clients (or the closest your software allows, such as a deposit on the "new client first groom" service).
3. Add the policy to the intake form with a signature, and the short version to the booking confirmation text.

**Day 10 (30 min): tell existing clients.**
Send one message, then repeat at checkout for a month. Skip numbers that have opted out of texts; email or tell those clients in person:

```
Hi [FIRST NAME], a quick update from [SALON]. Starting [DATE] we ask for
[48] hours' notice to change an appointment, and bookings are held with a
card on file. Nothing changes for you if you come as planned or let us know
in time. There's never a fee if [PET] is ill. Full details: [LINK].
Please reply YES to agree. Thank you for helping us keep [PET]'s spot
reserved for [PET].
```

Give 30-60 days' notice before the first fee is charged, and charge only clients who have agreed to the policy in writing. Collect cards from regulars at their next checkout, not by chasing them.

## Week 3 — Scoring and backfill

**Day 15 (60-90 min): build the score.**
Follow Method A or B in [risk-scoring-methods.md](./risk-scoring-methods.md). Backtest it. If you have fewer than 30 failures in the export, skip the tuning and use the starter points or the three-question check.

**Day 16 (45 min): start the short-notice list.**
1. Create the tag or spreadsheet with the fields in [backfill-workflow.md](./backfill-workflow.md).
2. Seed it today with anyone who has asked for an earlier date. Ask overdue regulars at checkout or by phone whether they want to be on it; text them an opening only if they agreed to marketing texts.
3. Add the question to your booking script: "Want an earlier spot if one opens?"
4. Print the wave routine and both texts for the front desk.
5. Cancel a test appointment to see what your software's waitlist does on its own.

**Day 19, Friday (30 min): first weekly review.** See the routine below.

## Week 4 — Run it and tune

- Run the daily and weekly routines without changes for the whole week.
- Day 26: first fee situation will probably have occurred. Use the heads-up message and the one-waiver rule. Note how it went.
- Day 30 (45 min): first monthly review with prompt 8. Compare with the Day 1 baseline. One month is noisy at small volume, so look at direction and at the leading indicators: confirmation rate and the share of cancellations arriving before the window.

## The routines once it is running

**Daily (5-10 min, front desk or owner)**
- Check the inbox for free-text replies the system did not match ("yes we'll be there", "can we do Thursday instead").
- Filter appointments two days out for unconfirmed. For those in the Medium or High band, send the personal second ask or call.
- Any cancellation: start the backfill waves within 15 minutes and log the outcome. Text only opted-in clients, 10 am-7 pm Monday to Saturday, no legal holidays; outside those hours, phone.
- Mark yesterday's no-shows, send the heads-up message, and charge after the deadline you stated unless the pet was ill or has died, there was an emergency, the slot was refilled, it is their one waiver, or they never accepted the policy.

**Weekly, Friday (30 min)**
- Score next week. For each High appointment: deposit paid? personal text sent? backup candidate noted?
- Refresh the short-notice list from the overdue report (clients who agreed to marketing texts only) and take off anyone who opted out.
- Glance at the week: failures, refills, fees charged and waived.

**Monthly (45 min)**
- Run the seven metrics in [metrics-and-mistakes.md](./metrics-and-mistakes.md).
- Review every fee waived and every complaint.
- Change one thing only (a reminder wording, the deposit scope, a wave size) so you can tell what worked.

**Quarterly (60 min)**
- Re-run the band backtest and adjust points.
- Prune the short-notice list.
- Move clients who have kept two bookings since a missed one off the deposit rule and tell them; it is a small loyalty moment.

## Rollout order if you can only do one thing a week

1. Reply-to-confirm reminder, timed before the window.
2. Card on file for online booking.
3. Short-notice list and the wave routine.
4. Deposit for new clients.
5. Weekly risk score.

This order runs from cheapest and least risky to most involved. Items 1-3 are worth doing even if you never build a score.

## How a groomer makes money with this

1. Block the Day 1 hour this week and get the baseline number; nothing else can be judged without it.
2. Do Day 2 the next morning. Reminders with a Y/N reply are the fastest gain and cost nothing extra on most plans.
3. Finish the policy and card-on-file install by the end of week 2, with notice to clients.
4. Have the first Friday review on the calendar as a recurring 30-minute event.
5. At Day 30, multiply the change in failed slots by your ticket and compare with the hours spent. At $80 a slot, four recovered slots a month is $320 of revenue, about $136 kept in a commission salon or $310 for an owner who grooms.
