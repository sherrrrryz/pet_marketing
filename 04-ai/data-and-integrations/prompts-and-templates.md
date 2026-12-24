---
title: Prompts and templates for grooming data — audit, cleanup, analysis, data dictionary, client update text
domain: ai
type: data-and-integrations
angle: prompts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, export-and-cleanup.md, data-you-need-to-capture.md, playbook.md, revenue-impact-and-metrics.md, ../prompt-library/operations-prompts.md, ../prompt-library/setup-prompts.md, ../foundations/limits-and-hallucination.md, ../foundations/privacy-basics.md, ../ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md, ../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../01-marketing/customer-lifetime-value-unit-economics/cohort-analysis.md, ../../03-pet-marketing/rebooking-and-retention/churn-diagnosis.md, ../../06-skills/analytics-and-reporting/anthropic-data--explore-data.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Prompts and templates for grooming data

Copy-paste prompts for an AI assistant that accepts file uploads (ChatGPT, Claude, Gemini or Copilot on a paid plan). They assume the three exports described in [export-and-cleanup.md](export-and-cleanup.md). The wider prompt collection is the [prompt library](../prompt-library/operations-prompts.md); migration-specific prompts are in [switching and data export](../ai-x-pet-grooming/grooming-software-ai-features/switching-and-data-export.md). Nothing here is duplicated from those.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Rules for every data prompt

1. **Upload the minimum.** Remove addresses, card details, gate codes, health notes and anything else the question does not need, and check the free-text notes for them. Use only an AI tool you have approved for client data, with training on your data off: [privacy basics](../foundations/privacy-basics.md).
2. **Make it show its work.** Assistants miscount and silently drop rows. Always ask for row counts in and out, and spot-check five results against the software. Why: [limits and hallucination](../foundations/limits-and-hallucination.md).
3. **Ask it to run code, not estimate.** Phrases like "use your data analysis tool" and "do not estimate" push the assistant to compute rather than guess.
4. **State today's date and your definitions** (active, overdue). The assistant does not know either.
5. **Ask for a file back**, not a table pasted in chat, for anything over 30 rows.

## The opener (paste first, once per session)

```
You are helping me analyse data from my pet grooming business. Today is [DATE].
I'm attaching [N] files exported from [SOFTWARE], with addresses, card details,
gate codes and health notes already removed: [list].

Rules for this whole conversation:
- Use your data analysis tool to compute every number. Do not estimate.
- Before any analysis, list each file's columns, row count, and date range, and
  tell me how the files link (which column is the client ID / pet ID).
- Tell me every assumption you make and every row you exclude, with counts.
- "Active" = at least one completed appointment in the last 12 months.
- "Overdue" = days since last completed visit is more than rebook interval x 7
  + 14, and there is no future appointment.
- If a pet has no rebook interval, estimate it as the median gap between its
  last 4 completed visits, rounded to whole weeks, and mark it as estimated.
- Do not use or repeat health notes. Do not send this data anywhere.
Confirm you understand, then do the file summary only.
```

## 1. Data audit

```
Run a data quality audit. Give me one table with count and % for each:
1. Active clients with a valid 10-digit US mobile number
2. Active clients with an email that looks valid
3. Active clients with SMS marketing consent = yes; how many have a consent date
4. Pets with breed blank or free-text that is not a recognised breed or mix
5. Pets with no weight
6. Pets with no rebook interval (before estimating)
7. Clients first seen in the last 90 days with no lead source
8. Probable duplicate clients (I check same mobile, or same last name and address, in my own software; you only flag client IDs sharing a pet name, breed and birth date)
9. Past appointments still showing a status of booked/scheduled
Then rank the nine problems by estimated annual revenue at risk, using my average
ticket of $[X] and showing your formula. Finish with the three fixes to do first.
```

## 2. Cleanup to the standard layout

```
Produce one cleaned file, one row per pet, with exactly these columns:
client_id, first_name, last_name, mobile, mobile_valid, email, zip,
sms_reminder_ok, sms_marketing_ok, sms_marketing_date, lead_source,
first_visit_date, pet_id, pet_name, breed, weight_lb, coat_type, rebook_weeks,
rebook_weeks_estimated, last_visit_date, next_appt_date, days_since_last,
days_overdue, visits_12m, spend_12m, usual_service, usual_groomer, status, flags

- Phones: digits only, 10 digits; mobile_valid = no if not 10 digits.
- sms_marketing_ok = yes only if the file shows a yes. Blank = no. If any
  duplicate of the client shows an opt-out or STOP, set it to no on every row.
  A STOP also sets sms_reminder_ok to no on every row with that number.
- Breed: map variants to one name per breed; list the mappings you made.
- status: active / lapsed (12-24 months) / dormant (24+ months).
- flags: DUPLICATE?, NO_MOBILE, BAD_EMAIL, NO_INTERVAL, and anything in notes
  suggesting the pet has died or the client moved (flag as CHECK_STATUS and quote
  the three words that made you think so).
Never delete a row. Give me the file as .xlsx plus a summary of counts per flag.
```

## 3. The overdue list (the monthly money prompt)

```
From the cleaned file, list pets where days_overdue >= 14, next_appt_date is
blank, status is active or lapsed, sms_marketing_ok = yes, mobile_valid = yes,
and flags does not contain CHECK_STATUS or DUPLICATE?.
Group them: A = 14-45 days overdue and visits_12m >= 4; B = 46-180 days;
C = more than 180 days. Sort each group by spend_12m, highest first.
Columns: group, client_id, first_name, pet_name, breed, last_visit_date,
days_overdue, usual_service, usual_groomer, spend_12m.
Tell me the count per group and the count I excluded for each reason.
Separately list overdue pets I cannot text (no consent or no valid mobile),
sorted by spend, so I can call them. Leave out CHECK_STATUS and anyone who
opted out or asked for no contact.
```

Then, for drafts:

```
Draft one text per group (A, B, C) in my voice: warm, plain, no exclamation
marks, under 300 characters, starts with [SALON NAME], uses [first_name] and [pet_name], offers two
specific slots as placeholders, asks "Any health change or bite since last
time?", ends with "Reply STOP to opt out." Group A has no
discount. Group C may mention [OFFER]. Give two variants of each.
```

Match the client IDs back to phone numbers inside your software, take out anyone who has since opted out, booked or complained and any pet you know has died or moved, and send from there, not from the assistant: 10am to 7pm, Monday to Saturday, not on a legal holiday. Consent rules: [TCPA and AI calls/texts](../risks-and-compliance/tcpa-and-ai-calls-texts.md).

## 4. Slipping regulars (early churn warning)

```
Find active pets whose most recent gap between visits is at least 30% longer
than their own median gap over the previous 4 visits, and who are not yet overdue
by my definition. These are regulars starting to stretch. List them with their
usual gap, latest gap, groomer and spend_12m. Is the pattern concentrated in one
groomer, one service, one ZIP code or the months after my price change on [DATE]?
Show the numbers behind any pattern you claim; say "no clear pattern" if there
is none.
```

Interpretation help: [churn diagnosis](../../03-pet-marketing/rebooking-and-retention/churn-diagnosis.md).

## 5. New-client return rate by source

```
For clients whose first visit was between [DATE] and [DATE] (at least 120 days
ago), calculate by lead_source: number of new clients, % who came back for a
second visit within 90 days, % still active today, and average spend in their
first 12 months (or to date). Sort by number still active. Flag any source with
fewer than 10 clients as too small to judge.
```

Method background: [cohort analysis](../../01-marketing/customer-lifetime-value-unit-economics/cohort-analysis.md).

## 6. Revenue per table hour (needs minutes recorded)

```
Using appointments with minutes recorded (or a MIN: tag in notes), calculate
revenue per hour by service and by breed, with the number of appointments behind
each figure. Ignore groups with fewer than 8 appointments. List the 10 lowest and
10 highest. For the 10 lowest, show what price would bring each to my target of
$[X] per hour.
```

Give clients 30 to 60 days' notice of a new price. The visit date decides which price applies.

## 7. Route density (mobile)

```
Count active clients, visits in the last 12 months and revenue by ZIP code. For
each ZIP show the usual day of week I visit. List ZIPs where I have fewer than 4
active clients (candidates to drop or surcharge) and ZIPs with overdue pets I
could win back on an existing route day.
```

Tell clients 30 to 60 days before a new surcharge starts.

## 8. Check the assistant's work

```
Pick 5 pets at random from the result. For each, show the raw rows from the
original files that you used, and the arithmetic. Then tell me anything about
these files that makes you less confident in the result.
```

Do the same five by hand in your software. If more than one is wrong, discard the result and restart with the opener.

## Template: data dictionary (one page, fill in once)

Paste this at the start of future sessions so the assistant and your staff use the same definitions.

```
DATA DICTIONARY — [BUSINESS], updated [DATE]
Source of truth: [SOFTWARE]. Exports: first Monday monthly, saved in [FOLDER].
Active client: completed visit in last 12 months.
Lapsed: 12-24 months. Dormant: 24+ months.
Overdue: days since last visit > interval x 7 + 14, no future appointment.
Rebook interval: weeks, per pet, set at checkout. Default if blank: [6].
Lead source options: [list of 8-10].
Appointment statuses that count as completed: [list]. No-show: [list].
Breed list: [where it lives]. Size bands: S <[20] lb, M [20-50], L [50-90], XL >[90].
Notes tags: MIN:<minutes>  COAT:<maintained|tangles|matted>  FLAG:<muzzle|senior|2person>
Consent fields: sms_reminder_ok, sms_marketing_ok (+ date, + method).
Who may export: [names].
```

## Template: annual "update your details" text

Sent to clients with reminder consent who have not opted out, as an account-servicing message. Leave out pets that have died. Keep it free of offers so it is not a marketing text.

```
Hi [First], it's [Salon]. We're updating our records for [Pet]. Is this still
your best mobile? Reply YES or send the new one, plus the best email for you. Reply STOP to opt out of texts.
```

At the next visit, ask for weight, vaccines and marketing opt-in in person.

## Template: front-desk consent ask

```
"We text appointment reminders. Would you also like the occasional text when we
have a last-minute opening or a seasonal offer? It's a few a month at most and
you can stop any time." 
[If yes: have them confirm on the tablet or by replying YES to the opt-in text.
Only then tick marketing consent, with the date, method and your initials.]
```

Verbal consent alone is weak evidence; a written or texted confirmation is what holds up. Send no marketing text until you have it. Not legal advice; see the compliance file linked above.

## How a groomer makes money with this

- **Save the opener and prompts 1-3 in a notes file.** The monthly routine becomes paste, upload, read.
- **Prompt 3 is the earner.** Run it monthly; everything else is quarterly.
- **Prompt 5 tells you where to look before you spend again.** A source with many new clients and few returns is costing you money, whatever the reason.
- **Prompt 6 finds underpriced work**, often worth more than any win-back: three breeds repriced by $10 at 40 grooms a month is $400 a month for no extra hours if clients stay, after 30 to 60 days' notice (about $190 after commission, payroll costs and card fees in a salon).
- **Always run prompt 8** before acting on numbers that surprise you.
