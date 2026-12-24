---
title: Business plan and financial projections template for a grooming startup
domain: pet-grooming
type: startup-cost-financing
angle: business-plan-and-projections
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [./financing-options.md, ./financing-canada.md, ./startup-cost-salon.md, ./metrics-and-revenue-impact.md, ../unit-economics/salon-pnl-model.md, ../unit-economics/mobile-van-pnl-model.md, ../unit-economics/home-based-solo-pnl-model.md, ../unit-economics/pnl-worksheet-template.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Business plan and projections

A lender wants one thing answered: will this business repay, and what happens if it fills slowly. Keep the plan to 8 to 12 pages.

## Plan outline

The sections follow the [SBA's traditional plan](https://www.sba.gov/business-guide/plan-your-business/write-your-business-plan), filled in for grooming.

| Section | What to write |
|---|---|
| Executive summary (write last) | "[Name] is a [salon / mobile / home] groomer in [area]. We need $[X] for [uses]; owner puts in $[Y]. Year-two revenue $[Z]; loan payments covered [N] times." |
| Company description | Services, format, why this area, your edge (breed skill, cats, one-on-one, low-stress) |
| Market analysis | Households x dog ownership x share using groomers ([site selection](../salon-buildout-layout/site-selection-and-demographics.md)); competitors with price for one standard dog and wait time |
| Organization | Entity, owners, experience, hires and pay plan ([pay models](../staffing-compensation/pay-model-comparison.md)) |
| Services and prices | Menu with minutes and price per service ([service menu](../service-menu/), [pricing](../pricing/price-per-hour-method.md)) |
| Marketing and sales | Pre-opening waitlist, rebooking at checkout, referral; details in [`03-pet-marketing`](../../03-pet-marketing/) |
| Funding request | Sources and uses table (below) |
| Projections | Five years, monthly or quarterly in year one, with assumptions; SBA asks for income, balance sheet, cash flow and capital budgets |

**Sources and uses**

| Uses | $ | Sources | $ |
|---|---|---|---|
| Build-out or vehicle | | Owner cash | |
| Equipment | | Loan(s) | |
| Pre-opening costs | | Landlord TI | |
| Working capital reserve | | Other | |
| **Total** | | **Total (must match)** | |

## Projection formulas

```
Dogs per month      = dogs per groomer per day x groomers x working days
Revenue             = dogs x average ticket + retail
Contribution        = revenue - groomer pay with burden - supplies - card fees
Monthly cash        = contribution - fixed costs - loan payment - owner draw
Cash need           = largest cumulative shortfall, plus 25%
Debt cover          = (profit before loan payments) / annual loan payments
```

## Worked example: salon, year one

Assumptions (unsourced estimates, aligned with the [salon P&L](../unit-economics/salon-pnl-model.md)): $80 ticket; 20 working days a month; owner groomer ramps from 2 to 6 dogs a day; one 45% commission groomer starts in month 4 and ramps from 2 to 5; contribution $74.79 per owner dog and $34.47 per employee dog; fixed costs $7,603 a month (rent $3,300, part-time bather $1,904, utilities, insurance, software, marketing, other); loan $135,000 at 13.25% over 10 years ($2,036); owner draw $4,000.

| Month | Dogs | Revenue | Cash after all costs and draw | Cumulative |
|---|---|---|---|---|
| 1 | 40 | $3,200 | -$10,647 | -$10,647 |
| 2 | 60 | $4,800 | -$9,151 | -$19,798 |
| 3 | 70 | $5,600 | -$8,403 | -$28,202 |
| 4 | 120 | $9,600 | -$6,277 | -$34,478 |
| 6 | 160 | $12,800 | -$4,091 | -$43,754 |
| 8 | 190 | $15,200 | -$2,654 | -$50,155 |
| 10 | 210 | $16,800 | -$1,562 | -$54,370 |
| 12 | 220 | $17,600 | -$1,217 | -$56,804 |

Year-one revenue is $143,200 and the cash shortfall about $56,800. If the book fills 25% slower, revenue is $107,400 and the shortfall about $83,500.

The $135,000 loan is an assumption that sits between the two [salon budgets](./startup-cost-salon.md): more than a lean project needs, much less than a standard one. The table shows what other loans do.

### How sensitive is the $56,800?

One change at a time from the base case; everything else stays the same (my calculation).

| Change | Shortfall by month 12 | Difference | Month-12 cash |
|---|---|---|---|
| **Base case** | **$56,800** | | **−$1,200** |
| Ticket $72 (10% lower) | $68,100 | +$11,300 | −$2,500 |
| Ticket $88 (10% higher) | $45,500 | −$11,300 | +$100 |
| Ticket $95 | $35,600 | −$21,200 | +$1,300 |
| 25% fewer dogs every month | $83,500 | +$26,700 | −$4,300 |
| 15% more dogs every month | $40,800 | −$16,000 | +$600 |
| Whole ramp runs 2 months late | $75,700 | +$18,900 | −$1,600 |
| Opening delayed 2 months (rent, loan and draw run, no bather yet) | $80,300 | +$23,500 | −$1,200 |
| Rent $1,000 a month lower / higher | $44,800 / $68,800 | ∓$12,000 | −$200 / −$2,200 |
| Commission 40% / 50% instead of 45% | $53,800 / $59,800 | ∓$3,000 | −$800 / −$1,700 |
| Owner draws $2,000, not $4,000 | $32,800 | −$24,000 | +$800 |
| Never hires the second groomer, keeps the bather | $79,900 | +$23,100 | −$4,700 |
| Loan at 10.25% instead of 13.25% | $54,000 | −$2,800 | −$1,000 |
| Loan $90,000 | $48,700 | −$8,100 | −$500 |
| Loan $237,240 (standard salon, 10% down) | $75,300 | +$18,500 | −$2,800 |
| **Two bad things: 25% fewer dogs and a $72 ticket** | **$92,000** | +$35,200 | −$5,300 |
| **Two good things: $88 ticket and a $2,000 draw** | **$21,500** | −$35,300 | +$2,100 |

How to read it:

- **Dogs, draw and opening date matter most.** Each moves the answer by $23,000 or more. The interest rate barely moves year one.
- **No single price fix rescues a two-groomer shop in year one.** Even at $95 the shop is $35,600 short, because the ramp, not the price, is the problem.
- **Plan on a range of about $45,000 to $85,000,** not one number. Hold the slow case ($83,500), or show the lender how you would cut the draw.
- Price rows assume you lose no clients. If a 10% increase costs you more than about 9% of owner dogs, it stops paying.

**What fixes it.** A third groomer. With the owner and two employees at 6 dogs each, plus a $1,867 part-time front desk, the month shows about +$1,700 at an $80 ticket and +$3,600 at $88, after the loan and the $4,000 draw (my calculation). A two-groomer shop paying this rent does not work at these numbers. Change the rent, ticket or team before you sign. The third groomer costs you money until that book is full.

## Mobile and home cash shape

Same method, owner only, 20 days a month (my model; inputs from the P&L files).

| | Mobile, new van | Home solo |
|---|---|---|
| Ticket / contribution per dog | $125 / $108.83 | $75 / $70.22 |
| Fixed costs a month | $1,349 + $1,648 loan | $646 |
| Owner draw | $4,000 | $3,000 |
| Dogs a day, month 1 to 12 | 1.5 to 5 | 1 to 4.5 |
| Year-one revenue | $106,250 | $51,000 |
| Lowest cumulative cash | -$8,900 | -$6,400 |
| 25% fewer dogs all year | -$17,600 | -$10,800 |
| At the $107 survey ticket ([evidence](../mobile-grooming-operations/pricing-premium-and-minimums.md)) | -$13,700; -$25,800 if also 25% slower | not applicable |

## Three scenarios to show a lender

| Scenario | Change | Show |
|---|---|---|
| Base | Your realistic ramp | Cash low point and month break-even arrives |
| Slow | 25% fewer dogs all year | That reserve still covers it |
| Cost shock | Build 15% over, opening 2 months late | How you pay for it |

Lender reviews under current SBA rules weigh management experience, market competition and pro forma debt ([SBA manual, SOP 50 10 8.1](https://www.sba.gov/document/sop-50-10-lender-development-company-loan-programs)). State your evidence for each: years grooming, clients who have said they will follow (check any [non-solicit](../hiring-training-retention/non-competes-and-client-ownership.md) you signed), competitor wait times.

## Assumption evidence sheet

```
Ticket $___   evidence: 5 competitor quotes, same dog, dated
Dogs/day ___  evidence: my timed average over 20 recent dogs
Ramp ___      evidence: waitlist of ___ names; rebooking plan
Rent $___     evidence: written offer, with NNN/CAM charges added
Payroll ___   evidence: named candidates, pay plan
Loan ___      evidence: lender term sheet
```

## How a groomer makes money with this

1. Build the 12-month cash sheet before the lease or van. It is a two-hour job that can save a year of losses.
2. Borrow or save the slow-case number, not the base case, and re-run the sensitivity rows with your own rent and ticket.
3. Test three prices. A 10% higher ticket helps, but in the salon example it still leaves the shop $45,500 short in year one, so do not sign on a price rise alone.
4. After opening, put actuals next to the forecast every month and act when dogs run 10% under for two months.
5. Reuse the same sheet for the second table, groomer or van.
