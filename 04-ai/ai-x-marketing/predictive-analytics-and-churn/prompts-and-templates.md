---
title: Prompts and templates for client prediction with an LLM
domain: ai
type: predictive-analytics-and-churn
angle: prompts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, spreadsheet-and-llm-methods.md, churn-and-lapse-scoring.md, ltv-prediction.md, demand-forecasting.md, when-data-is-too-small.md, playbook.md, ../../prompt-library/operations-prompts.md, ../../prompt-library/finance-and-pricing-prompts.md, ../../foundations/prompting-basics.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../ai-x-pet-marketing/ai-rebooking-and-winback/message-templates.md, ../../../06-skills/analytics-and-reporting/anthropic-data--analyze.md, ../../../06-skills/analytics-and-reporting/anthropic--xlsx.md, ../../../03-pet-marketing/reminders-email-sms-winback/rebook-nudge-templates.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Prompts and templates

Copy-paste prompts for an assistant that can read an uploaded file and run code (ChatGPT, Claude or Gemini on a paid plan as of Dec 2026; see [tools-and-vendors.md](tools-and-vendors.md)). They assume the `Visits` export described in [spreadsheet-and-llm-methods.md](spreadsheet-and-llm-methods.md). The general prompt collection is in [prompt-library](../../prompt-library/operations-prompts.md); this file holds only the prediction-specific ones.

Before any upload: remove names, phones, emails and addresses and keep only client_id ([privacy-and-client-data](../../risks-and-compliance/privacy-and-client-data.md)). Delete the columns by hand first, whichever assistant you use: one built into your spreadsheet also sends what it reads to its vendor. Prompt 0 is a second check, not the first.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The standing instruction (paste once at the top of every session)

```
You are helping a pet grooming business analyze its own appointment history.
Rules for this whole conversation:
1. Do all arithmetic by running code or with spreadsheet formulas. Never estimate totals by reading rows.
2. Next to every percentage, show n (the number of clients it is based on) and a 95% margin using 1.96*sqrt(p*(1-p)/n).
3. Do not report any segment with fewer than 30 clients; merge it into "other".
4. If the data cannot answer a question, say so. Do not fill gaps with industry averages unless I ask, and label them if you do.
5. Deliver results as an .xlsx with live formulas where possible, so I can audit every number.
6. The business has [620] active clients, average ticket [$78], [3] groomers. Typical rebooking cycle 4-8 weeks depending on coat.
```

## Prompt 0: clean and de-identify

```
Attached is an appointment export. Do the following and return a cleaned CSV plus a change log:
- Keep only: client id, pet, appointment date, service, amount, status, groomer. If you find a name, phone, email or address anywhere, including inside notes, drop it and tell me where it was.
- If there is no client id column, stop and tell me.
- Convert dates to real dates (YYYY-MM-DD). List any rows you could not parse.
- Map status to exactly: completed, booked, no-show, cancelled. Show me the mapping you used.
- Flag likely duplicate clients (same pet name and same groomer and overlapping dates under two ids). Do not merge them; list them.
- Report: rows in, rows out, date range, number of unique clients, total completed revenue.
```

## Prompt 1: build the workbook

```
Using the cleaned file, build an Excel workbook with three sheets: Visits, Settings, Clients.
Visits: one row per client per day (if several pets came the same day, add the amounts together), sorted by client_id then date, with a gap_days column (days since the same client's previous completed visit).
Settings: B1 as-of date = [2026-12-24]; a coat-group default cycle table (curly-doodle 42, long-drop 42, double 70, short 84, unknown 56).
Clients: one row per client with first_visit, last_visit, visits, total_spend, avg_ticket, default_cycle, own_interval (mean gap, only if 3+ visits), expected_interval = (own_interval*(visits-1) + default_cycle*2)/(visits+1) if 3+ visits else default_cycle, days_since, lateness = days_since/expected_interval, has_future_booking, last_gap.
Use formulas (MINIFS, MAXIFS, COUNTIFS, SUMIFS, XLOOKUP), not pasted values.
Then show me 5 sample clients with the calculation written out in words so I can check it.
```

## Prompt 2: backtest the lapse score

```
Run a backtest of lateness as a predictor of return.
- Snapshot date: [2026-06-24].
- For each client with at least one completed visit before the snapshot, compute lateness at the snapshot using ONLY visits before the snapshot (recompute expected_interval from pre-snapshot data).
- Outcome: did the client have a completed visit within 90 days after the snapshot?
- Bucket lateness: <1.0, 1.0-1.5, 1.5-2.5, 2.5-4, >4. For each bucket: n, number returned, rate, 95% margin.
- Then tell me: (a) does the rate fall steadily across buckets? (b) at what lateness does the return rate drop below 70%, and below 10%? (c) if any adjacent buckets are not statistically distinguishable, say so and suggest merged buckets.
- Repeat with a second snapshot [2025-12-24] and tell me whether the two tables agree.
Do not suggest any model more complex than buckets unless the data has more than 500 clients who failed to return.
```

## Prompt 3: this week's list with reasons

```
Using the Clients sheet (attached, de-identified), produce this week's outreach list:
- Exclude clients with a future booking, and anyone marked deceased, medical hold, do-not-contact or open complaint. If the file has no such column, say so at the top.
- status rules: lateness <1 on cycle; 1-1.5 slipping; 1.5-2.5 at risk; >2.5 lapsed.
- annual_value = avg_ticket*365/expected_interval. priority = annual_value * risk weight (slipping 0.35, at risk 0.6).
- Return the top 18 slipping + at-risk clients by priority, with columns: client_id, pet, coat_group, last_visit, days_since, expected_interval, lateness, annual_value, and a one-line plain-English reason (for example "usually every 5 weeks, now 11 weeks; last gap was already longer than usual").
- Mark every sixth row HOLD OUT (do not contact).
Reasons must only use facts in the row. Do not guess why they left.
```

## Prompt 4: draft the texts (after joining names back)

Paste only clients who opted in to marketing texts and have not opted out since; a rebooking nudge is an invitation to book, so it counts as marketing. Call the others, except anyone who asked not to be contacted, has an open complaint or has lost the pet. Use a placeholder such as {owner} instead of the owner's name and merge the names in with a spreadsheet formula afterwards. Offer times only where the record shows current vaccines and no bite or health flag; a person handles the rest. Leave the offer column blank for clients who come regularly: all their discounts added together stay at 5% at most if you pay commission (10% only if you groom yourself and have empty slots). Read every draft before it goes, check the opt-out list and deceased pets again right before sending, and send between 10 am and 7 pm, Monday to Saturday, no legal holidays.

```
Draft one short text per row below, from [groomer first name] at [salon name].
Rules: under 300 characters; use the pet's name; mention the two openings given; no discount unless the offer column has one; no guilt ("we miss you" is fine, "it's been too long" is not); no medical claims about the coat; end with "Any health change or bite since last time?" Vary the wording between rows so they do not read as a blast.
End every text with "Reply STOP to opt out". Write {owner} where the owner's name goes.
Columns: pet, weeks_since, usual_cycle_weeks, slot_1, slot_2, offer.
[paste rows]
```

Example output for a slipping client:

> Hi Dana, it's Mel at [salon name]. Bella's about due for her trim. I have Thu 1/14 at 10:00 or Sat 1/16 at 8:30 open. Want one of them? Any health change or bite since last time? Reply STOP to opt out

If the client picks a time but does not answer the health question, ask again before you confirm. Any health change or bite goes to a person.

More templates by scenario: [message-templates](../../ai-x-pet-marketing/ai-rebooking-and-winback/message-templates.md) and [rebook-nudge-templates](../../../03-pet-marketing/reminders-email-sms-winback/rebook-nudge-templates.md).

## Prompt 5: lifetime value and segments

```
From the workbook:
1. Annual retention r: of clients with 2+ completed visits in calendar 2025, what share had 1+ in 2026?
2. Second-visit rate p2: of clients whose first visit was 6-18 months before the as-of date, what share have 2+ visits?
3. For each client: next-12-month value = annual_value * p_active, where p_active comes from the backtest bucket rates (booked clients 0.95). 3-year value = that * (1 + r + r^2). Contribution = 3-year value * [0.45].
4. Show the distribution: median, 75th, 90th percentile of 3-year contribution, and the share of total value held by the top 20% of clients.
5. Compare first-12-month spend and came-back rate by: coat_group, groomer of first visit, month of first visit (and source, if the column exists). Apply the n >= 30 rule.
6. Give the expected 3-year revenue of a new client = first_ticket + p2 * median annual_value * (1 + r + r^2), and the maximum acquisition cost at a 3:1 contribution-to-cost ratio.
State every assumption. Tell me which two findings are large enough to act on and which are within the margin of error.
```

## Prompt 6: demand forecast and the weekly note

```
Build a Weekly sheet: completed grooms and revenue per week for the past 104 weeks, booked count for the next 12.
Forecast the next 12 weeks three ways: (1) same week last year times the ratio of the last 8 weeks to the same 8 weeks a year earlier, aligning Thanksgiving, Christmas and Easter weeks by holiday rather than by calendar offset; (2) if a booking-created date exists, a pickup forecast from typical booked-share at each lead time; (3) a seasonal exponential smoothing model.
Backtest each method on the last 26 weeks (forecasting each week using only data available 3 weeks before it) and report mean absolute percentage error per method. Recommend the single best method or the best simple average.
Capacity is [120] grooms per week. List weeks forecast below 85% or above 100% of capacity.
For each weak week, count unbooked clients whose next_due date (last_visit + expected_interval) falls in that week or the week after.
Finish with a note of at most 120 words I can read on Monday morning: the weeks that need action and the single action for each.
```

## Prompt 7: challenge the analysis

Run this after any of the above, ideally in a fresh chat with the output attached.

```
Act as a skeptical statistician reviewing this analysis for a small business with [620] clients.
List: every conclusion that rests on fewer than 30 clients; every place a correlation is described as a cause; any sign that information from after the snapshot date leaked into the prediction; any number that cannot be traced to a formula or code cell.
Then give the three conclusions you would still act on, and what you would need to see before acting on the rest.
```

## Prompt 8: vendor reality check

```
I run a grooming business with [620] active clients and about [136] clients lost per year. A vendor offers "AI churn prediction" for $[X]/month.
Write 8 questions I should send them, covering: minimum data their model needs, which inputs it uses, whether it is trained on my data or a pooled model, how it was validated, whether I can export the scores, how the score differs from days-since-last-visit versus each pet's own cycle, and whether they will run a backtest on my export before I buy.
Then tell me what answers would mean the feature is a relabelled overdue report.
```

## Template: the Outreach log

| A date | B client_id | C bucket | D priority_$ | E action | F held_out | G booked_within_45d | H ticket |
|---|---|---|---|---|---|---|---|
| 2027-01-04 | 1047 | At risk | 460 | Owner call | N | TRUE | 95 |
| 2027-01-04 | 0822 | Slipping | 81 | Personal text | Y | FALSE | |

Summary cells:

```
Contacted booking rate: =COUNTIFS(F:F,"N",G:G,TRUE)/COUNTIF(F:F,"N")
Held-out booking rate:  =COUNTIFS(F:F,"Y",G:G,TRUE)/COUNTIF(F:F,"Y")
Recovered revenue:      =SUMIFS(H:H,F:F,"N",G:G,TRUE)
```

Incremental bookings are roughly (contacted rate − held-out rate) × contacts. Read both rates with their margins ([when-data-is-too-small.md](when-data-is-too-small.md)).

## Using the prompts well

- One job per prompt. A single "analyze my business" prompt produces a long essay and no workbook.
- Ask for the file, then open it. If a number is typed rather than computed, send it back.
- Re-run prompt 2 with a second snapshot date before changing how you spend your time. Agreement between two periods is your cheapest robustness check.
- Save the standing instruction and your business facts in a project or custom instruction so they persist: [context-and-memory](../../foundations/context-and-memory.md).

## How a groomer makes money with this

1. Paste the standing instruction, run prompts 0-2 in one sitting (about 40 minutes), and you have a tested lapse score without writing a formula.
2. Run prompt 3 every Monday and prompt 4 for drafts; review, send to opted-in clients and call the rest (not anyone who said stop, has a complaint open or has lost the pet). That is the 30-minute routine in [playbook.md](playbook.md).
3. Run prompt 5 once a quarter to reset VIP tags and your acquisition ceiling.
4. Run prompt 6 monthly and act on the 120-word note.
5. Use prompt 8 before paying for any predictive add-on; most shops under 1,000 clients will find the spreadsheet is enough.
