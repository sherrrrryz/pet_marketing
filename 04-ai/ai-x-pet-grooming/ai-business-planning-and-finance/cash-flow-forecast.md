---
title: 13-week cash-flow forecast with AI - layout, formulas, prompts and a worked salon winter
domain: ai
type: ai-business-planning-and-finance
angle: cash-flow-forecast
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, pnl-analysis-prompts.md, loan-and-financing-analysis.md, expansion-and-second-van-decision.md, ../ai-bookkeeping-and-back-office/_overview.md, ../../ai-x-marketing/predictive-analytics-and-churn/_overview.md, ../../../02-pet-grooming/unit-economics/salon-pnl-model.md, ../../../02-pet-grooming/unit-economics/owner-pay-and-profit-benchmarks.md, ../../../02-pet-grooming/recurring-revenue-programs/, ../../../03-pet-marketing/seasonal-and-holiday-campaigns/_overview.md, ../../../06-skills/ops-and-bookkeeping/anthropic-small-business--cash-flow-snapshot.md, ../../../02-pet-grooming/financial-management-taxes/cash-flow-and-reserves.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# 13-week cash-flow forecast

Profit and cash are different things. The model salon earns $2,252 a month in operating profit and can still run short in a week when payroll, rent and an annual insurance bill land together after a slow January. A P&L never shows that. A 13-week cash forecast does, and it is a job an AI assistant sets up well, because it is mostly bookkeeping logic and date arithmetic.

Figures use the [salon P&L model](../../../02-pet-grooming/unit-economics/salon-pnl-model.md) (that folder's modelling assumptions, unsourced estimates). Weekly amounts and timing below are my illustration.

## When you need one

| Situation | Need |
|---|---|
| Salon with employees and rent | Yes, always. Update weekly |
| Before any loan, lease, hire or second van | Yes: it shows whether you can carry the deepest month |
| Owner-operator van or home solo with steady book | A lighter version: a monthly tax-and-reserve plan (below) |
| Bank balance has never fallen below two months of fixed costs | Quarterly is enough |

## The layout

One column per week, 13 columns. Rows:

| Row | Line | Source |
|---|---|---|
| 1 | Week starting | Date |
| 2 | Opening cash | Prior week's closing cash |
| 3 | Grooming receipts | Booked appointments for that week x average ticket x show rate, plus expected walk-in or late bookings |
| 4 | Retail, packages, gift cards, memberships | History |
| 5 | **Total receipts** | `=SUM(B3:B4)` |
| 6 | Payroll (net pay plus payroll taxes), on pay dates only | Payroll calendar |
| 7 | Rent or van payment | Due date |
| 8 | Loan payments | Due dates |
| 9 | Supplies and retail stock | History, plus planned orders |
| 10 | Card fees, software, utilities, phone, marketing | Monthly bills on their dates |
| 11 | Annual or quarterly items: insurance, licences, sales tax, estimated income tax | Calendar |
| 12 | Owner draws | Planned |
| 13 | **Total payments** | `=SUM(B6:B12)` |
| 14 | **Closing cash** | `=B2+B5-B13` |
| 15 | Reserve floor | Two months of fixed costs (about $21,500 in the salon model) |
| 16 | Flag | `=IF(B14<B15,"BELOW FLOOR","")` |

Two formulas link the weeks: `C2 = B14` (next week opens with this week's close), and one summary cell `=MIN(B14:N14)` for the lowest point in the quarter. The lowest point, and the week it falls in, is the output you act on.

## Worked example: the model salon in January and February

Assumptions: opening cash $14,000 on January 4; January receipts 15% below normal ($6,375 a week against $7,500); February 8% below ($6,900); biweekly payroll of $9,025 (the model's $234,662 annual labour ÷ 26, including the owner's wage); rent of $3,300 leaves the bank in the first business week of the month; other running costs $1,130 a week; annual insurance of $3,500 due in week 3.

| Week | Receipts | Payroll | Rent | Other | One-offs | Net | Closing cash |
|---|---|---|---|---|---|---|---|
| Jan 4 | $6,375 | | $3,300 | $1,130 | | +$1,945 | $15,945 |
| Jan 11 | $6,375 | $9,025 | | $1,130 | | −$3,780 | $12,165 |
| Jan 18 | $6,375 | | | $1,130 | $3,500 insurance | +$1,745 | $13,910 |
| Jan 25 | $6,375 | $9,025 | | $1,130 | | −$3,780 | $10,130 |
| Feb 1 | $6,900 | | $3,300 | $1,130 | | +$2,470 | $12,600 |
| Feb 8 | $6,900 | $9,025 | | $1,130 | | −$3,255 | $9,345 |

The salon is profitable across the year and still drops $4,655 in six weeks, to a low of $9,345: under half the $21,500 reserve floor. Nothing is wrong with the business. It simply started the slow season with too little cash. An owner who sees this table in November does three things in December, when the shop is full: holds back owner draws, sells gift cards or prepaid packages (5% off at most, and those grooms are still owed later), and books January appointments at checkout.

Other timing effects the forecast catches:

- **Three-payroll months.** Biweekly pay means two months a year carry three paydays: an extra $9,025 in that month.
- **Annual bills.** Insurance, licences, software renewals billed yearly.
- **Tax dates.** Quarterly estimated income tax for US owners is generally due in mid-April, mid-June, mid-September and mid-January (model knowledge; confirm dates with the IRS or your CPA). Sales tax on retail, where your state charges it, follows its own schedule.
- **Loan start dates** and the month a free-rent period ends.

## Prompt: build the forecast

```
Build a 13-week cash-flow forecast for my grooming business as a spreadsheet, one column per week
starting [DATE]. Attached: my last 6 months of bank transactions as CSV (account numbers
and client names removed) and next quarter's booked appointments by week.
1. From the bank file, identify every recurring payment, its usual amount and its day of the month
   or cycle. List them in a table and ask me to confirm before using them.
2. Estimate weekly receipts for the next 13 weeks from booked appointments x my average ticket of
   $[X] x a show rate of [97]%, plus my typical share of late bookings: [X]% of the week's revenue
   is usually booked inside 7 days.
3. Place payroll on my actual pay dates: [biweekly, next pay date ___]. Flag any month with three.
4. Add these known one-offs: [insurance renewal, tax payments, equipment, planned draws].
5. Rows and formulas as follows: [PASTE THE LAYOUT TABLE].
6. Show the lowest closing balance, the week it occurs, and the gap to my reserve floor of $[X].
7. Add two scenario switches: receipts down 15%; one groomer absent for 3 weeks.
Formulas only. Reconcile: your week-1 opening cash must equal my bank balance of $[X] today.
```

Step 1 matters most. The assistant is good at spotting recurring payments in a bank export, and it will mislabel some. Read the list.

## Prompt: what to do about a shortfall

```
My forecast shows cash falling to $[X] in the week of [DATE], $[Y] below my floor.
Rank these options by cash gained before that date, with the arithmetic and the downside of each.
Show prepaid and gift card money as owed and set aside, not as cash I can spend:
- Prepaid package of [5] grooms, sold to [N] regulars: a perk such as a fixed slot for clients
  already on schedule, [5]% off at most for the rest
- Holiday gift cards
- Moving [N] standing clients from 6-week to 5-week cycles
- Filling [N] open January slots from lapsed clients who agreed to marketing texts,
  or by hand-dialed calls
- Delaying [a planned equipment purchase]
- Reducing my own draw by $[X] for [N] weeks
- A line of credit at [X]%
Exclude anything that discounts more than 5% or damages next quarter's revenue, and say why.
```

A caution on prepaid packages and gift cards: they bring cash forward, they do not create it. The money is owed until the groom is done and should be kept aside, so do not count on it to cover a shortfall. What clients prepay should never expire. The grooms still have to be done later with no payment at the time. Ask the assistant to add a "prepaid grooms owed" row so the forecast shows those weeks as lower receipts. Federal and state rules limit gift-card expiry and fees, and unused balances can belong to the state after some years; check before you sell them. Ask your CPA when package and gift-card money counts as income. Membership structures are in [recurring-revenue-programs](../../../02-pet-grooming/recurring-revenue-programs/).

## The lighter version for owner-operators

A van or home business rarely runs short on operations. The cash problems are tax and equipment.

| Bucket | Rule of thumb (unsourced estimates; set yours with a CPA) | Van model | Home model |
|---|---|---|---|
| Tax set-aside | 25% to 30% of net, moved weekly to a separate account | About $2,000 to $2,400 a month on $97,420 | About $1,500 to $1,800 a month on $70,854 |
| Equipment and van replacement | Van: the loan payment amount again once the loan is paid off. Home: $125 a month | $1,416 a month after year 7 | $1,500 a year |
| Downtime reserve | Two weeks of net income, built once | About $4,000 | About $3,000 |
| Slow-season buffer | One month of personal expenses | Yours | Yours |

The self-employment tax alone is about $13,800 on the van model's net and about $10,000 on the home model's, per [mobile-van-pnl-model](../../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md) and [home-based-solo-pnl-model](../../../02-pet-grooming/unit-economics/home-based-solo-pnl-model.md).

```
I am a self-employed [mobile / home-based] groomer. Last 12 months: revenue $[X], business costs
$[Y]. Build a monthly plan showing how much to move each week into: taxes (use [28]% of net as a
placeholder and tell me what to ask my CPA to refine it), equipment replacement, and a downtime
reserve of [2] weeks of net income built over [6] months. Show what is left as my spendable pay
per week. Then show the same plan in my slowest month, using these monthly revenues: [PASTE].
```

## Keeping it honest

- Update actuals every week and keep the old forecast column. After eight weeks ask: "Compare forecast with actual receipts by week. Where am I consistently wrong and by how much?" Most owners over-forecast receipts by assuming every booked dog shows (my observation, unsourced).
- The forecast is only as good as the receipts line. Demand forecasting methods for small data are in [predictive-analytics-and-churn](../../ai-x-marketing/predictive-analytics-and-churn/_overview.md).
- Do not connect an AI tool directly to your bank login. Use a CSV export with account numbers and client names removed; see [privacy-and-client-data](../../risks-and-compliance/privacy-and-client-data.md).

How much to hold back is covered in [cash flow and reserves](../../../02-pet-grooming/financial-management-taxes/cash-flow-and-reserves.md).

## How a groomer makes money with this

1. Build the 13-week sheet once, in November or before any big commitment. Find the lowest week.
2. If the low point is under two months of fixed costs, act while the shop is busy: hold draws, pre-book January at checkout, fill slow weeks from the lapsed list (texts only to clients who agreed to marketing texts and have not opted out).
3. Mark three-payroll months and annual bills on the calendar now.
4. Owner-operators: open a separate tax account and automate a weekly transfer. The April tax bill is a common cash crisis for solo groomers (my observation, unsourced).
5. Avoid a merchant cash advance to cover a gap the forecast could have shown you three months earlier; the cost comparison is in [loan-and-financing-analysis.md](loan-and-financing-analysis.md).
