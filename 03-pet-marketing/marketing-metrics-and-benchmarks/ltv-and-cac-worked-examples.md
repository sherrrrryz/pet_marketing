---
title: LTV, Contribution Margin, CAC and Payback — Worked Examples by Business Type
domain: pet-marketing
type: marketing-metrics-and-benchmarks
angle: ltv-and-cac-worked-examples
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, kpi-definitions.md, benchmarks.md, by-business-type.md, revenue-impact.md, ../rebooking-and-retention/revenue-impact.md, ../paid-ads-for-groomers/revenue-impact.md, ../referral-programs/revenue-impact.md, ../memberships-and-subscriptions/_overview.md, ../customer-segments-and-high-value-clients/_overview.md, ../../01-marketing/customer-lifetime-value-unit-economics/clv-calculation.md, ../../01-marketing/customer-lifetime-value-unit-economics/allowable-acquisition-cost.md, ../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md]
sourcing: mixed
last_updated: 2026-12-24
---

# LTV, Contribution Margin, CAC and Payback: Worked Examples

This is the shared reference for client value in this domain. Revenue models in other folders (ads, referrals, offers, memberships) link here for the method and the default inputs. General theory is in [../../01-marketing/customer-lifetime-value-unit-economics/clv-calculation.md](../../01-marketing/customer-lifetime-value-unit-economics/clv-calculation.md); cost structures are in [../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md](../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md). This file applies both to grooming with numbers.

**Status of the inputs.** No audited grooming data set for retention, visit frequency or margin was found (see [benchmarks.md](benchmarks.md)). Tickets are anchored to published price data; every retention and frequency input is an (unsourced estimate). Replace them with your own numbers; the method is what matters.

## The five inputs

| Symbol | Input | How to get yours |
|---|---|---|
| T | Average grooming ticket, before tip and tax | Grooming revenue ÷ completed grooming visits, last 12 months |
| m | Contribution margin per visit | (T − costs that exist only because that dog was groomed) ÷ T |
| s | Second-visit rate: share of new clients who become regulars | New pets from 12 to 24 weeks ago with a second completed visit ÷ new pets in that window |
| v | Visits per year for a regular | Completed visits ÷ active pets, regulars only |
| r | Annual retention of regulars | Regular pets active 12 months ago that are still active ÷ regular pets active 12 months ago |

Definitions of each are in [kpi-definitions.md](kpi-definitions.md).

## Step 1: contribution per visit

Contribution is the ticket minus the costs that rise with one more groom. Rent, software, insurance and the van payment are not in it.

| Line | Salon, commissioned groomer | Mobile, owner-operator | Home-based solo | Franchise or group location |
|---|---|---|---|---|
| Ticket (T) | $85.00 | $125.00 | $75.00 | $80.00 |
| Groomer commission at 45% | $38.25 | none | none | $36.00 |
| Payroll burden at 12% of commission | $4.59 | none | none | $4.32 |
| Supplies | $2.50 | $3.00 | $2.50 | $2.50 |
| Card fee (2.6% + 15¢) | $2.36 | $3.40 | $2.10 | $2.23 |
| Fuel and van wear per stop | none | $9.00 | none | none |
| Royalty and brand fund at 7.5% | none | none | none | $6.00 |
| **Contribution per visit** | **$37.30** | **$109.60** | **$70.40** | **$28.95** |
| **Margin (m), computed** | **44%** | **88%** | **94%** | **36%** |
| **Margin used in this domain's models** | **45% ($38.25)** | **85% ($106.25)** | **90% ($67.50)** | **38% ($30.40)** |

Basis for the lines:

- Tickets: the $85 salon figure sits between the median advertised full groom for a small dog ($65.50) and a large dog ($95) on groomers' own price lists ([Groomer Locator, December 2026](https://groomerlocator.com/prices/); [source card](../../08-industry-data/prices-and-inflation/groomer-locator-prices.md)). It is an assumption about your mix, not a measured average ticket. For mobile, [MoeGo, 2026](https://www.moego.pet/blog/how-much-is-dog-grooming) gives starting prices of about $89 to $130+ without naming a source; the $107 case below is the surveyed figure. Home-based and group tickets are assumptions.
- Commission, burden, supplies and fuel follow the cost models in [../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md](../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md) (that file's inputs are its own unsourced estimates). The card rate is the Square in-person rate recorded in [../../01-marketing/customer-lifetime-value-unit-economics/benchmarks.md](../../01-marketing/customer-lifetime-value-unit-economics/benchmarks.md).
- Royalty: Scenthound's 2024 disclosure document lists a 6% royalty plus a brand fund of up to 1.5% ([Franchise Chatter, 2024](https://www.franchisechatter.com/2024/06/11/fdd-talk-scenthound-franchise-costs-fees-average-revenues-and-or-profits-2024-review/)). A non-franchise group has no royalty and lands near the salon column.
- The "margin used" row is rounded down for the solo operators to leave room for extras such as towels, laundry and a free add-on.
- **Payroll tax and the salon figure.** The $38.25 used across this domain is 45% of the ticket, rounded up from the $37.30 that is left after payroll burden. At the exact $37.30, a new salon client is worth $140 in year one and $392 over five years, not $143 and $402. If you pay **50%** commission, use about **$33.89**, the [01-marketing figure](../../01-marketing/customer-lifetime-value-unit-economics/standard-assumptions.md) after payroll tax: $127 and $356 on this page's visit counts. Results that only just break even at $38.25 can turn negative there.

**Two adjustments you must choose between.**

1. *Owner-operator with open slots.* If you groom the dog yourself in a slot that would otherwise be empty, your margin is the mobile or home column even in a salon (about 92% on an $85 ticket).
2. *Labor-loaded margin.* If your book is full, or you want to value your own time, charge yourself a groomer's 45% commission. Mobile falls to about 37% ($46.60 per visit) and home to about 43% ($32.60 per visit). Use this version when deciding whether to hire or add a van.

## Step 2: the retention curve

Grooming churn happens in two stages, so a single retention percentage misleads.

- **Stage 1, the first-visit cliff.** A share (1 − s) of new clients never come back: price shoppers, one-off deshed jobs, people passing through.
- **Stage 2, slow attrition of regulars.** Those who return leave at (1 − r) a year: moves, pet deaths, money, a bad visit.

Share of a new-client cohort still active, base cases:

| Time since first visit | Salon (s 55%, r 75%) | Mobile and home (s 65%, r 80%) | Group location (s 50%, r 70%) |
|---|---|---|---|
| First visit | 100% | 100% | 100% |
| End of year 1 | 55% | 65% | 50% |
| End of year 2 | 41% | 52% | 35% |
| End of year 3 | 31% | 42% | 25% |
| End of year 4 | 23% | 33% | 17% |
| End of year 5 | 17% | 27% | 12% |

Reference points for these choices are thin. A business-plan site gives 60% to 70% of grooming clients returning within 12 months, and 30% to 40% never returning after the first visit, without data ([Dojo Business, 2025](https://dojobusiness.com/blogs/news/pet-grooming-salon-customer-retention)). A mobile KPI page gives 55% to 70% of new clients active after a year, but it is AI-written and names no source for the figure ([Pulse RevOps](https://pulserevops.com/industry-kpis/ik0271); grade D in [benchmarks.md](benchmarks.md)). Neither is evidence, so replace s and r with your own first: [cohort-analysis-from-software-exports.md](cohort-analysis-from-software-exports.md). Solo operators are assumed to retain better because the client always sees the same groomer. That 65% describes an established solo. For a new home studio, plan on 55%, the rate in the conservative row below and in the [01 launch pages](../../01-marketing/launch-grand-opening-marketing/leaving-a-job-to-groom-at-home.md). Both are guesses; count your own after 30 first visits.

**Where the visit counts (v) come from.** They are planning estimates for *regulars*, not survey averages, and no headline LTV rests on a published frequency figure. For context, APPA's 2020 owner survey put the average at about 4 professional grooms per dog per year, 3.2 in lower-income and 4.6 in higher-income homes ([Frontiers in Veterinary Science, 2022](https://www.frontiersin.org/articles/10.3389/fvets.2022.827348/full)), and a 2018 trade article says "nearly five" without giving a source ([GlobalPETS](https://globalpetindustry.com/article/pet-grooming-booming/)). Both averages include occasional users. This model removes the one-and-done clients through s, so v is set higher: 6 is a dog on roughly an 8 to 9 week cycle. If your regulars really average 5, the base five-year contributions become $338 (salon), $1,198 (mobile), $761 (home-based) and $226 (group).

## Step 3: expected visits and LTV

```
Year-1 visits      = 1 + s × (v − 1)
Year-n visits      = s × r^(n−1) × v          for n = 2, 3, 4, 5
5-year visits      = sum of the above
LTV (revenue)      = 5-year visits × T
LTV (contribution) = 5-year visits × T × m
```

Everyone pays for the first visit; only regulars pay for the rest. The horizon is capped at five years: dogs age, households move, and the cap stands in for discounting. Add-ons, retail, tips and referrals are left out, which makes the figures conservative.

**Salon base case, step by step.** T = $85, m = 45%, s = 55%, v = 6, r = 75%.

| Year | Calculation | Expected visits |
|---|---|---|
| 1 | 1 + 0.55 × 5 | 3.75 |
| 2 | 0.55 × 0.75 × 6 | 2.48 |
| 3 | 0.55 × 0.75² × 6 | 1.86 |
| 4 | 0.55 × 0.75³ × 6 | 1.39 |
| 5 | 0.55 × 0.75⁴ × 6 | 1.04 |
| **Total** | | **10.52** |

LTV (revenue) = 10.52 × $85 = **$894**. LTV (contribution) = 10.52 × $38.25 = **$402**. First-year contribution = 3.75 × $38.25 = **$143**.

## LTV by business type

| Business type and case | T | m | s | v | r | Year-1 visits | 5-year visits | Year-1 contribution | 5-year LTV, revenue | 5-year LTV, contribution |
|---|---|---|---|---|---|---|---|---|---|---|
| Salon, conservative | $85 | 45% | 45% | 5 | 65% | 2.80 | 6.23 | $107 | $530 | $238 |
| **Salon, base** | $85 | 45% | 55% | 6 | 75% | 3.75 | 10.52 | $143 | $894 | **$402** |
| Salon, strong | $85 | 45% | 65% | 7 | 80% | 4.90 | 15.65 | $187 | $1,330 | $598 |
| Mobile owner-operator, conservative | $125 | 85% | 55% | 6 | 70% | 3.75 | 9.60 | $398 | $1,200 | $1,020 |
| **Mobile owner-operator, base** | $125 | 85% | 65% | 7 | 80% | 4.90 | 15.65 | $521 | $1,956 | **$1,662** |
| Mobile owner-operator, strong | $125 | 85% | 75% | 8 | 85% | 6.25 | 22.50 | $664 | $2,813 | $2,391 |
| Home-based, conservative | $75 | 90% | 55% | 5 | 75% | 3.20 | 8.84 | $216 | $663 | $597 |
| **Home-based, base** | $75 | 90% | 65% | 6 | 80% | 4.25 | 13.46 | $287 | $1,010 | **$909** |
| Home-based, strong | $75 | 90% | 75% | 7 | 85% | 5.50 | 19.72 | $371 | $1,479 | $1,331 |
| Group or franchise location, conservative | $80 | 38% | 40% | 5 | 60% | 2.60 | 5.21 | $79 | $417 | $158 |
| **Group or franchise location, base** | $80 | 38% | 50% | 6 | 70% | 3.50 | 8.82 | $106 | $706 | **$268** |
| Group or franchise location, strong | $80 | 38% | 60% | 7 | 78% | 4.60 | 13.98 | $140 | $1,118 | $425 |

Variants worth knowing:

- **Mobile at a $107 ticket.** $107 is the average price per pet that 354 mobile groomers reported in 2023 ([Wag'n Tails survey](../../08-industry-data/trade-surveys/wagntails-mobile-economic-impact-survey-2023.md)). On this file's own cost lines ($3.00 supplies, $2.93 card fee, $9.00 fuel and wear) it leaves $92.07 a visit. With base-case visits (4.90 in year 1, 15.65 over five years) that is $451 in year 1 and **$1,441** over five years, against $537 and **$1,715** at $125 on the same lines. At the rounded 85% margin used in the table: $1,423 against $1,662.
- Salon owner grooming in an otherwise empty slot (m = 92%): 5-year contribution $822.
- Mobile van run by an employed groomer (m = 38%): 5-year contribution $743.
- A sourced cross-check for the group column: Scenthound's 2023 results show an average of 535 members per center and $385,466 of revenue from members, which is about $720 per member per year, of which about $445 is the membership fee itself ([Franchise Chatter summary of the 2024 disclosure document](https://www.franchisechatter.com/2024/06/11/fdd-talk-scenthound-franchise-costs-fees-average-revenues-and-or-profits-2024-review/); the per-member division is mine). The base group case here yields $80 × 6 = $480 a year from a retained regular, so the membership model earns roughly 50% more per retained client.

## Step 4: CAC, payback and the ceiling

**CAC** = all acquisition spend for a channel in a period ÷ new clients from that channel who completed a first visit. Base figures for paid channels come from [../paid-ads-for-groomers/cost-benchmarks.md](../paid-ads-for-groomers/cost-benchmarks.md): a $31.50 search lead ([LocaliQ, 2026](https://localiq.com/blog/search-advertising-benchmarks/)) at a 60% booking rate is $52.50; a $21.72 Local Services lead for mobile grooming ([99 Calls, 2026](https://99calls.com/blog/mobile-service-businesses-getting-more-leads)) at 60% is $36.20.

**Payback** = the point where cumulative expected contribution passes CAC. Each later visit is weighted by the chance the client is still coming.

| Case | CAC | After visit 1 | After visit 2 | Payback | 5-year LTV:CAC | Year-1 contribution ÷ CAC |
|---|---|---|---|---|---|---|
| Salon, conservative | $90.00 | $38.25 | $55.46 | Visit 5, about week 42 | 2.6 | 1.2 |
| Salon, base | $52.50 | $38.25 | $59.29 | Visit 2, about week 9 | 7.7 | 2.7 |
| Salon owner in an empty slot | $52.50 | $78.20 | | Visit 1 | 15.7 | 5.6 |
| Mobile owner-operator, base | $36.20 | $106.25 | | Visit 1 | 45.9 | 14.4 |
| Home-based, base | $30.00 | $67.50 | | Visit 1 | 30.3 | 9.6 |
| Group location, conservative | $100.00 | $30.40 | $42.56 | Visit 8, about month 17 | 1.6 | 0.8 |
| Group location, base | $60.00 | $30.40 | $45.60 | Visit 3, about week 17 | 4.5 | 1.8 |

The home-based CAC is an assumption. How to read the table:

- **Commissioned salons and groups live or die on the second visit.** The first visit never repays a paid click. If s is under 45%, fix the first-visit experience and rebooking before buying more leads.
- **Owner-operators repay on visit one**, which is why the very high ratios in the mobile and home rows are not a reason to pour money into ads. Their limit is capacity, not CAC. Once the book is full, a new client is worth only the difference between them and the client they replace.
- **The 3:1 rule** often quoted for LTV:CAC comes from software companies (see [../../01-marketing/customer-lifetime-value-unit-economics/benchmarks.md](../../01-marketing/customer-lifetime-value-unit-economics/benchmarks.md)). The 15%-of-first-year-revenue cap used below is a conservative rule of thumb seen on one KPI page with no source behind it ([Pulse RevOps, 2026](https://pulserevops.com/industry-kpis/ik0271)); it is kept because it is stricter than the LTV test.

**Working ceilings on CAC** (pick the stricter of the two):

| Business type, base case | One third of 5-year contribution | 15% of first-year revenue | Suggested ceiling |
|---|---|---|---|
| Salon, commissioned | $134 | $48 | $50 to $75 |
| Mobile owner-operator | $554 | $92 | $90 with open slots; $0 when full |
| Home-based | $303 | $48 | $50 with open slots; $0 when full |
| Group or franchise location | $89 | $42 | $40 to $60 |

The method behind ceilings is in [../../01-marketing/customer-lifetime-value-unit-economics/allowable-acquisition-cost.md](../../01-marketing/customer-lifetime-value-unit-economics/allowable-acquisition-cost.md).

## Ontario salon in Canadian dollars

Same method, Canadian prices and pay. Inputs from the [Ontario model](../../02-pet-grooming/canada-specifics/worked-models-cad.md): $110 ticket before HST, 50% commission, 14% payroll burden, supplies at 5%, card fee 1.8% of the tax-in amount. Second visits, frequency and retention are this file's salon base case, because no Canadian figures were found.

| Per visit | CAD |
|---|---|
| Ticket, before 13% HST | $110.00 |
| Commission at 50% | $55.00 |
| Payroll burden | $7.70 |
| Supplies | $5.50 |
| Card fee on $124.30 | $2.24 |
| **Contribution** | **$39.56 (36%)** |

| Result | CAD |
|---|---|
| First-year contribution, 3.75 visits | $148 |
| Five-year revenue, 10.52 visits | $1,157 |
| Five-year contribution | **$416** |
| One third of five-year contribution | $139 |
| 15% of first-year revenue | $62 |
| **Suggested ceiling on a new client** | **$60 to $80** |

HST you collect is not revenue; leave it out of every line. The US ad figure of $52.50 a new client converts to about $75 at 1.4377, inside the ceiling but only repaid at visit 3. No Canadian ad benchmark was found, so test with $300 and use your own cost. Local Services Ads are not listed for pet care in Canada. At a 45% split you keep about $46 a visit.

## Ontario mobile van in Canadian dollars

Costs come from [Model 2, the Ottawa-level van](../../02-pet-grooming/canada-specifics/worked-models-cad.md): 800 stops a year at $180 before HST, 5% supplies, card fee of 2% of the tax-in amount, $9,000 of fuel and charging, $6,000 of maintenance. Every input except the price is an (unsourced estimate); the price sits inside [posted Ottawa van prices](../../02-pet-grooming/canada-specifics/mobile-cat-and-doodle-prices-cad.md). Visits use this file's mobile base case (s 65%, v 7, r 80%), a US planning estimate, because no Canadian figure was found.

| Per stop | At $180 | At $125 |
|---|---|---|
| Supplies | $9.00 | $6.25 |
| Card fee on the price plus 13% HST | $4.07 | $2.83 |
| Fuel and charging, $9,000 ÷ 800 | $11.25 | $11.25 |
| Maintenance, $6,000 ÷ 800 | $7.50 | $7.50 |
| **Contribution** | **$148.18 (82%)** | **$97.17 (78%)** |

| Result | At $180 | At $125 |
|---|---|---|
| First-year contribution, 4.90 visits | $726 | $476 |
| Five-year revenue, 15.65 visits | $2,816 | $1,956 |
| Five-year contribution | **$2,318** | **$1,520** |
| 15% of first-year revenue | $132 | $92 |
| **Suggested ceiling on a new client** | **$130 with open slots; $0 when full** | **$90; $0 when full** |

The lower column is the cheaper of [two Canadian van markets](../../02-pet-grooming/canada-specifics/mobile-cat-and-doodle-prices-cad.md). The van payment, insurance and winter storage are fixed, so they are not in either column.

## Home studio in Canadian dollars

Costs come from [Model 3, a studio in a small city](../../02-pet-grooming/canada-specifics/worked-models-cad.md) at the Kamloops and Red Deer price level: $85 before 5% GST, 8% supplies, card fee of 1.8% of the tax-in amount. The two percentages are (unsourced estimates). Visits use this file's home-based base case (s 65%, v 6, r 80%).

| Per visit | CAD |
|---|---|
| Ticket, before GST | $85.00 |
| Supplies | $6.80 |
| Card fee on $89.25 | $1.61 |
| **Contribution** | **$76.59 (90%)** |

| Result | CAD |
|---|---|
| First-year contribution, 4.25 visits | $326 |
| Five-year revenue, 13.46 visits | $1,144 |
| Five-year contribution | **$1,031** |
| One third of five-year contribution | $344 |
| 15% of first-year revenue | $54 |
| **Suggested ceiling on a new client** | **$55 with open slots; $0 when full** |

In a 13% province the card fee rises by about 12 cents. Neither example pays you a wage; for that, use the labour-loaded margin in [step 1](#step-1-contribution-per-visit).

**How many homes could buy?** Canadian surveys support planning on [36% to 50% of dog owners using a groomer](../../08-industry-data/canada/canadian-grooming-use-surveys.md). None gives visits a year.

## Sensitivity: which input matters most

Salon base case, 5-year contribution of $402, one input changed at a time:

| Change | 5-year contribution | Difference |
|---|---|---|
| Second-visit rate 55% to 65% | $468 | +$66 |
| Second-visit rate 55% to 45% | $336 | −$66 |
| Visits per year 6 to 7 | $466 | +$64 |
| Visits per year 6 to 5 | $338 | −$64 |
| Annual retention 75% to 85% | $485 | +$83 |
| Annual retention 75% to 65% | $336 | −$66 |
| Ticket $85 to $95 | $450 | +$48 |
| Ticket $85 to $75 | $355 | −$47 |

Ten points of second-visit rate, one visit a year, or ten points of retention are each worth more than a $10 price change per client. Price still wins in total dollars for a full book because it applies to every client at once with no added labor; see [../price-increases-and-communication/_overview.md](../price-increases-and-communication/_overview.md).

## Reconciling with other folders

Sibling models were written with slightly different inputs. They differ by under 10% and do not change any conclusion.

| File | Its inputs | Difference from this reference |
|---|---|---|
| [../rebooking-and-retention/revenue-impact.md](../rebooking-and-retention/revenue-impact.md) | $85 ticket; lifetime = annual revenue ÷ (1 − retention), no first-visit cliff, no horizon | Gives $2,040 lifetime revenue for a retained regular; this file's $894 is per *new* client and capped at five years |
| [../paid-ads-for-groomers/revenue-impact.md](../paid-ads-for-groomers/revenue-impact.md) | $78 salon and $115 mobile tickets; s = 50%; v = 7; 12-month view | 12-month contribution $140 versus $143 here |
| [../referral-programs/revenue-impact.md](../referral-programs/revenue-impact.md) | $85 ticket; s = 60%; 45% margin; three-year view | Three-year revenue $742 versus $687 here at s = 55% |

## Fill in your own

| Line | Your number |
|---|---|
| A. Average ticket (T) | |
| B. Variable cost per visit (commission, burden, supplies, card fee, fuel, royalty) | |
| C. Contribution per visit = A − B | |
| D. Second-visit rate (s) | |
| E. Visits per year, regulars (v) | |
| F. Annual retention, regulars (r) | |
| G. Year-1 visits = 1 + D × (E − 1) | |
| H. Years 2 to 5 visits = D × E × (F + F² + F³ + F⁴) | |
| I. 5-year contribution LTV = (G + H) × C | |
| J. CAC ceiling = lesser of I ÷ 3 and 15% × G × A | |
| K. Visits to payback at your actual CAC | |

## What this model does not capture

- Add-on, retail and tip income (upside), and referrals from each client (upside).
- Differences between segments. A doodle on a 4-week schedule at $120 is worth several times a short-coated dog on two baths a year; see [../customer-segments-and-high-value-clients/_overview.md](../customer-segments-and-high-value-clients/_overview.md).
- Discounted first visits. Subtract the discount from the first visit's contribution, and expect a lower s from discount-sourced clients.
- Capacity. Every figure assumes a slot is available.
- Canadian retention or visit frequency. The [salon](#ontario-salon-in-canadian-dollars), [van](#ontario-mobile-van-in-canadian-dollars) and [home](#home-studio-in-canadian-dollars) examples use Canadian prices with US planning estimates for visits.

## How a groomer makes money with this

1. Fill in lines A to K from your own software export ([how to do it](cohort-analysis-from-software-exports.md)). It takes under an hour and replaces every assumption on this page.
2. Write your CAC ceiling on the wall and compare each channel against it monthly ([monthly-scorecard.md](monthly-scorecard.md)).
3. If you pay commission and your second-visit rate is under 50%, stop increasing ad spend and work on the first visit and checkout rebooking ([../rebooking-and-retention/_overview.md](../rebooking-and-retention/_overview.md)); each ten points is worth about $66 per new client over five years.
4. If you are a full owner-operator, set acquisition spend near zero and use the LTV table to decide which clients to keep, which to reprice, and when a second van or groomer pays (use the labor-loaded margin).
5. Recompute once a year, and whenever you change prices or commission rates.
