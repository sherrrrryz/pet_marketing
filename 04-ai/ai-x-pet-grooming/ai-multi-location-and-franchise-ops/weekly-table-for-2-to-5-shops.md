---
title: The Weekly Table for 2 to 5 Shops - Filled In, With What to Do Next
domain: ai
type: ai-multi-location-and-franchise-ops
angle: weekly-table-for-2-to-5-shops
applies_to: [multi-location]
revenue_lever: retention
related: [_overview.md, location-benchmarking.md, prompts-and-templates.md, shared-calls-for-small-groups.md, playbook.md, ../../../02-pet-grooming/add-ons-upsells/add-on-catalog-with-margins.md, ../no-show-prediction-and-prevention/_overview.md, ../../../05-lead-conversion/pet-industry-specifics/multi-location-grooming-lead-handling/scorecards-by-location.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# The weekly table for 2 to 5 shops

[Location benchmarking](location-benchmarking.md) defines 12 ratios. This is the working version for an owner with no analyst: the counts to collect, a filled-in table, and how to get from the table to one job per shop.

The shops are three of the five in that file, with the raw counts behind their percentages. **All numbers are made up.**

## Counts first

Collect counts, not percentages. Percentages from three managers will be worked out three ways. Last four weeks, one column per shop:

| Count | Northgate | Eastfield | Lakeview |
|---|---|---|---|
| Groomer days worked | 72 | 72 | 72 |
| Dogs groomed | 439 | 446 | 374 |
| Grooming sales, no tax or tips | $36,876 | $35,234 | $28,424 |
| Tickets with an add-on | 132 | 54 | 67 |
| Left with a next date | 290 | 196 | 194 |
| Visits booked | 457 | 474 | 420 |
| No-shows and late cancels | 18 | 28 | 46 |
| Calls in open hours | 600 | 620 | 560 |
| Calls answered | 540 | 446 | 470 |
| New clients | 34 | 22 | 27 |
| Working days to next normal opening, today | 16 | 9 | 3 |

**Check before you go on:** visits booked minus no-shows must equal dogs groomed. Here 457 - 18 = 439, 474 - 28 = 446, 420 - 46 = 374. If a shop's counts do not tie, fix the count, not the shop.

## The table you read

| Ratio | Northgate | Eastfield | Lakeview | Look at |
|---|---|---|---|---|
| Dogs per groomer day | 6.1 | 6.2 | 5.2 | Lakeview, but check dog mix first |
| Average ticket | $84 | $79 | $76 | |
| Sales per groomer day | $512 | $489 | $395 | |
| Add-on rate | 30% | **12%** | 18% | Eastfield |
| Rebooked at checkout | 66% | **44%** | 52% | Eastfield |
| No-show rate | 4% | 6% | **11%** | Lakeview |
| Calls answered | 90% | **72%** | 84% | Eastfield |
| Days to next opening | **16** | 9 | **3** | Northgate is full; Lakeview has room |

The last row decides what the others are worth. Filling a chair at Lakeview pays. More calls to Northgate mostly lengthen its wait, unless they can be [offered Lakeview](shared-calls-for-small-groups.md).

## Put dollars on three gaps

Four weeks here is 24 working days, so a 300-day year has 12.5 of these periods. $34 is what an average dog leaves after groomer pay, payroll cost, supplies and card fee.

| Gap | Working | Four weeks | A year |
|---|---|---|---|
| Lakeview no-shows, 11% to 6% | 46 - 25 = 21 fewer empty slots. Half would have been refilled anyway: 10.5 x $34 | $357 | **$4,460** |
| Eastfield add-ons, 12% to 18% | 446 dogs x 5.8 points = 26 tickets x $7.50 kept on a $15 add-on | $194 | **$2,430** |
| Eastfield calls, 72% to 90% | 112 more calls answered x 30% want to book x 50% would not have called back x 33% book = 5.5 bookings x $74.80 | $415 | **$5,180** |

The 30%, 50% and 33% are the folder's [phone assumptions](centralized-ai-contact-center.md). $74.80 is the average value of a recovered booking: 40% new clients at $136 in the first year and 60% existing clients at $34.

The three add up to about $12,070 if every gap closes fully. Plan on half, about **$6,000**, for three shops. The call line also needs open slots at Eastfield; at nine days out, some callers will not wait.

## One job per shop

| Shop | This month | Who | Done when |
|---|---|---|---|
| Northgate | Nothing to fix. Write down its add-on question and checkout sentence for the others. Offer Lakeview to new callers | Manager | Both sentences on one card |
| Eastfield | Someone who is not grooming answers from 9 to 11 | Manager | 85% answered over four weeks |
| Lakeview | Compare reminder and deposit settings with Northgate's, line by line | Owner | Under 8% over four weeks |

Eastfield has three gaps. It still gets one job. The call gap comes first because it is worth the most and costs a rota change, not software.

## Prompt

```
Use code for every number. Attached: counts.csv, one row per shop, last
4 weeks. No client or staff names.
1. Check visits booked - no-shows = dogs groomed for each shop. If not,
   stop and list the shops.
2. Work out: dogs per groomer day, average ticket, sales per groomer day,
   add-on %, rebooked %, no-show %, calls answered %.
3. For each shop name the ONE gap with the largest yearly dollar value.
   Value it only with these inputs: $[34] per dog, $[7.50] per add-on,
   $[74.80] per recovered booking, [300] days a year. Show the working.
4. If days to next opening is over [10], value extra calls at $0 and say so.
5. Compare each shop with its own previous 4 weeks. Call a change "noise"
   if it rests on fewer than 10 events.
6. Draft a two-sentence note per manager: the number and one action.
Do not guess causes. Do not name or rank individual groomers.
```

Work out one dollar figure by hand each week before any note goes out.

## The 20-minute meeting

| Minutes | Do |
|---|---|
| 0-3 | Last month's job at each shop: done or not |
| 3-8 | Read the table. Nobody explains yet |
| 8-15 | One job per shop, with a name and a date |
| 15-20 | Best shop shows one sentence or setting the others copy |

## With only two shops

You have a pair, not a benchmark. Keep the same counts, and add a column for each shop's own previous quarter. Act only when a shop is worse than **both** its sister and its own past. Use half an hour every second week.

With four or five shops, use the middle shop as the first target, not the best one.

## Stop rules

- Counts do not tie two weeks running: stop comparing and fix the definitions.
- Same gap, same job, no movement in eight weeks: the cause is something else. Spend a morning in the shop.
- Any groomer says they are being rushed because of the table: remove dogs per groomer day from the shared copy.
- The meeting is skipped three times: cancel the tools that feed it. Nobody is using them.

## How a groomer makes money with this

- Collect the 11 counts this week. An assistant subscription and an hour are enough.
- Fix the setting or the rota before buying anything. In this example about $6,000 a year is a fair target with no new software.
- Send demand to the shop with room, and leave the full shop alone.
- One job per shop per month. Three jobs means none.
