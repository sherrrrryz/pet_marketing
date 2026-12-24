---
title: Auditing 20 lost calls and threads for causes
domain: lead-conversion
layer: general
type: funnel-leak-diagnosis
angle: recorded-call-and-thread-audit
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [diagnostic-framework.md, leak-symptoms-and-fixes.md, prioritizing-fixes.md, ../lead-tracking-crm-pipeline/reason-codes-and-dispositions.md, ../phone-call-handling/call-scoring-rubric.md, ../phone-call-handling/call-tracking-tools.md, ../calling-texting-compliance/call-recording-laws.md, ../ab-testing-booking-funnel/small-sample-methods.md]
builds_on: []
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Auditing 20 lost calls and threads for causes

Your tracker says what the lead did: went quiet, said it cost too much, booked elsewhere. It does not say what you did just before that. This audit does. You review 20 lost leads, give each one a cause, and leave with one thing to fix.

It is different from two neighbours. The [call scoring rubric](../phone-call-handling/call-scoring-rubric.md) grades how well a person handled a call. [Weekly coaching](../front-desk-training-and-accountability/call-review-and-coaching.md) improves one person. This audit looks for a pattern across the shop. The method is model knowledge from quality-review practice, and the sampling figures are calculated.

Allow about two and a half hours: 20 leads at six minutes, plus set-up and tallying `(unsourced estimate)`.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Two codes per lead

Every lead here carries both:

- **Disposition code**: what the lead did. Staff already chose it from L1–L10 in [reason codes and dispositions](../lead-tracking-crm-pipeline/reason-codes-and-dispositions.md). That file owns the list.
- **Cause code**: what the business did that contributed. The owner assigns it here.

| Cause | Meaning | Evidence you must point to |
|---|---|---|
| C0 | Nothing we could reasonably have done | Clear need we cannot meet, handled well |
| C1 | Never answered | No human call or message to them |
| C2 | Answered too late | First human reply past your floor for that channel |
| C3 | No offer | Question answered, no specific time offered. Not a miss if the pet was sent to a vet, or the bite, health, age and vaccine answers were still missing |
| C4 | Bare price | Price given with no question asked and nothing about what it includes |
| C5 | No alternative | Wanted time was unavailable; no other time, hold or waitlist offered |
| C6 | Concern missed | They raised a worry and we skipped past it |
| C7 | Follow-up missing | Open thread, no second or third attempt |
| C8 | Wrong or off-putting information | Wrong price, wrong policy, too many rules or questions first (never count bites, health, age and vaccines) |
| C9 | No way to reach them | Name or mobile not captured |

**One primary cause per lead: the earliest failure that could have changed the result.** A lead answered a day late and then never followed up is C2. Note a second cause if you like, but tally only the first.

## Step 1: draw the sample

1. List every lead closed as lost in the last full month. Use two months if you have fewer than 25.
2. Keep L1–L5, L9 and L10. Leave out F, N and Z codes. Leave out L6–L8 too: cancellations and no-shows belong to [booked-to-show conversion](../booked-to-show-conversion/_overview.md), and L8 leads no longer need you.
3. Sort by date. Divide the count by 20 and take every *k*th lead. With 38 eligible leads, take every other one, then add one at random.
4. Do not swap a lead because it is dull or embarrassing. If a recording is missing, code from the log and mark it.

Do not pick from memory. You will remember the rude caller, not the eleven who said "OK, thanks".

L1 leads have no conversation to hear. Audit the trail instead: when they came in, who tried, when, and how many times.

**Recordings:** use only calls recorded with proper notice ([call recording laws](../calling-texting-compliance/call-recording-laws.md)). No recordings? Text and DM threads need no extra set-up, and the call log covers L1.

## Step 2: code each lead

Read or listen to the whole contact once before writing. Then fill one row:

```
# | Date | Channel | Staff disposition | My disposition | First human reply (min)
  | Time offered? Y/N | Attempts after going quiet | Cause C_ | Evidence (time stamp or quote)
  | Would I have booked? Y/N
```

Rules that keep it honest:

- **No evidence, no code.** Write the time stamp or their words.
- **Code what happened, not who did it.** Leave staff names off the sheet.
- **Do not use C0 to be kind.** Use it only when you would do nothing differently.
- **Change the disposition when it is wrong.** If staff chose L3 and price was never called too high, record what you heard.

## Step 3: check your own coding

Ask a second person to code five of the 20 without seeing your answers. If you agree on four or five, carry on. If you agree on three or fewer, your definitions are loose. Settle the differences, write the rule down and recode.

Then compare staff dispositions with yours. More than four mismatches in 20 means the monthly reason-code count needs retraining before you rely on it `(unsourced threshold)`.

## Step 4: tally and read it

| If a cause appears in | The true share of lost leads is probably between |
|---|---|
| 0 of 20 | 0% and 16% |
| 3 of 20 | 5% and 36% |
| 5 of 20 | 11% and 47% |
| 8 of 20 | 22% and 61% |
| 10 of 20 | 30% and 70% |
| 12 of 20 | 39% and 78% |

(95% Wilson intervals, treating the sample as random.)

Twenty is enough to find the big cause and too few to rank the small ones. A problem behind 10% of losses has an 88% chance of showing up at least once. Act on a cause with 6 or more. Treat 3 against 5 as a tie.

## Worked example (illustrative)

A salon lost 41 leads last month. Removing three no-shows leaves 38 eligible, and 20 are sampled.

| Cause | Count | Mostly from |
|---|---|---|
| C3 No offer | 8 | L2, L3 |
| C7 Follow-up missing | 4 | L1, L2 |
| C2 Too late | 3 | L1 |
| C5 No alternative | 2 | L4 |
| C1 Never answered | 1 | L1 |
| C6 Concern missed | 1 | L10 |
| C0 | 1 | L5 |

Staff had logged three of these as price losses. On two of them the caller never objected. The price was given, nobody offered a time, and the call ended.

**Sizing it:** 8 of 20 is 40%, so about 15 of the 38 lost leads. If offering two times recovers a quarter of them `(unsourced estimate)`, that is 3.8 bookings × $322 = **about $1,224 in first-year revenue a month**, or $513 in margin at $135 each ([standard assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md)). The interval is wide (22% to 61%), so read it as "worth fixing", not as a forecast.

## Step 5: from cause to fix

| Top cause | First fix |
|---|---|
| C1, C2 | [Call log audit](../missed-calls-and-after-hours/call-log-audit.md), then [five-minute playbook](../speed-to-lead/five-minute-playbook.md) |
| C3 | [Asking for the booking](../phone-call-handling/asking-for-the-booking.md) |
| C4 | [How-much call playbook](../pricing-disclosure-and-quotes/how-much-call-playbook.md) |
| C5 | [Hold-a-slot policy](../waitlists-and-full-book/hold-a-slot-policy.md) and waitlist |
| C6 | [Trust and risk objections](../objection-handling/trust-and-risk-objections.md) |
| C7 | [Cadence playbook](../follow-up-cadences/cadence-playbook.md) |
| C8 | Correct the price card; keep the questions on bites, health, age and vaccines before any time, and move other rules after the booking |
| C9 | Ask for the mobile number before the price |

Pick one. Log the start date, and repeat the audit in a quarter with the same codes and the same sampling rule.

**Telling the team:**

> "I went through 20 leads we lost. In eight of them we answered the question and never offered a time. That's a habit in the shop, not one person. This month we all ask about bites, health, age and vaccines, then finish with two times."

## Rescue list

While coding, mark any lead under 30 days old that you could still book. Contact them if they have not opted out, between 10 a.m. and 7 p.m. their time, Monday to Saturday, never on a legal holiday. Skip Pennsylvania and Washington numbers with no logged yes to follow-up ([state laws](../calling-texting-compliance/state-laws.md)):

> "Hi Dana, it's Jen at Happy Paws. You asked about a groom for Milo and I never offered you a time. I'm sorry about that. How old is he, any health problems or bites, and are his vaccines up to date? If your pet is hurt or unwell, please call your vet instead. If that's all clear, I'll send you two times."

## How a groomer makes money with this

- Pull last month's lost leads and mark every *k*th one until you have 20.
- If you have no recordings, start with 20 message threads tonight.
- Fix the one cause that appears six or more times and leave the rest alone for a month.
- Send the rescue message between 10 a.m. and 7 p.m., Monday to Saturday, never to anyone who opted out. Act on the bite, health, age and vaccine answers before you name a time. One or two bookings from it pay for the time.
- Repeat quarterly, and compare the top cause, not the decimals.
