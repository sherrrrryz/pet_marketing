---
title: Workflow 11 - Birthday and gotcha-day messages from the client sheet
domain: ai
type: no-code-workflows
angle: birthday-and-gotcha-day
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [setup-and-tools.md, rebooking-reminder.md, winback-lapsed-clients.md, sms-consent-capture.md, new-client-welcome-sequence.md, ../ai-x-pet-marketing/personalized-pet-owner-messaging/birthday-and-gotcha-day.md, ../ai-x-pet-marketing/personalized-pet-owner-messaging/tone-for-pet-parents.md, ../ai-x-pet-marketing/personalized-pet-owner-messaging/pet-profile-data-model.md, ../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../03-pet-marketing/client-experience-as-marketing/pet-milestones-and-gifts.md, ../../01-marketing/email-sms-marketing/core-automated-flows.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Workflow 11 - Birthday and gotcha-day messages from the client sheet

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What it does

One date per pet in the sheet drives two messages a year: an email two weeks before the day with a small birthday treat to claim at the next groom, and a short greeting text on the day with no offer. The sheet picks the right date (birthday, gotcha day, or, after the first year, the anniversary of the first groom), skips pets that should never get one, and records the year so nobody is greeted twice.

What to say, which gift to give and why a free add-on beats a discount are in [../ai-x-pet-marketing/personalized-pet-owner-messaging/birthday-and-gotcha-day.md](../ai-x-pet-marketing/personalized-pet-owner-messaging/birthday-and-gotcha-day.md), with the survey evidence that nearly half of dog owners have celebrated the day. This file is the build.

**Check first:** many grooming and CRM platforms have a birthday automation. If yours has one and lets you suppress deceased pets and choose the offer, use it, but only for clients who agreed to marketing messages and have not opted out.

## What you need

| Item | Cost (Dec 2026) |
|---|---|
| `Salon Automation` sheet with the `Status` and `Text block` columns (from [setup-and-tools.md](setup-and-tools.md)) | Free |
| A birthday or gotcha date for each pet, collected on the intake form and at pickup | Free |
| Zapier Professional | $29.99/mo billed monthly ([Zapier pricing](https://zapier.com/pricing)) |
| Quo with carrier registration | 1 cent per segment through Zapier ([Quo pricing](https://www.quo.com/pricing)) |
| Gmail | Free |
| Marketing consent | The sequence promotes a visit, so treat both messages as marketing: `OK to email` for the email, `OK to text` for the text. See [sms-consent-capture.md](sms-consent-capture.md). Not legal advice. |

## Part 1: collect the date

A birthday program fails for lack of dates, not lack of software.

1. Intake form: add two optional questions, `Pet's birthday (a month is fine)` and `Gotcha / adoption day, if you celebrate that`.
2. Existing clients: ask at pickup for a month. "When's Bella's birthday? We like to do a little something." Type it into the sheet before the client leaves.
3. Month only: store the first of the month and put `M` in the `Date type` column, so the message says "birthday month". `M` works for birthdays only. Leave `Gotcha day` blank unless you know the exact day.
4. Unknown: leave blank. The sheet falls back to the first-groom anniversary.

## Part 2: the sheet (30 minutes, once)

Letters assume the `Clients` tab through the vaccine columns (AB-AF). Adjust to your layout; the formulas only care that the names match.

1. Add headers: AG `Pet birthday`, AH `Gotcha day`, AI `First visit date`, AJ `Date type`, AK `Celebration date`, AL `Occasion`, AM `Bday email year`, AN `Bday text year`.
2. Format AG, AH, AI and AK as dates. For `First visit date`, type it from your software's client record; the 12-month export in `Appointments raw` will not reach back far enough.
3. `AK2` (`Celebration date`, the next occurrence, so a January birthday is caught by a late-December run), drag down:
   `=LET(d,IF(AH2<>"",AH2,IF(AG2<>"",AG2,IF(AND(AI2<>"",AI2<TODAY()-330),AI2,""))),IF(d="","",LET(c,DATE(YEAR(TODAY()),MONTH(d),DAY(d)),IF(c<TODAY(),DATE(YEAR(TODAY())+1,MONTH(d),DAY(d)),c))))`
   This prefers the gotcha day when both are known, as the sibling file recommends for rescues. Swap the order if you prefer birthdays. The first-visit fallback starts after about 11 months, so a client who came last month gets no "anniversary".
4. `AL2` (`Occasion`), drag down:
   `=IF(AK2="","",IF(AH2<>"","gotcha day",IF(AG2<>"",IF(AJ2="M","birthday month","birthday"),"grooming anniversary")))`
5. Add a tab `Birthday email list`. Row 1 headers: `Client first name | Email | Pet name | Occasion | Celebration date | Year`. In `A2`:
   `=IFERROR(FILTER({Clients!A2:A,Clients!D2:D,Clients!E2:E,Clients!AL2:AL,Clients!AK2:AK,ARRAYFORMULA(IFERROR(YEAR(Clients!AK2:AK)))},(Clients!AA2:AA="")+(Clients!AA2:AA="Active"),Clients!N2:N="YES",Clients!AK2:AK>=TODAY()+10,Clients!AK2:AK<=TODAY()+16,ARRAYFORMULA(Clients!AM2:AM<>IFERROR(YEAR(Clients!AK2:AK)))),"")`
   Pets whose day is 10 to 16 days away and who have not had the email for that birthday. `Year` is the year of the celebration, not of the send, so a January birthday emailed in December is stamped correctly.
6. Add a tab `Birthday text list`. Row 1 headers: `Client first name | Mobile | Pet name | Occasion | Year`. In `A2`:
   `=IF(WEEKDAY(TODAY())=1,"",IFERROR(FILTER({Clients!A2:A,Clients!C2:C,Clients!E2:E,Clients!AL2:AL,ARRAYFORMULA(IFERROR(YEAR(Clients!AK2:AK)))},(Clients!AA2:AA="")+(Clients!AA2:AA="Active"),Clients!M2:M="YES",Clients!AP2:AP="",Clients!AK2:AK>=TODAY(),Clients!AK2:AK<=TODAY()+IF(WEEKDAY(TODAY())=7,1,0),ARRAYFORMULA(Clients!AN2:AN<>IFERROR(YEAR(Clients!AK2:AK))),Clients!AL2:AL<>"birthday month"),""))`
   Pets whose day is today. It is empty on Sundays, when marketing texts should not go out; Saturday's list includes Sunday's pets. Month-only pets get the email but no day-of text, because you do not know the day.

A date of 29 February resolves to 1 March in non-leap years.

**Suppression.** `Status` must be blank or `Active`. The moment you learn a pet has died, change `Status` to `Deceased`; that one cell removes the pet from this workflow, win-back and vaccine reminders. Set it to `Hold` while a complaint or injury is open. For senior pets the sibling file advises a softer message with no age; this build never states an age at all, which is the simplest way to follow that rule.

## Part 3: the Zaps

### Zap A: the two-weeks-before email (weekly)

1. **Trigger:** **Schedule by Zapier**, **Every Week**, Monday, 09:30. Trigger names per the [Zapier Schedule page](https://zapier.com/apps/schedule/integrations).
2. **Action:** **Google Sheets**, **Get Many Spreadsheet Rows (Advanced)**, worksheet `Birthday email list`, first 30 rows.
3. **Action:** **Looping by Zapier**, **Create Loop From Line Items**: map first name, email, pet name, occasion, year.
4. **In the loop:** **Filter by Zapier**: `Email` **Exists**.
5. **In the loop:** **Gmail**, **Send Email**:

```
Subject: [Pet name]'s [Occasion] is coming up

Hi [Client first name],

[Pet name]'s [Occasion] is nearly here. To mark it, [GIFT, e.g. a
blueberry facial] is on us at [Pet name]'s next groom, any time in the
next 30 days. No code needed; just mention this email. If there has been
any change in health, or any bite, since last time, tell us first.
Otherwise book here: [BOOKING LINK]

[NAME], [SALON]
[STREET ADDRESS] - reply "unsubscribe" to stop these emails
```

6. **In the loop:** **Google Sheets**, **Lookup Spreadsheet Row** in `Clients` (lookup `Email`, supporting `Pet name`), then **Update Spreadsheet Row**: `Bday email year` = the `Year` value from the loop.

When someone replies "unsubscribe", clear `OK to email` on every row with that address.

The window is seven days wide and the Zap runs weekly, so every pet falls inside exactly one run; the year stamp prevents a repeat if you run it twice.

### Zap B: the day-of text (daily)

1. **Trigger:** **Schedule by Zapier**, **Every Day**, 10:15, with weekends on (the list is empty on Sundays). Turn the Zap off on legal holidays.
2. **Action:** **Google Sheets**, **Get Many Spreadsheet Rows (Advanced)**, worksheet `Birthday text list`, first 10 rows.
3. **Action:** **Filter by Zapier**: the first row's `Mobile` **Exists**. On most days the list is empty and the Zap stops here.
4. **Action:** **Looping by Zapier**, **Create Loop From Line Items**.
5. **In the loop:** **Quo**, **Send a Message**:

```
Happy [Occasion] to [Pet name] from all of us at [SALON]. Give that
good dog a treat from us. - [NAME]. Reply STOP to opt out.
```

6. **In the loop:** **Lookup Spreadsheet Row** and **Update Spreadsheet Row**: `Bday text year` = the `Year` value from the loop.

No offer in the day-of text. If the pet has a groom booked within the week, add the treat to that appointment and tell them at pickup.

Whether a search step that returns no rows counts as a task was not verified; assume up to one task a day (about 30 a month) for Zap B's daily check. To avoid that, run Zap B weekly on Monday against a list of the next seven days and send all greetings that morning as "this week" messages, or send the handful of day-of texts by hand from the `Birthday text list` tab.

### Optional AI step

For the email only, an AI step can vary the opening line by breed and occasion. Insert **AI by Zapier**, **Analyze and Return Data** before the Gmail step:

```
Write the first two sentences of a short email from a dog groomer to a
client. Occasion: [Occasion]. Pet: [Pet name], [Breed]. Warm, plain,
no emojis, at most one exclamation mark. Do not mention the pet's age,
health, weight or anything about getting older. Do not invent facts
about this pet. If the occasion is "grooming anniversary", say it has
been a year or more of grooms with us and thank them. Return only the
two sentences.
```

Use the output in place of the first line of the template. Read the first 20 outputs in **Zap history**. A greeting is low-risk, but a line that implies a deceased or elderly pet "is getting on" is exactly what this prompt is written to prevent.

## Test plan

1. Add yourself with three fake pets: birthday 12 days from now; gotcha day today; no dates but `First visit date` 2 years ago on a date 14 days from now. All `Active`, both consents `YES`. Do not test on a Sunday.
2. `Birthday email list` must show pets 1 and 3 with occasions `birthday` and `grooming anniversary`. `Birthday text list` must show pet 2 with `gotcha day`.
3. Run Zap A with **Test** or the run-now control in the Zap editor. Expect two emails and `Bday email year` stamped. Run it again: no emails.
4. Run Zap B. Expect one text. Run again: none.
5. Set pet 1 to `Deceased`. It must leave both lists.
6. Set pet 1's `Date type` to `M`. Occasion must read `birthday month`.
7. Clear `OK to email` for pet 3. It must leave the email list.

## Cost per month

220 pets with dates on file for 150 of them: about 12-13 celebrations a month.

| Item | Tasks | Dollars |
|---|---|---|
| Zap A: about 12 emails x 3 tasks + 4 weekly reads | about 40 | inside the 750-task plan |
| Zap B: about 10 texts x 3 tasks + up to 30 daily reads | up to 60 | - |
| 10 texts x 1 segment at 1 cent | - | $0.10 |
| Gift cost, 5 claimed x $2 product | - | about $10 |

## Worked revenue example

Assumptions (unsourced estimates): 12 emails a month. A third of recipients were going to book that month anyway. Of the other eight, the email pulls two visits forward or prompts a booking that would have drifted. Five treats are claimed in total; two of those clients buy the add-on at full price ($12) on later visits, four times a year each.

- Pulled-forward visits: 2 x $75 = $150/mo in sales; about $140 kept by an owner who grooms, $64 by a salon paying commission. A visit that only moved earlier is worth less than that.
- Add-on adoption: 2 clients x $12 x 4 visits = $96 a year from each month's cohort, about $1,150 a year once every month has contributed, about $950 after product and before any commission.
- Reviews and shares: a birthday bandana photo the owner posts is free reach; not counted here.
- Cost: about $10 of product and 15 minutes of staff time a month.

This is a retention and goodwill workflow with modest direct revenue. Its main value is that the owner hears from you once a year with nothing to sell on the day itself.

## Failure points

| What goes wrong | Why | Fix |
|---|---|---|
| Greeting for a pet that has died | `Status` not updated | Update on the day you hear, from any channel. This is the one unforgivable error in the folder |
| Nobody on the lists | No dates collected | Ask at every pickup for a month; target 10 new dates a week |
| Same client gets three messages in a week | Three pets, birthdays close together, plus a rebooking nudge | Cap by eye in the first months, or add a household rule: skip if `Rebook reminder sent` is within 7 days |
| "Happy birthday" a week late | Month-only date treated as exact | Use `Date type` = `M` |
| Treat forgotten at the groom | Front desk did not know | Add "BDAY TREAT" to the appointment note when the email goes out; the weekly list is your prompt |
| Email lands in spam | Sent from a free Gmail address with a link-heavy template | Keep it plain text with one link |
| Year stamp blocks next year's message | The Zap wrote the send year, not the `Year` column | Map `Year` from the list |

**Make / n8n:** a daily scheduled scenario or workflow reading the two list tabs does the same job; in n8n each daily run is one execution regardless of rows. See [make-and-n8n-builds.md](make-and-n8n-builds.md).

## The no-automation manual version

1. Keep the two list tabs; they work without Zapier.
2. On the first Monday of each month, filter `Celebration date` for the coming month. Write the names on the wall calendar by the front desk.
3. Each Monday send that week's birthday texts from your phone, only to clients with `OK to text` = `YES` who have not opted out, 10am-7pm Monday to Saturday, not on legal holidays. In Quo you can schedule a message for a later date from the message box, so one sitting covers the week; cancel it if the client opts out or the pet dies first.
4. Add "BDAY TREAT" to any appointment in the window.

Or paste the month's list (pet names and occasions only) into an assistant and ask for one line per pet in your voice.

## How a groomer makes money with this

- Collect the date. Add the two questions to the intake form today and ask every client at pickup for a month.
- Make the gift an add-on you want clients to adopt, not a discount on the groom. A blueberry facial costs you a dollar or two and sells for $10-$15 afterwards.
- Email the offer two weeks before to clients who agreed to marketing email, and send opted-in clients nothing but a greeting on the day.
- Use the first-groom anniversary for pets without a date once they have been with you a year.
- Protect the program with the `Status` column. One greeting to a grieving owner costs more goodwill than a year of birthday texts earns.
