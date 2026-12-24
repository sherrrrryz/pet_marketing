---
title: Break-even and capacity models - build them with AI in a spreadsheet, with formulas and sensitivity grids
domain: ai
type: ai-business-planning-and-finance
angle: break-even-and-capacity-models
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, fundamentals.md, expansion-and-second-van-decision.md, kpi-dashboard-in-a-spreadsheet.md, ../ai-dynamic-pricing-and-quoting/price-increase-modeling.md, ../ai-booking-and-scheduling/_overview.md, ../../prompt-library/finance-and-pricing-prompts.md, ../../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md, ../../../02-pet-grooming/unit-economics/pnl-worksheet-template.md, ../../../02-pet-grooming/capacity-scheduling/capacity-math-dogs-per-day.md, ../../../02-pet-grooming/capacity-scheduling/time-standards-by-breed.md, ../../../02-pet-grooming/staffing-compensation/pay-model-comparison.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Break-even and capacity models

The concepts (contribution per dog, break-even dogs per day, margin of safety) are explained in [02-pet-grooming/unit-economics/break-even-and-contribution-margin](../../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md). This file is about getting an AI assistant to build the model as a working spreadsheet in under an hour, checking it, and using it to answer "what if" questions. All dollar inputs are that folder's model assumptions (unsourced estimates); the method is what you copy.

## The model in 16 cells

Build this yourself or paste the block into an assistant and say "turn this into a Google Sheet layout with these exact cell references". Column B holds your numbers.

| Cell | Label | Salon model | Formula |
|---|---|---|---|
| B1 | Groomers (or vans) | 3 | input |
| B2 | Dogs per groomer per day | 6 | input |
| B3 | Average ticket | $80.00 | input |
| B4 | Working days per year | 240 | input |
| B5 | Commission rate paid on each dog | 45% | input (0% if you groom every dog and your pay is the target) |
| B6 | Payroll burden on wages | 12% | input |
| B7 | Supplies per dog | $3.20 | input |
| B8 | Card rate / fixed fee / share paid by card | 2.6% / $0.15 / 90% | three inputs: B8, C8, D8 |
| B9 | Mobile only: fuel and wear per stop | $0 | input ($9.19 in the van model) |
| B10 | Fixed costs per year, net of retail gross profit | $121,568 | input |
| B11 | Dogs per year | 4,320 | `=B1*B2*B4` |
| B12 | Contribution per dog | $34.47 | `=B3-B3*B5*(1+B6)-B7-(B3*B8+C8)*D8-B9` |
| B13 | Break-even dogs per year | 3,526 | `=B10/B12` |
| B14 | Break-even dogs per day | 14.7 | `=B13/B4` |
| B15 | Margin of safety | 18% | `=(B11-B13)/B11` |
| B16 | Operating profit | about $27,300 | `=B11*B12-B10` |

B16 lands about $300 above the $27,018 in the full salon P&L because the per-dog shortcut ignores card fees on retail. That is close enough for decisions, and it is a useful reminder: a 16-cell model is an approximation of your books, never a replacement.

For an owner-operator (mobile or home), set B5 to 0, and B16 becomes "net to owner before tax": $97,400 for the van at 5 dogs and $125, $70,854 for the home groomer at 5 dogs and $75.

## Prompt: build and test the model

```
Build a break-even model for my grooming business as a spreadsheet I can download
(or give me the cell-by-cell layout for Google Sheets). Use exactly these inputs and formulas:
[PASTE THE TABLE ABOVE WITH YOUR NUMBERS]
Then:
1. Add an owner-income section: target owner income (input), dogs per day needed to hit it
   = (fixed costs + target) / contribution per dog / working days. If I am paid commission on my
   own dogs, count that wage toward the target.
2. Add a two-way sensitivity grid: average ticket across the top (my ticket -5%, 0, +5%, +10%, +15%),
   dogs per groomer per day down the side (5, 5.5, 6, 6.5, 7). Each cell = operating profit.
3. Test the model: with my inputs, B14 should be [X] and B16 should be [Y]. Show me the result
   of setting dogs per day to the break-even value. Profit must come out at zero. If not, find the error.
Every number must come from a formula that refers to the input cells. No typed-in results.
```

The test in step 3 is the important part. A break-even model that does not return zero profit at its own break-even volume has a mistake in it.

## What the sensitivity grid looks like

Salon model: operating profit after the owner's 45% grooming wage, then the owner's total take (wage plus profit). Figures are from the 16-cell formula and sit within about $350 of the full P&L versions.

| Ticket | 5 dogs | 5.5 dogs | 6 dogs | 6.5 dogs | 7 dogs |
|---|---|---|---|---|---|
| $76 | −$4,271 / $36,769 | $7,459 / $52,603 | $19,189 / $68,437 | $30,919 / $84,271 | $42,648 / $100,104 |
| $80 | $2,535 / $45,735 | $14,945 / $62,465 | **$27,355 / $79,195** | $39,766 / $95,926 | $52,176 / $112,656 |
| $84 | $9,340 / $54,700 | $22,431 / $72,327 | $35,522 / $89,954 | $48,613 / $107,581 | $61,704 / $125,208 |
| $88 | $16,146 / $63,666 | $29,917 / $82,189 | $43,688 / $100,712 | $57,460 / $119,236 | $71,231 / $137,759 |
| $92 | $22,951 / $72,631 | $37,403 / $92,051 | $51,855 / $111,471 | $66,307 / $130,891 | $80,759 / $150,311 |

Reading it: a $4 discount with half a dog fewer per groomer (top row, second column from the base) cuts profit from $27,355 to $7,459. An $8 increase at the same volume adds $16,300. Half a dog a day per groomer is worth about $12,400. Every cell assumes the clients stay at that price.

Owner-operator grids (net to owner before tax):

| Mobile van, ticket | 4 dogs a day | 5 dogs | 6 dogs |
|---|---|---|---|
| $115 | $61,936 | $85,714 | $109,493 |
| $125 | $71,299 | **$97,418** | $123,537 |
| $135 | $80,662 | $109,122 | $137,582 |
| $145 | $90,025 | $120,825 | $151,626 |

| Home solo, ticket | 4 dogs a day | 5 dogs | 6 dogs |
|---|---|---|---|
| $70 | $50,206 | $65,231 | $80,256 |
| $75 | $54,705 | **$70,854** | $87,004 |
| $85 | $63,701 | $82,100 | $100,499 |
| $95 | $72,698 | $93,346 | $113,994 |

For the van, $10 on the ticket is worth $11,700 a year and never adds a minute to the day. A sixth dog is worth $26,100 and adds about 90 minutes. The price rise costs no time but can lose some clients.

## The capacity half: can you physically do the dogs the model needs?

A break-even model tells you how many dogs you need. A capacity model tells you how many you can do. Owners who skip the second half write plans that need 7.5 dogs a day from a groomer who finishes 5.

Capacity inputs (all unsourced estimates for illustration; use your own timings from [time-standards-by-breed](../../../02-pet-grooming/capacity-scheduling/time-standards-by-breed.md)):

| Size / coat | Share of your book | Total minutes per dog | Of which a bather can do |
|---|---|---|---|
| Small, short or simple coat | 40% | 60 | 25 |
| Medium | 35% | 75 | 25 |
| Large | 15% | 100 | 30 |
| Doodle or heavy coat | 10% | 150 | 35 |
| **Weighted average** | | **80 min** | **about 27 min** |

With 7 hands-on hours (420 minutes) a day: a groomer working alone finishes 420 ÷ 80 = **5.2 dogs**. With a bather taking 27 minutes off each dog, the groomer's time per dog is about 53 minutes and the ceiling is **7.9 dogs**, as long as one bather can keep up (a bather with 420 minutes can prep about 16 dogs: enough for two groomers at that pace; three would need about one and a half bathers).

```
Here is my service mix and minutes per dog: [PASTE YOUR TABLE].
Each groomer has [X] hands-on minutes per day after breaks and cleanup.
Using spreadsheet formulas: (1) weighted average minutes per dog, with and without a bather;
(2) maximum dogs per groomer per day in each case; (3) the number of groomers one bather can support;
(4) revenue per hands-on hour for each size category at my prices: [PRICES];
(5) how my capacity and daily revenue change if I shift 10 points of mix from the lowest
revenue-per-hour category to the highest. Put the mix percentages in input cells so I can change them.
```

Item 4 usually produces the most valuable line in the whole exercise. If a $140 doodle takes 150 minutes ($56 an hour) and an $80 medium dog takes 75 ($64 an hour), the doodle is the worst-paid dog in the building. See [price-per-hour-method](../../../02-pet-grooming/pricing/price-per-hour-method.md).

## Joining the two halves

Ask the assistant to add one row to the model: `Capacity headroom = maximum dogs per day (capacity model) − dogs per day needed for my income target`. Three outcomes:

| Headroom | Meaning | Move |
|---|---|---|
| Positive, book not full | You have room and no demand | Marketing and rebooking problem, not a pricing or staffing problem |
| Positive, book full | Scheduling is wasting time (gaps, long slots) | See [ai-booking-and-scheduling](../ai-booking-and-scheduling/_overview.md) |
| Zero or negative | The plan is physically impossible at this price | Raise price, add a bather, or change mix. Do not "work harder" |

Example: the home groomer wants $100,000. At $75 that needs 6.8 dogs a day against a solo ceiling near 5.2. The model returns negative headroom, so the answer has to come from price: at $95 and 5 dogs the net is $93,346, and at about $101 and 5 dogs it reaches $100,000, if clients accept a one-third higher price. If not, the target or the date has to move.

## Decision tests to run through the same sheet

Each is one extra fixed cost and one question: how many more dogs pay for it? The unit-economics folder has the [reference table](../../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md); the prompt below reruns it on your numbers.

```
Using my model, test this decision: [e.g. hire a part-time front desk at $16/h for 25 h a week].
Add the full loaded annual cost (wage x hours x weeks x (1 + burden)) as new fixed cost.
Calculate: extra dogs per year and per day needed to break even; the same in rebooked visits,
saved no-shows or add-on dollars if those are how it pays; profit at three outcomes
(half of break-even, break-even, double). Tell me what I would need to see by day 60 to keep it.
```

## Limits

- The model treats every dog as average. Mix shifts (more doodles, fewer small dogs) change ticket and minutes together.
- Fixed costs are not fixed forever: past a certain volume you need another bather, tub or dryer. Ask the assistant to add step costs ("above 20 dogs a day add $38,000 for a second bather").
- It says nothing about demand. A grid cell showing $137,759 at $88 and 7 dogs is a description of arithmetic, not a forecast.

## How a groomer makes money with this

1. Build the 16-cell model this week. It takes one prompt and a 10-minute check.
2. Print the sensitivity grid and circle where you are and where you want to be. The path is one or two cells: a price move and half a dog a day.
3. Run the capacity model before promising yourself a volume number. If headroom is negative, the plan must change at the price line.
4. Rank your service categories by revenue per hands-on hour and reprice the bottom one first. Price modelling with attrition is in [price-increase-modeling](../ai-dynamic-pricing-and-quoting/price-increase-modeling.md).
5. Put every hire or new cost through the decision-test prompt and write down the 60-day number before you commit.
