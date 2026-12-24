---
title: Grooming Offers - Revenue Impact Model
domain: pet-marketing
type: grooming-offers
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [offer-math.md, new-client-offers.md, puppy-packages.md, gift-cards.md, rebooking-incentives.md, discount-discipline.md, ../marketing-metrics-and-benchmarks/_overview.md, ../rebooking-and-retention/_overview.md, ../../01-marketing/customer-lifetime-value-unit-economics/, ../../02-pet-grooming/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Grooming Offers - Revenue Impact Model

A worked dollar model of what restructuring offers is worth in one year, for a two-groomer commission salon and a solo mobile groomer, with a shorter note on home-based and multi-location businesses. All inputs are stated so you can replace them with your own. This is a planning model, not a forecast.

## Baseline assumptions

| Input | Salon (2 groomers, commission) | Mobile (solo owner-operator) | Basis |
|---|---|---|---|
| Grooms per year | 3,500 (14 a day, 5 days, 50 weeks) | 1,440 (6 a day, 5 days, 48 weeks) | Unsourced estimate |
| Average ticket | $80 | $115 | Salon between the US median advertised prices of $65.50 small and $95 large ([Groomer Locator, December 2026](https://groomerlocator.com/prices/)); mobile inside starting prices of $89-$130+ ([MoeGo](https://www.moego.pet/blog/how-much-is-dog-grooming), no source named) |
| Annual grooming revenue | $280,000 | $165,600 | Arithmetic |
| Active clients (6 visits a year each) | About 580 | 240 | Unsourced estimate |
| New clients per year | 180 | 60 | Unsourced estimate |
| Contribution margin on an extra groom | 40% | 85% | Derived in [offer-math.md](offer-math.md); commission range from [Franpos, 2026](https://franpos.com/grooming-salon-commission) |
| Baseline first-to-second-visit conversion | 45% | 45% | Human-salon average, [Boulevard via Salon Today, 2023](https://www.salontoday.com/1088748/boulevard-report-reveals-top-performing-salons-retain-56-more-first-time-visitor); proxy, not grooming data |
| Further visits in year one by a retained new client | 5 | 5 | Unsourced estimate |

These inputs differ from the shared reference in [ltv-and-cac-worked-examples.md](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md) ($85 salon and $125 mobile tickets, 45% salon margin, 55% and 65% second-visit rates): this model starts from a shop that has not yet fixed its offers, so it uses the unimproved 45% conversion, a 50% commission and slightly lower tickets. Its results are therefore a little conservative.

"Contribution" below means revenue minus the variable cost of the extra grooms and the cost of the offer. It assumes open slots exist. See the capacity check at the end.

## Lever 1: move the new-client reward to the second visit

Change: a $4-cost upgrade given on visit two when booked at first checkout, plus a written guarantee ([new-client-offers.md](new-client-offers.md)).

Arithmetic (salon, base case): conversion rises from 45% to 55%. Extra regulars = 180 x 10% = 18. Revenue = 18 x 5 visits x $80 = $7,200. Contribution = $7,200 x 40% = $2,880. Offer cost = 180 x 55% returners x $4 = $396. Net = $2,484.

| Case | Conversion | Salon revenue | Salon net contribution | Mobile revenue | Mobile net contribution |
|---|---|---|---|---|---|
| Conservative | 50% | $3,600 | $1,080 | $1,725 | $1,346 |
| Base | 55% | $7,200 | $2,484 | $3,450 | $2,801 |
| Strong | 65% | $14,400 | $5,292 | $6,900 | $5,709 |

Mobile arithmetic (base): 60 x 10% = 6 regulars x 5 x $115 = $3,450; x 85% = $2,933; less 33 returners x $4 = $132; net $2,801. The strong case is still below the 70% top-performer level in the Boulevard data.

## Lever 2: three-visit puppy package

Change: sell a prepaid puppy package ([puppy-packages.md](puppy-packages.md)).

Per-package incremental revenue, salon:
- With package: $150 + 70% x (6 adult visits x $90 = $540) = $528.
- Without package (one $60 puppy visit, 45% become regulars): $60 + 45% x $540 = $303.
- Incremental: **$225**, contribution at 40% = $90.

Mobile: package $255 + 70% x (6 x $115 = $690) = $738, versus $85 + 45% x $690 = $395.50. Incremental **$342.50**, contribution at 85% = about $291.

The 70% graduate-conversion figure is an unsourced planning assumption; track your own.

| Case | Packages (salon / mobile) | Salon revenue | Salon contribution | Mobile revenue | Mobile contribution |
|---|---|---|---|---|---|
| Conservative | 12 / 4 | $2,700 | $1,080 | $1,370 | $1,164 |
| Base | 30 / 10 | $6,750 | $2,700 | $3,425 | $2,911 |
| Strong | 60 / 20 | $13,500 | $5,400 | $6,850 | $5,823 |

This counts year one only. A coated-breed dog that stays is worth about $540-$690 a year for a decade.

## Lever 3: gift cards

Change: holiday and Mother's Day gift card pushes ([gift-cards.md](gift-cards.md)).

Inputs: 24% of cards redeemed by new customers ([Zenoti, 2025](https://www.zenoti.com/thecheckin/beauty-wellness-industry-statistics-2025), human salons); 42% of users spend more than the card value ([Fiserv, Q4 2025](https://www.fiserv.com/en/insights/articles-and-blogs/gift-cards-emerge-as-powerful-budgeting-tools-in-2025.html)); average overspend of $15 and average card of $75 salon / $115 mobile (unsourced estimates). Cards bought for existing clients are treated as pulled-forward cash, not new revenue. No breakage is counted and no bonus-card cost is included.

Arithmetic (salon, base): $4,000 face = about 53 cards. New-customer visits: 24% x $4,000 = $960. Overspend: 42% x 53.3 x $15 = $336. New recipients who become regulars: 12.8 x 45% = 5.76 x $400 = $2,304. Total incremental revenue $3,600; contribution at 40% = $1,440.

| Case | Face value sold (salon / mobile) | Salon incremental revenue | Salon contribution | Mobile incremental revenue | Mobile contribution |
|---|---|---|---|---|---|
| Conservative | $1,500 / $800 | $1,350 | $540 | $668 | $568 |
| Base | $4,000 / $2,000 | $3,600 | $1,440 | $1,670 | $1,419 |
| Strong | $9,000 / $5,000 | $8,100 | $3,240 | $4,174 | $3,548 |

If you add a free add-on card (up to $15) per $100 sold, with 60% redeemed, subtract about 5% of the face value sold under the promotion ([sum](gift-cards.md#bonus-card-promotions)).

## Lever 4: non-cash rebooking incentives

Change: replace any cash rebooking discount with access incentives, a streak reward and a monthly drawing ([rebooking-incentives.md](rebooking-incentives.md)). Program cost: $900 a year salon, $400 mobile (drawing prizes and streak upgrades; unsourced estimate).

Arithmetic (salon, base): average visits per active client rise from 6.0 to 6.4. Extra grooms = 580 x 0.4 = 232. Revenue = 232 x $80 = $18,560. Contribution = $7,424 - $900 = $6,524.

| Case | Lift in visits per client per year | Salon revenue | Salon net contribution | Mobile revenue | Mobile net contribution |
|---|---|---|---|---|---|
| Conservative | +0.2 | $9,280 | $2,812 | $5,520 | $4,292 |
| Base | +0.4 | $18,560 | $6,524 | $11,040 | $8,984 |
| Strong | +0.8 | $37,120 | $13,948 | $22,080 | $18,368 |

For scale: moving a client from an eight-week to a six-week cycle is +2.2 visits a year, so +0.4 on average means roughly one client in five tightening their cycle. Much of this lever overlaps with [rebooking-and-retention](../rebooking-and-retention/_overview.md); do not add the two models together.

Counter-example: the same salon paying $5 off on 1,750 prebooked visits spends $8,750, turning the conservative and base cases negative ($3,712 - $8,750 and $7,424 - $8,750).

## Lever 5: discount discipline

Change: quarterly audit, reason codes, cut blanket discounts ([discount-discipline.md](discount-discipline.md)). No extra capacity needed.

| Case | Discount rate recovered | Salon revenue recovered | Salon owner keeps* | Mobile revenue recovered (owner keeps all) |
|---|---|---|---|---|
| Conservative | 1 point | $2,800 | $1,288 | $1,656 |
| Base | 2 points | $5,600 | $2,576 | $3,312 |
| Strong | 3 points | $8,400 | $3,864 | $4,968 |

*Assumes groomers are paid 50% commission plus payroll tax on the collected price, so the owner keeps about 46% of recovered discounts and the groomers get the rest as a raise. If commission is paid on list price, the owner keeps 100%.

## Totals

| | Salon added revenue | Salon added contribution | Mobile added revenue | Mobile added contribution |
|---|---|---|---|---|
| Conservative | $19,730 | $6,800 | $10,939 | $9,026 |
| Base | $41,710 | $15,724 | $22,897 | $19,427 |
| Strong | $81,520 | $31,744 | $44,972 | $38,416 |
| As % of baseline revenue | 7% / 15% / 29% | | 7% / 14% / 27% | |

Reading the result:

- The mobile groomer's contribution is larger than the salon's despite half the revenue, because there is no commission line. That also means the solo operator has the least spare time to deliver it.
- Levers 4 and 1 carry most of the value and both are retention effects. The pure "offer" levers (puppy, gift cards) are smaller in year one but compound, because they add clients who stay for years.
- Lever 5 is the only one that needs no extra capacity and no marketing.

## Capacity check

| Case | Extra grooms needed, salon | % of 3,500 | Extra grooms needed, mobile | % of 1,440 |
|---|---|---|---|---|
| Conservative | About 210 | 6% | About 80 | 6% |
| Base | About 450 | 13% | About 170 | 12% |
| Strong | About 915 | 26% | About 350 | 24% |

(Extra grooms = added revenue excluding lever 5, divided by average ticket; a slight overstatement because gift card overspend is not extra grooms.) The strong case needs a part-time groomer or bather in the salon and is not physically available to a solo mobile groomer already doing six dogs a day. **If you do not have the slots, take the value as price instead of volume:** the same demand pressure supports a price increase, and a 5% increase on $165,600 is $8,280 with no extra dogs ([price-increases-and-communication](../price-increases-and-communication/_overview.md)).

## Other business types

**Home-based solo** (assume 960 grooms a year at $85 = $81,600, about 160 clients, 85% margin; unsourced estimates). Capacity is the hard limit, so the usable levers are puppy packages to choose the clients you want (6 packages a year at about $225-$340 incremental each: $1,350-$2,040), a small gift card program ($1,000 face: about $850 incremental revenue by the salon formula at an $85 ticket), and discount discipline (2 points = $1,632). Total: roughly $3,800 to $4,500 a year in added revenue or recovered discounts, most of it profit. Beyond that, raise prices.

**Multi-location** (per location, treat as the salon model). Two differences: offers can be tested in one store against another before rollout, and discount leakage is usually larger because more people can override prices. Five locations at the salon base case is about $78,600 in added contribution a year; the audit in lever 5 alone is about $12,900 across five stores at 2 points.

## What this model does not include

- Year two and later value of retained clients (it understates puppy packages and gift cards).
- Add-on and retail revenue from the extra clients ([add-ons-and-upsells](../add-ons-and-upsells/_overview.md)).
- Tips, which matter for groomer retention.
- The cost of owner or staff time to run the programs.
- Any overlap between levers 1 and 4 (a new client who prebooks is counted in lever 1 only if you exclude first-year new clients from lever 4's base; the overlap is small, under 10% of lever 4).

## How a groomer makes money with this

1. Replace the baseline table with your own five numbers: grooms per year, average ticket, active clients, new clients per year, contribution margin.
2. Start with lever 5 (no capacity needed), then lever 1, then lever 4. Add puppy packages and gift cards within the quarter.
3. Set the conservative case as the target for the first 90 days: for the example salon that is about $1,700 of added contribution per quarter, for the mobile groomer about $2,250.
4. Re-measure second-visit conversion, visits per client and discount rate every quarter; move to the base-case targets only when the conservative ones are met.
5. When the capacity check says you are out of slots, stop adding offers and raise prices.
