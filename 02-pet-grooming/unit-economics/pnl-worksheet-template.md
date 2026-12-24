---
title: P&L and unit-economics worksheet templates
domain: pet-grooming
type: unit-economics
angle: pnl-worksheet-template
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [./salon-pnl-model.md, ./mobile-van-pnl-model.md, ./home-based-solo-pnl-model.md, ./break-even-and-contribution-margin.md, ./kpi-dashboard.md, ./cost-structure-benchmarks.md, ../financial-management-taxes/chart-of-accounts-and-bookkeeping.md, ../financial-management-taxes/budgeting-and-forecasting.md, ../startup-cost-financing/business-plan-and-projections.md, ../../04-ai/]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# P&L and unit-economics worksheet templates

Fill-in versions of the models in this folder. Copy a block into a spreadsheet or print it. The "model" column shows the base-case values from the worked P&Ls, which are my modelling assumptions (unsourced estimates): they are there to show the shape, not to be copied.

## Worksheet 1: the five inputs

| Input | Salon model | Mobile model | Home model | Yours |
|---|---|---|---|---|
| A. Groomers (or vans) | 3 | 1 | 1 | |
| B. Dogs per groomer per day | 6 | 5 | 5 | |
| C. Average ticket, before tips and tax | $80 | $125 | $75 | |
| D. Working days per year | 240 | 240 | 230 | |
| E. Other revenue (retail, self-wash) | $14,400 | $0 | $0 | |
| **Grooming revenue = A × B × C × D** | $345,600 | $150,000 | $86,250 | |
| **Total revenue = grooming + E** | $360,000 | $150,000 | $86,250 | |

Where to find them: B and C from your booking software's appointment and sales reports for the last 3 months; D from your calendar (count the days you actually worked, not the days you meant to).

## Worksheet 2: annual P&L

| Line | Salon model | Mobile model | Home model | Yours ($) | Yours (% of revenue) |
|---|---|---|---|---|---|
| **Total revenue** | $360,000 | $150,000 | $86,250 | | 100% |
| Employee groomer pay | $103,680 | none | none | | |
| Owner's grooming wage (what a replacement would cost) | $51,840 | $67,500 | $38,813 | | |
| Bather(s) | $34,000 | none | none | | |
| Front desk / manager | $20,000 | none | none | | |
| Payroll taxes and workers' comp | $25,142 | $8,100 | $4,658 | | |
| **Total labour** | $234,662 | $75,600 | $43,470 | | |
| Rent and pass-throughs / build-out | $39,600 | none | $2,143 | | |
| Vehicle payment | none | $16,990 | none | | |
| Fuel | none | $8,146 | none | | |
| Vehicle maintenance | none | $4,880 | none | | |
| Grooming supplies | $13,824 | $4,500 | $3,450 | | |
| Retail cost of goods | $7,200 | none | none | | |
| Card fees | $9,007 | $3,876 | $2,053 | | |
| Software | $1,788 | $1,188 | $588 | | |
| Insurance | $3,500 | $4,500 | $900 | | |
| Utilities, phone, water | $7,200 | $1,800 | $2,400 | | |
| Marketing | $7,200 | $3,000 | $862 | | |
| Repairs, tools, sharpening | $4,000 | $1,200 | $1,500 | | |
| Accounting, licences, misc | $5,000 | $2,500 | $1,500 | | |
| **Total non-labour** | $98,319 | $52,580 | $15,396 | | |
| **True operating profit** | $27,018 | $21,820 | $27,384 | | |
| **Owner's total take (owner's wage + profit + payroll tax counted on that wage where the owner is not on payroll)** | $78,858 | $97,420 | $70,854 | | |

Notes:
- For the mobile and home columns the owner is assumed to be self-employed, so the "payroll taxes" shown against the owner's wage are a notional cost of replacing the owner; they are added back in the owner's take.
- Leave out loan principal on build-out, depreciation, income tax and tips. Add a line for debt payments below profit to see cash.

## Worksheet 3: contribution and break-even

| Step | Formula | Salon model | Mobile model | Home model | Yours |
|---|---|---|---|---|---|
| 1. Average ticket | from Worksheet 1 | $80.00 | $125.00 | $75.00 | |
| 2. Groomer pay on that dog incl. burden | ticket × commission % × 1.12 (0 if you groom it and are counting your pay as the target) | $40.32 | $0 | $0 | |
| 3. Supplies per dog | supplies ÷ dogs | $3.20 | $3.75 | $3.00 | |
| 4. Card fee per dog | card fees ÷ dogs | $2.01 | $3.23 | $1.78 | |
| 5. Fuel and wear per stop | (fuel + per-mile maintenance) ÷ dogs | none | $9.19 | none | |
| **6. Contribution per dog** | 1 − 2 − 3 − 4 − 5 | $34.47 | $108.83 | $70.22 | |
| 7. Fixed costs per year | everything not in 2 to 5, less retail gross profit | $121,568 | $33,178 | $9,893 | |
| **8. Break-even dogs per year** | 7 ÷ 6 | 3,526 | 305 | 141 | |
| 9. Break-even dogs per day | 8 ÷ working days | 14.7 | 1.3 | 0.6 | |
| 10. Margin of safety | (actual dogs − 8) ÷ actual dogs | 18% | 75% | 88% | |
| 11. Dogs per day for your income target | (7 + target) ÷ 6 ÷ working days | see [break-even](./break-even-and-contribution-margin.md) | 3.6 for $60,000 | 3.7 for $50,000 | |

## Worksheet 4: decision test

Use for any hire, lease, van, machine or advertisement. **If an employee will groom the extra dogs, take their pay (ticket × commission % × 1.12) off line B first.** A solo owner's contribution counts no groomer pay, so using it for a hire or a second van makes the plan look more than twice as good as it is.

```
Decision: ______________________________________
New fixed cost per year:            $________  (A)
  (include loan payments)
One-off costs: fit-out, permits,
  deposits, tax, equipment:         $________  (can I pay this and keep two months of bills?)
Contribution per dog (Worksheet 3): $________  (B)
Extra dogs needed per year: A ÷ B = ________
Per working day:                    ________
Where will those dogs come from?    ______________________________
Date I will check the result:       ________
```

## Worksheet 5: lever test

```
My annual dogs:                ________ (D)
My contribution per dog:       $________ (B)
My share of each extra revenue dollar (1 − commission×1.12 − card %; about 0.97 if solo): ________ (S)

Price +5%:        D × ticket × 0.05 × S              = $________
Price +10%:       D × ticket × 0.10 × S              = $________
+1 dog per groomer per day: groomers × days × B       = $________
Add-ons +$5 a dog: D × 5 × S                          = $________
No-shows halved:  (no-shows per year ÷ 2) × B         = $________

Now test the inputs you are least sure of:
Ticket $5 lower:            D × 5 × S                        = −$________
One dog fewer per groomer:  groomers × days × B              = −$________
Commission 5 points higher: employees' grooming revenue × 0.056 = −$________
Rent $5 a sq ft higher:     sq ft × 5                        = −$________
Could you still pay yourself after the worst one?  yes / no
```

Rank the five gains. Do the biggest easy one first. Model answers are in [levers ranked](./levers-ranked-by-profit-impact.md).

## Spreadsheet formulas

With inputs in column B (B1 groomers, B2 dogs per day, B3 ticket, B4 days, B5 commission %, B6 payroll burden %, B7 supplies per dog, B8 card %, B9 fixed costs):

| Cell | Formula | Result |
|---|---|---|
| B10 | `=B1*B2*B4` | Dogs per year |
| B11 | `=B10*B3` | Grooming revenue |
| B12 | `=B3-(B3*B5*(1+B6))-B7-(B3*B8)` | Contribution per dog |
| B13 | `=B9/B12` | Break-even dogs per year |
| B14 | `=B13/B4` | Break-even dogs per day |
| B15 | `=(B10-B13)/B10` | Margin of safety |
| B16 | `=B10*B12-B9` | Profit |

Check: 3, 6, 80, 240, 45%, 12%, 3.20, 2.5%, 121,568 returns a contribution of $34.48 and a profit of about $27,400, matching the salon model within rounding.

## What to ask your bookkeeper for (word for word)

> "Each month, please send me a profit and loss statement with a percentage-of-revenue column. Split payroll into groomer pay, bather pay, front desk and employer taxes. Show my own pay on its own line. Keep rent, supplies, card processing fees, software, insurance and marketing as separate lines rather than grouping them under 'operating expenses'. And put last month and the same month last year beside it."

That request turns a tax document into a management tool. Chart-of-accounts detail is in [bookkeeping](../financial-management-taxes/chart-of-accounts-and-bookkeeping.md).

## What to ask a seller, landlord or franchisor

| Asking | Question |
|---|---|
| Seller of a salon | "What are dogs per groomer per day and average ticket for each groomer for the last 12 months, and what does each groomer cost including payroll taxes?" |
| Seller | "Does the profit figure include a wage for you? How many hours a week do you groom?" |
| Landlord | "What is the all-in annual cost including taxes, insurance and common-area charges, and how much did those charges rise in each of the last three years?" |
| Franchisor | "What are the median and bottom-quartile revenue for units open two or more years, and which costs does Item 19 leave out?" |

## How a groomer makes money with this

1. Fill in Worksheets 1 to 3 this week from real reports. It takes about an hour and produces the three numbers that matter: contribution per dog, break-even dogs per day, margin of safety.
2. Run Worksheet 5 and act on the top result.
3. Use Worksheet 4 before every spending decision over $1,000.
4. Send the bookkeeper script today so next month's P&L arrives in a usable shape.
5. Redo the worksheets every six months and after any price or pay change.
