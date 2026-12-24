---
title: KPI prompts - copy-paste prompts for asking questions of your own grooming data
domain: ai
type: ai-marketing-analytics-and-reporting
angle: kpi-prompts
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, weekly-ai-report.md, attribution-for-a-local-business.md, call-tracking-and-conversation-intelligence.md, ga4-and-gbp-insights-with-ai.md, ../../prompt-library/finance-and-pricing-prompts.md, ../../prompt-library/marketing-prompts.md, ../ai-paid-ads/ad-account-audit-prompts.md, ../predictive-analytics-and-churn/_overview.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../../03-pet-marketing/marketing-metrics-and-benchmarks/kpi-definitions.md, ../../../02-pet-grooming/unit-economics/revenue-per-groomer-per-day.md, ../../../05-lead-conversion/pet-industry-specifics/grooming-funnel-benchmarks/measuring-in-grooming-software.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# KPI prompts

Twelve prompts for the questions a grooming owner actually needs answered from their own numbers. The weekly report prompt is in [weekly-ai-report.md](weekly-ai-report.md), the source-categorizing prompt in [attribution-for-a-local-business.md](attribution-for-a-local-business.md), and the GBP and GA4 prompts in [ga4-and-gbp-insights-with-ai.md](ga4-and-gbp-insights-with-ai.md); they are not repeated here. The master collection for every other job is the [prompt-library](../../prompt-library/_overview.md).

## Before you paste anything

1. **Use a mode that runs code on your file.** ChatGPT, Claude and Gemini can each analyze an uploaded CSV or spreadsheet by writing and running code (plan details in [general-assistants.md](../../tools-landscape/general-assistants.md)). That is far more reliable than arithmetic done in the chat text. Every prompt below says "calculate in code".
2. **Strip personal data.** Delete or replace owner names, phone numbers, emails and addresses. Keep a client ID, pet breed or size, dates, services and amounts. Two-line reason and the rules: [privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md).
3. **Paste the guardrail block first.** It prevents most bad answers.
4. **Check one number by hand** from every answer against your software before believing the rest.

### Guardrail block (prepend to every prompt)

```
Ground rules for this analysis:
- Calculate in code on the attached file. Show row counts and totals so I can check them against my software.
- State which columns you used and any rows you dropped and why.
- If a group has fewer than 30 rows, label its result "too small to judge" and do not draw conclusions from it.
- Separate what the data shows from what you are guessing. Label guesses "hypothesis".
- If the data cannot answer the question, say so and tell me what I would need to collect.
- Dollar figures: round to the nearest $10. Percentages: whole numbers.
- End with at most three actions, each with the number that justifies it.
```

### Context block (save once, reuse)

```
Business: [independent salon / mobile van / home-based / N-location group] in [town, state].
Team: [3 groomers, 1 bather, front desk part-time]. Open [Tue-Sat 8-5].
Typical month: [$35,000] revenue, [465] appointments, [$75] average ticket, [35] new clients.
Capacity: [about 115 appointments a week when full].
Prices: full groom small [$65] / medium [$80] / large [$105] / doodle [$120+]; bath [$45-70]; nails [$20].
Marketing: [Google Business Profile, Google Ads $600/mo, Instagram, referral card].
Goal this quarter: [..].
```

## Revenue and capacity

**1. Where is the empty capacity?**

```
Attached: appointment export for the last 12 weeks (date, start time, groomer, service, duration, price, status).
Each groomer can do [6] dogs a day, [5] days a week.
Calculate filled slots as a share of capacity by weekday and by groomer.
Show the three emptiest weekday/groomer combinations and the revenue missing at my average ticket if they were filled to the level of my best day,
and how much of it I would keep at $[34] contribution per groom (ticket minus groomer pay, supplies and card fees).
Suggest which client segment or offer suits those slots, without discounting my busiest days.
```

**2. Revenue per groomer hour.**

```
Attached: appointments with groomer ID (G1, G2; no names), duration and price, plus hours worked per groomer per week.
Calculate revenue per hour worked for each groomer, by week, and average ticket and dogs per day.
Flag differences over 15% between groomers and say whether the gap comes from price mix, speed or empty time.
This is for coaching and scheduling, not ranking people; word it accordingly.
```

Benchmarks to read it against: [revenue-per-groomer-per-day.md](../../../02-pet-grooming/unit-economics/revenue-per-groomer-per-day.md).

**3. Add-on attach rate.**

```
Attached: line-item sales for 8 weeks (appointment ID, groomer, base service, add-ons, amounts).
Calculate the share of appointments with at least one add-on, by groomer and by base service, and add-on revenue per appointment.
If every groomer matched the best groomer's attach rate, what is the extra monthly revenue?
List the three add-ons with the highest revenue and the three almost never sold.
```

## Retention

**4. Rebooking and return intervals.**

```
Attached: appointment history for 18 months (client ID, pet, breed or size, date, service, price).
For each client calculate visits, average days between visits and days since last visit.
Report: median interval overall and by coat group (doodle/poodle mixes, double-coated, short-coated, other);
share of clients whose last visit was more than 1.5 times their own usual interval ago ("overdue");
count and annual revenue of overdue clients at their own average ticket.
Give me the overdue list as client IDs sorted by annual value, top 50.
Leave out any client marked deceased pet, medical hold, open complaint or do not contact. If the file has no such column, say so, so I can remove them by hand before anyone is contacted.
```

The overdue list is your win-back list. Before any message goes out, remove clients who opted out, whose pet has died or who have an open complaint. Text only those who agreed to marketing texts, 10am-7pm Monday to Saturday, with your business name and a STOP line. What to send them: [ai-rebooking-and-winback](../../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md). Scoring who will lapse before they do: [predictive-analytics-and-churn](../predictive-analytics-and-churn/_overview.md).

**5. New-client cohort retention.**

```
Using the same file: group clients by month of first visit.
For each cohort show how many had a 2nd visit within 10 weeks and a 3rd visit within 20 weeks.
Show count and percent. Mark cohorts under 30 clients as too small individually and also give a pooled figure for the last 6 months.
If I have a source column, split the pooled figure by source.
```

This is the number that tells you whether a marketing channel brings clients who stay. A coupon site that delivers 20 first visits and 3 second visits is worse than a referral card that delivers 6 and keeps 5.

**6. No-show pattern.**

```
Attached: appointments for 6 months with status (completed, no-show, late cancel), booking date, appointment date, weekday, time, new/returning flag, deposit yes/no.
Calculate the no-show plus late-cancel rate overall and by: new vs returning; lead time (booked under 3 days, 3-14, over 14 days ahead); weekday; first slot of day vs others; deposit vs none.
Estimate lost revenue per month at my average ticket.
Which single policy change would remove the most lost revenue? Show the numbers behind it.
```

Policy options: [no-shows-deposits](../../../02-pet-grooming/no-shows-deposits/). Per-appointment risk scoring: [no-show-prediction-and-prevention](../../ai-x-pet-grooming/no-show-prediction-and-prevention/_overview.md).

## Marketing

**7. Source ROI (monthly).**

```
Three tables follow.
A: new clients by "how did you hear" primary category, with first-ticket revenue and whether they rebooked.
B: tracked counts by channel (calls from each tracking number, booking clicks by UTM source).
C: spend and platform-claimed conversions for each paid channel.
Build one table: source, new clients (A), tracked actions (B), claimed conversions (C), spend, cost per new client, rebook rate.
Point out every source where claimed conversions exceed new clients by more than 2x and give the likely reasons to check.
Using a first-year value of $[650] for a client who rebooks and $[first ticket] for one who does not, estimate first-year revenue for each paid source, multiply it by my contribution margin of [43]% (43 commission salon, 87 van, 94 home), and show the amount kept per dollar of spend.
Use three months of data if I supply it; say when one month is too thin to judge a channel.
Recommend: raise, hold, cut or run an on/off test, one line per channel.
```

**8. Ad spend sanity check.**

```
Attached: Google Ads search-terms report and campaign summary for 30 days (CSV).
I am a [mobile dog groomer] serving [zip codes]. I do not offer [boarding, daycare, vet services, self-wash].
Total the spend on search terms that are: my own business name; competitors' names; services I do not offer; job seekers ("groomer jobs", "grooming school"); locations outside my area.
Give me a negative-keyword list to paste. Leave my own business name off it and
report that spend separately. Also give the monthly dollars it would have saved.
```

A fuller audit set lives in [ad-account-audit-prompts.md](../ai-paid-ads/ad-account-audit-prompts.md).

**9. Transcript tagging (calls, texts or DMs).**

```
Below are transcripts of inbound calls to a pet grooming business, separated by "=====", each with an ID.
Names and numbers have been removed.
For each, return one row: ID; caller type (new client / existing client / other);
purpose (book / reschedule or cancel / price question / pickup status / complaint / other);
outcome (booked / waitlisted / not booked / message taken);
reason not booked (no opening soon enough / price / pet not accepted / vaccination requirement / service not offered / will think about it / call ended abruptly / n/a);
pet breed or size as stated; service; price quoted (number, range or none); next step offered (yes/no and what).
Quote the caller's own words (under 12 words) that support the "reason not booked".
List first any call that mentions a hurt or sick pet, a bite or a complaint, so I can check how it was handled.
Then summarize: new-client calls, percent booked, reasons ranked, and the two most common questions my staff could not answer.
If a transcript is too garbled to tag, say so rather than guessing.
```

Setup and how to act on the result: [call-tracking-and-conversation-intelligence.md](call-tracking-and-conversation-intelligence.md).

## Decisions

**10. Did the price increase work?**

```
Attached: appointments for the 12 weeks before and 12 weeks after my price increase on [date] (client ID, service, price, date).
Compare: average ticket, appointments per week, revenue per week, and the number of previously regular clients (3+ visits in the prior year) who have not returned within 1.5x their usual interval.
Adjust the comparison for season by also showing the same two periods last year if the data is there.
Net result in dollars per month, in money I keep:
extra price collected x [47]% (47 if groomers earn 45% commission, 97 if I groom alone),
minus visits lost x $[34] contribution per groom (34 salon, 109 van, 70 home). Show both parts.
```

How to plan and announce an increase: [price-increases-and-communication](../../../03-pet-marketing/price-increases-and-communication/).

**11. What should I be asking?**

```
Attached: [list the files]. Before analyzing, list the columns you found and what each seems to hold.
Then propose the five questions this data can answer that are most likely to be worth money to a grooming business of my type,
ranked by likely dollar impact, with the calculation you would run for each. Wait for me to pick.
```

Use this the first time you upload an export from new software. It is also the fastest way to learn what your software does and does not record ([measuring-in-grooming-software.md](../../../05-lead-conversion/pet-industry-specifics/grooming-funnel-benchmarks/measuring-in-grooming-software.md)).

**12. Monthly owner summary (multi-location).**

```
Attached: one row per location per week for the last 13 weeks with revenue, appointments, new clients, rebook %, no-show %, missed-call %, inquiries booked %, ad spend, review count and rating.
Produce a one-page summary: group totals vs prior 13 weeks; a location table ranked by revenue per groomer hour;
for each location the one metric furthest from the group median, in which direction, and its dollar size;
which practice at the best location on that metric the others should copy (ask me what they do differently if unknown).
Do not rank managers. Keep it to 300 words plus the table.
```

More for groups: [ai-multi-location-and-franchise-ops](../../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/_overview.md).

## Follow-up lines that improve any answer

- "Show me the 10 rows behind that number."
- "What would have to be true for the opposite conclusion? Check it."
- "Redo it excluding the week of [holiday / groomer absence]."
- "Is that difference bigger than normal week-to-week variation in this data?"
- "Give me the same thing as a table I can paste into Sheets."
- "What did you assume that I did not tell you?"

## How a groomer makes money with this

1. Run prompt 4 this month, and text only opted-in clients on it. The overdue-client list is the most direct money in this file: 40 overdue clients at $75 a visit and 8 visits a year represent $24,000 of annual revenue at risk (unsourced illustration); recovering a quarter of them is $6,000 of revenue, about $2,600 kept in a commission salon.
2. Run prompt 1 before spending on marketing. Filling empty Tuesday and Wednesday slots is worth more than more demand for Saturdays you cannot serve.
3. Run prompt 7 every month you spend money on ads, and prompt 8 every quarter; wasted search terms commonly account for a meaningful share of a small account's spend (unsourced estimate; check your own report).
4. Run prompt 6 before changing your deposit policy, so that you charge deposits where no-shows actually occur (often new clients and long lead times) rather than annoying regulars.
5. Save the guardrail and context blocks as a project so that every question starts from the same rules.
