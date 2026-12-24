---
title: The weekly AI report - a 15-minute Monday routine with prompt and worked example
domain: ai
type: ai-marketing-analytics-and-reporting
angle: weekly-ai-report
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, fundamentals.md, kpi-prompts.md, attribution-for-a-local-business.md, by-business-type.md, ../../no-code-workflows/weekly-report.md, ../../cost-and-roi/measurement-plan.md, ../../../03-pet-marketing/marketing-metrics-and-benchmarks/monthly-scorecard.md, ../../../05-lead-conversion/general/funnel-metrics-and-benchmarks/scorecard-template.md, ../../../02-pet-grooming/unit-economics/kpi-dashboard.md, ../../../03-pet-marketing/rebooking-and-retention/]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# The weekly AI report

This is the manual version: you gather a short list of numbers, paste them into a saved chat, and get back a one-screen report with one action. It takes about 15 minutes and needs nothing beyond a general assistant (ChatGPT, Claude or Gemini; plans and prices in [tools-landscape/general-assistants.md](../../tools-landscape/general-assistants.md)). Run it by hand for a month before automating. The automated build, with a Google Form, a sheet and a Zapier step that emails the report every Monday, is in [no-code-workflows/weekly-report.md](../../no-code-workflows/weekly-report.md); this file does not repeat it.

All benchmarks and thresholds below are unsourced working numbers unless linked. Replace them with your own four-week averages as soon as you have them.

## The scorecard: 14 lines

Keep one row per week in a spreadsheet. Columns A to N are typed in; the ratios are formulas.

| # | Line | Where it comes from | Formula or note |
|---|---|---|---|
| 1 | Revenue collected | Grooming software sales report | Before tips, including retail |
| 2 | Appointments completed | Appointment report | |
| 3 | Average ticket | Formula | Line 1 / line 2 |
| 4 | New clients seen | New-client report | First-ever visit |
| 5 | Rebooked before leaving | Rebooking report or a tally | Count of clients, then divide by line 2 |
| 6 | No-shows and same-day cancels | Appointment report | Divide by (line 2 + line 6) |
| 7 | Groomer hours (or van days) | Schedule | Revenue per groomer hour = line 1 / line 7 |
| 8 | Inbound calls and messages | Phone log, call tracking, DM inbox | |
| 9 | Missed calls | Phone log | Divide by line 8 |
| 10 | New-client inquiries | Tally or call-tracking tags | |
| 11 | New-client inquiries booked | Tally | Divide by line 10 |
| 12 | Ad spend | Ad accounts | All platforms |
| 13 | GBP calls / website clicks / directions | GBP performance page | Three numbers |
| 14 | Review count and rating | GBP | New reviews = this week minus last week |

Two more columns do the comparison work: the four-week average for each line, and the percent difference from it. The model should receive the differences already computed.

## The prompt

Save this once as a project instruction or pinned first message, with the context block filled in. Each Monday, paste only the numbers.

```
You are the analyst for a small pet grooming business. Write my weekly report.

BUSINESS CONTEXT
- Type: [3-groomer salon / solo mobile van / home-based solo / N locations]
- Normal week: about [108] appointments, [$8,100] revenue, [$75] average ticket
- Capacity: [3 groomers x 36 hours]; we are [fully booked / have open slots on Tue-Wed]
- Marketing running now: [Google Ads $200/week, Nextdoor posts, referral card]
- This quarter's goal: [fill Tuesday and Wednesday / raise rebook rate to 70% / add 30 new clients a month]
- Things you should know: [groomer on leave w/c Dec 7; price rise Nov 1]

RULES
1. Use only the numbers I give you. Do not calculate new ratios unless you show the arithmetic.
2. Compare each line with its four-week average, not with last week alone.
3. If a ratio is based on fewer than 30 events, say "too few to judge" instead of interpreting it.
4. Flag a line only if it is more than 10% off the four-week average, or has moved the same direction three weeks in a row (I will tell you the streaks).
5. For every flagged line give: what moved, the dollar size of it at my average ticket, two possible causes, and the one check that would tell me which cause is real.
6. Never invent a cause from outside the data. If you need information, ask for it in the "Questions" section.
7. No praise, no filler. Plain English a busy owner reads in two minutes.

OUTPUT FORMAT
- Headline: one sentence, the single most important thing.
- Scoreboard: table of lines, this week, 4-week average, % difference, flag (OK / WATCH / ACT).
- What moved and what it is worth in dollars (max 3 items).
- One action for this week: who does it, by when, how we will know it worked.
- Questions for me (max 3).

THIS WEEK'S NUMBERS
[paste the row, the four-week averages, the % differences and any three-week streaks]
```

## Worked example: three-groomer salon

Assumptions: about $35,000 a month, $75 average ticket, three groomers, Google Ads at roughly $200 a week. Numbers are invented for illustration.

| Line | This week | 4-week avg | Difference |
|---|---|---|---|
| Revenue | $7,640 | $8,150 | -6.3% |
| Appointments | 101 | 108 | -6.5% |
| Average ticket | $75.64 | $75.46 | +0.2% |
| New clients seen | 9 | 12 | -25% |
| Rebooked before leaving | 59 (58%) | 69 (64%) | -6 points |
| No-shows and same-day cancels | 6 (5.6%) | 4 (3.6%) | +2 |
| Inbound calls | 74 | 71 | +4% |
| Missed calls | 19 (26%) | 11 (15%) | +11 points |
| New-client inquiries | 21 | 20 | +5% |
| Inquiries booked | 10 (48%) | 13 (65%) | -17 points |
| Ad spend | $210 | $200 | +5% |
| GBP calls / site clicks / directions | 41 / 63 / 38 | 39 / 60 / 40 | flat |
| Reviews | +2 (4.8 avg) | +3 | |

What a good report says from this:

> **Headline:** Demand was normal but you answered fewer calls and booked fewer of the people who rang; that, not marketing, explains the weaker week.
>
> **What moved.** (1) Missed calls rose from 15% to 26% of inbound, 8 more than usual. If one in four missed calls was a new-client inquiry and half of those would have booked, that is one new client lost, worth about $650 in first-year revenue at a six-week cycle. (2) Inquiries booked fell from 65% to 48%, but on 21 inquiries this is too few to judge on one week; watch it. (3) Rebook-at-checkout fell six points: 6 fewer clients left with a next appointment, about $450 of revenue that now depends on a reminder working.
>
> **Not a problem:** New clients down 25% is 9 versus 12, too few to judge. GBP actions and ad spend are flat, so the top of the funnel did not change.
>
> **One action:** Pull the phone log and mark the day and hour of the 19 missed calls, then see who was covering the phone at the worst hour. Front desk lead, by Wednesday. Success: missed calls back under 15% next week.
>
> **Questions:** Was anyone off this week? Did the checkout person change?

The value is in the "not a problem" paragraph as much as the action. Without the rules, most owners and most chat assistants would have fixated on "new clients down 25%" and started discussing ad budgets.

## Thresholds to put in the context block

Working ranges for a grooming business (unsourced estimates; cross-check against [03-pet-marketing benchmarks](../../../03-pet-marketing/marketing-metrics-and-benchmarks/benchmarks.md) and [grooming funnel benchmarks](../../../05-lead-conversion/pet-industry-specifics/grooming-funnel-benchmarks/benchmark-table.md), which carry the sourced figures):

| Line | Healthy | Act when |
|---|---|---|
| Rebooked before leaving | 60% or higher | Under 50% for three weeks |
| No-shows and same-day cancels | Under 5% | Over 8% for three weeks |
| Missed calls in business hours | Under 15% | Over 25% in any week |
| New-client inquiries booked | 50% to 70% | Under 40% over a month |
| Revenue per groomer hour | Your own average | 10% below for three weeks |

## The Monday routine

1. **Minutes 0 to 5.** Open the grooming software's weekly summary. Type lines 1, 2, 4, 5, 6, 7 into the sheet.
2. **Minutes 5 to 9.** Phone log or call-tracking dashboard: lines 8 and 9. Tally sheet or tags: lines 10 and 11.
3. **Minutes 9 to 11.** Ad accounts and GBP: lines 12 to 14.
4. **Minutes 11 to 13.** Copy the row, the averages, the percent differences and any line that has moved the same way three weeks running into the saved chat.
5. **Minutes 13 to 15.** Read the report. Write the one action on the staff whiteboard with a name next to it.

Once a month, add the monthly questions: source ROI ([attribution-for-a-local-business.md](attribution-for-a-local-business.md)) and the deeper prompts in [kpi-prompts.md](kpi-prompts.md).

## Making it stick

- Keep an "actions" tab: date, action, owner, result two weeks later. Paste the last three actions into the next prompt and ask whether the numbers show they worked. This is what turns a report into a management loop.
- Send the report to staff in a cut-down form: three numbers and the action. Do not share per-groomer numbers in a group message; that belongs in a one-to-one ([staffing-compensation](../../../02-pet-grooming/staffing-compensation/)).
- When the same line is flagged four weeks running, stop reporting on it and fix the process. For missed calls, that means [ai-receptionist-and-phone](../../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md) or a text-back, either one telling callers with a hurt or unwell pet to call a vet now; for rebooking, a checkout script ([rebooking-and-retention](../../../03-pet-marketing/rebooking-and-retention/)).

## Where it goes wrong

- **The model does the math.** If you paste raw lists and ask for totals, check them. Better: formulas in the sheet.
- **Last week as the baseline.** Produces a new "crisis" every Monday.
- **Ten actions.** One action gets done. Ten do not.
- **No context block.** The model does not know a groomer was on holiday and will explain the dip with marketing theories.

More in [mistakes-and-failure-modes.md](mistakes-and-failure-modes.md).

## How a groomer makes money with this

1. Build the 14-line sheet today and back-fill four weeks from your software so the averages exist from day one.
2. Save the prompt with your context block. Run it every Monday for four weeks before spending on any analytics tool.
3. Treat missed calls and rebook-at-checkout as the two lines most likely to be worth money. In the example above, closing an 11-point missed-call gap and a 6-point rebook gap puts roughly $650 of first-year revenue and $450 of next visits at stake in one bad week. A commission salon keeps about 43% of whatever it saves, and some of those clients would have come back anyway, so think a few hundred dollars per bad week caught, for 15 minutes a week.
4. Log every action and its result. After a quarter you will have 12 small experiments and know which ones paid.
5. Automate only once the manual report is a habit: [no-code-workflows/weekly-report.md](../../no-code-workflows/weekly-report.md).
