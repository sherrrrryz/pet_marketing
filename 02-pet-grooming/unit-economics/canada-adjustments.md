---
title: Adjusting the unit-economics models for Canada
domain: pet-grooming
type: unit-economics
angle: canada-adjustments
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [./salon-pnl-model.md, ./mobile-van-pnl-model.md, ./home-based-solo-pnl-model.md, ./cost-structure-benchmarks.md, ../canada-specifics/price-and-wage-benchmarks-cad.md, ../canada-specifics/taxes-and-registration.md, ../financial-management-taxes/taxes-canada.md, ../staffing-compensation/wage-benchmarks-us-canada.md, ../legal-structure-employment-law/canada-employment-law.md, ../pricing/us-canada-price-benchmarks.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Adjusting the models for Canada

The three worked P&Ls in this folder are built in US dollars on US costs. The structure holds in Canada; six lines change. All amounts in this file are **CAD** unless marked.

Wages and payroll rates below are official. I found no Canadian grooming price survey and no Canadian franchise disclosure with grooming unit figures, but [posted prices](../canada-specifics/price-and-wage-benchmarks-cad.md) have since been collected, and [worked CAD models](../canada-specifics/worked-models-cad.md) rebuild a salon, van and home studio from them. **For Canadian planning start there.** This file shows what changes when you convert the US models; its price and cost inputs are my estimates (unsourced) unless linked.

## 1. Wages

Job Bank hourly wages for dog groomers, 2024-2025 reference period ([Government of Canada Job Bank](https://www.jobbank.gc.ca/marketreport/wages-occupation/14242/ca)):

| Region | Low | Median | High |
|---|---|---|---|
| Canada | $15.00 | $19.00 | $26.00 |
| British Columbia | $18.25 | $21.00 | $28.00 |
| Ontario | $17.95 | $19.23 | $25.00 |
| Quebec | $17.00 | $19.00 | $27.78 |
| Alberta | $15.00 | $17.00 | $24.29 |
| Nova Scotia | $17.00 | $17.00 | $32.00 |
| Manitoba | $16.40 | $16.40 | $26.91 |
| Saskatchewan | $15.70 | $15.70 | $19.00 |

For the model: a bather at $18.50 an hour and an experienced hourly groomer at $24 to $28 are reasonable planning figures (my estimates, set against the table). **Never go below your [provincial minimum](../legal-structure-employment-law/canada-employment-law.md):** $18.25 in BC and $17.95 in Ontario. Canadian job ads mostly offer about 50% ([wage benchmarks](../staffing-compensation/wage-benchmarks-us-canada.md)); that is what employers advertise, not a survey.

## 2. Payroll burden

The US model uses 12% on top of wages. A Canadian employer's stack:

| Item | Rate | Source |
|---|---|---|
| CPP, employer share | 5.95% of pensionable earnings between $3,500 and $74,600 in 2026; **5.75%, up to $76,700, in 2027**. A second tier (CPP2) applies above the ceiling | [CRA](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/payroll/payroll-deductions-contributions/canada-pension-plan-cpp/cpp-contribution-rates-maximums-exemptions.html) |
| EI, employer share | About 2.28% up to $68,900 in 2026 (employee rate 1.63%, employer maximum $1,572.30); about 2.30% up to $70,800 in 2027. Outside Quebec | [CRA](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/payroll/payroll-deductions-contributions/employment-insurance-ei/ei-premium-rates-maximums.html); employer percentage is my division of maximum premium by maximum earnings |
| Vacation pay | Typically 4% minimum, rising with service; set by province | Unsourced; check your province's employment standards |
| Workers' compensation (WSIB, WorkSafeBC, WCB) | Varies by province and industry class | Unsourced; get your rate from the provincial board |
| Public-holiday pay | Roughly 3% to 4% of commission wages; varies by province | Unsourced; check locally. Not in the 13% to 15% below |
| Employer health tax | Applies in some provinces above a payroll threshold | Unsourced; check locally |

**Planning figure: 13% to 15% on top of wages** (my estimate). A 45% commission therefore costs about 51% to 52% of the groomer's revenue, slightly more than in the US model.

Quebec uses QPP and QPIP with different rates; check Revenu Québec.

## 3. Sales tax changes the price conversation

Grooming is a taxable service: GST or HST (5% to 15% depending on province) and, where applicable, provincial sales tax are added to the ticket. A business with $30,000 or less of taxable revenue over four consecutive calendar quarters is a small supplier and need not register. Pass $30,000 within a single quarter and you must charge tax from the sale that crosses the line ([CRA](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/when-register-charge.html)). Consequences for unit economics:

- A home-based groomer at $97,000 of revenue is well over the threshold and must charge tax. A $90 groom becomes $101.70 in Ontario at 13% HST. Clients compare the tax-in price, so know yours.
- Registered businesses recover the GST/HST they pay on supplies, equipment, van and rent as input tax credits. Model your costs **net of recoverable tax**.
- A part-time groomer just under the threshold has a real price advantage over a registered competitor, and loses it on the crossing sale if one quarter tops $30,000, or soon after if four quarters together do ([CRA](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/when-register-charge.html)). Plan the price list for the day you register.

Detail: [taxes and registration](../canada-specifics/taxes-and-registration.md).

## 4. Self-employed owner's deductions

A US sole proprietor pays 15.3% self-employment tax. A Canadian sole proprietor pays **both halves of CPP**, 11.9% on net income between $3,500 and $74,600 for 2026, at most $8,460.90; for 2027, 11.5% up to $76,700 ([CRA](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/payroll/payroll-deductions-contributions/canada-pension-plan-cpp/cpp-contribution-rates-maximums-exemptions.html)), and no EI unless they opt in for special benefits (unsourced; verify with Service Canada). Above $74,600 only the second-tier CPP2 contribution applies. Health insurance is largely public, so the gap between an employee's and an owner's benefits is narrower than in the US.

## 5. Costs that run higher or differ

All unsourced estimates; verify locally.

| Line | US model | Canadian adjustment |
|---|---|---|
| Supplies and equipment | 3% to 4% of revenue | Often 10% to 25% dearer after exchange and shipping on US-made products; see [suppliers in Canada](../canada-specifics/suppliers-and-software-availability.md) |
| Van bought from the US | Not modelled | **US-made vehicles, new or used, carry a 25% Canadian surtax**, plus exchange, GST/HST and import costs: up to about C$46,000 of surtax on a US$127,990 van. Get a customs broker's written answer before you pay a deposit ([van prices](../mobile-grooming-operations/converters-and-van-prices.md)) |
| Fuel (mobile) | US$3.30 a gallon | Priced per litre and usually higher; convert your local price (1 US gallon = 3.785 L) |
| Winter (mobile) | Not modelled | Heated storage, winterised water systems, lost snow days: plan 5 to 15 extra down days in most provinces |
| Card fees | 2.6% + US$0.15 | Interac debit is widely used and carries a low flat fee per transaction; credit rates comparable. A higher debit share lowers the blended rate |
| Software | US$49 to US$149 a month | Usually billed in USD; add exchange |
| Insurance | Medians from US quotes | Different carriers and products; get Canadian quotes |
| Rent | US$26 per sq ft asking | Highly local; Toronto and Vancouver far above the Prairies and Atlantic Canada |

## 6. A Canadian salon model, restated

The US salon restated with Canadian inputs. Every input is my estimate (unsourced): ticket $95, 6 dogs per groomer per day, 240 days, 45% commission, 14% burden, bather and front desk $18.50 (desk 25 hours a week), rent $48,000 all-in, other costs scaled by about 1.3. The ticket now looks cautious: the weighted Ottawa-level menu in the worked CAD models averages about $110.

| Line | CAD | % of revenue |
|---|---|---|
| Grooming revenue (4,320 × $95) | $410,400 | |
| Retail | $17,000 | |
| **Revenue (before GST/HST)** | **$427,400** | **100%** |
| Employee groomer commission (2) | $123,120 | 28.8% |
| Owner's grooming wage | $61,560 | 14.4% |
| Bather | $37,000 | 8.7% |
| Front desk | $23,125 | 5.4% |
| Payroll burden, 14% | $34,270 | 8.0% |
| Rent, all-in | $48,000 | 11.2% |
| Supplies | $18,000 | 4.2% |
| Retail cost of goods | $8,500 | 2.0% |
| Card and debit fees (2.2% blended) | $9,400 | 2.2% |
| Software, insurance, utilities, marketing, repairs, misc | $37,000 | 8.7% |
| **Operating profit** | **$27,400** | **6.4%** |
| **Owner's take (wage + profit)** | **$89,000** | **20.8%** |

The shape is the same as the US model: labour about 65% including the owner, rent about 11%, owner's take about 21%. The big levers in [levers ranked](./levers-ranked-by-profit-impact.md) are the same; the dollars are not.

**Two costs make the real profit lower: plan on about $21,000, not $27,400.** Card fees apply to the bill with tax, which at 13% HST adds about $1,200. Public-holiday pay, which most provinces require for commission staff, could take about $5,000 more ([rules](../legal-structure-employment-law/canada-employment-law.md); my estimate, check your province). The table below leaves both out too.

### Which input matters most

| Change from the table above | Operating profit | Owner's take |
|---|---|---|
| Base: $95, 6 dogs, 45% | $27,400 | $89,000 |
| Ticket $110 | about $57,500 | about $128,800 |
| Ticket $85 | about $7,300 | about $62,400 |
| 5 dogs per groomer instead of 6 | about −$1,400 | about $49,900 |
| Employees on 50% | about $11,800 | about $73,400 |
| Rent $60,000 | about $15,400 | about $77,000 |
| **$110, 5 dogs, employees on 50%** | about $8,700 | about $68,100 |

The last row borrows three inputs from the [Ontario storefront](../canada-specifics/worked-models-cad.md), which reaches $73,875 for the owner by its own route. So the two Canadian models differ mainly on ticket, dogs per day and commission, not arithmetic. Count your own completed dogs per groomer before you trust either.

## How a groomer makes money with this

1. Rebuild the model for your province: local wage from Job Bank, your WCB rate, your actual all-in rent, your tax-in price.
2. Use 14% payroll burden when costing any commission or hourly offer.
3. If you are near the GST/HST threshold, decide your registered price list now and announce increases before you cross it.
4. Model costs net of input tax credits once registered; many small groomers forget to claim them on equipment and vehicle costs.
5. Mobile operators: budget winter down days and storage as a fixed cost, and price the van to earn the year's income in roughly 46 working weeks.
