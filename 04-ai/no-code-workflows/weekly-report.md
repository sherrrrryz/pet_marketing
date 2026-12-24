---
title: Workflow 6 - Weekly business report emailed every Monday
domain: ai
type: no-code-workflows
angle: weekly-report
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [setup-and-tools.md, rebooking-reminder.md, lead-form-to-booking.md, review-request-and-reply.md, ../ai-x-marketing/ai-marketing-analytics-and-reporting/, ../ai-x-pet-grooming/ai-business-planning-and-finance/, ../cost-and-roi/, ../../02-pet-grooming/unit-economics/, ../../02-pet-grooming/no-shows-deposits/benchmarks.md, ../../01-marketing/customer-lifetime-value-unit-economics/]
sourcing: mixed
last_updated: 2026-12-24
---

# Workflow 6 - Weekly business report emailed every Monday

## What it does

Every Monday at 7:00 a.m. you get a short email: last week's revenue, appointments, average ticket, rebook rate, no-shows, new clients, lead conversion and reviews, each compared with the week before and the four-week average, followed by three observations and one suggested action. The numbers come from a three-minute close-out form you fill in on Saturday plus counts the other workflows already log. The sheet does the arithmetic; the AI only writes the words.

That split matters. Language models are unreliable at arithmetic on a table and reliable at describing numbers already calculated. Every ratio in this report is a spreadsheet formula.

## What you need

| Item | Cost (Dec 2026) |
|---|---|
| `Salon Automation` sheet with the `Weekly numbers` tab | Free |
| Google Form for the Saturday close-out | Free |
| Zapier Professional (multi-step Zap with an AI step) | $29.99/mo monthly ([Zapier pricing](https://zapier.com/pricing)); this workflow uses about 12 tasks a month |
| Gmail | Free |
| Your grooming software's weekly summary or sales report | To read the totals from |

No client names or contact details go to the AI in this workflow, only weekly totals.

## Step 1: the close-out form (15 minutes)

1. forms.google.com > **Blank form**, title `Week close-out`.
2. Add these questions, all **Short answer** with **Response validation > Number**, except the first and last:
   - Week ending (Date)
   - Revenue collected ($, services plus retail, before tips)
   - Retail revenue ($)
   - Appointments completed
   - New clients seen
   - No-shows and same-day cancels
   - Clients who booked their next visit before leaving
   - Groomer hours worked (all groomers combined)
   - Google review count (the total shown on your profile today)
   - Google rating
   - Anything unusual this week? (Paragraph: "closed Thursday for snow", "new bather started")
3. **Responses > Link to Sheets > Select existing spreadsheet** > `Salon Automation`. Rename the tab `Weekly numbers`.
4. Save the form link to your phone's home screen. Set a repeating Saturday alarm.

The Google Forms response sheet puts a timestamp in column A and your answers from column B. The letters below assume: B week ending, C revenue, D retail, E appointments, F new clients, G no-shows, H prebooked, I hours, J review count, K rating, L notes.

## Step 2: let the sheet do the math

Add these columns to the right of the form columns. Each formula goes in row 1 of its column and writes its own header; `ARRAYFORMULA` makes it apply to every new form row automatically (formulas you drag down by hand do not extend to rows a form adds).

| Column | Header | Formula in row 1 (replaces the header cell) |
|---|---|---|
| M | Avg ticket | `={"Avg ticket";ARRAYFORMULA(IF((C2:C="")+(E2:E="")+(E2:E=0),"",ROUND(C2:C/E2:E,2)))}` |
| N | Prebook % | `={"Prebook %";ARRAYFORMULA(IF((H2:H="")+(E2:E="")+(E2:E=0),"",ROUND(H2:H/E2:E*100,0)))}` |
| O | No-show % | `={"No-show %";ARRAYFORMULA(IF((G2:G="")+(E2:E="")+(E2:E+G2:G=0),"",ROUND(G2:G/(E2:E+G2:G)*100,1)))}` |
| P | Revenue per groomer hour | `={"Rev per hour";ARRAYFORMULA(IF((C2:C="")+(I2:I="")+(I2:I=0),"",ROUND(C2:C/I2:I,2)))}` |
| Q | New reviews | `={"New reviews";"";ARRAYFORMULA(IF((J3:J1000="")+(J2:J999=""),"",J3:J1000-J2:J999))}` |
| R | Leads (only if you built [lead-form-to-booking.md](lead-form-to-booking.md)) | `={"Leads";MAP(B2:B,LAMBDA(w,IF(w="","",COUNTIFS(Leads!A:A,">="&w-6,Leads!A:A,"<"&w+1))))}` |
| S | Leads booked (same) | `={"Leads booked";MAP(B2:B,LAMBDA(w,IF(w="","",COUNTIFS(Leads!A:A,">="&w-6,Leads!A:A,"<"&w+1,Leads!R:R,"Booked"))))}` |

A week with no appointments (holiday closure) or a skipped question gives a blank, not an error or a false 0%. `Leads!R` is the `Status` column in the current lead form; change the letter if yours differs. The count covers the seven days ending on the week-ending date.

Now make a fixed window for the Zap to read:

1. Add a tab `Report feed`.
2. In `A1` enter: `=ARRAYFORMULA('Weekly numbers'!B1:S1)`
3. In `A2` enter: `=SORTN(FILTER('Weekly numbers'!B2:S,'Weekly numbers'!B2:B<>""),8,0,1,FALSE)`. Format column A as a date. Rows 2-9 now always hold the latest eight weeks, newest first.
4. In `A11` type `Prior 4-week average`. In `B11` enter `=IF(COUNT(B3:B6)<4,"n/a",ROUND(AVERAGE(B3:B6),1))` and drag right to `R11`.
5. In `A12` type `Change vs average, %`. In `B12` enter `=IF(AND(ISNUMBER(B2),ISNUMBER(B11)),IF(B11=0,"n/a",ROUND((B2/B11-1)*100,0)),"n/a")` and drag right to `R12`. Clear `K11:K12`, the notes column.

## Step 3: the Zap

1. Zapier: **Create > Zap**.
2. **Trigger:** **Schedule by Zapier**, **Every Week**, day **Monday**, time **7:00am** ([Zapier Schedule page](https://zapier.com/apps/schedule/integrations)). Check your account's time zone under **Settings**.
3. **Action:** **Google Sheets**, **Get Data Range**, spreadsheet `Salon Automation`, worksheet `Report feed`, range `A1:R12` ([Zapier Google Sheets page](https://zapier.com/apps/google-sheets/integrations)).
4. **Action:** **AI by Zapier**, **Analyze and Return Data**. Prompt below. Map the range output from step 3 into the `[DATA]` slot.
5. **Action:** **Gmail**, **Send Email**. To = you (and a manager or partner). Subject: `Week in review - [SALON]`. Body = AI output. Body type: plain.
6. **Publish**, then use **Test** on each step once with real data in the sheet.

Tasks: 3 a week (range read, AI, email).

### The report prompt

```
You are the bookkeeper-analyst for [SALON], a [one-groomer home salon /
3-groomer shop / 2-van mobile business] in [CITY]. Below is a table of
weekly results, newest week first, with a header row. The last two rows are
the average of the four weeks before the latest one, and the latest week's
percentage change against that average. Everything is already calculated; do
not recalculate or estimate anything. If a cell is
blank, say "not entered".

Targets: avg ticket $[80], prebook [70]%, no-show under [5]%, revenue per
groomer hour $[45], [2] new reviews a week.

Write a plain-text email, under 220 words, in this order:
1. One sentence: the week in a nutshell.
2. NUMBERS: one line each for revenue, appointments, avg ticket, prebook %,
   no-show %, new clients, revenue per groomer hour, new reviews. Format:
   "Revenue: $X (week before $Y; 4-week avg $Z)". Copy the 4-week average
   from its row.
3. WATCH: up to three observations. Only mention a change if the change row
   shows 10% or more either way, or a target is crossed. Refer to the
   owner's note for the week if it explains a change.
4. ONE THING: a single concrete action for this week tied to the weakest
   number, phrased as something a groomer can do in under an hour. Never
   suggest grooming faster, or raising a price without 30 to 60 days' notice. If it
   involves texts, say "opted-in clients only"; if reviews, "ask every
   client, no reward". Never suggest a blanket discount.
5. DATA CHECK: list anything that looks like a typing error (for example
   revenue ten times a normal week, or more prebooks than appointments).
No greetings, no sign-off, no praise, no emojis.

[DATA]
```


## Variations

- **Multi-location:** add a `Location` question to the form and one row per location per week. Change the `Report feed` query to sort by week then location and widen the range. Ask the prompt for one block per location plus a one-line comparison.
- **Mobile:** add `Miles driven` and `Stops` to the form, and formula columns for revenue per stop and miles per stop. Drive time is the cost a mobile groomer most needs to see weekly.
- **Text instead of email:** replace step 5 with **Quo**, **Send a Message** to your own cell and ask the prompt for under 480 characters. Zapier also has a built-in **SMS by Zapier** app with a **Send SMS** action and a limited message allowance ([Zapier](https://zapier.com/apps/sms/integrations)).
- **No Zapier, Google only:** Gemini features in Google Sheets, including the `=AI()` function, are available on Workspace Business Standard and above and on Google AI Pro, per Google's Workspace Updates posts ([June 2025 announcement](https://workspaceupdates.googleblog.com/2025/06/generate-data-with-gemini-in-google-sheets.html)). Open the Gemini side panel in the sheet on Monday and ask for the same summary. This is on demand, not scheduled.
- **No Zapier, ChatGPT:** ChatGPT Plus includes scheduled tasks ([ChatGPT pricing](https://chatgpt.com/pricing), read Dec 2026), but a scheduled chat cannot read your private sheet unless you connect Google Drive and it has access at run time. Not verified end to end; the manual version below is more dependable.
- **Make / n8n:** schedule trigger, Google Sheets read range, AI module, email. On Make's Free plan this one fits easily within 1,000 credits and 2 scenarios ([Make pricing](https://www.make.com/en/pricing)).

## Test plan

1. Enter eight weeks of real history through the form, oldest week first, because `New reviews` compares each row with the one above (back-fill from your software's reports; 20 minutes).
2. Check the formula columns against a calculator for two weeks.
3. Run the Zap with **Test**. Compare every number in the email with the sheet. Any mismatch means the range is wrong or the model is calculating; tighten the prompt or add formula columns.
4. Type an obvious error into a copy of the latest row (revenue 10x). Re-run. The DATA CHECK line should catch it. Fix the row.
5. Leave one field blank. The email should say "not entered", not a guess.
6. Wait for a real Monday. Confirm arrival time and that it is not in spam.

## Cost per month

About 12 tasks. No message fees. If this were your only automation it would fit Make's free plan; on Zapier it rides along on the Professional plan you already pay for.

## What it is worth

The report does not earn money by existing. It earns money when it shortens the time between a number going wrong and you noticing.

Worked example (assumptions stated): a 2-groomer salon completes 60 appointments a week at an $80 average ticket. No-shows creep from 2 a week to 5 after a reminder setting is accidentally switched off.

- Cost of the drift: 3 extra empty slots x $34 contribution ($80 ticket less groomer pay, supplies and card fee) = about $100 a week.
- Without a weekly look, owners typically notice in the monthly numbers, say after 6 weeks (unsourced estimate): about $610 lost.
- With the Monday email, the no-show line doubles in week one and the WATCH section flags it: about $100 lost, $500 saved.

The same logic applies to prebook rate. At 60 appointments a week, a slide from 70% to 55% is 9 clients a week leaving without a next appointment; if a third of them drift to a longer cycle or another groomer, that is 3 lost visits a week, about $100 of contribution. No-show benchmarks and fixes: [../../02-pet-grooming/no-shows-deposits/benchmarks.md](../../02-pet-grooming/no-shows-deposits/benchmarks.md).

## Failure points

| What goes wrong | Why | Fix |
|---|---|---|
| Email arrives with last week's numbers repeated | Close-out form not filled in | Saturday alarm; add a Sunday 6 p.m. Zap that emails "close-out missing" if the newest `Week ending` is more than 3 days old |
| Numbers in the email differ from the sheet | The model recalculated, or the range missed a column | Keep all math in the sheet; re-check the range in step 3 |
| One week appears twice | Form submitted twice | Delete the wrong row in `Weekly numbers` |
| Percentages look wrong | Form answers stored as text (a stray "$" or comma) | Use number validation on every question |
| Report praises a bad week | Prompt too soft | Keep "no praise" and concrete targets in the prompt |
| It becomes noise | Same advice each week | Change ONE THING to "rotate through pricing, rebooking, no-shows, reviews, leads" |
| Arrives at the wrong hour | Zapier account time zone | Fix under **Settings** in Zapier |

## The no-automation manual version

1. Fill in the same form on Saturday (or type the numbers straight into the sheet).
2. Monday with coffee: select `Report feed` rows 1 to 12, copy, paste into ChatGPT, Claude or Gemini with the report prompt.
3. Read it. Write the ONE THING on the whiteboard.

Five minutes. The scheduled version exists only because the manual one gets skipped in busy weeks, which are the weeks it matters.

## How a groomer makes money with this

- Start the Saturday close-out this week, even before building anything. Eight weeks of clean numbers is the asset; the email is a convenience.
- Pick targets for average ticket, prebook rate and no-show rate and put them in the prompt. A report without targets just describes.
- Act on ONE THING every week. One small fix a week for a year is the entire value of the report.
- Add revenue per groomer hour. It is the number that tells you whether to raise prices (with 30 to 60 days' notice), fix wrong slot lengths, or stop taking the dogs that take three hours for a two-hour price.
- Share the email with staff on commission; people fix what they can see. Never tie a bonus to revenue per hour, dog count or reviews: it rewards rushing.
