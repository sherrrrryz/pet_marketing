---
title: Expansion and the second-van decision - month-by-month models for a new van, a fourth table and a second location
domain: ai
type: ai-business-planning-and-finance
angle: expansion-and-second-van-decision
applies_to: [salon, mobile, multi-location]
revenue_lever: capacity
related: [_overview.md, break-even-and-capacity-models.md, loan-and-financing-analysis.md, lease-and-contract-review.md, cash-flow-forecast.md, ../ai-hiring-and-staffing/_overview.md, ../ai-multi-location-and-franchise-ops/_overview.md, ../../ai-x-marketing/ai-market-research/_overview.md, ../../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md, ../../../02-pet-grooming/unit-economics/model-comparison-by-business-type.md, ../../../02-pet-grooming/unit-economics/salon-pnl-model.md, ../../../02-pet-grooming/mobile-grooming-operations/converters-and-van-prices.md, ../../../03-pet-marketing/mobile-route-density-marketing/_overview.md, ../../../02-pet-grooming/mobile-grooming-operations/scaling-a-fleet.md, ../../../01-marketing/launch-grand-opening-marketing/relocation-and-second-location.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Expansion and the second-van decision

Expansion is where a grooming owner can lose several years of savings on one signature. It is also where an AI assistant is most useful, because the job is building a month-by-month cash model and attacking its assumptions, and most owners have never built one.

All inputs come from the worked P&Ls in [02-pet-grooming/unit-economics](../../../02-pet-grooming/unit-economics/_overview.md) (that folder's modelling assumptions, unsourced estimates). The figures show the shape of each decision. Yours will differ.

## Climb the ladder in order

Each rung costs more capital and more management than the one below. Model the lower rungs first; they often remove the reason to expand.

| Rung | Capital | Worth per year in the models | Test before moving up |
|---|---|---|---|
| 1. Fill the existing book | $0 | Salon: half a dog per groomer per day is about $12,400 | Utilisation above 90% for 8 straight weeks |
| 2. Raise price | $0 | If no visits are lost: salon +10%, about $21,500 to the owner; van +$10, $11,700 | A waitlist or a next opening more than 2 weeks out, after the increase |
| 3. Add a bather | First payroll | Home solo: about $13,300 net | Groomer hands-on time is the bottleneck, not demand |
| 4. Add a table or a day | About $6,000 | Up to $27,000 (below) | Rungs 1 to 3 done and demand still turned away |
| 5. Second van, hired groomer | About $25,000 cash up front (over $30,000 in the slow case) plus an $88,000 loan | About $21,800 at a full book (below) | A named groomer and a measured waitlist in a defined territory |
| 6. Second location | $150,000 or more | Negative in the base model (below) | A proven manager, pricing well above the base case |

## The second van, month by month

A second van is a different business from the first: the owner keeps about 87% of each ticket in the van they drive, and about 37% of each ticket in the van they staff.

| Per dog, second van with a hired groomer | Amount |
|---|---|
| Ticket | $125.00 |
| Groomer at 45% commission plus 12% burden | −$63.00 |
| Supplies, card fee, fuel, wear | −$16.17 |
| **Contribution per dog** | **$45.83** |

Fixed costs are about $33,178 a year ($2,765 a month): loan payment of $1,416 on $88,000 at 9% over 7 years, plus insurance, software, phone, marketing and the rest. Break-even is 724 dogs a year, **3.0 dogs per working day**. Below three dogs a day the van loses money every month it runs.

Upfront cash: $22,000 down payment plus about $3,000 for recruiting, wrap and launch marketing (my estimate) = $25,000.

**Expected case** (20 working days a month, book builds from 1.5 to 5 dogs a day over 10 months):

| Month | Dogs per day | Contribution | Net after fixed | Cumulative cash |
|---|---|---|---|---|
| 0 | | | | −$25,000 |
| 1 | 1.5 | $1,375 | −$1,390 | −$26,390 |
| 2 | 2.0 | $1,833 | −$932 | −$27,322 |
| 3 | 2.5 | $2,292 | −$473 | −$27,795 |
| 4 | 3.0 | $2,750 | −$15 | −$27,810 |
| 6 | 4.0 | $3,666 | $902 | −$26,465 |
| 9 | 4.5 | $4,125 | $1,360 | −$22,844 |
| 12 | 5.0 | $4,583 | $1,818 | −$17,389 |
| 18 | 5.0 | $4,583 | $1,818 | −$6,480 |
| 22 | 5.0 | $4,583 | $1,818 | about +$800 |
| 36 | 5.0 | $4,583 | $1,818 | +$26,247 |

**Three scenarios, same van:**

| Scenario | Ramp | Cash position at month 12 | At month 24 | Payback |
|---|---|---|---|---|
| Expected | 5 dogs a day by month 10 | −$17,389 | +$4,429 | Month 22 |
| Slow | 4 dogs a day by month 12, never 5 | −$30,680 | −$19,861 | Month 47 |
| Stuck | Plateaus at 3 dogs a day | −$27,930 | −$28,111 | Never |

Three things the table says that a "second van = double the income" plan misses:

1. **The whole decision is the ramp.** The difference between 4 and 5 dogs a day is the difference between a two-year and a four-year payback.
2. **The deepest hole is about $28,000 in the expected case and over $30,000 in the slow one.** Hold enough cash for the slow case, not just the down payment, plus something for repairs and a vacant month.
3. **A groomer who quits resets the clock.** An empty van still costs $2,765 a month. Two vacant months erase about three months of full-book profit.

Compare the alternative use of the same demand: if the waitlist is long enough to fill a second van, it is long enough to raise van one by $10 a dog, which is worth $11,700 a year if no visits are lost, with no capital and no employee. The risk is some clients leaving; a real waitlist can refill those slots. Do it first, then see how much waitlist remains.

## Prompt: build the expansion model

```
I run [one owner-operated mobile grooming van]. I am considering a second van with a hired groomer.
Build a 36-month monthly cash model in a spreadsheet with an inputs tab and three scenario columns
(cautious, expected, optimistic). Inputs:
- Ticket $[125]; groomer pay [45]% commission plus [12]% payroll burden
- Variable cost per dog besides labour $[16.17]
- Fixed costs per month $[2,765], of which loan payment $[1,416]
- Upfront cash $[25,000]
- Working days per month [20]
- Dogs per day by month for each scenario: [paste three ramps]
- Groomer vacancy: assume [1] vacant month in year 1 and [1] in year 2 with zero dogs
- Cannibalisation: [X]% of the new van's dogs come from my own van's book
Outputs for each scenario: monthly net cash, cumulative cash, deepest cumulative shortfall and its
month, payback month, year-3 annual profit, and break-even dogs per day.
Then a sensitivity table: payback month for ticket $115/$125/$135 x commission 40%/45%/50%.
Formulas only, no typed results. Finally state the single dogs-per-day figure at month 6 below
which I should sell the van, and show how you derived it.
```

## Prompt: is the demand real?

The model is only as good as the ramp. Before trusting "5 dogs by month 10", measure.

```
Attached: 6 months of appointments (date, zip code, new/returning, amount) and my log of
enquiries I could not book (date, zip, reason). Client names removed.
1. Count turned-away or waitlisted enquiries per month and per zip code.
2. Calculate my current lead time to the next open slot, by month.
3. Estimate how many of the turned-away enquiries would have become regulars, using my own
   new-client-to-regular rate from the appointment data. Show the calculation.
4. Convert that into dogs per day for a second van at a [5]-week rebooking cycle.
5. List the zip codes that would form the densest second territory.
Say plainly if the data is too thin to support a second van.
```

If you have no log of turned-away enquiries, start one today and wait 60 days. A second van justified by "I'm always busy" is justified by nothing. Territory and density work is in [mobile-route-density-marketing](../../../03-pet-marketing/mobile-route-density-marketing/_overview.md) and [mobile-route-optimization](../mobile-route-optimization/_overview.md).

## The fourth table in a salon

Assumes the table fits in the existing 1,200 sq ft, the new groomer is on 45% commission, and the shop needs 20 more bather hours a week to keep up.

| Item | Amount |
|---|---|
| One-off equipment (table, dryer, tools; my estimate) | $6,000 |
| Extra bather hours: 20 h x 50 weeks x $17 x 1.12 | $19,040 a year |
| Marketing to fill the table, $300 a month | $3,600 a year |
| **New fixed cost** | **$22,640 a year** |
| Contribution per dog | $34.47 |
| **Break-even** | **657 dogs a year: 2.7 dogs a day** |

| New groomer averages | Added profit per year |
|---|---|
| 2 dogs a day | −$6,094 |
| 3 | $2,178 |
| 4 | $10,451 |
| 5 | $18,724 |
| 6 | $26,997 |

The money at risk is small next to a van or a second shop: equipment plus a few months of the new fixed cost. Check that your lease, power, drains and any local limits on animals or tables allow it. The hard part is finding the groomer; see [ai-hiring-and-staffing](../ai-hiring-and-staffing/_overview.md).

## The second salon location

The base salon earns $27,018 after paying the owner a groomer's wage. A copy of it across town, with a hired groomer at the owner's table and a $50,000 manager (plus 12% burden), **loses $28,982 a year** in the unit-economics model. Then add the build-out loan.

| Second location must cover | Per year |
|---|---|
| Fixed costs of the base salon | $121,568 |
| Manager, loaded | $56,000 |
| Build-out loan: $150,000 at 10.5% over 10 years (illustrative; see [loan analysis](loan-and-financing-analysis.md)) | $24,288 |
| **Total** | **$201,856** |

| Ticket | Contribution per dog | Dogs per groomer per day to break even (3 groomers, 240 days) |
|---|---|---|
| $80 | $34.47 | 8.1 |
| $88 | $38.25 | 7.3 |
| $96 | $42.03 | 6.7 |

On these assumptions a three-table commission shop cannot carry a manager and a loan. A second location works only with some combination of five or more tables, pricing 15% to 20% above the base, a manager who also grooms, or a membership model. Ask the assistant to rebuild the table for each of those and see which one you actually believe.

## Prompt: the pre-mortem

Run this last, in a fresh chat, so the model is not anchored on the plan it just helped build.

```
Act as a sceptical lender reviewing this expansion plan: [PASTE INPUTS AND RESULTS].
It is 18 months later and the expansion failed. Write the five most likely reasons, ranked,
specific to a pet grooming business of this type. For each: the early warning number I could
have tracked, the month it would have shown, and what it would have cost to stop at that point.
Then tell me which single assumption in the plan you trust least and what evidence would change
your mind.
```

## Kill criteria (write them before you sign)

| Decision | Stop or sell if |
|---|---|
| Second van | Under 3.0 dogs a day at month 6, or the groomer seat is vacant more than 6 weeks in year 1 |
| Fourth table | Under 2.7 dogs a day at month 4 |
| Second location | Cumulative cash below the planned deepest hole by 25%, at any month |

Operating detail is in [scaling a fleet](../../../02-pet-grooming/mobile-grooming-operations/scaling-a-fleet.md); the marketing plan for a second shop is in [relocation and second location](../../../01-marketing/launch-grand-opening-marketing/relocation-and-second-location.md).

## How a groomer makes money with this

1. Before any expansion, model rungs 1 and 2 on your own numbers. In the models, a price rise on a full van earns about half of what a full second van does, with no loan and no employee; on a full salon, +10% is close to a fourth table at five to six dogs a day. Both assume no visits are lost.
2. Build the 36-month model with three ramps. Read the "deepest shortfall" line of the cautious case first and confirm you have that cash, plus the reserve in [cash-flow-forecast.md](cash-flow-forecast.md).
3. Log turned-away enquiries by zip code for 60 days. Let that number, not optimism, set the ramp.
4. Run the pre-mortem in a fresh chat and add its top two warning numbers to your [weekly KPI sheet](kpi-dashboard-in-a-spreadsheet.md).
5. Write the kill criteria on the first page of the plan and tell someone else what they are.
