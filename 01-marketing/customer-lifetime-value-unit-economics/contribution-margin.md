---
title: Contribution Margin per Visit and per Groomer-Hour
domain: marketing
type: customer-lifetime-value-unit-economics
angle: contribution-margin
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [fundamentals.md, capacity-and-utilization-economics.md, worked-models.md, ../offers-pricing-psychology/discounting-rules.md, ../offers-pricing-psychology/price-increase-playbook.md, ../upsell-cross-sell-average-ticket/add-on-menu-design.md, ../../02-pet-grooming/]
sourcing: mixed
last_updated: 2026-12-24
---

# Contribution margin

Contribution margin is what a visit leaves behind after the costs that visit caused. It is the base number under CLV, allowable CAC, break-even and every discount decision. Detailed grooming cost structures live in [`../../02-pet-grooming/`](../../02-pet-grooming/); this page shows how to turn them into a decision number.

## Step 1: sort costs

| Usually variable (per groom) | Usually fixed (per month) |
|---|---|
| Groomer commission | Rent, CAM, utilities base |
| Employer payroll tax on commission | Hourly or salaried front desk, manager |
| Shampoo, conditioner, blades, bows, towels laundry | Insurance, licenses |
| Card processing | Booking software, phone, internet |
| Mobile: fuel, generator, wear per stop | Van loan or lease payment |
| Per-message SMS reminders | Marketing retainers, website |

The test is behavior, not the name: *if I groom one more dog this week, does this cost go up?* A bather paid hourly who is there anyway is fixed. A bather paid per dog is variable.

## Step 2: per-visit math

Sourced inputs you can reuse:

- Commission: no survey of groomer rates exists. Job ads and trade press mostly show 40% to 55%, with 50% the most common offer ([commission rates](../../02-pet-grooming/staffing-compensation/commission-rates-and-math.md)); a 2017 survey of boarding-led facilities found a 50% median ([IBPSA](../../08-industry-data/trade-surveys/ibpsa-dog-gurus-financial-survey-2017.md)).
- Employer payroll tax: 6.2% Social Security plus 1.45% Medicare = 7.65% of wages ([IRS](https://www.irs.gov/taxtopics/tc751)). You also owe the employer share on groomers' reported tips ([IRS](https://www.irs.gov/taxtopics/tc761)), about 78 cents on a $10.17 tip, the [average on one booking platform](../../08-industry-data/technology-and-software-benchmarks/moego-tipping-2025.md); that cost is left out of the table below. So are federal unemployment tax (normally 0.6% of the first $7,000 per employee, or $42 a year, [IRS](https://www.irs.gov/taxtopics/tc759)), state unemployment tax and workers' compensation. With all of them, a 12% load is a fair planning figure ([02 pay models](../../02-pet-grooming/staffing-compensation/pay-model-comparison.md)); it cuts the salon's contribution from $33.89 to $32.04.
- Square's standard in-person rate is 2.6% + 15 cents on the free plan; card-on-file and keyed payments are 3.5% + 15 cents ([Square](https://squareup.com/us/en/payments/our-fees); other providers in [processing costs](../payments-checkout-tipping/payment-methods-and-processing-costs.md)). An $85 groom costs $2.36 tapped and $3.13 on a saved card, so an all-card-on-file shop contributes $33.12, not $33.89.
- The IRS business mileage rate is 76 cents a mile from July 1, 2026 ([IRS](https://www.irs.gov/tax-professionals/standard-mileage-rates)); it was 72.5 cents before that. It is a fair stand-in for the all-in running cost of a vehicle per mile.

Hypothetical per-visit contribution for the four models in [worked-models.md](worked-models.md):

| | Salon (commission) | Mobile van (owner) | Home-based (owner) | Chain location |
|---|---|---|---|---|
| Ticket | $85.00 | $107.00 | $70.00 | $82.00 |
| Groomer pay incl. payroll tax | $45.75 | owner | owner | $42.37 |
| Supplies (unsourced estimate) | $3.00 | $4.00 | $3.00 | $3.00 |
| Card fee | $2.36 | $2.93 | $1.97 | $2.12 |
| Travel (12 miles × $0.76) | | $9.12 | | |
| **Contribution** | **$33.89** | **$90.95** | **$65.03** | **$34.51** |
| Contribution % | 39.9% | 85.0% | 92.9% | 42.1% |

Spreadsheet (B2 ticket, B3 commission %, B4 payroll tax %, B5 supplies, B6 card %, B7 card fixed fee, B8 other variable):

```
=B2-(B2*B3*(1+B4))-B5-(B2*B6+B7)-B8
```

### The owner-operator trap

The 85% and 93% margins are not real profit margins. They contain the owner's wage. Always compute a second version with an imputed wage:

- Mobile: 1.5 hours per stop including the drive at $35 an hour = $52.50. Contribution after owner wage: **$38.45**.
- Home-based: 1.5 hours at $30 an hour = $45.00. Contribution after owner wage: **$20.03**.

For reference, the BLS median annual wage for animal caretakers (the category that includes groomers) was $35,360 in May 2025 ([BLS](https://www.bls.gov/ooh/personal-care-and-service/animal-care-and-service-workers.htm)), roughly $17 an hour; an experienced groomer's market rate is higher (the $30 to $35 used here is an unsourced estimate). Use the first version to decide whether to fill an empty hour (any positive contribution helps). Use the second to decide whether the business is worth your time and what a client is really worth.

## Step 3: per-hour math

When time is the constraint, rank services by contribution per groomer-hour, not per visit. Hypothetical home-based menu:

| Service | Price | Supplies + card | Hours | Contribution | Per hour |
|---|---|---|---|---|---|
| Bath and tidy, small dog | $50 | $3.45 | 0.75 | $46.55 | **$62.07** |
| Full groom, small dog | $70 | $4.97 | 1.25 | $65.03 | $52.02 |
| Full groom, standard doodle | $140 | $8.79 | 3.00 | $131.21 | $43.74 |

The $140 doodle is the biggest ticket and the worst use of an hour. To match the small-dog groom's $52 an hour, the doodle needs to be priced near $165: (52.02 × 3 + 5 + 0.15) ÷ (1 − 0.026) = $165.5.

Spreadsheet: `=(price-supplies-(price*cardpct+cardfixed))/hours`.

## What contribution margin tells you about discounts

A discount comes entirely out of contribution, softened only by what you save on commission and card fees.

Salon, $10 off an $85 groom where the groomer is paid on the discounted price: ticket $75, labor $40.37, supplies $3, card $2.10, contribution $29.53. A 12% price cut removed 13% of the margin. If the groomer is paid on the full price (common, and fairer to staff), contribution falls to $24.15: a 12% price cut removed **29%** of the margin. Rules for when discounting still pays are in [../offers-pricing-psychology/discounting-rules.md](../offers-pricing-psychology/discounting-rules.md).

The same logic runs in reverse for price increases. On commission, the salon keeps only about 44 cents of each extra dollar ($1 − $0.538 labor − $0.026 card). Owner-operators keep about 97 cents. This is why a price rise is the single strongest lever for a solo groomer and why commission salons often pair price rises with add-ons that carry lower commission.

## Add-ons and retail

- Add-ons that take minutes (teeth brushing, nail grinding, de-shed treatment) carry high contribution per hour. A $12 add-on taking 5 minutes is $144 an hour before commission.
- Retail contribution = price − wholesale cost − card fee − any staff commission. One software vendor puts retail commission at about 5% to 10% and gives no source ([Franpos](https://franpos.com/grooming-salon-commission)).

## How a groomer makes money with this

- Build the per-hour table for your top eight services this week. Raise the price of the bottom two first.
- Before approving any discount, compute contribution after the discount and ask how many extra visits are needed to break even: old contribution ÷ new contribution − 1. For the salon $10 example with staff paid on full price: 33.89 ÷ 24.15 − 1 = 40% more visits needed.
- Owner-operators: write your imputed hourly wage on a sticky note. Any service or client that does not clear it after supplies and travel is one to reprice, reschedule into a dense route day, or release.
- Commission salons: check whether commission is paid on add-ons, on discounted or full price, and before or after card fees. Each choice moves contribution by 1 to 5 points.
