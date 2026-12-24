---
title: Groomer departure handover — keeping a departing groomer's clients
domain: ai
type: ai-rebooking-and-winback
angle: groomer-departure-handover
applies_to: [salon, mobile, multi-location]
revenue_lever: retention
related: [_overview.md, ai-timed-triggers.md, winback-sequences.md, message-templates.md, by-business-type.md, examples-and-case-studies.md, standing-appointments-and-closed-books.md, ../personalized-pet-owner-messaging/_overview.md, ../../ai-x-pet-grooming/ai-client-communication-and-records/, ../../ai-x-pet-grooming/ai-hiring-and-staffing/, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../../02-pet-grooming/hiring-training-retention/non-competes-and-client-ownership.md, ../../../02-pet-grooming/hiring-training-retention/turnover-cost-math.md, ../../../03-pet-marketing/how-owners-choose-and-switch-groomers/switching-triggers.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Groomer departure handover

When a groomer leaves, her regulars are the largest block of clients a shop can lose in a single week. This file covers the part AI and a spreadsheet can do: finding exactly whose clients they were, ranking them, matching each to a new groomer, and writing a personal handover message from the groom notes. The employment-law side (non-competes, who owns the list, the notice-day checklist) is in [../../../02-pet-grooming/hiring-training-retention/non-competes-and-client-ownership.md](../../../02-pet-grooming/hiring-training-retention/non-competes-and-client-ownership.md); this file links to it and does not repeat it.

Applies to shops with employees. If the departing groomer was a booth renter or independent contractor, the clients are generally hers, and this sequence should not be run on her book.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What is at stake: dollar math

Assumptions (state your own): the departing groomer has 180 active pets, an $82 average ticket and 7 visits per pet per year.

```
Annual revenue attached to her book:  180 x $82 x 7  = $103,320
Each 10 points of save rate:          18 pets x $574  = $10,332 a year
```

| Scenario | Save rate | Revenue kept | 
|---|---|---|
| No plan; clients find out when they call | 45% (unsourced estimate) | $46,494 |
| Handover sequence below, run within 7 days | 65% (unsourced estimate) | $67,158 |
| Difference | 20 points | $20,664 a year |

After the new groomer's pay with payroll cost, supplies and card fees, a commission salon keeps about 43% of sales, so the 20-point difference is roughly $8,900 of contribution for about 15 hours of owner time.

**How solid are those save rates?** Not very, and they are marked as estimates for that reason. I found no measured save rate for grooming. The nearest published figures are from hair salons:

- One Wisconsin salon owner reported keeping more than 60% of a departed stylist's guests after emailing every guest seen in the past year, offering a $20 shopping pass and personally apologizing to each ([Salon Today, Dec 2018](https://www.salontoday.com/articles/three-strategies-to-recoup-guests-after-a-stylist-leaves-your-salon)). That is one owner's self-report, written by someone who also sells a stylist-matching tool.
- A 2010 Salon Today reader survey found under a third of guests said they would follow a departing stylist, with more than half undecided; a later consumer survey reported 84% saying they would be likely to follow a favorite stylist ([Salon Today, 2010](https://www.salontoday.com/articles/beauty-pulse-why-stylists-fly-the-salon-coop); [Salon Today, later survey](https://www.salontoday.com/articles/86-of-americans-will-switch-salons-to-follow-their-favorite-stylist); both seen as search summaries, not opened first-hand). Stated intent in surveys swings widely; neither is a forecast.

Plan on a range of 40-75% and measure your own (formula at the end).

## Step 1: find her clients in an export

Export 18-24 months of completed appointments with at least: client ID, client name, pet name, breed, appointment date, service, price, **staff member**, status. Add a second export of future appointments.

"Her client" is not "anyone she ever groomed". Use the last four completed visits per pet:

| Tier | Rule | Typical handling |
|---|---|---|
| A — exclusive | All of the last 4 visits (or all visits if fewer than 4, minimum 2) were with the departing groomer | Owner phone call, then text |
| B — primary | At least half of the last 4, including the most recent | Personal text or email |
| C — incidental | One or two visits, not the most recent | No special message; normal reminders |

**Spreadsheet method.** Sort by pet, then date descending. Number each pet's visits (`=COUNTIFS(A$2:A2, A2)` on the sorted sheet gives 1 for the latest visit, 2 for the one before, and so on). Filter to rows numbered 1-4, then build a pivot table with pet as rows, staff as columns and count as values. Tier A is where the departing groomer's count equals the row total.

**LLM method.** Upload the CSV to an assistant with file analysis (ChatGPT, Claude or Gemini). First delete client names, phone numbers, emails and addresses, which this step does not need, and keep the client ID to match results back ([../../risks-and-compliance/privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md)).

```
Attached is my appointment export. Columns: [LIST COLUMNS].
The groomer who is leaving is recorded in the staff column as "[NAME]".
Today is [DATE]. Her last day is [DATE].

For each pet, look only at COMPLETED appointments and take the 4 most recent.
Classify:
- Tier A: all of those visits were with [NAME] (pets with only 1 visit are
  Tier C)
- Tier B: at least half were with [NAME] AND the most recent one was
- Tier C: everything else that includes [NAME]
Ignore pets whose last visit was more than [26] weeks ago.

Return a table, one row per pet in Tier A or B, with: client ID, pet, breed,
tier, visits in last 12 months, revenue in last 12 months, average days
between visits, date of last visit, date of next booked appointment (blank
if none), and the name of any OTHER groomer who has groomed this pet.
Sort by revenue, highest first. Show the row counts per tier and tell me
how you handled anything ambiguous. Do not guess missing values.
```

Check ten rows by hand against the client records before trusting the list.

## Step 2: rank and reassign

Work the list in this order: (1) Tier A or B with an appointment in the next 14 days, (2) top 30 by 12-month revenue, (3) everyone else in Tier A, (4) the rest of Tier B.

Reassignment rules, in priority order:

1. A groomer who has already groomed this pet (the last column of the export).
2. Skill match: hand-scissored doodles and drop coats go to the groomer who does that work well; large double coats to whoever does the best, safest deshed.
3. Same weekday and time as the client's usual slot. Keeping the slot matters more to many clients than who holds the clippers (unsourced estimate).
4. Behavior and health notes: seniors, biters and anxious dogs go to the most experienced handler.
5. Load: do not put more on one groomer than her calendar can absorb; an offered slot four weeks late is a lost client.

```
Here is the Tier A/B list and my remaining groomers with their strengths
and open capacity per week: [PASTE BOTH].
Propose a new groomer for each pet using these rules in order: [PASTE THE
FIVE RULES]. Keep each client's usual weekday where possible. Flag any pet
where no good match exists and any groomer who would exceed her capacity.
Output a table: pet, proposed groomer, reason in under 12 words.
```

## Step 3: the outreach sequence

| When | Who | Channel | Purpose |
|---|---|---|---|
| Day 0 (notice given) | Owner + departing groomer | In person | Agree the wording and the last day. Ask her to introduce her replacement in person where there is overlap |
| Days 1-2 | Top 30 by revenue, and anyone booked in the next 14 days | Owner phone call | Personal, before they hear it elsewhere |
| Days 1-3 | All Tier A/B with a future appointment | Text or email about that appointment | Confirm the slot stays, name the new groomer |
| Days 3-7 | Tier A/B with no future appointment | Text or email | Tell them, offer two specific slots. Marketing: opted-in clients only |
| First visit with new groomer | Each client | In person + next-day text | 15 minutes extra on the slot; owner or manager greets; ask how the cut was |
| Day 30 | Tier A/B with no visit and no booking | One follow-up, opted-in clients only; check opt-outs, deceased pets and complaints first | Then into the normal [winback-sequences.md](winback-sequences.md) |
| Day 60 and 90 | Owner | Review | Save rate by tier and by new groomer |

A message about an existing appointment is an appointment notice. A message inviting someone with no appointment to book is marketing and needs the consent described in [../../risks-and-compliance/tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md). Send those texts only to clients who agreed to marketing texts and have not opted out, 10am-7pm Monday to Saturday, no legal holidays. When in doubt, make the call yourself.

## Templates

**Owner phone call (top clients)**

> "Hi [FIRST NAME], it's [OWNER] from [SALON]. I wanted you to hear this from me: [GROOMER]'s last day with us is [DATE]. We're grateful for her [N] years here. [PET]'s records and cut notes stay with us, and I'd like [NEW GROOMER] to take over. She's groomed [PET] before / she does most of our [BREED TYPE]. Your [DAY] at [TIME] slot is still yours. Shall I keep it? And any change in [PET]'s health, or any bite, since last time? ... And if anything about the first groom isn't right, call me directly."

**Text, appointment already booked**

```
Hi [FIRST NAME], [OWNER] at [SALON]. A heads-up before [PET]'s visit on
[DATE]: [GROOMER] is moving on after [N] years with us. [NEW GROOMER] will
be grooming [PET] and has all the notes ([ONE DETAIL FROM NOTES]). Same
day, same time. Any questions, or any change in [PET]'s
health or any bite since last time, call or text me here.
```

**Text or email, nothing booked** (opted-in clients only; an email also needs your postal address and an unsubscribe link)

```
Hi [FIRST NAME], [OWNER] at [SALON]. [GROOMER]'s last day with us is
[DATE]. [NEW GROOMER] is taking over [PET]'s grooming and already has the
notes on [ONE DETAIL]. [PET] is due around [DUE DATE]. I can hold [SLOT 1]
or [SLOT 2] for you. Which works, and any change in [PET]'s health, or any
bite, since last time? Reply STOP to opt out.
```

**Day after the first groom**

```
Hi [FIRST NAME], [OWNER] at [SALON]. How did [PET]'s groom with [NEW GROOMER] turn out? If
anything should be different next time, tell me and I'll add it to the
notes. If [PET] seems sore or unwell, please call your vet now, then let us
know. Next visit is [DATE].
```

**If asked where she went:** "She's [starting her own business / moved to another salon / left grooming]. We wish her well. I'd love to keep looking after [PET] here." Do not criticize her; statements about a former employee that are false and damaging can create legal exposure of their own, and clients repeat what they hear.

## Personalizing from groom notes with AI

The detail that convinces a client is proof that the knowledge stayed with the shop: the blade length, the ear sensitivity, the fact that Milo hates the dryer.

```
You are helping a grooming salon write handover messages. For each pet
below I give: owner first name, pet name, breed, departing groomer, new
groomer, next appointment (or due date), and the last 3 groom notes.

For each pet write (a) ONE short phrase, under 15 words, naming a specific
detail from the notes that shows we know this dog, and (b) the finished
text message using template [A if next appointment is filled, B if not].

Rules: use ONLY facts in the notes; if the notes are empty or unclear
write "NO DETAIL" and leave the phrase out of the message. Never mention
health conditions, bites, aggression or anything that could embarrass the
owner; choose a neutral detail (cut length, favorite treat, calm in the
tub). Always keep the template's question about a change in health or any
bite. Do not say why the groomer is leaving. Under 320 characters each,
but never cut that question, the salon name or the "Reply STOP to opt out" line.
Output as a table.

[PASTE ROWS: NO PHONES, EMAILS, ADDRESSES OR GATE CODES, IN THE NOTES EITHER]
```

Read every message before sending. The two errors to look for are an invented detail and a note that was about a different pet in the same household.

A second prompt produces a one-screen handover card per pet for the new groomer (cut, blade lengths, behavior, health flags, owner preferences, last three prices). That one should include the bite and health notes.

## Non-solicit and client-list caveats (check locally; not legal advice)

What you can do about a departed groomer contacting clients depends on what she signed and where you are. The full table is in the [02 file](../../../02-pet-grooming/hiring-training-retention/non-competes-and-client-ownership.md). The points that bear on a handover campaign:

- **No federal non-compete ban exists.** The FTC rule was blocked in August 2024 and the agency dropped its appeal in September 2025 ([Foley, July 2026](https://www.foley.com/insights/publications/2026/07/noncompete-agreements-federal-state-overview/)). State law governs.
- **California, Minnesota, North Dakota, Oklahoma and Wyoming** void employee non-competes; Washington's ban takes effect June 30, 2027 (same source). In California the Supreme Court has also treated a bar on soliciting a former employer's customers as void under Business and Professions Code section 16600 (Edwards v. Arthur Andersen, 2008, as summarized in law-firm commentary; not read first-hand). Minnesota's statute leaves customer non-solicits outside its ban (search summary).
- **Wage thresholds.** Several states void restrictions for workers under an income line that most groomers fall below. Colorado and Illinois are reported to apply thresholds to customer non-solicits as well as non-competes, and a Virginia appeals court in 2026 is reported to have held that low-wage workers can be barred from directly soliciting clients but not from accepting clients who come to them ([Morgan Lewis, June 2026](https://www.morganlewis.com/pubs/2026/06/virginia-further-limits-noncompete-covenants-while-court-addresses-nonsolicitation-covenants), search summary; not verified first-hand). Figures change every January.
- **Everywhere:** a client may follow her groomer; what you can protect is the list and records. Remove software access on notice day and do not let the handover messages make claims about her contract.
- **Canada:** Ontario bans employee non-competes; other provinces apply a strict reasonableness test (see the 02 file).

## Measuring it

```
Save rate = Tier A+B pets with a completed visit within 1.5x their usual
            interval after her last day / Tier A+B pets
```

Report at 30, 60 and 90 days, by tier and by new groomer. A new groomer whose save rate is 20 points under the others needs coaching or a different mix of dogs. Record the reason for every loss you learn of.

## How a groomer makes money with this

1. Today, before anyone resigns: confirm your export includes the staff column and that every groom note is in the software, not in a groomer's head or phone.
2. Once a year, schedule each regular with a second groomer so the "other groomer who has groomed this pet" column is not empty.
3. On notice day: run the tiering, call the top 30 within 48 hours, and message everyone with an appointment in the next 14 days.
4. Use the notes prompt to put one true, specific detail in each message; read all of them.
5. Add 15 minutes to each first groom with the new groomer and send the next-day check-in.
6. Track save rate at 30, 60 and 90 days. At $574 a pet per year in sales in this example (about $247 kept), each extra pet kept pays for about an hour of the owner's calling time many times over.
