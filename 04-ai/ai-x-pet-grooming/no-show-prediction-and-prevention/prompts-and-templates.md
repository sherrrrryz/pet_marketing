---
title: Prompts and templates for no-show analysis, scoring, policy and messages
domain: ai
type: no-show-prediction-and-prevention
angle: prompts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./_overview.md, ./risk-scoring-methods.md, ./reminder-sequences.md, ./deposit-and-policy-automation.md, ./backfill-workflow.md, ./metrics-and-mistakes.md, ../../prompt-library/, ../../foundations/, ../../risks-and-compliance/, ../ai-client-communication-and-records/, ../../../02-pet-grooming/no-shows-deposits/enforcement-scripts.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Prompts and templates

Copy-paste prompts for a general chat assistant (ChatGPT, Claude, Gemini or similar). Prompts 1-3 and 8 need a plan with file upload and a data-analysis (code-running) tool. Replace everything in [BRACKETS].

**Before uploading any export:** delete the columns with client names, phone numbers, emails and addresses. Keep a client ID, pet size or breed if you want it, dates, status, service, price and staff. Check your assistant's data-use settings. See [`../../risks-and-compliance/`](../../risks-and-compliance/).

Message templates for the reminder sequence itself are in [reminder-sequences.md](./reminder-sequences.md); the policy template and fee heads-up are in [deposit-and-policy-automation.md](./deposit-and-policy-automation.md); waitlist texts are in [backfill-workflow.md](./backfill-workflow.md). This file holds the prompts that produce and adapt them.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## 1. Measure my no-show problem

```
I run a [salon / mobile / home-based] dog grooming business with [N] groomers.
Attached is a CSV of appointments for the last [12] months. Columns:
[LIST YOUR COLUMN NAMES AND WHAT EACH MEANS, INCLUDING THE STATUS VALUES].

Use your data analysis tool to run the numbers on the file itself. Do not
estimate. Then:
1. Tell me how many rows you read and flag any data problems (blank dates,
   duplicate rows, odd statuses).
2. Classify each appointment as Completed, No-show, Late-cancel (cancelled
   less than [48] hours before the appointment) or Early-cancel.
3. Give me the failed-slot rate = (No-show + Late-cancel) / all booked
   appointments, overall and by month.
4. Break the rate down by: new vs returning client (new = no earlier
   completed visit), lead time (0-6, 7-27, 28-55, 56+ days between booking
   and appointment), day of week, time of day (before 11, 11-2, after 2),
   groomer, and service type.
5. For each breakdown show the count of appointments and failures, not only
   the percentage, and mark any group with fewer than 30 appointments as
   "too small to trust".
6. Estimate the revenue lost per month using the price column.
Finish with the three biggest patterns in plain English.
```

## 2. Build and backtest a risk score

```
Using the same file, build a simple point score that predicts which
appointments fail (No-show or Late-cancel). Rules:
- Only use information known BEFORE each appointment: the client's count of
  prior no-shows and late cancels in the previous 12 months, number of prior
  completed visits, lead time in days, day/time, and [card on file Y/N if
  present].
- Do not use name, address, zip code, breed, or anything about the person.
- Start from these points: 1 prior no-show +3; 2 or more +5; each prior late
  cancel +1 (max 2); new client +3; 1-2 prior visits +1; lead time 28-55
  days +1; 56+ days +2; no card on file +2; 6+ visits with no no-shows -2.
- Score every historical appointment, group into Low (2 or less), Medium
  (3-5) and High (6+), and show me the actual failure rate and count in each
  band.
- If High is not at least 3 times Low, adjust the points using what the data
  shows, keep them as small whole numbers, and show the before/after table.
- Tell me honestly if there is too little data to tune anything.
Finally, write the score as one Google Sheets formula, assuming these
columns: [G = prior no-shows, H = prior late cancels, I = prior completed
visits, J = lead time days, K = card on file Y/N].
```

## 3. Score next week

```
Attached are (1) my appointment history and (2) next week's bookings. Using
the scoring rules below, calculate a risk score for each of next week's
appointments from each client's history. Return a table sorted highest
first: client ID, pet, day/time, groomer, score, band, and the one or two
reasons for the score. Then list the appointments where I should make a
confirmation call, and separately those my published deposit rule already
covers. My rule: [PASTE RULE]. Do not suggest a deposit outside it.

Scoring rules: [PASTE YOUR FINAL POINT TABLE]
```

## 4. Draft my cancellation policy

```
Write an appointment and cancellation policy for my dog grooming business.
Facts:
- Business: [NAME], [salon / mobile / home-based], [CITY, STATE].
- Cancellation window: [48] hours. Late-cancel fee: [50]% of the service.
  No-show fee: [50]% (never the full price; in Quebec, no fee at all).
  Late arrival grace: [15] minutes.
- Deposit: [$25] for new clients, holiday weeks [LIST], and the next two
  bookings after a missed appointment. Refundable with notice.
- We never charge for pet illness, a pet that has died, real emergencies, or when the slot gets
  refilled. The first miss in any 12 months is waived.
- [MOBILE ONLY: no one home after 10 minutes = missed appointment.]

Write three versions: (a) full policy for the intake form, under 250 words,
numbered, with a signature line and a card-on-file authorization sentence;
(b) a 2-sentence version for the online booking page; (c) a 160-character
version for the booking confirmation text. Tone: warm, direct, no legal
jargon, no exclamation marks, explains why the policy exists (one groomer,
one dog, time reserved). Then list anything in it I should have a local
attorney check for [STATE].
```

## 5. Reminder variants in my voice

Take names, phones and addresses out of the sample texts first.

```
Here is how I write to clients: [PASTE 3-4 REAL TEXTS YOU HAVE SENT].
Here is my current 72-hour reminder: [PASTE].

Write 3 alternative versions, each about 300 characters, that:
- start with "[SALON]:", then the pet's name, day and time;
- ask for a reply of Y to confirm or N to cancel, as single letters;
- ask "Any change in health, or any bite, since last time?";
- mention that cancelling now lets a dog on the waitlist take the spot;
- do not mention fees or threaten anything;
- keep the merge fields exactly as written: [FIRST NAME] [PET] [DAY] [TIME]
  [GROOMER].
Make each version take a different angle (waitlist benefit / the groomer has
set time aside / simple and brief) so I can test which gets more replies.
Also give me a Spanish version of the best one.
```

## 6. Rank my waitlist for an opening

Paste only clients who agreed to marketing texts and have not opted out. Leave out new clients until a person has read their answers on bites, health, age and vaccines. Check the opt-out list again before sending, and send 10 am-7 pm Monday to Saturday, no legal holidays.

```
A slot just opened: [DAY], [START TIME], [LENGTH] minutes, with [GROOMER].
[MOBILE: the stop before is in [AREA], the stop after is in [AREA].]

Here is my short-notice list (client ID, pet, size, usual service, usual
duration in minutes, preferred groomer, days/times available, area, weeks
since last groom):
[PASTE ROWS — NO OWNER NAMES, PHONES OR ADDRESSES]

Rank the best 8 candidates using these rules in order: service fits in the
time available; groomer match; [mobile: closest to the stops before/after];
most overdue; longest on the list. Show the top 4 as "wave 1" and the next 4
as "wave 2". For each wave-1 person write a personalized text under 320
characters that starts with "[SALON]:", offers the slot, asks for "any change in
health, or any bite, since last time", says the first reply that's clear to book
gets it and to call the vet instead if the pet is unwell, and ends "Reply STOP to
opt out". Do not offer a discount. Then remind me to text only clients who agreed
to marketing texts, and to read each answer before I confirm.
```

## 7. Reply to a fee complaint

Decide first. If the client never accepted the policy, it was their first miss, the pet was ill or has died, or the slot was refilled, waive the fee.

```
A client is upset about a missed-appointment fee. Draft a reply for me to
send by text.
Situation: [WHAT HAPPENED, DATES, WHAT REMINDERS WERE SENT, WHETHER THEY
REPLIED].
Client history: [N] visits over [N] years, [N] previous missed appointments.
Their message: "[PASTE, NAMES AND NUMBERS REMOVED]"
My decision: [waive it as their one-per-year courtesy / keep the fee / split
the difference by applying it as credit to their next groom].

Write a reply under 500 characters that acknowledges their frustration
first, states the facts without blame, gives my decision plainly, and ends
with a concrete next step (rebooking link or date options, with "Any change in
health, or any bite, since last time?" before anything is confirmed). If the pet is ill or
hurt, instead say to call their vet, no charge, no dates. If it has died, only
condolences. No sarcasm, no
policy lecture, no "as per our policy".
```

## 8. Monthly review

```
Attached is this month's appointment export plus the previous 3 months.
Calculate and compare, with counts: failed-slot rate; pure no-show rate;
late-cancel rate; share of cancellations that came before the [48]-hour
window; confirmation rate (if a confirmed column exists); backfill rate (if
a refilled column exists); new-client failure rate vs returning; fee dollars
collected. Show a small table, month by month, and the 3-month rolling
figure. Then tell me in 5 bullet points what changed, whether any change is
bigger than normal month-to-month noise given my volume, and the one thing
to fix next month.
```

## 9. Project instructions (set once)

If your assistant supports saved projects or custom instructions, store this so every later prompt is shorter:

```
You are helping the owner of [BUSINESS NAME], a [TYPE] dog grooming business
in [CITY, STATE] with [N] groomers, about [N] appointments a month and an
average ticket of $[N]. Our cancellation window is [48] hours. We use
[SOFTWARE]. Definitions: failed slot = no-show or late cancel that was not
refilled. When I give you data, always run calculations on the file with
your analysis tool, show counts alongside percentages, and say when a group
is too small to draw conclusions from. When you write client messages, use
short, warm, plain sentences, the pet's name early, and never threaten.
If a pet is hurt or ill, the message says to call the vet now, no charge, and
offers no date. If a pet has died, only condolences. Any message that offers a
time asks "Any change in health, or any bite, since last time?" first. Any
marketing text goes only to clients who agreed, names my business and ends
"Reply STOP to opt out".
Never invent numbers; if something is not in the data, say so.
```

## Checking the AI's work

- Ask it to state the row count it read. If your export has 4,800 rows and it says 1,000, it sampled.
- Spot-check one figure yourself with a filter in the spreadsheet (for example, count of No-show rows in March).
- If the answer contains a rate with no count behind it, ask for the count.
- Messages it drafts are drafts. Read each once aloud before saving it as a template.

Give the assistant your tone by pasting in the [enforcement scripts](../../../02-pet-grooming/no-shows-deposits/enforcement-scripts.md).

## How a groomer makes money with this

1. Run prompt 1 on a 12-month export this week. The output is your baseline and your list of where the failures concentrate.
2. Run prompt 2, paste the resulting formula into a sheet, and use prompt 3 (or the sheet) every Friday.
3. Use prompt 4 to produce the three policy versions and install them in the booking flow, intake form and confirmation text.
4. Use prompt 5 to refresh reminder wording each quarter; keep the version with the higher confirmation rate.
5. Keep prompt 6 open on the front-desk computer for the moment a slot opens.
6. Run prompt 8 on the first Monday of each month.
