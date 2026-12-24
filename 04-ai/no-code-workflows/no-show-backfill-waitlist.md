---
title: Workflow 9 - Cancelled slot to ranked waitlist text wave
domain: ai
type: no-code-workflows
angle: no-show-backfill-waitlist
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [setup-and-tools.md, rebooking-reminder.md, sms-consent-capture.md, grooming-software-integration-access.md, make-and-n8n-builds.md, ../ai-x-pet-grooming/no-show-prediction-and-prevention/backfill-workflow.md, ../ai-x-pet-grooming/no-show-prediction-and-prevention/prompts-and-templates.md, ../ai-x-pet-grooming/no-show-prediction-and-prevention/reminder-sequences.md, ../ai-x-pet-grooming/mobile-route-optimization/, ../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../02-pet-grooming/capacity-scheduling/waitlists-and-fill-the-gaps.md, ../../02-pet-grooming/no-shows-deposits/reminder-cadence.md, ../../03-pet-marketing/inquiry-and-phone-conversion/waitlist-management.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Workflow 9 - Cancelled slot to ranked waitlist text wave

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What it does

When an appointment cancels, you record the opening in ten seconds (or a calendar trigger records it for you). The sheet ranks your short-notice list against that opening: who fits the time, who needs that groomer, who has waited longest. The top five get an individual text. If nobody takes it in 20 minutes, the next five are texted. You confirm the first yes by hand.

The routine itself, the ranking logic and what to do when nothing fills are in [../ai-x-pet-grooming/no-show-prediction-and-prevention/backfill-workflow.md](../ai-x-pet-grooming/no-show-prediction-and-prevention/backfill-workflow.md). This file builds it.

**Check first:** Square Appointments (Plus or Premium) can notify waitlisted clients automatically, and MoeGo recommends waitlist matches for staff to send; both are described with sources in the sibling file. If your software does this and understands slot length, use it for clients who agreed to opening texts and have not opted out.

## What you need

| Item | Cost (Dec 2026) |
|---|---|
| A short-notice list: 20-40 names per groomer, 8-15 per zone for mobile (the sibling file explains how to collect it) | Free |
| `Salon Automation` sheet | Free |
| Google Form `Slot opened` | Free |
| Zapier Professional (multi-step, Looping, Delay) | $29.99/mo billed monthly ([Zapier pricing](https://zapier.com/pricing)) |
| Quo with carrier registration | 1 cent per segment through Zapier ([Quo pricing](https://www.quo.com/pricing)) |
| Each waitlist client's agreement to be texted about openings | Recorded per row. Get it in writing: a ticked box or a texted YES. It covers opening alerts only; do not use the list for other promotions. See [sms-consent-capture.md](sms-consent-capture.md). Not legal advice. |

## Part 1: the sheet (30 minutes, once)

1. Add a tab `Waitlist` with headers:
   `A Client first name | B Mobile | C Pet name | D Size | E Usual service | F Minutes needed | G Groomer | H Days OK | I Zone | J OK to text | K Priority | L Last offered | M Status | N Added on`
   - `Minutes needed`: what you would book for that dog, as a number.
   - `Groomer`: a name, or `Any`.
   - `Days OK`: letters with no spaces, for example `MTuWThF`, or `Any`. Always write `Tu` for Tuesday, or it will match Thursday.
   - `Priority`: `1` overdue regular or top client, `2` normal, `3` new or occasional.
   - `Status`: `Active` or `Paused`. Keep a new pet `Paused` until a person has read the owner's answers about bites, health, age and vaccines. Pause a row the day a pet dies or a client complains.
2. Create a Google Form named `Slot opened` with five questions: **Date** (date), **Start time** (short answer), **Minutes available** (short answer, number), **Groomer** (multiple choice with your names), **Day letter** (multiple choice: M, Tu, W, Th, F, Sa). Mobile groomers add a sixth, **Zone**, now, because a question added later lands in a different column. In the form's **Responses** tab choose **Link to Sheets**, pick `Salon Automation`, and rename the new tab `Openings`. Add two columns to the right of the form columns: `Status` and `Filled by`.
3. Save the form link to your phone's home screen.
4. Add a tab `Ranked`. In column A type labels and in column B these formulas, which read the most recent opening (the form writes B date, C start, D minutes, E groomer, F day letter):
   - `B1` minutes: `=INDEX(Openings!D:D,COUNTA(Openings!A:A))`
   - `B2` groomer: `=INDEX(Openings!E:E,COUNTA(Openings!A:A))`
   - `B3` day letter: `=INDEX(Openings!F:F,COUNTA(Openings!A:A))`
   - `B4` date: `=TEXT(INDEX(Openings!B:B,COUNTA(Openings!A:A)),"ddd mmm d")`
   - `B5` start time: `=INDEX(Openings!C:C,COUNTA(Openings!A:A))`
5. In `Ranked!D1:I1` type headers `Client first name | Mobile | Pet name | Minutes needed | Priority | Last offered`. In `D2`:
   `=IFERROR(SORT(FILTER({Waitlist!A2:A,Waitlist!B2:B,Waitlist!C2:C,Waitlist!F2:F,Waitlist!K2:K,ARRAYFORMULA(IF(Waitlist!L2:L="",0,Waitlist!L2:L))},Waitlist!F2:F>0,Waitlist!F2:F<=B1,Waitlist!L2:L<TODAY(),Waitlist!J2:J="YES",Waitlist!M2:M="Active",(Waitlist!G2:G=B2)+(Waitlist!G2:G="Any")>0,(Waitlist!H2:H="Any")+ISNUMBER(SEARCH(B3,Waitlist!H2:H))>0),5,TRUE,6,TRUE),"")`
   In words: keep people whose dog fits the minutes, who agreed to texts, who are active, whose groomer matches and who can do that day; sort by priority, then by who was offered a slot longest ago (a 0 means never offered, and comes first). Anyone offered a slot today is left out, so a second wave reaches new people. A pet with no minutes filled in is left out too.
6. Add a tab `Wave send` with headers `Client first name | Mobile | Pet name | Day | Time | Groomer | Queued on`.

If you built the `Opt-outs` tab from [troubleshooting-and-maintenance.md](troubleshooting-and-maintenance.md), add one more condition inside `FILTER`: `ISNA(MATCH(RIGHT(REGEXREPLACE(TO_TEXT(Waitlist!B2:B),"\D",""),10),ARRAYFORMULA(RIGHT(REGEXREPLACE(TO_TEXT('Opt-outs'!B2:B),"\D",""),10)),0))`. It drops any number that has replied STOP. Until then, clear `OK to text` on the waitlist row by hand.

Mobile groomers: put the opening's zone in `B6` with `=INDEX(Openings!G:G,COUNTA(Openings!A:A))` and add the condition `Waitlist!I2:I=B6`, so only clients in the zone you are working that day are ranked. Route fit matters more than wait time; see [../ai-x-pet-grooming/mobile-route-optimization/](../ai-x-pet-grooming/mobile-route-optimization/).

## Part 2, Level 1: you pick, the Zap texts

1. When a slot opens, submit the `Slot opened` form. Open `Ranked`. Read the top rows for ten seconds: skip the dog that will not fit after all.
2. Between 10am and 7pm, Monday to Saturday, not on a legal holiday, copy the top three to five rows' name, mobile and pet into `Wave send`, with the day, time and groomer. Paste values only.
3. The Zap:
   1. **Trigger:** **Google Sheets**, **New Spreadsheet Row**, worksheet `Wave send`.
   2. **Action:** **Google Sheets**, **Lookup Spreadsheet Row** in `Waitlist` (lookup `Mobile`, supporting `Pet name`). Then **Filter by Zapier**: `OK to text` **Exactly matches** `YES` and `Status` **Exactly matches** `Active`, in case a STOP came in after you pasted.
   3. **Action:** **Quo**, **Send a Message**. Body:

```
Hi [Client first name], it's [NAME] at [SALON]. You asked about openings:
[Day] at [Time] with [Groomer] is free for [Pet name]. Reply YES, and any
health change or bite since last time, and I'll confirm. First clear YES gets it. Reply STOP to opt out.
```

   4. **Action:** **Google Sheets**, **Update Spreadsheet Row**: set `Last offered` to today.
4. No taker after 20 minutes (10 for same-day): paste the next five.
5. First YES: check that the vaccines on file are current and ask "Any change in health, or any bite, since last time?" If all is well, book it in your software; if not, review it yourself before you confirm. Then reply to confirm, type `Filled` and the name in `Openings`, and set that pet to `Paused` in `Waitlist`. Send the near-miss reply from the sibling file to anyone who answers later, and offer them a normal booking.

Each text is an individual message, not a group text. Tasks per text: 3.

## Part 2, Level 2: automatic two-wave send

Build this after Level 1 has filled slots for a month and the ranking has stopped surprising you. `Ranked` reads only the newest opening, so submit one opening at a time and wait for its waves to finish (about 25 minutes) before the next.

1. **Trigger:** **Google Forms**, **New Form Response**, form `Slot opened` ([Zapier Google Forms page](https://zapier.com/apps/google-forms/integrations)).
2. **Action:** **Delay by Zapier**, **Delay For**, 1 minute, so the sheet has recalculated. Then **Filter by Zapier** on the hour and weekday: continue only 10am to 7pm, Monday to Saturday. Turn the Zap off on legal holidays.
3. **Action:** **Google Sheets**, **Get Many Spreadsheet Rows (Advanced)**, worksheet `Ranked`, columns D-F, first 5 rows.
4. **Action:** **Looping by Zapier**, **Create Loop From Line Items**, mapping name, mobile and pet; iteration limit 5.
5. **In the loop:** the same **Lookup Spreadsheet Row** and **Filter** as Level 1; **Quo**, **Send a Message** with the template, using the form's date, time and groomer; then **Update Spreadsheet Row** in `Waitlist` to stamp `Last offered`.
6. **After the loop:** **Delay by Zapier**, **Delay For**, 20 minutes.
7. **Action:** **Google Sheets**, **Lookup Spreadsheet Row** in `Openings` for this response's row.
8. **Action:** **Filter by Zapier**: `Status` **Does not exist**. If you typed `Filled`, the Zap stops here.
9. **Action:** a second **Get Many Spreadsheet Rows (Advanced)** on `Ranked` and a second loop. Because wave 1 stamped `Last offered` today, those five have dropped off `Ranked` and the next five are now on top.

Action names are as listed on Zapier's [Google Sheets](https://zapier.com/apps/google-sheets/integrations) and [Looping](https://zapier.com/apps/looping/integrations) pages (checked 24 Dec 2026). Steps that sit after a loop run once per loop iteration unless you structure the Zap as two Zaps; Zapier's Looping documentation covers this, and behavior was not tested for this file. The safer structure is **two Zaps**: Zap A is steps 1-5. Zap B has the same trigger, a 21-minute Delay, the same hour and weekday Filter, then steps 7-9.

### Alternative triggers (no form to fill)

| Your calendar lives in | Trigger | Evidence |
|---|---|---|
| Google Calendar | **Google Calendar**, **Event Cancelled** (fires when an event is cancelled or deleted) | [Zapier Google Calendar page](https://zapier.com/apps/google-calendar/integrations), checked 24 Dec 2026 |
| Acuity, Square and other platforms with a cancellation trigger | See the per-vendor table | [grooming-software-integration-access.md](grooming-software-integration-access.md) |
| Software that emails you a cancellation notice | **Email Parser by Zapier** | Same file |

With these, add a step that writes a row to `Openings` (the current time in column A, then date, start, minutes, groomer, day letter) so `Ranked` works unchanged. `Ranked` counts column A to find the newest row; leave it blank and it reads the wrong opening. Calendar triggers do not know the slot length unless the event carries it; Level 1's form is more reliable.

### Optional AI step: catching YES replies

**Quo**, **Incoming Message Received**; **AI by Zapier**, **Analyze and Return Data**:

```
A grooming client was offered a last-minute appointment by text. Classify
their reply as exactly one of: PET HURT OR ILL, PET DIED, YES, NO, QUESTION,
OPT OUT, OTHER. If the reply mentions a sick, hurt or dead pet, use that label
even if they also say yes or no. If they say yes but report any other health
change, or any bite, use QUESTION.
Reply: [MESSAGE BODY]
```

then **Filter** out only an exact `NO`, so questions, opt-outs and odd answers reach you too, and **Gmail**, **Send Email** to yourself (or a push notification app) with the number and time received. The earliest timestamp wins. The AI does not book and does not reply. For `PET HURT OR ILL`, phone at once, send them to a vet and offer no slot. For `PET DIED`, stop every message about that pet the same day. For an opt-out, clear `OK to text` the same day on every row with that number, here and in `Clients`.

## Test plan

1. Put yourself in `Waitlist` three times with three fake pets: 60, 90 and 150 minutes needed.
2. Submit `Slot opened` with 90 minutes. `Ranked` must show the 60 and 90 dogs only.
3. Change one pet's `Groomer` to a name that does not match. It must drop out.
4. Level 1: paste one row to `Wave send`. Expect one text with the right day and time, and `Last offered` stamped.
5. Level 2: submit the form. Expect up to five texts within about three minutes. Type `Filled` in `Openings` before 20 minutes pass; expect no second wave. Repeat without typing `Filled`; expect a second wave to different rows.
6. Set a row's `OK to text` blank and `Status` to `Paused` in turn. Neither may be texted. Blank its `Minutes needed` and it must also drop out.

## Cost per month

Three-groomer salon, 16 openings a month, two waves on half of them, 5 texts per wave: about 120 texts.

| Item | Tasks | Dollars |
|---|---|---|
| 120 texts x 3 tasks | 360 | inside 750 if this is one of few workflows; otherwise the 1,500-task tier at $58.50/mo ([Zapier pricing](https://zapier.com/pricing)) |
| Get Many Rows, lookups | about 40 | - |
| 120 texts x 2 segments at 1 cent | - | $2.40 |

A solo groomer with 6 openings a month uses about 100-150 tasks.

## Worked revenue example

Using the sibling file's figures: 16 openings a month, 35% filled with a routine against about 2 by luck (unsourced estimates).

- 16 x 0.35 = 5.6 slots refilled; less the 2 that would have filled anyway = 3.6 incremental.
- In an $80 salon that keeps $34 a groom after commission: 3.6 x $34 = about $122/mo, $1,470 a year ($288/mo in sales).
- Solo mobile groomer, 6 openings a month, 2 more filled than by luck at $115, keeping about $99: about $200/mo.
- What the automation adds over the manual routine is speed. Texting five people takes it 2 minutes instead of 10, and it happens while you are still drying a dog. For same-day openings that difference decides whether the slot fills.

Measure: in `Openings`, count rows with `Filled` divided by all rows, monthly.

## Failure points

| What goes wrong | Why | Fix |
|---|---|---|
| Two clients both think they have the slot | Two YES replies, both confirmed | Only you confirm. Send the near-miss text to the second immediately |
| Big dog offered a short slot | `Minutes needed` is out of date | Review quarterly |
| Someone on the list never appears | `Minutes needed` is blank, or they were already offered a slot today | Fill it in; they return tomorrow |
| Same five people every time | `Last offered` not updating | Check the Update step maps today's date |
| Wave 2 fires after the slot filled | `Status` typed after 20 minutes | Type `Filled` first, reply to the client second |
| Texts at 6:30 a.m. for a same-day opening | Form submitted early | Send only 10am to 7pm, Monday to Saturday, not on legal holidays: add a Filter on hour of day, or submit after 10. Phone your best match for an earlier slot |
| List goes stale | People stop wanting short notice | Twice a year, text the people still opted in: "[SALON]: still want last-minute openings? Reply YES. Reply STOP to opt out." Pause non-responders |
| Client annoyed by repeated offers | Offered weekly, never fits | Cap by eye: if `Last offered` was under 7 days ago, skip |

**Make / n8n:** Make can watch the `Openings` tab with **Watch New Rows**, read `Ranked` with **Search Rows**, and iterate without a looping add-on. In n8n the whole wave is one execution. See [make-and-n8n-builds.md](make-and-n8n-builds.md).

## The no-automation manual version

1. Keep the `Waitlist` and `Ranked` tabs; they need no Zapier. Submit the form, read the top five.
2. Keep the offer text in your phone's text replacement (iPhone: **Settings > General > Keyboard > Text Replacement**; wording varies by OS version) or in a saved-reply feature if your phone app has one. Send it to each of the five individually.
3. Set a 20-minute timer. No reply: next five.
4. Or paste the list (first names and pet details only) and the opening into an assistant with the ranking prompt in [prompts-and-templates.md](../ai-x-pet-grooming/no-show-prediction-and-prevention/prompts-and-templates.md).

## How a groomer makes money with this

- Start the list today: at every booking more than two weeks out, ask "want an earlier spot if one opens, and may I text you about it?" Get the yes in writing and add a row for each. The list is the asset; the Zap is a convenience.
- Build the `Ranked` tab even if you never automate the texts. Ten seconds to a ranked top five beats scrolling the client list.
- Do not discount the slot. The reward is an earlier date. If you want a sweetener, a free nail grind costs three minutes.
- Pair this with reply-to-cancel reminders 48-72 hours out so openings arrive with notice ([reminder cadence](../../02-pet-grooming/no-shows-deposits/reminder-cadence.md)).
- Track fill rate monthly. Below 25%, the list is too short or too stale; above 50%, consider a slightly tighter cancellation window because demand is clearly there.
