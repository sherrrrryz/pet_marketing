---
title: P&L analysis prompts - a five-part monthly review with a worked salon example
domain: ai
type: ai-business-planning-and-finance
angle: pnl-analysis-prompts
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, fundamentals.md, kpi-dashboard-in-a-spreadsheet.md, mistakes-and-failure-modes.md, ../../prompt-library/finance-and-pricing-prompts.md, ../ai-bookkeeping-and-back-office/_overview.md, ../../../02-pet-grooming/unit-economics/salon-pnl-model.md, ../../../02-pet-grooming/unit-economics/cost-structure-benchmarks.md, ../../../02-pet-grooming/unit-economics/levers-ranked-by-profit-impact.md, ../../../02-pet-grooming/unit-economics/owner-pay-and-profit-benchmarks.md, ../../../06-skills/ops-and-bookkeeping/anthropic-small-business--month-end-prep.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# P&L analysis prompts

Five prompts, run in order once a month, turn a Profit and Loss export into a short list of things to fix. The shorter single-shot version (FIN-10) is in the [prompt library](../../prompt-library/finance-and-pricing-prompts.md); this file is the full review with a worked example.

Before you start: read the working method in [fundamentals.md](fundamentals.md), paste the business-context block, and upload a P&L by month (12 months if you have them) plus the dog count per month from your booking software. Before you upload any appointment export, delete client names, phones, emails, addresses and notes, and replace staff names with A, B, C. Benchmarks in the prompts are the model values from [02-pet-grooming/unit-economics](../../../02-pet-grooming/unit-economics/_overview.md), which are that folder's modelling assumptions, not industry statistics. Replace them with your own targets once you have six months of history.

## Prompt 1: clean and restate

Most small-business P&Ls are not usable as exported. Owner draws sit in expenses, the van payment is missing because it is a loan, tips are counted as revenue.

```
Attached is my Profit and Loss by month and my dogs-groomed count by month.
Step 1. Use code to read the file. List every revenue and expense line with its 12-month total.
Confirm that your total revenue and net income match the file's own totals to the dollar.
If they do not, stop and show me the difference.
Step 2. Restate the P&L into these groups:
 Revenue: grooming, add-ons, retail, other. Exclude tips passed to staff and sales tax collected.
 Labour: groomer pay, bather, front desk/manager, payroll taxes and workers' comp, owner's pay.
 Occupancy or vehicle: rent and pass-throughs, or van payment, fuel, maintenance.
 Other: supplies, retail cost of goods, card fees, software, insurance, utilities, marketing,
 repairs, professional fees, everything else.
Step 3. List every line you were unsure how to classify and ask me. Do not guess.
Step 4. Tell me which of these are probably missing from the file: owner's wage at a market rate,
loan principal payments, depreciation, personal expenses run through the business.
Output a restated P&L table by month, in dollars. No commentary yet.
```

Answer its questions. The usual three: "Is 'Owner draw' your pay or a distribution?", "Is 'Auto' the grooming van or a personal car?", "Does 'Sales' include tips?"

## Prompt 2: common-size and compare

```
Using the restated P&L, calculate each line as a percent of total revenue for each month
and for the trailing 12 months. Add a column with these targets and a column with the gap
in percentage points and in dollars per month at my current revenue:
[SALON targets: labour excluding owner 50% or less; owner grooming wage about 14%; rent 11% or less;
 supplies 4% of grooming revenue; card fees 2.5%; software 0.5%; insurance 1%; utilities 2%;
 marketing 2%; operating profit after owner wage 7.5% or more]
[MOBILE targets: van payment 11%; fuel 5.5%; maintenance 3.5%; insurance 3%; supplies 3%;
 card fees 2.6%; marketing 2%; net to owner 65%]
[HOME targets: supplies 4%; card fees 2.4%; all costs under 18%; net to owner 82%]
Rank the gaps by dollars per month, largest first. Use code for all arithmetic.
```

Keep only the target block for your business type. The targets are the base cases in the [salon](../../../02-pet-grooming/unit-economics/salon-pnl-model.md), [mobile](../../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md) and [home](../../../02-pet-grooming/unit-economics/home-based-solo-pnl-model.md) models.

## Prompt 3: explain the change (variance bridge)

It separates "we groomed fewer dogs" from "we spent more per dog".

```
Compare [MONTH] with [my average of the prior 3 months / the same month last year / the target month below].
Build a bridge from the comparison profit to this month's profit with these steps, in dollars:
 a) Volume: change in dogs groomed x contribution per dog
    (contribution = average ticket - groomer commission with payroll burden - supplies - card fee)
 b) Price/mix: change in average ticket x dogs groomed x the share I keep after commission
 c) Each fixed or semi-fixed cost line that moved by more than $100
 d) Unexplained remainder
The steps must add up to the total change. Show the arithmetic for each step.
For each step over $200, give the most likely operational cause and the one report in my
booking or payroll software that would confirm it.
```

## Prompt 4: per-dog and per-groomer view

```
From the appointment export, by groomer and by month calculate: groomer-days worked, dogs completed,
dogs per groomer-day, grooming revenue per groomer-day, average ticket, add-on revenue per dog,
no-show and late-cancel rate. Then calculate what each groomer leaves the business after their own
pay and payroll burden. Label groomers A, B, C. Flag any groomer more than 10% below the shop average
on dogs per day or ticket, and say how many dollars a month that gap is worth. Show each groomer's mix of dog size and coat next
to the gap, because a groomer who gets the doodles will do fewer dogs. Do not suggest pay or discipline.
```

## Prompt 5: the action list

```
Based on everything above, give me at most five actions for next month. For each: the P&L line it
moves, the expected dollar effect per month with the arithmetic, what I must do this week, and the
number I should watch to know it worked. Order by dollars. Exclude anything under $100 a month.
A price rise or new fee needs 30 to 60 days' notice, so count nothing from it next month.
Then list what you could not determine from the data and what I should start recording.
```

## Worked example: a salon whose profit disappeared

Setting: the 3-groomer salon from the unit-economics model. A normal month is $30,000 revenue and $2,252 operating profit after the owner's grooming wage. In March the owner sees about $200.

| Line | Model month | March | % of March revenue |
|---|---|---|---|
| Dogs groomed | 360 | 342 | |
| Grooming revenue ($80 ticket) | $28,800 | $27,360 | |
| Retail | $1,200 | $1,040 | |
| **Total revenue** | **$30,000** | **$28,400** | 100.0% |
| Groomer commission, 2 employees | $8,640 | $8,208 | 28.9% |
| Owner grooming wage | $4,320 | $4,104 | 14.5% |
| Bather | $2,833 | $3,150 | 11.1% |
| Front desk | $1,667 | $1,667 | 5.9% |
| Payroll taxes and comp (12%) | $2,095 | $2,055 | 7.2% |
| **Total labour** | **$19,555** | **$19,184** | **67.5%** |
| Rent | $3,300 | $3,300 | 11.6% |
| Supplies | $1,152 | $1,480 | 5.2% |
| Retail cost of goods | $600 | $520 | 1.8% |
| Repairs | $333 | $900 | 3.2% |
| Card fees, software, insurance, utilities, marketing, misc | $2,808 | $2,813 | 9.9% |
| **Operating profit** | **$2,252** | **$203** | **0.7%** |

(March figures are an invented illustration built on the model; they are not data from a real salon.)

What Prompt 3 should return, and does when the arithmetic is done by code:

| Bridge step | Arithmetic | Effect |
|---|---|---|
| Model-month profit | | $2,252 |
| Volume: 18 fewer dogs | 18 x $34.47 contribution | −$620 |
| Repairs above normal | $900 − $333 | −$567 |
| Supplies above 4% of grooming | $1,480 − $1,094 | −$386 |
| Bather overtime, with 12% burden | ($3,150 − $2,833) x 1.12 | −$355 |
| Retail gross profit | $520 − $600 | −$80 |
| Small lines and rounding | | −$41 |
| **March profit** | | **$203** |

What the owner learns that the raw P&L hides:

- **Total labour dollars went down, yet labour is the problem.** Commission fell with volume, which masked $355 of bather overtime. A person scanning the P&L sees "labour $19,184, lower than usual" and moves on.
- **Eighteen dogs is under one dog a day** across three groomers (5.7 per groomer-day against 6, over 20 working days). It reads as a normal month on the floor and costs $620.
- **Supplies at 5.4% of grooming revenue** is a $386 overage. Either a bulk order landed in March (timing, ignore) or shampoo dilution has drifted (real, fix). The AI cannot tell which; it should say so and ask for the purchase dates.
- **Repairs are a one-off.** $567 of the gap will not recur. The recurring gap is closer to $1,500, or about $1,100 if the supplies overage is only timing.

The action list then writes itself: fill 18 slots (a [waitlist and rebooking](../../../02-pet-grooming/capacity-scheduling/waitlists-and-fill-the-gaps.md) job), cap bather hours at 40 or move check-in off the bather, check dilution ratios. Worth about $1,360 a month, $16,300 a year, if all three hold.

## Variations by business type

**Mobile.** Add to Prompt 2: "Calculate fuel cost per dog, miles per dog and maintenance per mile, by month." Fuel rising faster than dog count is a route-density problem, covered in [mobile-route-optimization](../mobile-route-optimization/_overview.md). Ask Prompt 1 to add the van loan payment as a cash line if the P&L shows only interest.

**Home-based solo.** The P&L is short and almost all margin. Prompt 4 matters more than Prompt 2: revenue per hands-on hour by service type shows which dogs to stop taking or reprice. See [price-per-hour-method](../../../02-pet-grooming/pricing/price-per-hour-method.md).

**Multi-location.** Run Prompt 2 per location with head-office costs held out, then ask: "Rank locations by four-wall profit and by labour %, and bridge the gap between the best and worst location." More in [ai-multi-location-and-franchise-ops](../ai-multi-location-and-franchise-ops/_overview.md).

## What a good answer looks like

| Good | Send it back |
|---|---|
| Totals reconcile to your file | "Approximately $360k" |
| Every step shows its arithmetic | A bridge that does not add up |
| Says "I cannot tell if this is timing; check purchase dates" | Confident cause with no evidence |
| Five actions with dollar sizes | Fifteen generic tips ("consider reducing costs") |
| Uses your targets | Quotes "industry average" figures without a source |

When the output is generic, the fix is nearly always more data or a sharper question, not a different model.

## How a groomer makes money with this

1. Block 30 minutes on the first Monday after month-end. Run Prompts 1 to 5 on last month's P&L.
2. Insist on the variance bridge. Knowing that profit fell $2,049 is useless; knowing $620 was volume, $386 supplies and $355 overtime is three jobs for next week.
3. Separate one-off from recurring in every review, and chase only the recurring lines.
4. Save the restated P&L as a spreadsheet. Next month, upload it with the new month and ask only Prompts 3 and 5. That is the 20-minute version.
5. Take the top revenue-side action first. In the unit-economics models a 10% price rise (after 30 to 60 days' notice) with no visits lost is worth about $21,500 a year to the salon owner against $1,382 for a 10% supplies cut; see [levers ranked](../../../02-pet-grooming/unit-economics/levers-ranked-by-profit-impact.md).
