---
title: Loan and financing analysis with AI - payment math, true APR of an offer, DSCR, and reading a term sheet
domain: ai
type: ai-business-planning-and-finance
angle: loan-and-financing-analysis
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, expansion-and-second-van-decision.md, lease-and-contract-review.md, cash-flow-forecast.md, mistakes-and-failure-modes.md, ../../prompt-library/finance-and-pricing-prompts.md, ../../cost-and-roi/_overview.md, ../../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md, ../../../02-pet-grooming/mobile-grooming-operations/converters-and-van-prices.md, ../../../02-pet-grooming/salon-buildout-layout/buildout-cost-benchmarks.md, ../../../06-skills/ops-and-bookkeeping/anthropic-small-business--contract-review.md, ../../../02-pet-grooming/mobile-grooming-operations/operating-costs-per-day.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Loan and financing analysis

General information, not financial, tax or legal advice. Rates and caps below are as reported by third-party sites in December 2026 and move monthly. Confirm with the lender and a CPA.

A lender's quote arrives as a monthly payment. The owner's job is to turn it into four numbers: the true annual rate, the total cost, the dogs per day needed to cover it, and what happens if things go wrong. An AI assistant does this in minutes, as long as the arithmetic runs in a spreadsheet or in code (see [fundamentals.md](fundamentals.md)).

## Four formulas that cover almost everything

Works in Google Sheets and Excel.

| Question | Formula | Example |
|---|---|---|
| Monthly payment | `=PMT(rate/12, months, -principal)` | `=PMT(9%/12, 84, -88000)` → $1,415.84 |
| True annual rate of a quote | `=RATE(months, -payment, amount_received)*12` | `=RATE(60, -389, 15000)*12` → 19.0% |
| Total interest paid | `=payment*months - principal` | $1,415.84 x 84 − $88,000 = $30,930 |
| Interest in a given year | `=-CUMIPMT(rate/12, months, principal, first_month, last_month, 0)` | Year 1 of the van loan: about $7,500 |

In the `RATE` formula use the amount you actually receive after fees. A $15,000 loan with a $600 origination fee taken out puts $14,400 in your hands, and the true rate is higher than the stated one.

## The van loan under different terms

Base case from the [mobile van model](../../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md): $110,000 van, 20% down, $88,000 financed.

| Rate | Term | Monthly | Per year | Total interest |
|---|---|---|---|---|
| 7% | 7 years | $1,328 | $15,938 | $23,565 |
| 9% | 7 years | $1,416 | $16,990 | $30,930 |
| 11% | 7 years | $1,507 | $18,081 | $38,569 |
| 9% | 5 years | $1,827 | $21,921 | $21,604 |

Two readings. First, two points of interest is about $1,100 a year, which is 10 dogs at the owner-operator's $108.83 contribution. Rate matters, but far less than one dog a day ($26,100 a year). Second, the 5-year term saves $9,300 of interest and costs $411 more a month. For an owner-operator that is affordable. For a second van with a hired groomer it raises break-even from 3.0 to about 3.5 dogs a day, during the months when the book is still building.

## What lenders look at: debt service coverage

DSCR = cash available to pay debt ÷ annual loan payments. Lenders commonly want 1.25 or better (a common rule of thumb, unsourced; each lender sets its own). For the second van with a hired groomer, cash before debt service is contribution of $45.83 a dog minus $16,188 of non-loan fixed costs:

| Dogs per day | Cash before debt service | Loan payments | DSCR |
|---|---|---|---|
| 3 | $16,810 | $16,990 | 0.99 |
| 4 | $27,809 | $16,990 | 1.64 |
| 5 | $38,808 | $16,990 | 2.28 |

A lender underwriting the new van alone wants to see it reach about 3.4 dogs a day (DSCR 1.25). In practice the lender looks at the whole business, including the first van's cash flow, and usually asks for a personal guarantee.

## SBA 7(a) rate caps, December 2026

The SBA sets maximum rates as a spread over the prime rate; lenders can charge less. As reported by third-party lender sites, prime rose from 7.00% to 7.25% on December 10, 2026, and the variable-rate ceilings are ([Lendio](https://www.lendio.com/blog/sba-loan-interest-rates); [RAN Funding](https://ranfunding.com/sba-loan-rates/)):

| Loan size | Maximum spread | Cap at 7.25% prime |
|---|---|---|
| $50,000 or less | Prime + 6.5% | 13.75% |
| $50,001 to $250,000 | Prime + 6.0% | 13.25% |
| $250,001 to $350,000 | Prime + 4.5% | 11.75% |
| Over $350,000 | Prime + 3.0% | 10.25% |

One source says December caps are set from the prime rate on the first business day of the month (7.00%), which would make each cap a quarter point lower ([Cressida Direct](https://www.cressidadirect.com/market-insights/sba-loan-rates)). The sources are lender marketing pages, not SBA.gov, so check the current figure before you compare a quote to it. A typical grooming loan (van or build-out of $50,000 to $250,000) falls in the second row: a quote near 13% is at the ceiling, not a good deal.

## Comparing offers: the same $15,000 of equipment, three ways

| Offer | Quoted as | Monthly | Total paid | True annual rate |
|---|---|---|---|---|
| Bank equipment loan | 12% over 60 months | $334 | $20,020 | 12.0% |
| Equipment lease, $1 buyout | "$389 a month" | $389 | $23,340 | 19.0% |
| Merchant cash advance of $20,000 | "Factor rate 1.35", repaid from daily card sales over about 8 months | about $161 a business day | $27,000 | roughly 90% a year |

(Offers are illustrative, not quotes from named lenders; true rates are my calculations.)

The lease costs $3,320 more than the loan for the same dryer and tub. The cash advance is the one to understand: a "factor rate" is not an interest rate. Paying $7,000 to use an average balance of about $10,000 for two-thirds of a year is roughly 90% annualized. On a salon making $2,252 a month in profit, a $3,375 monthly repayment is not survivable. If you are considering one to cover payroll, the real problem is in the [cash-flow forecast](cash-flow-forecast.md).

## Prompt: compare financing offers

```
I am financing [ITEM] costing $[X]. I have these offers: [PASTE EACH QUOTE OR UPLOAD THE PDFs,
with account numbers removed].
For each offer, using spreadsheet formulas or code (not mental arithmetic):
1. Amount I actually receive after all fees; every fee listed with its dollar amount.
2. Monthly payment, number of payments, total paid, total finance cost.
3. True annual rate using RATE on the amount received. If repayment is daily or a percent of
   sales, estimate the rate under two repayment speeds and say which assumption you used.
4. What I owe if I pay off after 24 months, including any prepayment penalty.
5. Collateral, personal guarantee, blanket lien on business assets, automatic renewal,
   end-of-term buyout, variable-rate clauses, late fees, default triggers.
6. Annual payment as a number of dogs: payment / my contribution per dog of $[X].
Put the offers side by side in one table. List anything in the documents you could not find or
that is ambiguous, quoting the section. Do not recommend one until I answer your questions.
```

## Prompt: can my business carry this debt?

```
Here is my restated P&L for the last 12 months [PASTE] and the proposed loan: $[X] at [X]% over
[X] months. Calculate: cash available for debt service (profit after a market wage for me, plus
existing interest and depreciation); DSCR on existing plus new debt; DSCR if revenue falls 10% and
if it falls 20%; the revenue level where DSCR hits 1.0; and how many months of the new payment my
current cash reserve covers. Show formulas. Then list the five questions a loan officer is most
likely to ask me and the document that answers each.
```

## Reading a term sheet: what to make the AI find

Upload the document with account and tax ID numbers blacked out and ask for a clause-by-clause list. The items that cost groomers money:

| Clause | Why it matters |
|---|---|
| Personal guarantee | Your house and savings stand behind the business loan |
| Blanket lien (UCC-1 on all assets) | Blocks a second lender later, including for a second van |
| Variable rate tied to prime | A 1-point rise on $88,000 is about $540 a year |
| Prepayment penalty | Removes the option to refinance or sell the van and clear the note |
| Balloon payment | A lump sum due at the end that the payment schedule hides |
| "Evergreen" lease renewal | Lease auto-renews for 12 months unless you give notice in a narrow window |
| Cross-default | Missing a payment on one loan puts all of them in default |
| Required insurance and maintenance standards | Adds cost not shown in the payment |

An AI read is a first pass. It can miss a clause in a long scanned PDF, and it will not know your state's rules. For any guarantee or lien, pay for an hour of an attorney's time; contract method is in [lease-and-contract-review.md](lease-and-contract-review.md).

## The tax side: questions for your CPA

Equipment and vehicles may be deductible faster than the loan is repaid, up to limits that depend on your business income. For 2026, one tax guide puts the Section 179 limit at $2,560,000 and reports 100% bonus depreciation for qualifying property acquired after January 19, 2025 ([Xero guide](https://www.xero.com/us/guides/section-179-deduction/)). Special caps apply to some vehicles, and whether a converted grooming van falls under them depends on its build, so this is a question for your CPA, not a chatbot. A deduction lowers tax; it does not make an unprofitable van profitable.

## When not to borrow

- You could not make the payments in the cautious scenario.
- The purpose is covering operating losses rather than buying a productive asset.
- You have not raised prices in two years. In the salon model a 10% increase is worth about $21,500 a year to the owner if no visits are lost, the same as the annual payment on an $88,000 van loan at 5 years.
- The payment would take the cash reserve below two months of fixed costs.

For the van's running costs in the model, use [operating costs per day](../../../02-pet-grooming/mobile-grooming-operations/operating-costs-per-day.md).

## How a groomer makes money with this

1. Run every quote through `RATE`. Do not sign an offer until you can convert it to a true annual rate; ask the lender for the missing figures.
2. Get three offers for anything over $10,000 and put them in one table with the comparison prompt. On $15,000 of equipment the gap between the best and second-best offer above is $3,320.
3. Express each payment in dogs per day. "$1,416 a month" is abstract; "0.65 dogs a day at my contribution" is a number you can manage.
4. Stress-test DSCR at minus 10% and minus 20% revenue before you sign, not after a slow January.
5. Take the AI's clause list to an attorney for the guarantee and lien terms. An hour of legal time is cheap against a seven-year note.
