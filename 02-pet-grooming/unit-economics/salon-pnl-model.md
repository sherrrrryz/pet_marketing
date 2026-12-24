---
title: Worked P&L model for a 3-groomer storefront salon
domain: pet-grooming
type: unit-economics
angle: salon-pnl-model
applies_to: [salon, multi-location]
revenue_lever: other
related: [./cost-structure-benchmarks.md, ./break-even-and-contribution-margin.md, ./levers-ranked-by-profit-impact.md, ./owner-pay-and-profit-benchmarks.md, ./pnl-worksheet-template.md, ../staffing-compensation/pay-model-comparison.md, ../salon-buildout-layout/buildout-cost-benchmarks.md, ../startup-cost-financing/startup-cost-salon.md, ../business-models/storefront-salon.md, ../scaling-multi-location/multi-unit-economics.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Worked P&L: a 3-groomer storefront salon

A full-year model of the most common independent format: three grooming tables in a leased strip-centre unit, the owner grooming at one of them.

**Read this first.** Every input below is my modelling assumption (unsourced estimate) unless a source is linked. Inputs were chosen to sit near published benchmarks, so a result that lands close to one is not independent proof the model is right. The [sensitivity table](#which-input-matters-most) shows how far the answer moves when an input is wrong. Replace each input with your own number in the [P&L worksheet](./pnl-worksheet-template.md).

## Assumptions

**Check your minimum wage before using the $17 bather and $16 desk rates.** Each is below the legal minimum in British Columbia (C$18.25), Ontario (C$17.95), Prince Edward Island (C$17.30) and many US states and cities. Use your legal rate or higher; profit then falls.

| Input | Value | Basis |
|---|---|---|
| Groomers | 3 (owner + 2 employees) | Assumption |
| Dogs per groomer per day | 6 completed dogs, with bather support | Middle of the road. An invented trade-press example contrasts a rushed shop at 8 with a well-run one at 6 ([Groomer to Groomer, 2021](https://www.groomertogroomer.com/the-real-cost-of-clean/)); a real shop with 4 groomers, 2 bathers and 2 dryers books 30 to 40 dogs, 7.5 to 10 each ([Groomer to Groomer, 2023](https://digital.groomertogroomer.com/issue/july-2023/make-scheduling-work-for-you/)) |
| Average grooming ticket incl. add-ons, before tips and tax | $80 | Bark's 2025 averages are $77 for a medium dog and $85 across all sizes ([via MoeGo](https://www.moego.pet/blog/how-much-is-dog-grooming)). Low against Thumbtack's typical $95 to $160 ([Thumbtack](https://thumbtack.com/p/dog-grooming-prices)), but a shop's average also contains baths and tidy-ups |
| Working days per groomer | 240 (5 days × 48 weeks) | Assumption |
| Retail sales | $14,400 (4% of revenue) at 50% gross margin | Assumption |
| Employee groomer pay | 45% commission on grooming revenue | A software vendor calls 45% to 50% most common ([Franpos](https://franpos.com/grooming-salon-commission)); no survey exists, and 50% is the figure most often seen in job ads ([commission rates](../staffing-compensation/commission-rates-and-math.md)) |
| Owner's grooming wage | Same 45% commission as an employee | So that "profit" is real profit |
| Bather | 1 full-time, $17/h × 2,000 h | BLS median for animal caretakers $35,360 in May 2025 ([BLS](https://www.bls.gov/ooh/personal-care-and-service/animal-care-and-service-workers.htm)) |
| Front desk | Part-time, $16/h × 25 h × 50 weeks | Assumption |
| Payroll taxes and workers' comp | 12% of all wages | Employer FICA is 7.65% ([IRS](https://www.irs.gov/taxtopics/tc751)); "at least 12%" all-in per [Groomer to Groomer, Sept 2025](https://digital.groomertogroomer.com/issue/september-2025/commission-based-pay-for-groomers-why-it-no-longer-works/) |
| Space | 1,200 sq ft at $26 base + $7 pass-throughs | US asking rent $26.13/sq ft in Q4 2025 ([Colliers](https://knowledge-leader.colliers.com/nicole-larson/vacancy-rates-stabilize-as-market-absorbs-2025-bankruptcies-u-s-retail-q4-2025/)); TenantBase puts the 2026 average at $24.69 ([TenantBase](https://www.tenantbase.com/blog/how-much-does-retail-space-cost-in-2026/)). Pass-throughs are my estimate; published ranges run from $2 to $15 ([lease terms](../salon-buildout-layout/lease-terms.md)) |
| Card processing | 2.6% + $0.15, on 90% of sales | [Square](https://squareup.com/help/us/en/article/5068) tap, dip or swipe rate; 10% cash/cheque is my estimate. Card on file costs 3.5% + $0.15: running every card that way adds $2,916 a year |
| Software | $149 a month | MoeGo salon Growth list price as reported by [Software Advice](https://www.softwareadvice.com/pet-grooming/moego-profile/) (search excerpt, page not opened); confirm on the [vendor's page](https://www.moego.pet/pricing) |

## Revenue

| Line | Math | Annual |
|---|---|---|
| Dogs groomed | 3 groomers × 6 dogs × 240 days | 4,320 dogs |
| Grooming revenue | 4,320 × $80 | $345,600 |
| Retail | | $14,400 |
| **Total revenue** | | **$360,000** |

Per groomer: $480 a day, $115,200 a year. Per table: the same. The median revenue in [The Daily Groomer's 2023 survey](https://thedailygroomer.beehiiv.com/p/grooming-financials-report) of 281 salons was $346,011. That is similar but not like for like: its revenue includes tips and other services, at least one respondent also ran boarding, and most had 5 to 6 employees against four here (two groomers, a bather and part-time front desk).

**Six dogs means six finished dogs on every one of 240 days.** If 10% of slots go empty, you finish 5.4 a day: the owner's take falls to about $58,800 and true profit to about $12,100. Enter completed dogs, not bookable slots.

**Why $80 here and $108 in the pricing folder?** The [price per hour method](../pricing/price-per-hour-method.md) works out what a *solo* storefront groomer needs: about 1,037 grooms a year carrying $36,000 of overhead alone, plus a pay, tax and reserve target of $73,000. This salon spreads its overhead over 4,320 grooms with a bather, and pays the owner what is left ($34 an hour) instead of starting from a target. $80 is a plausible base, not a recommended price; the "tuned" version below shows what a higher ticket does.

## Full-year P&L

| Line | Annual | % of revenue |
|---|---|---|
| **Revenue** | **$360,000** | **100.0%** |
| Employee groomer commission (2 × $115,200 × 45%) | $103,680 | 28.8% |
| Owner's grooming wage ($115,200 × 45%) | $51,840 | 14.4% |
| Bather | $34,000 | 9.4% |
| Front desk | $20,000 | 5.6% |
| Payroll taxes and workers' comp (12% of $209,520) | $25,142 | 7.0% |
| **Total labour** | **$234,662** | **65.2%** |
| Rent and pass-throughs | $39,600 | 11.0% |
| Grooming supplies (4% of grooming revenue) | $13,824 | 3.8% |
| Retail cost of goods | $7,200 | 2.0% |
| Card fees | $9,007 | 2.5% |
| Software | $1,788 | 0.5% |
| Insurance (BOP, bailee, workers' comp premium top-up) | $3,500 | 1.0% |
| Utilities (water, electric, gas, internet) | $7,200 | 2.0% |
| Marketing | $7,200 | 2.0% |
| Repairs, sharpening, equipment replacement | $4,000 | 1.1% |
| Accounting, licences, bank, misc | $5,000 | 1.4% |
| **Total non-labour** | **$98,319** | **27.3%** |
| **Operating profit (after owner's wage)** | **$27,018** | **7.5%** |
| **Owner's total take (wage + profit)** | **$78,858** | **21.9%** |

Not included: loan payments on the build-out, depreciation, income tax, and tips (which go to staff and are not salon revenue).

## Sanity check against a real disclosure

Labour excluding the owner's own grooming is $176,601, or **49.1%** of revenue. Scenthound's 82 reporting franchise shops averaged **48.8%** payroll and **10.3%** rent in 2025 ([filing summary](../../08-industry-data/franchises-and-chains/scenthound.md)). The shape is similar, but the two are not the same thing. Scenthound's payroll includes a manager's salary; this model's 49.1% leaves out the owner's $58,061 of loaded grooming wage. Counting it, labour here is 65.2%. The 82 shops that reported costs also had higher sales ($505,363) than all 114 ($461,041).

## What the model tells an owner

1. **The owner earns about $34 an hour.** $78,858 over roughly 2,300 hours (grooming plus management). The same person could earn most of that as a senior groomer elsewhere with no lease. The salon pays off through the levers below and through a sellable asset, not through the base case.
2. **True profit is thin: $27,018, or $6.25 per dog.** A 5% slip in dogs (0.3 fewer dogs per groomer per day) costs about $7,400 of contribution and wipes out more than a quarter of profit.
3. **The front desk is the swing line.** $22,400 loaded cost is 83% of profit. It must earn its keep in rebooking, add-on sales and no-show recovery, or be replaced by online booking and a bather who checks dogs in, but never by leaving a wet, drying or tethered pet alone. If nobody else can cover the door, keep the desk.
4. **Commission is a ceiling on margin.** Each employee groomer leaves the salon 49.6% of their revenue ($57,139 each) to pay everything else. Two employee groomers therefore cover $114,278 of the $144,399 of overhead (rent, bather, desk and the rest, net of retail sales); the owner's own table has to cover the remainder before profit appears.

## Four versions of the same salon

Same building, different operating choices. Figures come from changing only the stated inputs.

| Version | Change | Revenue | Operating profit | Owner's take |
|---|---|---|---|---|
| Base | As above | $360,000 | $27,018 | $78,858 |
| Tuned | Ticket $88 (+10%), no other change | $394,560 | $43,351 | $100,375 |
| Full | Ticket $88 and 7 dogs per groomer per day | $457,920 | $70,894 | $137,422 |
| Absentee | Base, but a hired groomer replaces the owner at the table and a $50,000 manager (plus 12% burden) runs the shop | $360,000 | −$28,982 | −$28,982 |

The "absentee" row is the uncomfortable one: a three-table commission salon at an $80 ticket loses money once it has to pay someone else to both groom and manage. Owner-absent models need either membership pricing and volume (the Scenthound route, $461,041 a shop on average in 2025, median $427,445, per its [2026 filing](../../08-industry-data/franchises-and-chains/scenthound.md)) or five-plus tables.

## Which input matters most

One input changes at a time; the owner still grooms. The low and high values come from evidence collected in this knowledge base since the model was built, not from a statistical range. Supplies and marketing stay fixed in dollars when price moves.

| Input (base) | Low case: owner's take | High case: owner's take | Swing | Where the range comes from |
|---|---|---|---|---|
| Average ticket ($80) | $65: $38,514 | $95: $119,203 | **$80,700** | $65 is the median *lowest advertised* groom, $95 the bottom of Thumbtack's typical range ([price benchmarks](../pricing/us-canada-price-benchmarks.md)) |
| Dogs per groomer per day (6) | 5: $45,398 | 7: $112,319 | **$66,900** | 5 is what the [Ontario model](../canada-specifics/worked-models-cad.md) uses; 7 is within trade estimates ([capacity math](../capacity-scheduling/capacity-math-dogs-per-day.md)) |
| Employees' commission (45%) | 50%: $65,956 | 40%: $91,761 | **$25,800** | 40% to 55% covers most job ads ([commission rates](../staffing-compensation/commission-rates-and-math.md)) |
| All-in rent ($33 a sq ft) | $41: $69,258 | $28: $84,858 | $15,600 | $26 base plus $15 of pass-throughs, against $25 plus $3 ([lease terms](../salon-buildout-layout/lease-terms.md)) |
| Supplies per dog ($3.20) | $5: $71,082 | $2: $84,042 | $13,000 | About $2 a dog built up line by line ([consumables](../equipment-tools-products/shampoo-and-consumables-cost-per-dog.md)); the Ontario model uses 5% of a $110 ticket |
| Payroll burden (12%) | 15%: $72,573 | 12%: $78,858 | $6,300 | Both figures from [Groomer to Groomer, Sept 2025](https://digital.groomertogroomer.com/issue/september-2025/commission-based-pay-for-groomers-why-it-no-longer-works/) |

Reading it:

- **Ticket and dogs per day decide the outcome.** Either one at the low end removes nearly all the true profit: at $65 the shop loses $3,606 after the owner's wage, and at 5 dogs it makes $2,198.
- **The base case is probably cautious on ticket and supplies, and optimistic on commission.** If your groomers are on 50%, start from $65,956, not $78,858.
- **Fewer dogs at a proper price is the same business.** Five dogs at $95 gives $79,018, the same as six at $80, with 720 fewer dogs a year to groom.

## Monthly view for cash planning

| Per month | Amount |
|---|---|
| Revenue | $30,000 |
| Payroll incl. owner wage and taxes | $19,555 |
| Rent | $3,300 |
| Everything else | $4,893 |
| Profit | $2,252 |

A single slow month (say 15% down in January) removes about $4,500 of revenue and roughly $1,900 of contribution, most of that month's profit. Hold two months of fixed costs, about $21,500, in reserve. Demand swings are covered in [seasonality](../seasonality/demand-calendar.md).

## How a groomer makes money with this

1. Rebuild this table with your own numbers. If your owner's take is under 20% of revenue, something structural is off; find the line that differs most from the model.
2. Raise the average ticket by 10% before anything else, with 30 to 60 days' notice. It moves owner's take by about $22,000 here if no clients leave, the largest low-effort gain; see [price increase playbook](../pricing/price-increase-playbook.md).
3. Give the front desk three measurable jobs (rebook rate, add-on attach rate, deposit collection) or restructure the role.
4. Protect dogs per groomer per day. Track it weekly; below 5 in this model the salon is at break-even (see [break-even](./break-even-and-contribution-margin.md)).
5. Do not add a fourth table until the first three average 6 or more dogs a day at your target ticket.
