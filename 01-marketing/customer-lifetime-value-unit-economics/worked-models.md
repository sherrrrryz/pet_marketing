---
title: Worked Unit-Economics Models — Salon, Mobile Van, Home-Based, 4-Location Chain
domain: marketing
type: customer-lifetime-value-unit-economics
angle: worked-models
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [standard-assumptions.md, model-spreadsheet.csv.md, sensitivity-and-scenarios.md, clv-calculation.md, contribution-margin.md, cac-and-payback.md, allowable-acquisition-cost.md, capacity-and-utilization-economics.md, scripts-and-templates.md, revenue-impact.md, ../../02-pet-grooming/]
sourcing: mixed
last_updated: 2026-12-24
---

# Worked models

**All four businesses on this page are hypothetical.** The inputs are chosen to be plausible, and a few are anchored to published figures (noted below), but none describes a real company. Replace every input with your own. The salon is the reference example for all of `01-marketing/`; its inputs and the reasons for them are in [standard-assumptions.md](standard-assumptions.md). A version you can paste is in [model-spreadsheet.csv.md](model-spreadsheet.csv.md). Detailed cost structures for each business type belong to [`../../02-pet-grooming/`](../../02-pet-grooming/).

Anchors used: employer payroll tax of 7.65% ([IRS](https://www.irs.gov/taxtopics/tc751)); 50% commission, the most common offer in job ads ([02 commission rates](../../02-pet-grooming/staffing-compensation/commission-rates-and-math.md)); card fee 2.6% + 15 cents, or 2.4% + 15 cents on Square Premium ([Square](https://squareup.com/us/en/payments/our-fees)); mobile software at $99 per van per month ([MoeGo pricing](https://www.moego.pet/pricing)); a mobile ticket of $107, the average price per pet in a [2023 survey of 354 mobile groomers](../../08-industry-data/trade-surveys/wagntails-mobile-economic-impact-survey-2023.md); travel at the IRS rate from July 1, 2026, 76 cents a mile ([IRS](https://www.irs.gov/tax-professionals/standard-mileage-rates)); Google Ads cost per lead of $31.50 for Animals and Pets ([LocaliQ, 2026](https://localiq.com/blog/search-advertising-benchmarks/)). Everything else (tickets for the other three, supplies per dog, regular rate, retention, visits per year, rent, van payment, lead-to-client rate) is an unsourced estimate.

**Changed December 2026:** the regular rate is now 55% for the salon, 70% mobile, 65% home and 50% chain, matching [05 lead conversion](../../05-lead-conversion/pet-industry-specifics/groomer-dollar-math/fundamentals.md); it was 5 points higher in each. The mobile ticket was $115 and travel 72.5 cents a mile. New-client value no longer counts the first visit twice.

## The spreadsheet

Put labels in column A and values in column B of a blank sheet. Works in Google Sheets and Excel.

| Cell | Input | Salon | Mobile van | Home-based | Chain (per location) |
|---|---|---|---|---|---|
| B2 | Average ticket | 85 | 107 | 70 | 82 |
| B3 | Groomer commission % | 50% | 0% | 0% | 48% |
| B4 | Employer payroll tax % | 7.65% | 0% | 0% | 7.65% |
| B5 | Supplies per groom | 3 | 4 | 3 | 3 |
| B6 | Card fee % | 2.6% | 2.6% | 2.6% | 2.4% |
| B7 | Card fee fixed | 0.15 | 0.15 | 0.15 | 0.15 |
| B8 | Other variable per visit (travel) | 0 | 9.12 | 0 | 0 |
| B9 | Visits per year, regular client (first visit included) | 7 | 8 | 7 | 6.5 |
| B10 | Regular rate (p2) | 55% | 70% | 65% | 50% |
| B11 | Annual retention of regulars (r) | 75% | 80% | 80% | 70% |
| B12 | Discount rate | 10% | 10% | 10% | 10% |
| B13 | CAC, paid channel | 63 | 45 | 20 | 70 |
| B14 | Fixed costs per month | 8,500 | 2,949 | 314 | 16,200 |
| B15 | Capacity, grooms per week | 90 | 25 | 16 | 198 |
| B16 | Weeks open per year | 50 | 48 | 48 | 51 |
| B17 | Current utilization | 80% | 100% | 100% | 78% |

| Cell | Output | Formula |
|---|---|---|
| B19 | Labor per visit | `=B2*B3*(1+B4)` |
| B20 | Card fee per visit | `=B2*B6+B7` |
| B21 | Contribution per visit | `=B2-B19-B5-B20-B8` |
| B22 | Contribution margin % | `=B21/B2` |
| B23 | Annual contribution, regular | `=B9*B21` |
| B24 | Expected lifetime, years | `=1/(1-B11)` |
| B25 | Regular CLV | `=B23*B24` |
| B26 | Regular CLV, discounted | `=B23*(1+B12)/(1+B12-B11)` |
| B27 | New-client CLV | `=B21+B10*(B25-B21)` |
| B28 | LTV:CAC | `=B27/B13` |
| B29 | Payback, in visits | `=ROUNDUP(1+MAX(0,(B13-B21)/(B10*B21)),0)` |
| B30 | Payback, in weeks | `=(B29-1)*52/B9` |
| B31 | Allowable CAC, 3:1 rule | `=B27/3` |
| B32 | Allowable CAC, 6-month payback | `=B21+B10*B21*ROUNDDOWN(B9/2,0)` |
| B33 | Allowable CAC (use this) | `=MIN(B31,B32)` |
| B34 | Capacity, grooms per year | `=B15*B16` |
| B35 | Grooms per year at current utilization | `=B34*B17` |
| B36 | Annual revenue | `=B35*B2` |
| B37 | Annual contribution | `=B35*B21` |
| B38 | Annual fixed costs | `=B14*12` |
| B39 | Operating profit | `=B37-B38` |
| B40 | Break-even grooms per year | `=B38/B21` |
| B41 | Break-even utilization | `=B40/B34` |
| B42 | Value of 1 utilization point per year | `=B34*0.01*B21` |
| B43 | Regulars needed to fill current volume | `=B35/B9` |
| B44 | New clients per year to stand still | `=B43*(1-B11)/B10` |

Results (rounded):

| Output | Salon | Mobile van | Home-based | Chain location |
|---|---|---|---|---|
| Contribution per visit | $33.89 | $90.95 | $65.03 | $34.51 |
| Contribution margin | 39.9% | 85.0% | 92.9% | 42.1% |
| Regular CLV | $949 | $3,638 | $2,276 | $748 |
| Regular CLV, discounted | $746 | $2,668 | $1,669 | $617 |
| New-client CLV | $537 | $2,574 | $1,502 | $391 |
| LTV:CAC | 8.5 | 57 | 75 | 5.6 |
| Payback | 3rd visit, about 15 weeks | 1st visit | 1st visit | 4th visit, 24 weeks |
| Allowable CAC | $90 | $346 | $192 | $86 |
| Grooms per year | 3,600 | 1,200 | 768 | 7,876 |
| Revenue | $306,000 | $128,400 | $53,760 | $645,868 |
| Contribution | $122,000 | $109,138 | $49,943 | $271,824 |
| Fixed costs | $102,000 | $35,388 | $3,768 | $194,400 |
| Operating profit | $20,000 | $73,750 | $46,175 | $77,424 |
| Break-even utilization | 66.9% | 32.4% | 7.5% | 55.8% |
| Value of 1 utilization point | $1,525 | $1,091 | $499 | $3,485 |
| Regulars needed | 514 | 150 | 110 | 1,212 |
| New clients to stand still | 234 | 43 | 34 | 727 |

"Regulars needed" treats every slot as a regular's. One-time visitors fill some slots, so the true figures run about 3% lower in the salon.

The mobile and home-based columns do not yet pay the owner for grooming. Read the notes below before comparing columns.

## Model 1: independent salon (hypothetical)

Three groomers including the owner, each scheduled for 6 dogs a day, 5 days a week: 90 slots. Running at 80%, so 72 grooms a week. Fixed costs of $8,500 a month: rent $3,500, part-time front desk and bather $2,800, utilities $600, software $150, insurance $250, marketing $800, other $400.

Reading the numbers:

- **The owner's pay has two parts.** Every groom is charged at 50% commission, including the 1,200 the owner does. Owner's grooming pay: 1,200 × $42.50 = $51,000. Owner's profit: $20,000. Total about $71,000. The $20,000 is what the business earns for being owned.
- **All profit lives above 67% utilization.** At 80% the salon sits 13 points above break-even; 13 × $1,525 ≈ $20,000.
- **It needs 19 or 20 new clients a month to stay level.** 514 regulars × 25% churn = 129 lost; at a 55% regular rate that takes 234 first visits.
- **Acquisition is clearly worth it while 18 slots a week are empty**, but pay no more than about $90 per new client.
- **Price rises leak to commission.** Of each $1 of price increase the salon keeps about $0.44.

Best moves: lift the regular rate and retention, fill the 18 empty slots, then price.

## Model 2: owner-operated mobile van (hypothetical)

One van, one groomer-owner, 5 dogs a day, 5 days a week, 48 weeks: 1,200 grooms at $107. That is $128,400 a year. Franchise vans run higher: Zoomin Groomin's median was [$170,979 in 2025](../../08-industry-data/franchises-and-chains/zoomin-groomin.md), and [02's van model](../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md) assumes $125 for a well-priced van. Fixed costs $2,949 a month: van payment $1,900, insurance $350, software $99, phone and data $100, maintenance reserve $300, marketing $200. Van prices are in [02 cost benchmarks](../../02-pet-grooming/unit-economics/cost-structure-benchmarks.md); your payment will depend on new vs used.

- **Pay yourself first, on paper.** At $35 an hour for 1.5 hours per stop (groom plus drive), the owner's wage is $52.50 a stop. Contribution after owner wage is $38.45, new-client CLV $1,088 (not $2,574), allowable CAC under the same rules $146, and break-even utilization 77% (920 grooms), not 32%.
- **The whole business is 150 households.** 1,200 slots ÷ 8 visits. Losing 30 a year means finding 43 new clients a year, under 4 a month. Marketing volume is a non-issue; selectivity is the issue.
- **Time is the constraint.** The van is full. A sixth dog a day (from tighter routing) is worth 240 × $90.95 = $21,828 a year. A $10 price rise is worth 1,200 × $9.74 = $11,688.
- **Earnings per hour:** $73,750 over roughly 1,800 grooming and driving hours is about $41 an hour before admin time and self-employment tax.

Best moves: route density, price, and choosing clients by zone and dog size. Not ads.

## Model 3: home-based solo groomer (hypothetical)

Four dogs a day, 4 days a week, 48 weeks: 768 grooms at $70. Fixed costs $314 a month: insurance $60, booking software $49, extra utilities $80, equipment and sharpening $75, marketing $50. Check local zoning and home-occupation rules before relying on this cost base; they vary by city and county.

- **After paying yourself $30 an hour for 1.5 hours ($45 a dog):** contribution is $20.03 per visit, new-client CLV about $463, break-even 188 grooms (24% of capacity).
- **110 households fill the book.** 34 new clients a year replaces churn. Word of mouth and a Google Business Profile normally cover that ([../local-seo-google-business-profile/_overview.md](../local-seo-google-business-profile/_overview.md)).
- **Price is nearly pure profit.** $5 more per groom adds 768 × $4.87 = $3,740 a year with no extra work. The model can lose 7% of visits and still break even on that increase (1 − 65.03 ÷ 69.90).
- **Earnings per hour:** $46,175 over about 1,150 grooming hours is $40 an hour before admin and self-employment tax.

Best moves: price, service mix by contribution per hour, and guarding the calendar against no-shows.

## Model 4: four-location chain (hypothetical)

Each location: 6 groomers × 6 dogs × 5.5 days = 198 slots a week, at 78% utilization. Commission 48%. Location fixed costs $16,200 a month: rent $5,500, manager and front desk $7,500, utilities, software and insurance $2,000, local marketing $1,200. Head office costs $120,000 a year (operations lead, bookkeeping, brand marketing).

| | Per location | Chain (×4) |
|---|---|---|
| Revenue | $645,868 | $2,583,472 |
| Contribution | $271,824 | $1,087,296 |
| Location fixed costs | $194,400 | $777,600 |
| Location profit (four-wall) | $77,424 | $309,696 |
| Head office | | $120,000 |
| Chain operating profit | | $189,696 (7.3%) |

- **Break-even utilization is 55.8% four-wall, 64.4% with a $30,000 head-office share** (=(194400+30000)/34.51/10098).
- **One utilization point across four locations is $13,940 a year.** Moving every site from 78% to 83% is about $69,700, a 37% rise in chain profit.
- **Blended vs paid CAC.** Total marketing of $87,600 (local $57,600 plus $30,000 brand) over 2,908 new clients is a blended CAC of $30. The paid-channel CAC of $70 is still inside the $86 allowable figure.
- **Compare locations on regular rate.** With everything else equal, a site at 57% has a new-client CLV of $441 and a site at 40% has $320. On 727 new clients a year, that gap is worth $88,000 of lifetime contribution per annual intake. This is the first number to put on a location scorecard.

Best moves: utilization by location and daypart, regular rate by location and groomer, then groomer retention.

## How a groomer makes money with this

- Build the sheet with your own inputs; it takes under an hour once you have last year's revenue, visit count and expense list.
- Read three outputs first: contribution per visit (B21), break-even utilization (B41), new clients to stand still (B44).
- Change one input at a time (price +$5, retention +5 points, utilization +5 points) and note the profit change. Work on whichever moves profit most; [revenue-impact.md](revenue-impact.md) shows the comparison for these four models.
- Owner-operators: add your own wage in B8 as an extra variable cost (hours per stop × hourly rate) and rerun. That version is the one to use when deciding whether to hire or add a van ([examples.md](examples.md)).
