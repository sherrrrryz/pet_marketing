---
title: Revenue Impact of Seasonal and Holiday Campaigns — Worked Model
domain: pet-marketing
type: seasonal-and-holiday-campaigns
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, fundamentals.md, holiday-rush-playbook.md, slow-season-fillers.md, shedding-and-summer.md, pet-holidays-and-awareness-days.md, mistakes.md, ../rebooking-and-retention/revenue-impact.md, ../add-ons-and-upsells/revenue-impact.md, ../grooming-offers/offer-math.md, ../marketing-metrics-and-benchmarks/_overview.md, ../../02-pet-grooming/capacity-scheduling/capacity-math-dogs-per-day.md, ../../02-pet-grooming/unit-economics/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Revenue Impact of Seasonal and Holiday Campaigns — Worked Model

This is a model, not a forecast. No published dataset measures what seasonal campaigns add to a grooming business, so every input is an assumption unless a source is linked. Replace the inputs with your own.

## What is being modelled

Six seasonal levers, each described in another file of this folder:

| # | Lever | Mechanism | Playbook |
|---|---|---|---|
| A | Holiday capacity | Extra hours or days in the six weeks before Christmas | [holiday-rush-playbook.md](holiday-rush-playbook.md) |
| B | Holiday packages | A paid upgrade on holiday-period appointments | Same |
| C | Gift cards | Card sales that bring visits which would not otherwise happen | [../grooming-offers/gift-cards.md](../grooming-offers/gift-cards.md) |
| D | January to February fill | Empty trough slots recovered through pre-booking, bounce-back cards and reactivation | [slow-season-fillers.md](slow-season-fillers.md) |
| E | Shedding-season de-shed | Upgrade attach on double-coated dogs in spring and fall | [shedding-and-summer.md](shedding-and-summer.md) |
| F | Pet-holiday hooks | Themed add-ons on five occasions a year | [pet-holidays-and-awareness-days.md](pet-holidays-and-awareness-days.md) |

Not modelled: the retention value of seating regulars in December, review volume gained in peak, and summer campaigns (too market-dependent). Those are upside.

## Sourced anchors used

- Opening an hour earlier or closing an hour later in peak can add 5 to 10 pets a week for a salon ([Groomer to Groomer, 2017](https://www.groomertogroomer.com/?p=32927)). Used for lever A.
- Almost one in four gift card redeemers at human salons and spas is a new customer ([Zenoti, 2026](https://www.zenoti.com/thecheckin/how-gift-cards-can-fuel-post-holiday-growth-for-salons-spas-medspas-barbershops-and-fitness-studios)). The model counts only half of gift card value as incremental, a deliberately cautious assumption.
- US median advertised full-groom prices are $65.50 for small dogs and $95 for large ([Groomer Locator, December 2026](https://groomerlocator.com/prices/)); giant breeds average $120 ([Bark, 2025, method not stated, via MoeGo](https://www.moego.pet/blog/how-much-is-dog-grooming), as reported in [../../02-pet-grooming/pricing/us-canada-price-benchmarks.md](../../02-pet-grooming/pricing/us-canada-price-benchmarks.md)). The $80 salon ticket sits inside that range. It is below the $85 (and the mobile $115 below the $125) in the [LTV reference](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md) because a seasonal book holds more bath-only and tidy visits. At $85 and $125 the base totals rise to about $10,270 and $7,010.
- A winter trough exists for roughly half of groomers ([The Daily Groomer poll, 2026](https://thedailygroomer.beehiiv.com/p/slow-season-poll-results)). Its depth is my assumption.

## Case 1: Independent salon, two groomers

**Baseline (all assumptions)**

| Input | Value |
|---|---|
| Slots per week | 60 (2 groomers × 6 dogs × 5 days) |
| Working weeks | 50 |
| Average fill across the year | 85% |
| Average ticket | $80 |
| Baseline revenue | 60 × 50 × 0.85 × $80 = **$204,000** |
| Holiday period | 6 weeks at 100% fill = 360 appointments |
| Trough | 6 weeks at 70% fill = 18 empty slots a week = 108 empty slots |

**Lever arithmetic**

| Lever | Conservative | Base | Strong |
|---|---|---|---|
| A. Extra holiday capacity | 4 dogs/wk × 4 wks × $80 = **$1,280** | 8 × 5 × $80 = **$3,200** | 10 × 6 × $85 = **$5,100** |
| B. Holiday package at +$15, attach 10% / 20% / 30% of 360 | 36 × $15 = **$540** | 72 × $15 = **$1,080** | 108 × $15 = **$1,620** |
| C. Gift cards at $75, half counted as incremental | 15 × $75 × 0.5 = **$563** | 40 × $75 × 0.5 = **$1,500** | 80 × $75 × 0.5 = **$3,000** |
| D. Trough slots recovered, 15% / 35% / 55% of 108, at $76 after a $4 credit (5%) | 16 × $76 = $1,216 | 38 × $76 = $2,888 | 59 × $76 = $4,484 |
| D. Less credit used on half of the 252 trough visits that would have happened anyway (126 × $4) | −$504 → **$712** | −$504 → **$2,384** | −$504 → **$3,980** |
| E. De-shed at +$20; 16 weeks × 60 × 85% = 816 visits; 25% double-coated = 204; attach 10% / 20% / 30% | 20 × $20 = **$400** | 41 × $20 = **$820** | 61 × $20 = **$1,220** |
| F. Five hooks a year, 8 / 15 / 25 add-ons each at $12 | 40 × $12 = **$480** | 75 × $12 = **$900** | 125 × $12 = **$1,500** |
| **Total added revenue** | **$3,975** | **$9,884** | **$16,420** |
| As a share of baseline | 1.9% | 4.8% | 8.0% |

**What the owner keeps**

| | Conservative | Base | Strong |
|---|---|---|---|
| Direct costs: bandanas, product, printed cards, signs (assumption) | $250 | $450 | $700 |
| Owner-operators (no commission): revenue less direct costs | $3,725 | $9,434 | $15,720 |
| Employed groomers at 50% commission: half of revenue less direct costs | $1,738 | $4,492 | $7,510 |

Commission structures vary; see [../../02-pet-grooming/staffing-compensation/](../../02-pet-grooming/staffing-compensation/_overview.md).

**Time cost.** About 25 hours a year of planning and execution (assumption): 8 for the holiday plan, 5 for the trough, 4 for two shedding campaigns, 8 for five hooks. At the base case that is roughly $395 of added revenue per hour of marketing time, or about $180 kept if groomers earn 50% commission.

## Case 2: Solo mobile groomer, one van

**Baseline (all assumptions)**

| Input | Value |
|---|---|
| Slots per week | 30 (6 dogs × 5 days) |
| Working weeks | 50 |
| Average fill | 90% |
| Average ticket | $115 |
| Baseline revenue | 30 × 50 × 0.90 × $115 = **$155,250** |
| Holiday period | 6 weeks at 100% = 180 appointments |
| Trough | 6 weeks at 80% fill = 6 empty slots a week = 36 empty slots |

**Lever arithmetic**

| Lever | Conservative | Base | Strong |
|---|---|---|---|
| A. Extra route days in the holiday period | 2 days × 5 dogs × $115 = **$1,150** | 4 × 6 × $115 = **$2,760** | 6 × 6 × $115 = **$4,140** |
| B. Holiday package at +$15, attach 10% / 20% / 30% of 180 | 18 × $15 = **$270** | 36 × $15 = **$540** | 54 × $15 = **$810** |
| C. Gift cards at $115, half counted | 5 × $115 × 0.5 = **$288** | 15 × $115 × 0.5 = **$863** | 30 × $115 × 0.5 = **$1,725** |
| D. Trough slots recovered, 15% / 35% / 55% of 36, at full price with a free upgrade | 5 × $115 = **$575** | 13 × $115 = **$1,495** | 20 × $115 = **$2,300** |
| E. De-shed at +$25; 16 weeks × 30 × 90% = 432 visits; 25% double-coated = 108; attach 10% / 20% / 30% | 11 × $25 = **$275** | 22 × $25 = **$550** | 32 × $25 = **$800** |
| F. Five hooks, 3 / 6 / 10 add-ons each at $12 | 15 × $12 = **$180** | 30 × $12 = **$360** | 50 × $12 = **$600** |
| **Total added revenue** | **$2,738** | **$6,568** | **$10,375** |
| As a share of baseline | 1.8% | 4.2% | 6.7% |

Direct costs (assumption): $150 / $250 / $400 for supplies and cards, plus fuel for the extra route days. A solo owner keeps most of the rest. For mobile, lever A depends on weather and on your body; the strong case means six extra working days in six weeks and is not sustainable for everyone.

## Other business types, in brief

**Home-based solo groomer** (20 slots a week, $90 ticket, capacity capped so lever A is zero; assumptions). Base case: B, 120 holiday appointments × 20% × $15 = $360; C, 10 cards × $90 × 0.5 = $450; D, 18 empty trough slots × 35% ≈ 6 × $90 = $540; E, 16 × 20 × 25% = 80 double-coat visits × 20% = 16 × $20 = $320; F, 5 × 4 × $12 = $240. **Total about $1,910**, on roughly 12 hours of effort. For a capped book, the larger prize is using the holiday priority list to justify standing appointments and a price increase; see [../price-increases-and-communication/_overview.md](../price-increases-and-communication/_overview.md).

**Multi-location.** The salon case scales roughly per location: five similar locations at the base case is about 5 × $9,884 = **$49,420**. Central planning spreads the 25 hours across all sites, so the return on marketing time is higher, and a shared waitlist lets cancellations at one site be filled from another.

## Money you avoid losing

Two mistakes from [mistakes.md](mistakes.md), priced with the salon inputs above:

| Mistake | Arithmetic | Cost |
|---|---|---|
| 15% holiday coupon used by 30% of 360 fully booked appointments | 108 × $12 | **$1,296** given away |
| 30% January sale: 20 extra bookings, 100 regulars also use it (200 January appointments) | 20 × $56 − 100 × $24 | **−$1,280** net |

Avoiding both is worth about $2,576, more than half of the conservative case, with no work at all.

## Sensitivity: which inputs matter most

| Change (salon, base case) | Effect on total |
|---|---|
| Trough is 80% full, not 70% (72 empty slots) | D falls from $2,384 to 25 × $76 − $504 = $1,396; total −$988 |
| Bounce-back credit is $8, not $4 | D falls to 38 × $72 − 126 × $8 = $1,728; total −$656. In the conservative case D is only $144 |
| No extra holiday hours | Total −$3,200 |
| Holiday package priced at $25, same 20% attach | B rises to $1,800; total +$720 |
| Double-coated share is 40% of visits | E rises to 65 × $20 = $1,300; total +$480 |
| All gift card value counted as incremental | C doubles; total +$1,500 |

The two largest levers are holiday capacity and the trough fill. Both are decided by what you do between August and December.

## How to measure your own result

1. Tag every campaign booking and add-on in your software.
2. Compare the same six weeks year over year: appointments, revenue per appointment, percent of trough slots filled on December 31.
3. Count bounce-back cards handed out and redeemed, and gift cards sold and redeemed by new clients.
4. Record hours spent. Drop any campaign that returns less than your hourly grooming rate.

KPI definitions are in [../marketing-metrics-and-benchmarks/_overview.md](../marketing-metrics-and-benchmarks/_overview.md).

## How a groomer makes money with this

- Put your own slots, fill rate and ticket into the tables above; the structure holds even if every number changes.
- Start with the two biggest levers: decide holiday hours by August, and hand out bounce-back cards from November 15.
- Add a +$15 holiday package and a +$20 de-shed upgrade to online booking; together they are worth about $1,900 a year to the base-case salon for almost no time.
- Sell gift cards from Small Business Saturday; even counted at half value they add $1,500 in the base case and land in the slow months.
- Cancel peak discounts and blanket January sales first. That saving is immediate.
- Expect 2% to 8% of annual revenue from seasonal work, not a transformation. The larger gains come from rebooking and pricing; see [../rebooking-and-retention/revenue-impact.md](../rebooking-and-retention/revenue-impact.md).
