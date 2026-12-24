---
title: 30-day data and integrations playbook — from messy records to a monthly AI review of your book
domain: ai
type: data-and-integrations
angle: playbook
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, data-you-need-to-capture.md, export-and-cleanup.md, grooming-software-apis-and-integrations.md, connecting-tools.md, backups-and-security.md, prompts-and-templates.md, revenue-impact-and-metrics.md, ../adoption-roadmap/first-week-quick-wins.md, ../no-code-workflows/lead-form-to-booking.md, ../ai-x-pet-marketing/ai-rebooking-and-winback/playbook.md, ../risks-and-compliance/compliance-checklist.md, ../../03-pet-marketing/reminders-email-sms-winback/win-back-campaigns.md, ../../03-pet-marketing/rebooking-and-retention/rebooking-at-checkout-scripts.md, ../../02-pet-grooming/no-shows-deposits/deposits-and-card-on-file.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# 30-day data and integrations playbook

A sequence for an owner who has never exported their data and has no integrations beyond what came with the software. Total owner time: about 10 hours across four weeks, then 45 minutes a month. Time and result figures are estimates from practice, not published benchmarks.

The order is deliberate: **protect, clean, use, then connect.** Most owners want to start at "connect". The money is in "use".

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Before you start

You need:

- Owner login to the grooming software
- A paid AI assistant account with file upload and training on your data switched off ([privacy basics](../foundations/privacy-basics.md))
- A cloud drive folder only you control
- Your consent wording and how opt-ins were collected ([compliance checklist](../risks-and-compliance/compliance-checklist.md))

## Week 1: protect and measure (2.5 hours)

| Day | Task | Time | Done when |
|---|---|---|---|
| 1 | Two-factor login on reset email, grooming software, payment processor, Google Business Profile | 30 min | All four show two-factor on |
| 1 | Export clients, pets, appointments (24 months + future). Save dated copies to the cloud folder | 20 min | Three files open and show this week's new clients |
| 2 | Send the vendor email from [grooming-software-apis-and-integrations.md](grooming-software-apis-and-integrations.md) | 5 min | Sent |
| 3 | Run the data audit prompt ([prompts-and-templates.md](prompts-and-templates.md)) on a copy of the export, with addresses, notes, gate codes and card details deleted first | 30 min | You have the nine counts from the audit table in [data-you-need-to-capture.md](data-you-need-to-capture.md) |
| 4 | Write down your baseline numbers (below) | 20 min | Saved in the folder |
| 5 | Give each staff member their own login; restrict export rights | 45 min | No shared logins remain |

**Baseline to record** (you will compare at day 30 and day 90):

```
Date: ________
Active clients (visit in last 12 months): ____
Active clients with valid mobile: ____ (___%)
Active clients with marketing text opt-in on file: ____ (___%)
Pets with rebook interval: ____ (___%)
Pets overdue 14+ days with no future appointment: ____
Duplicate client records: ____
New clients last 90 days with lead source: ____ (___%)
Grooms last month: ____   Revenue last month: $____
```

## Week 2: clean (3 hours)

| Task | Time | Notes |
|---|---|---|
| Run the cleanup prompt; get the standard-layout file | 40 min | Seven jobs in [export-and-cleanup.md](export-and-cleanup.md) |
| Decide on flagged duplicates; merge in the software | 45 min | Start with duplicates that have future appointments |
| Mark deceased pets, moved-away clients, do-not-book | 30 min | Ask your groomers; they know who is gone |
| Fix the top 50 clients by 12-month spend: phone, email, interval | 45 min | In the software, not just the sheet |
| Set rebook intervals for pets missing one, using the estimated values | 20 min | Check anything under 3 or over 12 weeks |

Change two habits the same week, so the data stays clean:

- **Check-in:** "Is 555-0142 still the best mobile for you?" and update weight.
- **Checkout:** record minutes on the table, set the next appointment or the interval. Script help: [rebooking at checkout](../../03-pet-marketing/rebooking-and-retention/rebooking-at-checkout-scripts.md).

Tape a card at the desk:

```
CHECK-IN: confirm mobile · weight · coat today
CHECKOUT: minutes · add-ons · next date (or weeks) · any new flag
NEW CLIENT: how did you hear? · both text boxes on the form
```

## Week 3: use (2.5 hours)

This is the week that pays.

**Step 1. Build the overdue list (20 min).** Re-export so the list reflects this week. Filter: days overdue ≥ 14, no future appointment, status active or lapsed, marketing opt-in = yes, not flagged. Prompt in [prompts-and-templates.md](prompts-and-templates.md).

**Step 2. Split it into three groups (10 min).**

| Group | Definition | Message |
|---|---|---|
| A. Slipping regulars | 14-45 days overdue, 4+ visits in the last 12 months | Friendly nudge, no offer |
| B. Lapsed | 46-180 days overdue | Nudge with a soft reason to come back |
| C. Long gone | 180+ days | One message; small offer or new-service news |

**Step 3. Draft and send (45 min).** Have the assistant draft one message per group in your voice using pet name and first name only. Read every draft. Right before sending, take out anyone who has since opted out, booked, complained or lost the pet. Send through your grooming software or text tool so opt-outs are honoured automatically, between 10am and 7pm, Monday to Saturday, not on a legal holiday. Example for group A:

```
Hi [First], it's [Your name] at [Salon]. [Pet] is about due for a tidy-up.
I have [day] at [time] or [day] at [time]. Want one? Any health change
or bite since last time? Reply STOP to opt out.
```

Offering two specific slots is generally held to get more replies than "book anytime" (unsourced; test it on your own list). More templates and offer logic: [AI rebooking and win-back playbook](../ai-x-pet-marketing/ai-rebooking-and-winback/playbook.md) and [win-back campaigns](../../03-pet-marketing/reminders-email-sms-winback/win-back-campaigns.md).

**Step 4. Handle no-mobile and no-opt-in clients (30 min).** These cannot get a marketing text. Phone the top 20 by spend personally, unless they asked you not to call; email the rest, with your postal address and an unsubscribe link ([email rules](../risks-and-compliance/email-rules-can-spam.md)). Ask for the opt-in when they come in.

**Step 5. Ask the four other standing questions (30 min).** Top 20 spenders with no future appointment; new clients from 60-120 days ago who never returned; services or breeds with the lowest revenue per table hour (if you have minutes); lead sources ranked by clients still active.

**Step 6. Log results (15 min).** A simple sheet: date sent, group, number sent, replies, bookings, revenue. Without this you will not know whether to repeat it.

## Week 4: connect, but only where the answers point (2 hours)

Use the vendor's reply and the decision path in [connecting-tools.md](connecting-tools.md).

| If | Then | Time |
|---|---|---|
| A built-in reminder, review request, rebook nudge or accounting sync is switched off | Turn it on. This is the first "integration". Rebook nudges: only clients who agreed to marketing texts. Review requests: only if every client gets the same public link whatever they rate (test by rating yourself low) | 30 min |
| You get web or social leads and reply slower than 5 minutes | Build lead form → instant text: [recipe](../no-code-workflows/lead-form-to-booking.md) | 2 hours |
| Your platform has a webhook or Zapier trigger on checkout and no built-in review request | Build that one flow, sending every client the same public link | 2 hours |
| You are on Square | Connect the assistant read-only and re-ask this month's questions live | 30 min |
| None of the above | Stop. Book the monthly routine and move on | 0 |

Then finish the month:

- [ ] Fill in the connection list in [backups-and-security.md](backups-and-security.md)
- [ ] Make the quarterly offline backup
- [ ] Put the 45-minute monthly routine in your calendar for the first Monday
- [ ] Re-run the baseline and compare

## What good looks like at day 30 and day 90

Targets are unsourced estimates for a business that started with typical gaps.

| Measure | Start (typical) | Day 30 | Day 90 |
|---|---|---|---|
| Active clients with valid mobile | 88-92% | 94% | 97%+ |
| Pets with rebook interval | 40-70% | 90% | 95% |
| Duplicate client records | 3-6% | under 1% | under 1% |
| New clients with lead source | 30-60% | 85% | 90%+ |
| Overdue pets with no future appointment | 12-18% of active pets | down a quarter | down a third to a half |
| Win-back bookings per month (salon; a solo should expect 1-5) | 0-3 | about 16 | about 6 (the list shrinks as you clear it) |

## Worked example: three businesses, one month

| | Home-based solo | Mobile van | 3-groomer salon |
|---|---|---|---|
| Assumptions | 5 dogs/day, $70, about 180 active clients | 6 dogs/day, $110, about 220 active clients | 440 grooms/month, $80, about 700 active clients |
| Overdue list after cleanup | 22 | 28 | 96 |
| Booked at 17% (unsourced estimate) | 4 | 5 | 16 |
| First-visit sales (kept after groomer pay, fuel, supplies, card fee) | $280 ($260) | $550 ($470) | $1,280 ($540) |
| If half resume at 7 visits/year, sales (kept) | $980/yr ($910) | $1,925/yr ($1,645) | $4,480/yr ($1,900) |
| Owner hours in the 30 days | 6 | 7 | 10 |
| Out-of-pocket | $20 assistant | $20 assistant | $20-40 assistant + Zapier |

Capacity check: a solo groomer with a full book should not send a 22-person win-back; there is nowhere to put them. Use the list to replace your least profitable slots or to justify a price increase instead, with 30-60 days' notice ([price increases](../../03-pet-marketing/price-increases-and-communication/)). A van should filter the list by ZIP so recovered clients fall on existing route days.

## If you only have two hours

1. Two-factor login on email and grooming software (20 min).
2. Export and save (20 min).
3. Overdue-list prompt on the export with addresses, emails, phone numbers and notes columns deleted, skipping cleanup, but manually remove anyone you know has moved or lost their pet (40 min).
4. Contact the top 20 (40 min): text those with a marketing opt-in on file and no later STOP, between 10am and 7pm Monday to Saturday, no legal holidays; phone the others, unless they asked you not to call.

It is cruder and will include a few wrong numbers, but it reaches the clients who matter most.

## How a groomer makes money with this

- **Week 3 is the revenue week.** Do not let weeks 1-2 expand to fill the month; a 90%-clean list sent now beats a perfect list sent in March.
- **Send in small batches** of 20-30 so the phones and the calendar can absorb replies, and so one bad draft does not reach everyone.
- **Pair win-back with card on file or a deposit** for clients who lapsed after repeat no-shows, once they agree to it in writing: [deposits and card on file](../../02-pet-grooming/no-shows-deposits/deposits-and-card-on-file.md).
- **Repeat monthly.** The first run clears the backlog; later runs catch slipping regulars at 2-3 weeks overdue, when a nudge still works.
- **Add one integration only when a monthly task has annoyed you three months running.** That is the signal it is worth automating.
