---
title: AI-timed triggers — each pet's own interval and overdue detection from a CSV
domain: ai
type: ai-rebooking-and-winback
angle: ai-timed-triggers
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [fundamentals.md, rebooking-cadence-by-coat-type.md, tools-and-vendors.md, playbook.md, winback-sequences.md, ../../data-and-integrations/export-and-cleanup.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../ai-x-marketing/predictive-analytics-and-churn/spreadsheet-and-llm-methods.md, ../../ai-x-marketing/ai-personalization-and-segmentation/llm-segmentation-from-a-csv.md, ../../no-code-workflows/rebooking-reminder.md, ../../../03-pet-marketing/reminders-email-sms-winback/rebook-nudge-templates.md]
sourcing: mixed
last_updated: 2026-12-24
---

# AI-timed triggers

A trigger is a rule that says "send this message to this client now". This file shows how to time triggers from each pet's own interval, and how to find overdue pets from a plain CSV export when your grooming software cannot do it for you.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The logic in one paragraph

For every pet: take the last completed visit, add the target interval, and you have a due date. Divide days since last visit by the target interval and you have the overdue ratio. Messages fire at fixed points on that ratio, so a 4-week dog and a 12-week dog are each contacted at the right moment for them.

## Trigger map

| Stage | Overdue ratio | Example: 5-week doodle | Example: 10-week Lab | Action |
|---|---|---|---|---|
| Not due | under 0.8 | weeks 0-4 | weeks 0-8 | Nothing |
| Pre-due nudge | 0.8 | day 28 | day 56 | Due reminder 1: "Milo is due the week of..." |
| Due | 1.0 | day 35 | day 70 | Due reminder 2 with two specific slots and "Any change in health, or any bite, since last time? We'll confirm once you reply" |
| Overdue | 1.2 | day 42 | day 84 | Personal check-in, mention coat consequence |
| Lapsed | 1.6 | day 56 (8 weeks) | day 112 | Win-back step 1 |
| Lapsed, late | 2.4 | day 84 (12 weeks) | day 168 | Win-back step 2, value-add offer |
| Lost | 5.0 or 26 weeks, whichever is first | day 182 | day 182 | Win-back step 3, last message, then stop |

For a 4-6 week dog these points land on the familiar 8, 12 and 26 weeks since last groom. For long-interval dogs the ratio stops you messaging a Lab owner at week 8 when the dog is not even due. Cap everything at 26 weeks: beyond that, treat the client as lost regardless of coat.

Every trigger carries the same three exclusions, checked again at the moment of sending: the client has a future appointment; the client has not agreed to marketing on that channel, or has opted out since (a STOP covers every pet on that number); the client or pet is flagged do-not-contact, open complaint, moved or deceased. Send marketing texts 10am-7pm Monday to Saturday, never on a legal holiday, with your business name and a STOP line.

## Choosing the target interval

- **Fewer than three visits on record:** use the recommended interval from [rebooking-cadence-by-coat-type.md](rebooking-cadence-by-coat-type.md).
- **Three or more visits, personal interval within 20% of recommended:** use the personal interval. It reflects real behavior.
- **Personal interval much longer than recommended** (a 5-week coat on a 9-week habit): time the reminder from the recommended interval for curly and drop coats, but word it as advice, not a nag. This is the group where a tighter cycle is worth the most ([revenue-model.md](revenue-model.md)).
- **Personal interval shorter than recommended:** use the personal one. Never slow a good client down.

MoeGo shows both numbers on the desktop client profile: the preferred frequency you set and a frequency calculated from visit history ([MoeGo help](https://help.moego.pet/en/articles/12833982-client-grooming-frequency), as of Dec 2026). If you are on MoeGo, compare the two there instead of building a spreadsheet.

## Method A: spreadsheet (Google Sheets or Excel)

Use this when your software can export appointments but has no interval-based reminder.

**Step 1. Export two files.** From your software's reports or client list, export (a) completed appointments for the last 18 months: client ID, pet name, appointment date, service; and (b) the client list: client ID, first name, pet name, breed, text consent, email consent, future appointment date if any. Export paths differ by vendor; see [../../data-and-integrations/export-and-cleanup.md](../../data-and-integrations/export-and-cleanup.md).

**Step 2. Build a `Visits` tab** with columns A = pet key (client ID + pet name), B = pet name, C = date, D = service. Remove no-shows and cancellations.

**Step 3. Build a `Pets` tab**, one row per pet:

| Col | Header | Formula (row 2) |
|---|---|---|
| A | Pet key | from export |
| B | First name | from export |
| C | Pet | from export |
| D | Coat group | from the cadence prompt or by hand |
| E | Recommended weeks | by hand or lookup |
| F | Visits (18 mo) | `=COUNTIFS(Visits!A:A,A2)` |
| G | Last visit | `=MAXIFS(Visits!C:C,Visits!A:A,A2)` |
| H | Personal interval (days) | `=IF(F2>=3,(G2-MINIFS(Visits!C:C,Visits!A:A,A2))/(F2-1),"")` |
| I | Target interval (days) | `=IF(H2="",E2*7,IF(H2<E2*7,H2,IF(H2<=E2*7*1.2,H2,E2*7)))` |
| J | Due date | `=G2+I2` |
| K | Overdue ratio | `=ROUND((TODAY()-G2)/I2,2)` |
| L | Future appointment? | from export (Y/N) |
| M | Stage | `=IF(L2="Y","booked",IF(TODAY()-G2>=182,"lost",IF(K2>=2.4,"lapsed-late",IF(K2>=1.6,"lapsed",IF(K2>=1.2,"overdue",IF(K2>=1,"due",IF(K2>=0.8,"pre-due","not due")))))))` |

Column H is the average gap: days between first and last visit divided by the number of gaps. It is simple and good enough; one long gap (a winter away) will inflate it, which is why column I falls back to the recommended interval when the personal one runs more than 20% long.

**Step 4. Filter column M** each Monday. A stage is not yet a send list: first remove everyone without marketing-text consent, everyone who has opted out, and any deceased, moved, complaint or do-not-contact record. Paste new exports into `Visits` weekly, or monthly at minimum.

**Step 5. Add a "last contacted" date and "message sent" column** so nobody receives the same step twice.

## Method B: LLM assistant with file upload

The $20-a-month tier of the main assistants can read a CSV and do this arithmetic: ChatGPT Plus and Claude Pro are $20 a month and Google AI Pro is $19.99 a month ([Yahoo Tech roundup, Nov 2026](https://tech.yahoo.com/ai/articles/upgrading-ai-chatbot-heres-much-090003350.html)). Verify current prices on each provider's page.

**Before uploading:** delete phone, email, address and last-name columns. The model needs only an ID, the pet name, breed, and dates. Keep the ID so you can match results back in your own system. See [../../risks-and-compliance/privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md).

```
I run a dog grooming business. Attached is a CSV of completed
appointments for the last 18 months with columns: client_id,
pet_name, breed, appointment_date, service. A second CSV lists
client_id values that already have a future appointment.

Today's date is [DATE]. Use code to do the calculations; do not
estimate by eye.

1. For each client_id + pet_name, find: number of visits, last visit
   date, and average days between visits (only if 3+ visits).
2. Assign a recommended interval in weeks from the breed using:
   curly/wool or doodle or poodle = 5; shih tzu, yorkie, maltese,
   havanese = 5; schnauzer or terrier = 7; golden, aussie, sheltie,
   bernese = 7; husky, malamute, samoyed, pyrenees = 10; lab, beagle,
   boxer, bulldog, pit mix, other short coat = 10; unknown = 6.
3. Target interval = average days between visits if it exists and is
   no more than 20% longer than the recommended interval; otherwise
   the recommended interval.
4. Overdue ratio = days since last visit / target interval.
5. Exclude anyone in the future-appointment file.
6. Label each pet: pre-due (0.8-0.99), due (1.0-1.19), overdue
   (1.2-1.59), lapsed (1.6-2.39), lapsed-late (2.4+), lost (182+
   days since last visit, overrides the others).
7. Return a downloadable CSV with: client_id, pet_name, breed,
   visits, last_visit, target_interval_days, due_date,
   overdue_ratio, label. Then show me counts per label and the 20
   pets with the most visits among lapsed and lapsed-late.

Flag any rows you could not parse instead of guessing.
```

**Check the output.** Pick ten pets you know well and confirm the last-visit date and label by hand. LLMs with a code tool are reliable at this arithmetic, but a mis-parsed date column (day/month swapped) will silently corrupt every row.

## Method C: at-risk before overdue

This is the predictive version. It catches the clients drifting away while they still look active. Run it quarterly on the same export:

```
Using the same appointment CSV, find clients who are NOT yet overdue
but show warning signs. For each client_id + pet_name with 4 or more
visits, calculate:
- the average gap of their earlier visits versus their last two gaps
- whether their most recent visit was a lower-priced service than
  their usual one
- whether they had a cancellation or no-show after their last
  completed visit (if a status column exists)

List pets whose last two gaps are at least 30% longer than their
earlier average, or who downgraded service, or who cancelled without
rescheduling. Give the reason in plain words for each. Sort by total
visits, highest first.
```

Hand this list to whoever has the best relationship with those clients. A call, or a short personal text to those who agreed to marketing texts, works better here than any automation, because these are your regulars.

## Automating the send

The spreadsheet produces lists; something still has to send. Options, in order of effort:

1. **Send from your grooming software.** Filter or tag the opted-in clients from the list and use the software's mass-text or campaign feature. Consent and opt-out handling stay inside a system built for it.
2. **A no-code automation** (Zapier or Make) that reads new rows in the "due" stage, checks consent, opt-outs, future appointments, and deceased, complaint and do-not-contact flags at the moment of sending, and only then sends through your SMS tool. A blank or unexpected value goes to you, not to the client. Build notes: [../../no-code-workflows/rebooking-reminder.md](../../no-code-workflows/rebooking-reminder.md).
3. **By hand for small lists.** A solo groomer with 150 clients will have 5-10 names a week. Texting the opted-in ones personally from the business line takes ten minutes and tends to get the best reply rate (unsourced estimate).

Do not let an LLM send texts unsupervised from a raw list. The model drafts; a consent-aware sending tool sends; a human spot-checks.

Wording for each nudge is in [rebook nudge templates](../../../03-pet-marketing/reminders-email-sms-winback/rebook-nudge-templates.md).

## How a groomer makes money with this

1. Run Method A or B once this week to see your real numbers: how many pets are due, overdue, lapsed and lost. Most owners have never seen this count.
2. Contact the "overdue" stage first, by text only if they opted in. Many are one message away from booking and need no offer.
3. Set the weekly rhythm: export Monday morning, filter by stage, remove opt-outs and flagged clients, send between 10am and 11am (Tuesday if Monday is a holiday), book replies the same day.
4. Run the at-risk prompt each quarter and personally call the top 20 by visit count, or text those who opted in. Losing a 10-visit-a-year client costs about $800 a year in sales at an $80 ticket.
5. Each month, compare the count in each stage with the month before. A shrinking "overdue" group and a growing "booked" group is the system working.
