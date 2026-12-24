---
title: Workflow 7 - New-client welcome sequence
domain: ai
type: no-code-workflows
angle: new-client-welcome-sequence
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [setup-and-tools.md, lead-form-to-booking.md, review-request-and-reply.md, rebooking-reminder.md, ../ai-x-pet-marketing/personalized-pet-owner-messaging/, ../ai-x-marketing/ai-crm-and-marketing-automation/, ../ai-x-pet-grooming/no-show-prediction-and-prevention/no-show-economics.md, ../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../02-pet-grooming/no-shows-deposits/reminder-cadence.md, ../../02-pet-grooming/recurring-revenue-programs/prebooking-system.md, ../../01-marketing/email-sms-marketing/fundamentals.md, ../../01-marketing/retention-loyalty-memberships/fundamentals.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Workflow 7 - New-client welcome sequence

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What it does

A first-time client gets four short messages, timed around the first appointment:

| # | When | Channel | Job |
|---|---|---|---|
| 1 | Within minutes of booking | Email | Confirm, set expectations, collect what you need (vaccines, coat history) |
| 2 | Day before the appointment | Text | Prep tips, arrival details; reduces first-visit no-shows |
| 3 | Evening after the appointment | Text | Thank-you, aftercare, "anything not right, tell me first" |
| 4 | Three days after | Email | Recommended schedule for this coat, rebooking link, review link if not yet asked |

First visits are an easy place to lose a client: the owner did not know what to expect, the price surprised them, or nobody suggested when to come back. The sequence handles those three things the same way every time.

**Check first:** most booking software sends its own confirmation and reminder. Keep those and remove message 1's confirmation line and message 2 if they would duplicate. Messages 3 and 4 are rarely built in.

## What you need

| Item | Cost (Dec 2026) |
|---|---|
| A "new client booked" signal (table below) | Depends on software |
| Zapier Professional (Delay steps are paid-only; a delay can hold a run up to 30 days) | $29.99/mo monthly ([Zapier pricing](https://zapier.com/pricing), [Zapier delay help](https://help.zapier.com/hc/en-us/articles/8496288754829-Add-delays-to-Classic-Zaps)) |
| Gmail | Free |
| Quo or Twilio for the two texts | See [setup-and-tools.md](setup-and-tools.md) |
| Text and email consent captured at booking | See [../risks-and-compliance/tcpa-and-ai-calls-texts.md](../risks-and-compliance/tcpa-and-ai-calls-texts.md). Not legal advice. |

### Pick your trigger

| Your setup | Trigger | Notes |
|---|---|---|
| Square Appointments | **Square**, **New Appointment** then a Filter on "first appointment", or **New Customer** | Both listed on [Zapier Square page](https://zapier.com/apps/square/integrations); New Appointment is a polling trigger |
| Acuity Scheduling | **Acuity Scheduling**, **New Appointment** | [Zapier Acuity page](https://zapier.com/apps/acuity-scheduling/integrations) |
| Time To Pet | **Time To Pet**, **New Client Created** | Client triggers only; no appointment date in the trigger ([Zapier Time To Pet page](https://zapier.com/apps/time-to-pet/integrations)) |
| Gingr, MoeGo Enterprise, Vagaro with webhooks | **Webhooks by Zapier**, **Catch Hook** | See [grooming-software-integration-access.md](grooming-software-integration-access.md) |
| Software that emails you "New booking" | **Email Parser by Zapier**, **New Email** | Forward the notification to your parser address |
| Anything else | **Google Sheets**, **New Spreadsheet Row** in a `New clients` tab | You or the front desk add one row per new client; 20 seconds each |

The build below uses the Google Sheets trigger because it works for everyone. The steps after the trigger are identical for the others.

## Build

Add a pet only after a person has read the owner's answers on bites, health, age and vaccines and accepted the visit. If your software books new clients without those questions, send them and wait for the answers before message 1.

Add a tab `New clients` with headers: `Client first name | Mobile | Email | Pet name | Breed | Coat type | Appointment date | Appointment time | OK appt texts | OK to email | Stage | Day before | Row key`.

Type `Appointment date` as a real date (for example 2027-01-14) and `Appointment time` as text (9:30 AM).

Add a second tab, `New client draft`, with the same headers, and fill each row in there. Put these in row 2 and drag down:
- `L2` (`Day before`): `=IF(G2="","",TEXT(G2-1,"yyyy-mm-dd")&" 10:00")`
- `M2` (`Row key`): `=IF(G2="","",RIGHT(REGEXREPLACE(TO_TEXT(B2),"\D",""),10)&"|"&LOWER(TRIM(D2))&"|"&TEXT(G2,"yyyy-mm-dd"))`

When a row is complete, copy it and **Paste special > Values only** into `New clients`. This stops the Zap firing on a half-typed row. The key tells two pets, or an old and a rescheduled visit, apart.

1. Zapier: **Create > Zap**.
2. **Trigger:** **Google Sheets**, **New Spreadsheet Row**, worksheet `New clients`.
3. **Action:** **Filter by Zapier**: `OK to email` exactly matches `YES`.
4. **Action:** **AI by Zapier**, **Analyze and Return Data**, standard tier, with the coat-care prompt below. Output is two sentences used in message 4.
5. **Action:** **Gmail**, **Send Email**. Message 1.
6. **Action:** **Delay by Zapier**, **Delay Until**, mapped to `Day before`. Letting the sheet work out the date is more reliable than date arithmetic inside the Zap.
7. **Action:** **Google Sheets**, **Lookup Spreadsheet Row** in `New clients` by `Row key`, to re-read `Stage`. **Filter by Zapier**: `Stage` does not contain `Cancelled` or `Hold`, and `OK appt texts` exactly matches `YES`. (If the client did not consent to texts, send messages 2 and 3 by email instead; duplicate the Zap with Gmail steps.)
8. **Action:** **Quo**, **Send a Message**. Message 2.
9. **Action:** **Delay by Zapier**, **Delay Until**, `[Appointment date] 6:30pm`.
10. **Action:** **Google Sheets**, **Lookup Spreadsheet Row** in `New clients` by `Row key` to re-read `Stage`. **Filter by Zapier**: `Stage` does not contain `Cancelled`, `No-show` or `Hold`, and `OK appt texts` still exactly matches `YES`.
11. **Action:** **Quo**, **Send a Message**. Message 3.
12. **Action:** **Delay by Zapier**, **Delay For**, `3` `days`. Then look the row up again by `Row key` and **Filter**: `OK to email` still exactly matches `YES` and `Stage` does not contain `Hold`.
13. **Action:** **Gmail**, **Send Email**. Message 4.
14. **Action:** **Google Sheets**, **Update Spreadsheet Row**: `Stage` = `Welcome complete`.
15. **Publish.**

If an appointment is cancelled or the client does not show, type `Cancelled` or `No-show` in `Stage`. Step 7 then stops the day-before text, and step 10 stops the thank-you from going to someone who never came. Type `Hold` the moment there is a complaint, an injury or a death. When a client replies STOP, clear `OK appt texts` on their rows here as well as in `Clients`; for "unsubscribe", clear `OK to email`. If the appointment is more than 30 days out, the day-before delay exceeds Zapier's limit; for those, add the row to `New clients` closer to the date.

Tasks per new client: AI 1 + email 1 + lookup 1 + text 1 + lookup 1 + text 1 + lookup 1 + email 1 + update 1 = 9. Delays and filters are free ([Zapier](https://zapier.com/blog/what-is-a-task-in-zapier/)).

**Make / n8n:** Make uses a "Sleep" tool for short pauses only, so long waits are usually built as a scheduled scenario that checks dates in the sheet each morning; n8n has a Wait node. Neither was tested for this file.

## The messages

**Message 1: email, at booking**

```
Subject: [Pet name]'s first visit to [SALON] - what to expect

Hi [Client first name],

[Pet name] is booked for [Appointment date] at [Appointment time].
I'm [NAME] and I'll be the one grooming [him/her/them].

Three things that make a first visit go well:
1. Bring proof of [rabies] vaccination (a photo of the record is fine).
2. A quick walk before drop-off helps.
3. Reply before the visit if [Pet name] has ever bitten or snapped, has
   a health problem or takes medicine, or is nervous about dryers, nails
   or being left. I'd rather know.

First grooms usually take [2-3 hours]. I'll text when [Pet name] is ready.
Pricing: [full groom for this size is $RANGE]; if the coat needs extra work
I will tell you before I start, never after.

If [Pet name] is ill or hurt, call your vet first and let me know; no fee.
Need to move the appointment for another reason? [RESCHEDULE LINK or phone]. Our cancellation
policy is [24 hours' notice].

[NAME], [SALON], [ADDRESS or "we come to you"], [PHONE]
```

**Message 2: text, day before**

```
Hi [Client first name], [NAME] from [SALON]. See you and [Pet name] on
[Appointment date] at [Appointment time]. [Parking / which door / "I'll text when I'm 10 min
away"]. Please bring the vaccine record. Any change in
health, or any bite, since you booked? Reply and tell me. If [Pet name] is ill or hurt, call your vet
and tell me; there is no fee. Reply STOP to opt out.
```

**Message 3: text, evening after**

```
Thanks for trusting me with [Pet name] today. If the haircut isn't quite
how you wanted it, text me here. If [Pet name] seems sore or unwell, call
your vet first, then phone me on [PHONE]. - [NAME], [SALON]
```

**Message 4: email, three days after**

```
Subject: Keeping [Pet name]'s coat easy

Hi [Client first name],

It was good to meet [Pet name]. [AI COAT-CARE SENTENCES FROM STEP 4]

Clients on a regular schedule get first pick of times, and the grooms are
quicker and easier on the dog. If there is any change in health, or any bite,
tell me first. Otherwise you can book the next one here: [LINK]

If you have a minute, a Google review helps other owners find a small
business like mine: [REVIEW LINK]. Honest feedback of any kind is welcome,
and you can always just reply to this email.

[NAME], [SALON], [STREET ADDRESS]
Reply "unsubscribe" to stop these emails.
```

This email invites a booking, so it counts as marketing: keep the address and the way out ([email rules](../risks-and-compliance/email-rules-can-spam.md)).

If you send the review link here, set `Review asked` in `Clients` so [review-request-and-reply.md](review-request-and-reply.md) does not ask the same person again. The review ask goes to every new client, without conditions or rewards.

### The coat-care prompt (step 4)

```
Write exactly two plain sentences for a grooming client email.
Sentence 1: a recommended grooming interval for this coat, stated as a
range in weeks, starting "For a [COAT TYPE] coat like [PET NAME]'s, most
dogs do best with a groom every".
Sentence 2: one simple at-home tip between visits (brushing frequency or
tool) suited to that coat.

Use this table and nothing else for the interval:
curly / doodle / poodle: 4-6 weeks
long / drop coat (shih tzu, maltese, yorkie): 4-6 weeks
long double coat (golden, sheltie, aussie): 6-8 weeks
dense double coat (husky, malamute, samoyed): 8-12 weeks
wire coat (terriers, schnauzer): 6-8 weeks
short / smooth: 8-12 weeks for bath and nails
hairless (chinese crested, xolo): 4-6 weeks, with a weekly bath at home
unknown: 6-8 weeks

No health claims, no product brands, no exclamation marks.
Pet: [PET NAME]   Breed: [BREED]   Coat type: [COAT TYPE]
```

The table inside the prompt is the point: the AI picks a row and phrases it, so the advice is yours. Read the first 20 in **Zap history**. If you would rather have no AI here, use **Formatter by Zapier > Utilities > Lookup Table** to turn each coat type into a sentence you wrote. Replace the intervals with your own from [../ai-x-pet-marketing/ai-rebooking-and-winback/rebooking-cadence-by-coat-type.md](../ai-x-pet-marketing/ai-rebooking-and-winback/rebooking-cadence-by-coat-type.md). The intervals shown are common trade guidance (unsourced estimate).

## Test plan

1. Add yourself to `New clients` with tomorrow's date, both consents YES. Expect message 1 by email within minutes. Read it on a phone.
2. For speed, temporarily replace each Delay with **Delay For 2 minutes**. Re-add the row. Expect email, text, text, email in order, about 2 minutes apart.
3. Add a row, then type `Cancelled` in `Stage` before the first text. Expect messages 2, 3 and 4 not to send.
4. Add a row with `OK appt texts` blank. Expect message 1 only (or the email-only variant if you built it).
5. Add a row with coat type left blank. The AI sentence should use the "unknown" interval, not invent a breed fact.
6. Reply STOP to message 2 and confirm message 3 does not arrive.
7. Restore the real delays. Add one real new client and watch the full sequence over the week in **Zap history**.

## Cost per month

15 new clients x 9 tasks = about 135 tasks. Texts: 15 x 2 messages x 2 segments x 1 cent = $0.60 through Quo.

## Worked revenue example

Assumptions (unsourced estimates): 15 new clients a month. Without a sequence, 45% come back for a second visit. With expectations set, a same-day thank-you and a rebooking prompt, 60% do.

- Extra retained clients: 15 x 15 points = 2.25 a month.
- Each retained regular at 8 visits a year keeps about $560 a year for an owner-groomer ($70 a visit), $256 for a commission salon ($32), $790 for a van ($99).
- A month's cohort is worth about $1,260 more a year (owner-groomer), $580 (commission salon) or $1,780 (mobile), and the effect stacks: after 12 months, 27 extra regulars, if you have room for them.
- First-visit no-shows: if the day-before text cuts them from 2 a month to 1, that is another $32-$99 a month. See [../ai-x-pet-grooming/no-show-prediction-and-prevention/no-show-economics.md](../ai-x-pet-grooming/no-show-prediction-and-prevention/no-show-economics.md).

Measure it: in `New clients`, add a column `Second visit booked` and fill it from the rebooking sheet 8 weeks later. Compare cohorts before and after.

## Failure points

| What goes wrong | Why | Fix |
|---|---|---|
| Day-before text sent at 2 a.m. or immediately | Delay Until could not read the date, or the time had already passed (Zapier releases the delay immediately when the time is in the past) | Use a real date column; add rows at least 2 days ahead, or accept that late bookings skip message 2 |
| Client gets your sequence and the software's reminders, 6 messages in 3 days | Duplicate with built-in reminders | Drop message 2 or turn off the software's equivalent |
| Thank-you sent to a no-show | `Stage` not updated | Update on the day; step 10 depends on it |
| "him/her/them" left in an email | Placeholder not replaced | Add a `Pronoun` column or rewrite sentences to use the pet's name |
| Rescheduled appointment, old timing | Delay was set from the original date | Mark the old row `Cancelled`, add a new row |
| Emails land in Promotions or spam | Links and images | Plain text, two links at most, send from the address clients already reply to |
| Returning client added by mistake | Staff error | Harmless but odd; add a Lookup in `Clients` and filter out anyone with a `Last visit date` |

## The no-automation manual version

1. Save the four messages as Gmail templates and phone text replacements.
2. When a new client books, send message 1 immediately and put two calendar entries on the appointment day: "text [Pet] thank-you 6:30" and, three days later, "email [Pet] care + rebook".
3. Use your booking software's reminder for the day-before message.
4. Keep a paper list of new clients by month and tick who rebooked.

About four minutes per new client. At 15 new clients a month that is an hour, which is why this is worth automating once the wording is proven.

## How a groomer makes money with this

- Send message 3 by hand this week to every new client who agreed to appointment texts and has no open complaint or injury. It costs nothing, catches complaints before they become reviews, and tells you whether clients respond.
- State the price range and the "I'll tell you before I start" promise in message 1. Price surprise is the most avoidable reason first-timers do not return.
- Put the recommended interval in writing in message 4. Many owners have never been told how often their dog should be groomed.
- Offer to book the next visit at pickup first; the sequence is the safety net, not the plan. See [../../02-pet-grooming/recurring-revenue-programs/prebooking-system.md](../../02-pet-grooming/recurring-revenue-programs/prebooking-system.md).
- Track second-visit rate by monthly cohort. It is the clearest single measure of whether your first-visit experience works.
