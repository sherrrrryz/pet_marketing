---
title: Offer Math
domain: pet-marketing
type: grooming-offers
angle: offer-math
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [fundamentals.md, discount-discipline.md, revenue-impact.md, new-client-offers.md, bundles-and-packages.md, ../marketing-metrics-and-benchmarks/_overview.md, ../../01-marketing/customer-lifetime-value-unit-economics/, ../../01-marketing/offers-pricing-psychology/frameworks.md, ../../02-pet-grooming/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Offer Math

Every other file in this folder points here for arithmetic. General CLV and CAC theory lives in [01-marketing customer lifetime value](../../01-marketing/customer-lifetime-value-unit-economics/); full grooming P&L models belong in [02-pet-grooming unit economics](../../02-pet-grooming/_taxonomy.md). This file is only the math needed to judge an offer.

## Step 1: know your contribution per groom

Contribution = price minus the costs that exist only because that dog was groomed.

### Commission salon (example)

| Line | Amount | Basis |
|---|---|---|
| Average full groom | $80.00 | Assumption, between the $65.50 small and $95 large US median advertised prices ([Groomer Locator, December 2026](https://groomerlocator.com/prices/)) |
| Groomer commission 50% | -$40.00 | 40-60% is the typical range per [Franpos, 2026](https://franpos.com/grooming-salon-commission) |
| Employer payroll tax about 7.65% of pay | -$3.06 | Rate used in the Franpos worked example |
| Shampoo, blades, laundry, bandana | -$3.00 | Unsourced estimate |
| Card processing about 3% | -$2.40 | Unsourced estimate |
| **Contribution** | **$31.54 (39%)** | |

Rent, software, insurance and the owner's pay come out of that $31.54.

### Solo owner-operator (mobile or home-based)

There is no commission line, so the cash contribution of one more dog in an otherwise empty slot is high: on a $115 mobile groom (MoeGo lists mobile starting prices of about $89 to $130+), subtract about $6 fuel, $4 supplies and $3.45 card fee for roughly **$101 (88%)**. This folder uses 85% to be cautious. The catch: a solo groomer's slots are few, so the real constraint is time. When the day is full, the cost of a discounted dog is the full-price dog it displaced.

## Step 2: the break-even volume table

To earn the same total contribution after a discount, volume must rise by:

**required increase = discount % / (contribution margin % - discount %)**

(Derivation: contribution per unit falls from m to m - d as a share of list price, so units must rise by m / (m - d) - 1.) This assumes the groomer is paid on list price, so the whole discount comes out of the owner's share.

| Discount | Commission salon, 40% margin | Solo operator, 85% margin |
|---|---|---|
| 5% | +14% | +6% |
| 10% | +33% | +13% |
| 15% | +60% | +21% |
| 20% | +100% | +31% |
| 25% | +167% | +42% |
| 30% | +300% | +55% |
| 40% | No contribution left on any groom | +89% |

Reading the table: a commission salon that runs 20% off must groom twice as many dogs under the offer as it would have groomed without it, just to stand still. A solo operator can afford deeper discounts in cash terms but has no spare hours to do 31% more dogs.

If the groomer is paid on the discounted price instead, the groomer absorbs about half the discount. For a salon at 50% commission, the owner's break-even increases are roughly: 10% off needs +12%, 20% off needs +28% (the owner's contribution on an $80 groom falls from $31.54 to $28.09 at 10% off and $24.63 at 20% off). The groomer's pay per dog falls by the same percentage as the discount, which is a retention risk of its own.

## Step 3: cost per retained client

A new-client offer is worth running if it buys a regular for less than that regular is worth.

**Cost per retained client = offer cost per redemption / share of redeemers who become regulars**

**First-year value of a retained client = further visits in year one x ticket x contribution margin**

Example values: a retained client makes 5 more visits in the first year at $80. Revenue $400; contribution at 39-40% is about $160 for a commission salon, and 5 x $115 x 85% = about $489 for a solo mobile groomer. (Six visits a year is an assumption; a dog on a strict six-week cycle comes 8.7 times.)

| Offer | Cost per redemption | Assumed share who become regulars | Cost per retained client | Verdict vs $160 |
|---|---|---|---|---|
| Free add-on at first visit | $4 | 45% | $9 | Excellent |
| $20 off first groom | $20 | 45% | $44 | Fine, if slots were empty |
| $20 off, but the offer attracts deal seekers | $20 | 25% | $80 | Marginal |
| Second-visit upgrade (paid only to returners) | $4 | 100% of those paid | $4 per returner | Excellent |
| 50% daily-deal voucher (below) | $58 lost contribution | 20% | $288 | Loses money |

The 45% figure is the average first-to-second-visit conversion in Boulevard's 2023 human-salon dataset; top salons reach 70% ([Salon Today](https://www.salontoday.com/1088748/boulevard-report-reveals-top-performing-salons-retain-56-more-first-time-visitor)). The 20% figure is the share of daily-deal users who returned at full price in Rice University's 2011 study ([release](https://phys.org/news/2011-06-tough-daily-sites.pdf)). Neither is grooming-specific. Use your own cohort numbers as soon as you have them.

## Step 4: the daily-deal case in full

Assume an $80 groom sold as a $40 voucher, with the platform keeping half of the voucher price. Half is a pessimistic illustration: Groupon says its share is negotiated, calls the "Groupon takes half" claim a myth, and uses 20%, 30% and 40% in its own examples ([Groupon Merchant](https://www.groupon.com/merchant/pricing)). At 30% you receive $28.00 and the cash result below becomes -$18.06 a dog, still a loss. Put your actual quote in.

| Line | Per voucher groom |
|---|---|
| Cash received | $20.00 |
| Groomer commission on list price + payroll tax | -$43.06 |
| Supplies | -$3.00 |
| **Cash result** | **-$26.06** |
| Contribution given up versus a full-price groom ($31.54) | $57.60 |

For 100 vouchers: $2,606 out of pocket and 100 slots used. If 20% return at full price, that is 20 regulars at a cash cost of $130 each, or $288 each if those slots could have been sold at full price. Against about $160 of first-year contribution per regular, the deal roughly breaks even in year one in the best case (empty slots) and loses heavily in the worst. In the Rice Groupon survey, businesses in the unprofitable third saw only about 15% of deal customers return ([MIT Technology Review, 2010](https://www.technologyreview.com/2010/10/25/199737/social-coupons-good-for-business/amp/)); at 15% the cash cost per regular is $174.

## Step 5: frequency offers

A frequency offer (bundle, bath pack, rebooking reward) pays when:

**extra visits x contribution per visit > discount or reward given on all visits, including the ones that would have happened anyway**

Example: 200 clients average 6 visits a year at $80. You offer $5 off every prebooked visit and 60% of visits qualify.

- Cost: 200 x 6 x 60% x $5 = $3,600.
- Break-even extra visits: $3,600 / $31.54 = 114 visits, a 9.5% rise in frequency (6.0 to 6.57 visits a year).

If your realistic lift is 0.3 visits a year, the offer loses money. A zero-cost access incentive with the same lift earns 200 x 0.3 x $31.54 = $1,892. See [rebooking-incentives.md](rebooking-incentives.md).

## Step 6: dollars or percent?

Use the Rule of 100 described by Jonah Berger: below $100, a percentage usually looks larger; above $100, the dollar figure does ([Berger](https://jonahberger.com/fuzzy-math-what-makes-something-seem-like-a-good-deal/)).

| Offer | Say it as | Not as |
|---|---|---|
| $12 off a $60 bath | "20% off" | "$12 off" |
| $25 off a $175 puppy package | "Save $25" | "14% off" |
| A $15 add-on with a $100 gift card | "Free add-on, worth $15" | "15% bonus" |

Fixed-dollar offers have one more advantage: they do not grow when the ticket grows. "$10 off" costs $10 on a $60 bath and on a $140 doodle groom; "15% off" costs $9 and $21.

## The five-line offer calculator

Fill this in before any offer goes public.

| Line | Your number |
|---|---|
| 1. Cost per redemption (discount + product + extra labor + platform fee) | $ |
| 2. Expected redemptions | |
| 3. Share of redemptions that would have bought anyway at full price | % |
| 4. Share of the truly new or extra buyers who become regulars | % |
| 5. First-year contribution of a regular | $ |

**Net value = (line 2 x (1 - line 3) x line 4 x line 5) + contribution from the extra first visits - (line 1 x line 2)**

Worked example, winter weekday offer of a free $15 de-shed upgrade (cost $4) for new clients, commission salon, groomer paid on list price:

- Redemptions: 40. Would have come anyway: 25%. So 30 truly extra.
- Regulars from the 30: 45% = 13.5. Value: 13.5 x $160 = $2,160.
- First-visit contribution on 30 extra grooms: 30 x $31.54 = $946.
- Cost: 40 x $4 = $160.
- **Net: about $2,946.**

Same offer as "$20 off": cost 40 x $20 = $800; net about $2,306. As a 50% voucher through a deal site, using the retention and cost figures above, the result is negative.

## Sanity checks

- If line 3 is above 50%, you are mostly discounting existing demand. Narrow the audience or the time window.
- If an offer open to existing clients needs more than a 30% volume lift to break even (table above), do not run it in a commission salon.
- Capacity: confirm you have the slots. Extra demand with no slots creates a waitlist, which is a pricing signal, not an offer success.
- Sales tax: whether grooming and discounts are taxable varies by state and province: check locally.

## How a groomer makes money with this

1. Calculate your own contribution per groom today; it takes five numbers.
2. Tape the break-even table next to the desk. Nobody approves a discount without looking at it.
3. Run the five-line calculator on your current new-client offer; if cost per retained client is above half of first-year contribution, restructure it.
4. Switch percentage discounts on high-ticket grooms to fixed dollars.
5. Decline any deal-site proposal unless the arithmetic in Step 4, with your real numbers, shows a positive cash result per dog.
