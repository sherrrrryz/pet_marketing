---
title: Measuring an AI rollout - the 90-day scorecard, weekly check and keep-or-kill rules for groomers
domain: ai
type: adoption-roadmap
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, fundamentals.md, numbers-and-benchmarks.md, revenue-impact.md, mistakes-and-failure-modes.md, ../cost-and-roi/_overview.md, ../no-code-workflows/weekly-report.md, ../ai-x-marketing/ai-marketing-analytics-and-reporting/_overview.md, ../ai-x-pet-grooming/ai-receptionist-and-phone/measuring-recovered-revenue.md, ../../02-pet-grooming/capacity-scheduling/metrics.md, ../../03-pet-marketing/rebooking-and-retention/metrics.md, ../../02-pet-grooming/no-shows-deposits/metrics-and-revenue-impact.md, ../../05-lead-conversion/general/lead-tracking-crm-pipeline/_overview.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Measuring the rollout

The roadmap has one rule about measurement: every step is attached to a number before it starts, and the number decides whether the step stays. This file gives the scorecard, a 15-minute weekly routine, attribution methods that work without analytics software, and the keep-or-kill rules. Target values come from [numbers-and-benchmarks.md](numbers-and-benchmarks.md); dollar conversion from [revenue-impact.md](revenue-impact.md). All thresholds here are unsourced planning estimates.

## Two kinds of numbers

| Kind | Question it answers | Examples | Check |
|---|---|---|---|
| **Outcome** | Is the business better? | No-show rate, rebook rate, new clients, reviews, revenue per groomer-day | Weekly and monthly |
| **Adoption** | Is the tool actually being used, safely? | Share of appointments with a groom note, AI call logs reviewed, drafts sent without edits, error count | Weekly |

Owners usually watch outcomes and skip adoption. Then an outcome stalls and nobody knows the front desk stopped reviewing call logs in week four. Track both.

## The scorecard

Copy this into a spreadsheet. One column per week, 13 weeks. Fill the baseline before day 1.

| # | Metric | How to calculate | Where the data is | Baseline | Day 30 | Day 60 | Day 90 target |
|---|---|---|---|---|---|---|---|
| 1 | Missed calls with no reply in 5 minutes | Missed calls minus those answered by text-back or agent | Phone log, text tool | | | | Under 3 a week |
| 2 | New clients booked | First-ever appointments created this week | Booking software | | | | Up 15-25% on baseline |
| 3 | No-show plus late-cancel rate | (No-shows + cancels under 24 hrs) / appointments scheduled | Booking software | | | | Under 5% |
| 4 | Rebooked before leaving | Clients leaving with a future appointment / clients checked out | Booking software or a tally sheet | | | | 60-70% |
| 5 | Lapsed share | Clients last seen 12+ weeks ago / clients seen in the last 12 months | Client export | | | | Under 12% |
| 6 | New Google reviews and reply time | Count; hours from review to owner reply | Google Business Profile | | | | 8-15 a month (salon); replies under 48 hrs |
| 7 | Add-on attach rate | Tickets with at least one add-on / tickets | Booking software or POS | | | | Up 5 points |
| 8 | Revenue per groomer-day (or per van-day) | Service revenue / groomer days worked | Booking software | | | | Up 5-10% |
| 9 | Utilization | Grooms done / grooms possible | Calendar | | | | Decides stage, see [roadmap-by-stage.md](roadmap-by-stage.md) |
| 10 | AI tool spend | Sum of subscriptions and usage fees | Card statement | | | | Under 1-2% of revenue |
| 11 | Owner admin hours | Honest estimate, or a timer for one week a month | You | | | | Down 2-4 hrs a week |
| A1 | Groom notes captured | Appointments with a note / appointments | Booking software | | | | 90%+ |
| A2 | AI logs reviewed | Days this week someone read call or chat logs | Champion's checklist | | | | 5 of 5 working days |
| A3 | Client-facing AI errors | Wrong name, price, policy or recipient that reached a client | Friday friction check | | | | 0-1 a month, each logged |
| A4 | Staff using their one task | People doing their assigned AI task / people assigned | Observation | | | | All |

Mobile groomers add **drive minutes per day** and **stops per day**. Multi-location groups keep one scorecard per site and a summary row; the gap between best and worst site on metrics 3, 4 and 6 is itself a metric.

A solo groomer can run on six rows: 1, 3, 4, 6, 8 and 10.

## Attribution without analytics software

You need to know which step produced which booking. Four low-effort methods:

| Method | How | Good for |
|---|---|---|
| **Tag at booking** | Add a source tag or note to the appointment: TB (text-back), AI (voice agent), WB (win-back), RB (rebook nudge), GBP, REF | Everything. Takes 3 seconds per booking |
| **Reply counting** | Count replies and bookings from each batch send within 7 days | Win-back and rebook texts |
| **Before/after with a quiet period** | Change one thing, hold everything else for two weeks, compare with the same weeks last year if you have them | Reminders, deposits, review requests |
| **Holdout** | Send the win-back to every second name on the list; compare bookings from the two halves after 14 days | Win-back and rebooking, when the list is 200+ (100 names in each half); below that the difference is mostly luck |

Seasonality distorts grooming numbers: December and early summer are busy for almost everyone. Compare with the same month last year where you can, not just with last month. A rollout that starts in January will look worse than it is; one that starts in May will look better.

For phone agents specifically, use the recovered-revenue method in [../ai-x-pet-grooming/ai-receptionist-and-phone/measuring-recovered-revenue.md](../ai-x-pet-grooming/ai-receptionist-and-phone/measuring-recovered-revenue.md).

## The 15-minute weekly check

Same day and time every week. Monday before opening works.

1. **Fill this week's column** (7 minutes). Most numbers are two reports and a phone log.
2. **Read five AI conversations** (4 minutes): three call or chat logs and two sent drafts, picked at random. You are looking for wrong facts and off tone.
3. **One decision** (4 minutes): what gets fixed, switched off or started this week. Write it in the sheet.

Prompt for the weekly read-out (paste the scorecard with client names removed):

```
Here is my grooming business scorecard for the last [N] weeks, with my baseline and
day-90 targets. In under 200 words:
1. Which two metrics moved most, and is the move bigger than normal week-to-week noise?
2. Which metric is furthest from target?
3. One specific thing to change this week, and what number should move if it works.
4. Anything in the adoption rows (A1-A4) that suggests the team has stopped using a tool.
Do not congratulate me. If the data is too thin to say, say so.
```

To automate the report itself, see [../no-code-workflows/weekly-report.md](../no-code-workflows/weekly-report.md).

## Keep, fix or kill

Apply to each paid tool or automation at day 30 and day 60 after it went live.

| Test | Keep | Fix (one more 30-day cycle) | Kill |
|---|---|---|---|
| Measured monthly gain against monthly cost | 3x or more | 1-3x | Under 1x at day 60 |
| Owner or staff time it takes each week | Under plan | Over plan but falling | Over plan and rising |
| Client-facing errors | None, or caught at "approve" | 1-2, cause found and fixed | Repeated, or cause unknown |
| Being used | Daily without prompting | Only when reminded | Not opened in 2 weeks |

Gain counts as recovered grooms times your contribution per groom (ticket minus commission and product), plus paid hours the tool removed, at what you paid for them. Your own saved time counts as dollars only if it became a groomed dog; otherwise write it down as hours. Use the same figures every time so tools can be compared.

Worked example. A salon pays $150 a month for an AI receptionist. Over 30 days, bookings tagged "AI" total 9, of which 5 are new clients and 4 are existing clients who would probably have called back. Count the 5: 5 x $85 x 45% contribution = $191 in month one, 1.3x cost. That is "fix", not "keep". But if 60% of those clients settle into about 7 visits a year, each is worth roughly 4.6 visits x $38 = $176 in contribution on a 12-month view, so the month's cohort is worth about $880, provided you have the slots. Decision: keep for another 30 days, raise the conversion (review logs for calls that ended without a booking), and re-test. If month two is also under 6 new clients, drop back to text-back only.

The example shows the standard trap: judging an acquisition tool on first-visit revenue alone undercounts it, and judging it on lifetime value alone lets a weak tool hide. Write down both.

## Leading signs in the first two weeks

Outcomes take a groom cycle to show. These show sooner:

| Step | Sign it is working within 14 days | Sign of trouble |
|---|---|---|
| Missed-call text-back | 30-50% of texted callers reply | Under 15% reply: wording or delay problem |
| Reminders with confirm | 70%+ of clients reply to confirm | Confused replies: wording unclear |
| Review requests | 1 review per 8-12 requests | None after 40 requests: link broken or timing wrong |
| Win-back | First bookings within 48 hours | More STOP replies than bookings: list or consent problem |
| Voice-note records | Notes on most dogs by day 5 | Dropped by week 2: too many steps |
| AI receptionist | Under 10% of callers ask for a human immediately | Hang-ups in the first 10 seconds: greeting problem |

## The day-90 review (one hour)

1. Fill the day-90 column. Convert each change to dollars with the method in [revenue-impact.md](revenue-impact.md).
2. List every tool, its cost, its owner, and its keep, fix or kill status.
3. Re-calculate utilization and re-read [roadmap-by-stage.md](roadmap-by-stage.md). If you crossed 85%, the next 90 days are about price and capacity, not leads.
4. Ask the team the two Friday questions one more time, then: "What should we do next?"
5. Pick at most three steps for the next 90 days and attach a number to each.
6. Update the tool register and review date in [ai-policy-template.md](ai-policy-template.md).

## How a groomer makes money with this

1. Fill the baseline column tonight. Without it, every later decision is a guess.
2. Tag the source on every new booking starting tomorrow (TB, AI, WB, RB, GBP, REF). This one habit makes every tool measurable.
3. Run the 15-minute weekly check for 13 weeks. Make one decision each week.
4. At day 30 and day 60 for each tool, apply keep, fix or kill. Cancelling one $100 tool that fails the test saves $1,200 a year, five times what a $20 assistant costs.
5. Do the day-90 review and re-stage the business before choosing the next three steps.
