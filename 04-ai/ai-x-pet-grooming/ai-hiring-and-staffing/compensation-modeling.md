---
title: Modeling groomer pay plans with AI before you make an offer
domain: ai
type: ai-hiring-and-staffing
angle: compensation-modeling
applies_to: [salon, mobile, multi-location]
revenue_lever: cost
related: [_overview.md, job-ad-and-sourcing.md, staff-scheduling.md, retention-analysis.md, ../ai-bookkeeping-and-back-office/_overview.md, ../ai-business-planning-and-finance/_overview.md, ../../prompt-library/finance-and-pricing-prompts.md, ../../../02-pet-grooming/staffing-compensation/pay-model-comparison.md, ../../../02-pet-grooming/staffing-compensation/commission-rates-and-math.md, ../../../02-pet-grooming/staffing-compensation/employee-vs-contractor-classification.md, ../../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Modeling groomer pay plans with AI before you make an offer

Most grooming pay plans are inherited: "50% because that is what everyone pays". An LLM with a spreadsheet lets an owner test a plan against a good week, an average week and a bad week in fifteen minutes, before promising it to anyone. Which pay models exist and their trade pros and cons are in [pay model comparison](../../../02-pet-grooming/staffing-compensation/pay-model-comparison.md). The pay-period calculation after the hire is in [ai-bookkeeping-and-back-office](../ai-bookkeeping-and-back-office/_overview.md). This file is the modeling step in between.

## What the model must answer

1. What does the groomer take home in a slow, normal and strong week?
2. What does the owner keep per groomer in each?
3. Where does the plan break (pay below minimum wage, owner contribution below rent share)?
4. How does it compare with what the groomer could earn down the road?

## Baseline numbers

All figures are unsourced estimates for a 3-groomer salon at about $35,000 a month. Replace with yours.

| Input | Value |
|---|---|
| Revenue per groomer, normal week | $2,450 (about 6.5 dogs a day x $76 x 5 days) |
| Slow week | $1,600 |
| Strong week, with bather support | $3,015 (8 dogs a day) |
| Employer payroll taxes and workers' comp | 10% of wages |
| Supplies and card fees | 4% of revenue |
| Shared bather | $17/hour x 40 hours = $680 a week + 10% = $748, split over 3 groomers = $249 each |

## Three plans, normal week

| | A: 50% commission, no bather | B: 45% commission, shared bather | C: $24/hour + 20% of revenue over $2,000 |
|---|---|---|---|
| Revenue | $2,450 | $3,015 | $2,450 |
| Groomer gross pay | $1,225 | $1,357 | $960 + $90 = $1,050 |
| Payroll burden (10%) | $123 | $136 | $105 |
| Supplies and fees (4%) | $98 | $121 | $98 |
| Bather share | $0 | $249 | $0 |
| **Owner contribution** | **$1,004** | **$1,152** | **$1,197** |
| Contribution % of revenue | 41% | 38% | 49% |
| Groomer pay per year (50 weeks) | $61,250 | $67,850 | $52,500 |

Plan B pays the groomer $132 a week more and the owner $148 a week more per groomer than plan A, **if** the bather really lifts output from 6.5 to 8 dogs a day and the dogs are there to book. If the bather only adds half a dog a day (revenue $2,640), B gives the groomer $1,188 and the owner about $979: both lose slightly. The whole plan rests on that one assumption, so test it for a month before changing anyone's rate.

## The slow week shows who carries the risk

| Slow week, $1,600 revenue | A: 50% | C: hourly + bonus |
|---|---|---|
| Groomer pay | $800 | $960 |
| Burden + supplies | $80 + $64 | $96 + $64 |
| Owner contribution | $656 | $480 |

Commission puts slow weeks on the groomer; hourly puts them on the owner. Plan C looks best for the owner in a normal week and worst in a slow one. Any plan that pays more above a sales target (C, or tiered commission) can tempt people to rush, so set a daily limit on dogs per groomer first. Do not add a bonus for speed or dog count. Also check plan A: $800 over 40 hours is $20 an hour, above most minimum wages (a few cities are now at or above $20; unverified, check yours), but at $1,000 of revenue it is $12.50 an hour and falls below the minimum in many states. Commission employees must still receive at least minimum wage and overtime for the pay period in most cases; see [commission rates and math](../../../02-pet-grooming/staffing-compensation/commission-rates-and-math.md) and check your state.

## Prompt: build the model

Use a model that can run calculations or produce a spreadsheet file (the major assistants can; see [general assistants](../../tools-landscape/general-assistants.md)). Do not trust mental arithmetic from a chat reply.

```
Build a pay-plan comparison for one groomer in my salon as a spreadsheet with formulas,
not typed numbers.

INPUTS (put in a clearly labelled inputs tab so I can change them):
- Weekly revenue scenarios: slow $1,600, normal $2,450, strong $3,015
- Hours worked: 40
- Payroll burden 10% of wages; supplies and card fees 4% of revenue
- State minimum wage $[X]; overtime over 40 hours at 1.5x
- Shared bather cost per groomer per week: $249 (only in plans that use one)

PLANS:
A) 50% commission on grooming services
B) 45% commission with shared bather
C) $24/hour plus 20% of weekly revenue above $2,000
D) [my idea: e.g. 40% + $5/hour, or tiered 45/50/55% at $2,000/$2,600/$3,200]

OUTPUT for each plan x scenario: groomer gross pay, effective hourly rate, minimum-wage
check (flag if below), owner contribution in $ and %, and annualized groomer pay at
10 slow / 30 normal / 10 strong weeks.
Then tell me: which plan pays the groomer most, which pays me most, which has the smallest
gap between slow and strong weeks for the groomer, and which assumptions matter most.
Do not give legal advice; list the wage-law questions I should check for [state].
```

Verify three cells by hand with a calculator. If they match, trust the rest.

## Prompt: stress-test an offer

```
I plan to offer: [plan]. Comparison point: $[X]/week at [50% commission, no bather, 6
dogs/day], from [local ads, or the candidate's own unprompted statement]. Using my model inputs, show week 1-12 while her
column fills (assume 3, 4, 5, 6 dogs/day ramping over 8 weeks), with and without a
guaranteed floor of $[18]/hour. What does the guarantee cost me in total, and in which
week does she pass the comparison point?
```

Do not ask a candidate what she earns now: many states ban the question. Use local ads unless she offers the figure herself.

Worked example for the guarantee: ramp of 3, 4, 5, 6 dogs a day over weeks 1-2, 3-4, 5-6, 7-8 at $76 is $1,140, $1,520, $1,900, $2,280 a week. At 50% that is $570, $760, $950, $1,140. An $18 floor ($720 a week) tops up only weeks 1-2 by $150 each: total cost $300 plus burden. A guarantee that sounds expensive costs $330 and takes away much of the risk a groomer runs by switching shops.

## Prompt: is my offer competitive?

AI cannot see local wages reliably. Feed it evidence you collect:

```
Here are 8 groomer job ads within 20 miles that I copied today [paste]. Extract for each:
pay structure, stated range, bather support, schedule, benefits. Put them in a table,
convert each to an estimated weekly take-home at 6.5 dogs/day x $76 where possible, and
show where my offer ranks. Mark anything you had to assume.
```

The only official anchor is broad: the BLS reports a median of $35,360 a year for animal caretakers in May 2025 ([BLS Occupational Outlook Handbook](https://www.bls.gov/ooh/personal-care-and-service/animal-care-and-service-workers.htm)), a group that includes kennel and shelter staff. Finished groomers on commission typically earn well above it; local ads are better evidence. Regional figures are in [wage benchmarks](../../../02-pet-grooming/staffing-compensation/wage-benchmarks-us-canada.md).

## Mobile and multi-location variants

- **Mobile van employee.** Add fuel, the van payment and drive time to the model. At $110 a groom and 6 dogs a day, a van produces about $3,300 a week; a 40-45% commission is typical in owner-supplied vans (unsourced estimate). Model contribution after roughly $940 a week of van costs at 6 stops a day: about $664 fixed plus $9.19 a stop in fuel and wear ([mobile van P&L model](../../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md)).
- **Multi-location.** Run the model per location with that location's ticket and volume. A single chain-wide rate overpays in low-ticket stores and loses groomers in high-ticket ones.

## What AI gets wrong here

- **Arithmetic in prose.** Always ask for formulas or code.
- **Wage law.** Models state overtime and commission rules with confidence and miss state detail. Treat as questions for your payroll provider or accountant.
- **Contractor shortcuts.** If the model suggests "just pay them as 1099 contractors" to save payroll tax, stop. A groomer who works your schedule, on your clients, with your prices is usually an employee; see [employee vs contractor classification](../../../02-pet-grooming/staffing-compensation/employee-vs-contractor-classification.md).
- **Pay equity.** If the model output would have two groomers doing the same work on different rates, write down the job-related reason (tenure, certification, speed) or fix it.

## How a groomer makes money with this

- Build the model once; it takes 15 minutes and is reused for every offer and every raise conversation.
- Before the next hire, test whether a shared bather at 45% beats 50% without one in your shop. On the baseline above it is worth about $148 a week per groomer to the owner, about $22,000 a year across three groomers, and a raise for every groomer, but only if the bather lifts output from 6.5 to 8 dogs a day and the dogs are there to book. At 7 dogs a day both sides lose slightly.
- Offer a 60-day hourly floor. It costs a few hundred dollars and makes switching less risky for the candidate.
- Show the candidate the slow/normal/strong table. Transparent pay math is itself a recruiting advantage.
- Recheck the model after every price increase: a 6% price rise on commission is an automatic 6% raise for groomers, which you can say out loud.
