---
title: Workflow 3 - Rebooking reminder from an appointment export
domain: ai
type: no-code-workflows
angle: rebooking-reminder
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [setup-and-tools.md, new-client-welcome-sequence.md, weekly-report.md, grooming-software-integration-access.md, ../ai-x-pet-marketing/ai-rebooking-and-winback/rebooking-cadence-by-coat-type.md, ../ai-x-pet-marketing/ai-rebooking-and-winback/fundamentals.md, ../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../03-pet-marketing/reminders-email-sms-winback/rebook-nudge-templates.md, ../../03-pet-marketing/rebooking-and-retention/fundamentals.md, ../../02-pet-grooming/recurring-revenue-programs/prebooking-system.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Workflow 3 - Rebooking reminder from an appointment export

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What it does

Once a week you paste an appointment export into a Google Sheet. The sheet works out which pets are coming due and have nothing on the calendar. Those clients get one short text with the pet's name and your booking link. The sheet records the send so nobody is nudged twice for the same cycle.

This is built on an export, not a live connection, because most grooming software lets you download appointments even when it offers no Zapier app or API (see [grooming-software-integration-access.md](grooming-software-integration-access.md)).

**Check first:** many grooming platforms have a built-in rebook or "due for grooming" reminder. If yours does, turn it on only for clients who agreed to marketing texts and have not opted out, sending 10am-7pm Monday to Saturday, not on legal holidays, with your business name and a STOP line. Then stop here. Build this only if the built-in one is missing, costs extra per message, or cannot use different intervals per pet. The stronger habit is booking the next visit at pickup: [../../02-pet-grooming/recurring-revenue-programs/prebooking-system.md](../../02-pet-grooming/recurring-revenue-programs/prebooking-system.md). This workflow catches the clients who said "I'll call you".

## What you need

| Item | Cost (Dec 2026) |
|---|---|
| Appointment export (CSV) from your software with client mobile, pet name, service, date, status | Free in most software |
| `Salon Automation` Google Sheet from [setup-and-tools.md](setup-and-tools.md) | Free |
| Zapier Professional | $29.99/mo monthly ([Zapier pricing](https://zapier.com/pricing)) |
| Quo with carrier registration (1 cent per segment through Zapier) or Twilio | See [setup-and-tools.md](setup-and-tools.md) |
| Text consent recorded in `OK to text` | A rebooking nudge promotes a paid service, so treat it as marketing: [../risks-and-compliance/tcpa-and-ai-calls-texts.md](../risks-and-compliance/tcpa-and-ai-calls-texts.md). Not legal advice. |

## Part 1: make the sheet calculate who is due (45 minutes, once)

1. Add a tab `Appointments raw`. Headers in row 1: `Mobile | Pet name | Service | Date | Status | Ticket`. Each week you will paste the export here, replacing the old rows. If your export's columns are in a different order, move them on the imported tab first (drag the column header), then copy. Then add two helper columns that fill themselves:
   - `G1`: `={"Key";ARRAYFORMULA(IF(A2:A="","",RIGHT(REGEXREPLACE(TO_TEXT(A2:A),"\D",""),10)&"|"&LOWER(TRIM(B2:B))))}`
     This joins the last 10 digits of the phone and the pet name, so `(555) 123-4567` and `+15551234567` match.
   - `H1`: `={"Kind";ARRAYFORMULA(IF(A2:A="","",IF(REGEXMATCH(LOWER(TO_TEXT(E2:E)),"cancel|no.?show"),"OFF",IF(NOT(ISNUMBER(D2:D)),"CHECK DATE",IF(INT(D2:D)>TODAY(),"BOOKED",IF(REGEXMATCH(LOWER(TO_TEXT(E2:E)),"^(completed?|checked out|finished|paid)"),"DONE",IF(INT(D2:D)=TODAY(),"BOOKED","?")))))))}`
     This is the one place that knows your software's status words. Edit the words between the quote marks to match your export. `?` is a past visit nobody closed; `CHECK DATE` is a date that came in as text.
2. In `Clients`, add three columns after `Review asked`: `Rebook reminder sent` (column S), `Future appt` (column T), `Due flag` (column U). Adjust the letters below if your columns differ. `AA` (`Status`) and `AP` (`Text block`) come from [setup-and-tools.md](setup-and-tools.md).
3. In `Clients!H2` (`Last visit date`) enter, then drag down:
   `=IF(C2="","",LET(k,RIGHT(REGEXREPLACE(TO_TEXT(C2),"\D",""),10)&"|"&LOWER(TRIM(E2)),d,MAXIFS('Appointments raw'!D:D,'Appointments raw'!G:G,k,'Appointments raw'!H:H,"DONE"),IF(d=0,"",INT(d))))`
   Format the column as a date (**Format > Number > Date**).
4. In `T2` (`Future appt`): `=IF(C2="","",IF(COUNTIFS('Appointments raw'!G:G,RIGHT(REGEXREPLACE(TO_TEXT(C2),"\D",""),10)&"|"&LOWER(TRIM(E2)),'Appointments raw'!H:H,"BOOKED")>0,"YES",""))`
   A visit later today counts as booked. A cancelled one does not.
5. `K` (`Cadence weeks`): type a number for each pet. To see how often a pet really comes, put this in any spare cell on its row. It gives the middle gap between completed visits, or blank with fewer than three:
   `=LET(k,RIGHT(REGEXREPLACE(TO_TEXT(C2),"\D",""),10)&"|"&LOWER(TRIM(E2)),d,IFERROR(SORT(UNIQUE(FILTER('Appointments raw'!D:D,'Appointments raw'!G:G=k,'Appointments raw'!H:H="DONE")))),n,COUNT(d),IF(n<3,"",ROUND(MEDIAN(ARRAYFORMULA(FILTER(d,SEQUENCE(n)>1)-FILTER(d,SEQUENCE(n)<n)))/7,0)))`
   That is what the client does, not what the coat needs, so type the interval you recommend. Starting points by coat are in [../ai-x-pet-marketing/ai-rebooking-and-winback/rebooking-cadence-by-coat-type.md](../ai-x-pet-marketing/ai-rebooking-and-winback/rebooking-cadence-by-coat-type.md). If unsure, use 6.
6. `L2` (`Next due date`) is already `=IF(OR(H2="",K2=""),"",H2+K2*7)`.
7. In `U2` (`Due flag`): `=IF(L2="","",IF(AND(L2<=TODAY()+10,L2>=TODAY()-21,M2="YES",T2="",OR(S2="",S2<H2),OR(AA2="",AA2="Active"),AP2=""),"DUE",""))`
   In words: due within the next 10 days or up to 3 weeks overdue, agreed to marketing texts, nothing booked, not already reminded since the last visit, and not marked deceased, inactive or stopped. Pets more than 3 weeks overdue belong in a win-back message, not this one.
8. Add a tab `Due this week`. Type the headers `Client first name | Mobile | Pet name | Breed | Due date` in row 1. In `A2` enter:
   `=IFERROR(FILTER({Clients!A2:A,Clients!C2:C,Clients!E2:E,Clients!F2:F,Clients!L2:L},Clients!U2:U="DUE"),"")`
   Format column E as a date. This lists everyone flagged, and stays empty when nobody is due.
9. Add a tab `Not in Clients`. In `A1`: `=IFERROR(UNIQUE(FILTER({'Appointments raw'!A2:A,'Appointments raw'!B2:B},'Appointments raw'!H2:H="DONE",ISNA(MATCH('Appointments raw'!G2:G,ARRAYFORMULA(RIGHT(REGEXREPLACE(TO_TEXT(Clients!C2:C),"\D",""),10)&"|"&LOWER(TRIM(Clients!E2:E))),0)))),"Everyone is in Clients")`
   These pets have visited but have no `Clients` row, so no list can include them. Add them.
10. Add headers to the `Send queue` tab: `Client first name | Mobile | Pet name | Breed | Due date | Queued on`.

Test the formulas with five fake pets: one due next week, one due in two months, and three more due next week: one with a future appointment, one whose future appointment is cancelled, one with `Status` = `Deceased`. Only the first and the cancelled one should appear in `Due this week`.

## Part 2: the Zap (Level 1, you press go each week)

A person looks at the list before anything sends. That glance catches the dog that passed away, the client who moved, and the one you would rather not see again.

1. Zapier: **Create > Zap**.
2. **Trigger:** **Google Sheets**, **New Spreadsheet Row**, spreadsheet `Salon Automation`, worksheet `Send queue`.
3. **Action:** **Filter by Zapier**: `Mobile` **Exists**.
4. **Action (optional):** **AI by Zapier**, **Analyze and Return Data**, with the prompt in the next section. Skip this step to use the fixed template; the fixed template is the safer default.
5. **Action:** **Google Sheets**, **Lookup Spreadsheet Row**, worksheet `Clients`, lookup column `Mobile` = step 2 mobile, supporting lookup column `Pet name` = step 2 pet name (the second lookup matters when one client has two dogs). Then **Filter by Zapier**: `OK to text` **Exactly matches** `YES`, `Text block` **Does not exist**, and `Status` is blank or `Active`. This is the last check for a STOP that came in after you pasted.
6. **Action:** **Quo**, **Send a Message** (or **Twilio**, **Send SMS**). To = `Mobile`. Body = the AI output, or:

```
Hi [Client first name], [Pet name] is due for a groom.
Any health change or bite since last time? Tell us first. If not, we have
openings this week and next: [BOOKING LINK]. - [NAME] at [SALON]. Reply STOP to opt out.
```

7. **Action:** **Google Sheets**, **Update Spreadsheet Row**, row = the row from step 5, set `Rebook reminder sent` to today's date as `YYYY-MM-DD` (add **Formatter by Zapier > Date / Time** if needed; it uses no task). If the cell holds text instead of a real date, that pet is never reminded again. Check that a sent date sits on the right of its cell.
8. **Publish.**

Tasks per reminder: lookup 1 + text 1 + update 1 = 3, plus 1 if the AI step is used at the standard tier ([Zapier task rules](https://zapier.com/blog/what-is-a-task-in-zapier/)).

### The weekly routine (10 minutes, Monday morning)

1. Export the last 12 months of appointments plus all future ones from your software. In `Appointments raw`, select columns **A to F from row 2 down** and press Delete, so last week's rows do not linger. Paste the new rows. Leave columns G and H alone. Filter `Kind` for `?` and `CHECK DATE`, and fix those.
2. Open `Due this week`. Read the list. Note anyone to skip.
3. Select the rows you want, copy, go to `Send queue`, right-click the first empty row, **Paste special > Values only**. Type today's date in `Queued on`.
4. Paste between 10am and 7pm, Monday to Saturday, never on a legal holiday. If Monday is a holiday, do it Tuesday.
5. Zapier checks the sheet within a few minutes and sends each text. The rows drop off `Due this week` as `Rebook reminder sent` fills in.
6. When a client says yes, check that the vaccines on file are current and ask "Any change in health, or any bite, since last time?" If the vaccines have lapsed or the answer is yes, a person reviews it before you confirm the visit. If any reply says the pet is hurt or ill, phone at once, send them to a vet and offer no time.

Paste in batches of 20 or fewer the first few weeks so a mistake reaches 20 people, not 200.

## The AI personalization prompt (optional step 4)

```
Write one SMS for a pet grooming business. Under 300 characters, plain and
friendly, no emojis, no exclamation marks, no discounts.

Business: [SALON], sender first name: [NAME]
Client first name: [Client first name]
Pet name: [Pet name]
Breed: [Breed]
Booking link: [BOOKING LINK]

Say the pet is due for a groom, name the business and give the booking link. You may add ONE short, generally true coat-care reason that fits the
breed (for example, curly and double coats tangle faster when visits
stretch). Always ask word for word: "Any health change or bite since last time?"
and say to tell us first if so. Beyond that, do not mention health, behavior,
price, or anything about past visits. Do not invent facts about this pet. End with: Reply STOP to opt out.
Return only the message text.
```

Read the first 20 AI outputs in **Zap history** before trusting it. If any output states something untrue, go back to the fixed template.

## Level 2: fully scheduled (after four clean weeks of Level 1)

This version sends without you pasting rows. You still paste the export weekly.

1. New Zap. **Trigger:** **Schedule by Zapier**, **Every Week**, Tuesday, 10:00 (texts land mid-morning). The Schedule app's triggers are Every Hour, Every Day, Every Week, Every Month and Custom Frequency ([Zapier Schedule page](https://zapier.com/apps/schedule/integrations)).
2. **Action:** **Google Sheets**, **Get Many Spreadsheet Rows (Advanced)**, worksheet `Due this week`, first 50 rows.
3. **Action:** **Looping by Zapier**, **Create Loop From Line Items**. Map the mobile, first name, pet name and due date columns from step 2 as the loop values. Set the loop's iteration limit to 50.
4. Inside the loop: **Filter by Zapier**, mobile **Exists**, then the same Lookup and Filter, Send and Update steps as Level 1 (steps 5-7). Turn the Zap off for any week when Tuesday is a legal holiday.
5. **Publish**, then run it once by hand with only your own row flagged.

Both action names are listed on Zapier's [Google Sheets](https://zapier.com/apps/google-sheets/integrations) and [Looping](https://zapier.com/apps/looping/integrations) pages. How the rows from step 2 appear as fields for step 3 depends on your sheet; expect to spend 20-30 minutes on mapping, and stay on Level 1 if the test run does not produce exactly one text per row.

Why not a single Zap with a 6-week Delay after each appointment? Zapier holds a delayed run for at most one month ([Zapier help](https://help.zapier.com/hc/en-us/articles/8496288754829-Add-delays-to-Classic-Zaps)), and a delay cannot know whether the client has booked in the meantime. The sheet can.

**Make / n8n:** both can run on a schedule, read the `Due this week` range and iterate rows without a separate looping app. In n8n one run counts as a single execution regardless of how many rows it loops ([n8n pricing](https://n8n.io/pricing/)), which makes it cheap for this pattern if someone technical sets it up.

## Test plan

1. Add yourself to `Clients` twice with two fake pets, both due next week, `OK to text` = YES.
2. Paste both rows into `Send queue`. Expect two texts, each with the right pet name.
3. Check `Clients`: `Rebook reminder sent` filled on both rows; both gone from `Due this week`.
4. Paste a row with a blank mobile. Expect a filtered run, no error.
5. Add a future appointment for fake pet 1 in `Appointments raw`, clear its `Rebook reminder sent`. It must not appear in `Due this week`.
6. Add a completed appointment dated today for fake pet 2. `Last visit date`, `Next due date` should move forward and the flag should clear.
7. Reply STOP and confirm the next queued row for your number does not deliver. Then set your `OK to text` to blank, which is what you do for any client who opts out, on every row with that number.

## Cost per month

Assume 220 pets in the sheet and 60 flagged as due without a booking each month.

| Item | Tasks | Dollars |
|---|---|---|
| 60 reminders x 3 tasks (4 with AI) | 180-240 | within the 750-task plan |
| 60 texts x 2 segments at 1 cent | - | $1.20 |
| Zapier Professional | - | $29.99 (shared with other workflows) |

## Worked revenue example

Assumptions (unsourced estimates; measure your own): 60 reminders a month. Without a reminder, 15% of those clients would book within three weeks anyway (9). With the reminder, 35% do (21).

- Extra bookings inside three weeks: 12 a month. Some of those clients would have come back later without the text; assume half (6) are visits you would have lost.
- Owner-groomer at $75, keeping $70: 6 x $70 = $420/mo. Commission salon keeping $32: about $190/mo. Mobile at $115, keeping $99: about $590/mo. Open slots needed.
- Shortening the average gap also adds visits per year: a client on a true 6-week cadence makes 8.7 visits a year; one who drifts to 9 weeks makes 5.8. At $75 that drift costs about $217 per client per year in sales. This is the same money seen per client, not an addition.

Measure it: a month after a batch, filter `Rebook reminder sent` to that week and count rows where `Future appt` is YES or `Last visit date` is later than the reminder. Subtract the clients who would have booked anyway: leave ten due clients un-texted once and see how many book.

## Failure points

| What goes wrong | Why | Fix |
|---|---|---|
| Client with a booking gets nudged | Export did not include future appointments | Always export future dates; `Future appt` depends on them |
| Nobody appears in `Due this week` | A status word the `Kind` column does not know, or dates imported as text | Look at column H. Add the word to the `H1` formula; for `CHECK DATE`, select the date column and use **Format > Number > Date** |
| Same client texted twice | Two pets, sent as two texts | Acceptable, or dedupe by hand in the weekly glance |
| Text names a pet that has died | No one reviewed the list | Keep Level 1's human glance; set `Status` to `Deceased` the day you hear |
| Text fails on numbers without `+1` | Export uses `(555) 123-4567` | In a spare column enter `="+1"&RIGHT(REGEXREPLACE(TO_TEXT(C2),"\D",""),10)`, drag down, copy, and **Paste special > Values only** over `Mobile` |
| Opt-outs keep getting texts | STOP was handled by the carrier but the sheet still says YES | Clear `OK to text` whenever someone opts out by any means |
| Sends at 6 a.m. | Rows pasted early | Paste during business hours; Level 2 uses a fixed 10:00 schedule |

## The no-automation manual version

1. Monday: export appointments. Sort by last visit date. Highlight pets whose last visit was 5-8 weeks ago with nothing booked.
2. Remove anyone without marketing-text consent, anyone who has opted out and any pet that has died. Copy the fixed template above and change the names by hand; no AI is needed, and client details stay off it.
3. Send each text from your business phone. In Quo you can schedule a message for later from the message box, so a batch written at 7 a.m. can go out at 10.
4. Mark each client's record "nudged [date]".

Thirty minutes a week for a 200-client book. Do this for a month; if it produces bookings, the automated version will too.

## How a groomer makes money with this

- Run the manual version this Monday. Ten texts to overdue regulars who opted in and have not since opted out cost almost nothing to test.
- Fill `Cadence weeks` honestly per pet. A doodle on 8 weeks that should be on 5 is lost revenue and a harder groom.
- Keep the weekly human glance until four clean weeks have passed, then decide whether Level 2 is worth it.
- Pair the reminder with open slots: if Tuesday and Wednesday are light, say "openings Tuesday and Wednesday" in the template that week.
- Track incremental bookings monthly and add the number to the weekly report ([weekly-report.md](weekly-report.md)).
