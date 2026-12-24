---
title: Revenue Impact of Route-Density Marketing — Worked Dollar Model
domain: pet-marketing
type: mobile-route-density-marketing
angle: revenue-impact
applies_to: [mobile, multi-location]
revenue_lever: capacity
related: [route-density-economics.md, metrics.md, waitlists-and-premium-pricing.md, hyperlocal-targeting.md, ../marketing-budget-and-channel-mix/_overview.md, ../price-increases-and-communication/revenue-impact.md, ../referral-programs/revenue-impact.md, ../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md, ../../02-pet-grooming/unit-economics/levers-ranked-by-profit-impact.md, ../../02-pet-grooming/staffing-compensation/_overview.md, ../../01-marketing/customer-lifetime-value-unit-economics/worked-models.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Revenue Impact: Worked Model

This is a model, not a forecast. Inputs marked "mine" are assumptions; replace them with your own numbers from the audit in [metrics.md](metrics.md). The full van P&L is in [`../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md`](../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md).

## The three levers

| Lever | Mechanism | Where it is explained |
|---|---|---|
| A. More stops per day | Zone days plus in-zone acquisition cut drive time; freed minutes become stops | [zone-days.md](zone-days.md), [hyperlocal-targeting.md](hyperlocal-targeting.md) |
| B. Higher price per stop | Zone waitlists support a higher new-client rate, a general increase, and out-of-zone and priority fees | [waitlists-and-premium-pricing.md](waitlists-and-premium-pricing.md) |
| C. Fewer miles | Shorter routes | [route-density-economics.md](route-density-economics.md) |

External anchors for plausibility:

- A fleet reported +0.8 appointments per groomer per day (5.2 to 6.0) when drive time per leg fell from 25 to 12 minutes ([Upper customer story](https://www.upperinc.com/success-stories/paws-and-suds/); vendor-published and self-reported).
- Franchise vans span a wide range: Zoomin Groomin's 2025 bottom, middle and top thirds averaged $109,364, $171,729 and $232,998 per van ([1851 Franchise summary of the 2026 FDD](https://1851franchise.com/zoomin-groomin-franchise-costs-fees-profit-data-2732889)).
- Mobile typically prices 20% to 30% above salon per [MoeGo / Paragon](https://www.moego.pet/blog/paragon-guide). Mobile groomers reported $107 a pet in a 2023 survey ([card](../../08-industry-data/trade-surveys/wagntails-mobile-economic-impact-survey-2023.md)); MoeGo's 2026 guide shows $89 to $130+ ([MoeGo](https://www.moego.pet/blog/how-much-is-dog-grooming)). The $125 and $120 tickets below are planning assumptions toward the upper end.

## Case 1: solo owner-operator van

### Baseline (assumptions mine)

| Input | Value |
|---|---|
| Working days | 240 |
| Stops per day | 5.0 (stop 75 min, legs about 27 min, 510 route minutes) |
| Average ticket | $125 |
| Annual revenue | 240 x 5.0 x $125 = **$150,000** |
| Active clients | about 150 (1,200 visits / 8 per year) |
| Variable cost of an added groom | 10% (products about 4% to 8% of revenue per [Beancount](https://beancount.io/blog/2026/06/01/mobile-pet-grooming-business-bookkeeping-van-route-per-stop-revenue-section-179-care-custody-control-bite-liability-add-on-services-pet-per-day-kpi-guide), plus card fees; rounding mine) |
| Mileage value | $0.76 per mile, the IRS business rate from July 1, 2026 ([Journal of Accountancy](https://www.journalofaccountancy.com/news/2026/jul/irs-raises-standard-mileage-rates-for-remainder-of-2026/)); it was $0.725 for January to June |

### Scenario inputs

| | Conservative | Base | Strong |
|---|---|---|---|
| Legs fall from 27 min to | 21 min | 16 min | 11.5 min |
| Stops per day (510 / (75 + leg)) | 5.3 | 5.6 | 5.9 |
| Added stops per day | 0.3 | 0.6 | 0.9 |
| Blended price lift (new-client rate, general increase, fees) | 3% | 6% | 10% |
| Miles cut per day | 10 | 15 | 25 |
| Clients lost in the zone move | 5% (8) | 7.5% (11) | 10% (15) |

### Arithmetic

**Lever A, stops.** Added revenue = added stops x $125 x 240; contribution at 90%.

| | Conservative | Base | Strong |
|---|---|---|---|
| Added revenue | 0.3 x 125 x 240 = $9,000 | $18,000 | $27,000 |
| Contribution (90%) | $8,100 | $16,200 | $24,300 |

**Lever B, price.** Applied to revenue after lever A; 97% kept after card fees.

| | Conservative | Base | Strong |
|---|---|---|---|
| Revenue after A | $159,000 | $168,000 | $177,000 |
| Price lift | 3% = $4,770 | 6% = $10,080 | 10% = $17,700 |
| Kept (97%) | $4,627 | $9,778 | $17,169 |

**Lever C, miles.** Miles x 240 x $0.76.

| | Conservative | Base | Strong |
|---|---|---|---|
| Saving | $1,824 | $2,736 | $4,560 |

**Marketing cost** (unit costs from [hyperlocal-targeting.md](hyperlocal-targeting.md) and [neighbor-and-street-offers.md](neighbor-and-street-offers.md)).

| | Conservative | Base | Strong |
|---|---|---|---|
| Door hangers at $75 a week | 12 wk = $900 | 18 wk = $1,350 | 24 wk = $1,800 |
| Neighbor credits at $50 | 6 = $300 | 12 = $600 | 20 = $1,000 |
| 1-mile Meta ads at $35 a week | 12 wk = $420 | 18 wk = $630 | 24 wk = $840 |
| EDDM at $246 a drop | none | none | 3 = $738 |
| Total | $1,620 | $2,580 | $4,378 |

New clients required: added visits / 8 per year, plus replacements for those lost. Base: (0.6 x 240) / 8 = 18, plus 11 replaced = 29 new in-zone clients in the year, a little over one every two weeks. These must be clients who stay. If about a third never return, the base case needs about 45 first visits, but 18 weeks of hangers (about 1.25 a week) plus 12 introductions bring about 35 before any from ads. The strong case needs 27 + 15 = 42 who stay, or about 65 first visits. **So plan on the conservative case,** which needs 17 who stay, about 26 first visits. The dollar cost leaves out your time: hanging 20 at each of 25 stops takes about 4 hours a week, or 75 hours over the base case's 18 weeks. The [twelve-month plan](../twelve-month-marketing-plans/mobile-plan.md) uses half that volume.

**One-time transition cost.** Lost clients are assumed replaced within a quarter, so each costs about two visits: clients x 2 x $125 x 90%.

| | Conservative | Base | Strong |
|---|---|---|---|
| Transition loss | 8 x 2 x 125 x 0.9 = $1,800 | $2,475 | $3,375 |

### Result

| | Conservative | Base | Strong |
|---|---|---|---|
| A + B + C | $14,551 | $28,714 | $46,029 |
| Less marketing | -$1,620 | -$2,580 | -$4,378 |
| **Run-rate gain per year** | **$12,931** | **$26,134** | **$41,651** |
| Less one-time transition | -$1,800 | -$2,475 | -$3,375 |
| **Year-one gain** | **$11,131** | **$23,659** | **$38,276** |
| New annual revenue | $163,770 | $178,080 | $194,700 |
| Return on marketing spend (A+B+C / spend) | 9.0x | 11.1x | 10.5x |

Sanity check: the strong case lands at $194,700 of revenue, inside the range of the middle-to-top franchise vans above. The gain is almost all owner income, because the van, insurance and loan do not change.

### Sensitivity (solo van)

| Change | Annual contribution |
|---|---|
| +0.1 stops per day | 0.1 x 125 x 240 x 0.9 = $2,700 |
| +1% price | $150,000 x 1% x 0.97 = $1,455 |
| -5 miles per day | 5 x 240 x 0.76 = $912 |
| One more neighbor client (first year) | about $1,003 if they stay a year ([route-density-economics.md](route-density-economics.md)) |

**At a $107 ticket** (what groomers reported in 2023), the run-rate gain is $11,098, $22,393 and $35,679 on a $128,400 baseline: about 14% lower in each case, and the ranking of levers does not change.

The 90% margin and 8 visits a year differ from the [LTV reference](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md) (85%, 7 visits) because this model values an extra groom on a van already running and clients on a fixed 6 to 7 week route. At 85%, base lever A falls from $16,200 to $15,300.

If the owner prefers time to money, the base case can be taken instead as the same $150,000 in about 215 working days (150,000 / (5.6 x 125) = 214.3), about five weeks off.

## Case 2: three-van fleet with employed groomers

### Baseline (assumptions mine)

| Input | Value |
|---|---|
| Vans | 3 |
| Days per van | 250 |
| Stops per van-day | 5.2 (the pre-optimisation figure in the [Upper](https://www.upperinc.com/success-stories/paws-and-suds/) case) |
| Average ticket | $120 |
| Annual revenue | 3 x 250 x 5.2 x $120 = **$468,000** |
| Groomer commission | 45% of service revenue (unsourced estimate; see [`staffing-compensation`](../../02-pet-grooming/staffing-compensation/_overview.md)) |
| Owner's contribution on an added groom | 45% (after commission and 10% variable cost) |
| Owner's share of a price rise | 52% (after commission and 3% card fees) |
| Active clients | about 490 |

### Scenarios

| | Conservative | Base | Strong |
|---|---|---|---|
| Added stops per van-day | 0.3 | 0.6 | 0.8 |
| Added revenue (x 120 x 250 x 3) | $27,000 | $54,000 | $72,000 |
| Owner contribution (45%) | $12,150 | $24,300 | $32,400 |
| Revenue after A | $495,000 | $522,000 | $540,000 |
| Price lift | 2% = $9,900 | 4% = $20,880 | 7% = $37,800 |
| Owner share (52%) | $5,148 | $10,858 | $19,656 |
| Miles cut per van-day | 10 | 15 | 20 |
| Mileage saving (x 250 x 3 x 0.76) | $5,700 | $8,550 | $11,400 |
| Marketing spend (hangers, credits, ads, EDDM, community days; mine) | -$4,000 | -$6,500 | -$9,000 |
| **Run-rate owner gain per year** | **$18,998** | **$37,208** | **$54,456** |
| Clients lost in zone move | 5% (24) | 7.5% (37) | 10% (49) |
| One-time transition (clients x 2 x $120 x 45%) | -$2,592 | -$3,996 | -$5,292 |
| **Year-one owner gain** | **$16,406** | **$33,212** | **$49,164** |
| New annual revenue | $504,900 | $542,880 | $577,800 |

**Not in the table:** the employer's 7.65% payroll tax ([basis](../../02-pet-grooming/unit-economics/salon-pnl-model.md)) on the added commission, about $2,600 a year in the base case, and any workers' compensation or overtime.

Two further effects that are real but not in the totals:

- **Groomer pay rises without a raise.** In the base case commissioned groomers share 45% of ($54,000 + $20,880) = $33,696, about $11,200 each per year. That is a retention and recruiting advantage; see [`../employer-brand-and-groomer-recruiting/_overview.md`](../employer-brand-and-groomer-recruiting/_overview.md).
- **A fourth van is deferred or better seeded.** Base-case added capacity equals 0.6 x 3 = 1.8 stops a day, about a third of a van, with no new vehicle. When van four does come, zone waitlists give it a dense starting book ([waitlists-and-premium-pricing.md](waitlists-and-premium-pricing.md)).

A franchisee would also pay royalty and ad-fund contributions on the added revenue; at Zoomin Groomin those are 8% and 2% of gross ([1851 Franchise](https://1851franchise.com/zoomin-groomin-franchise-costs-fees-profit-data-2732889)), which would cut the owner contribution on lever A from 45% to about 35%.

## What makes the model fail

| Risk | Effect | Guard |
|---|---|---|
| Freed minutes are not refilled | Lever A is zero; you only get a shorter day | Do not start the zone move until in-zone marketing is producing a client every week or two |
| More clients leave than assumed | Transition loss doubles | Move at rebooking, offer the flex day, keep an exceptions list ([zone-days.md](zone-days.md)) |
| Local demand is thin | Hangers and ads return under 0.5% | Score zones first ([hyperlocal-targeting.md](hyperlocal-targeting.md)); only 4% of US pet owners use mobile groomers ([GlobalPETS, 2026](https://globalpetindustry.com/article/brushing-up-on-grooming-data/)) and APPA reported mobile grooming spend fell in 2025 ([APPA](https://americanpetproducts.org/news/americas-dog-owners-are-becoming-smarter-spenders)) |
| Groomer cannot physically do the extra dog | Burnout, quality drops | Take part of the gain as a shorter day; six a day is a commonly cited steady state and eight is unusual ([Beancount](https://beancount.io/blog/2026/06/01/mobile-pet-grooming-business-bookkeeping-van-route-per-stop-revenue-section-179-care-custody-control-bite-liability-add-on-services-pet-per-day-kpi-guide)) |
| Price lift meets resistance | Lever B at the conservative level | Raise new-client rates first; they have no old price |

## Canada

The structure is identical; use local ticket levels and the CRA per-kilometre rate (figures in the [operations file](../../02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md)). Winter adds drive time per leg, which raises the value of density. A slightly higher share of Canadian owners (6%) report using mobile groomers ([GlobalPETS, 2026](https://globalpetindustry.com/article/brushing-up-on-grooming-data/)).

## How a groomer makes money with this

1. Put your own numbers into the baseline table: days, stops per day, ticket. Multiply out annual revenue.
2. Use the sensitivity table to set a target: each +0.1 stops a day is about $2,700 a year for a solo van; each 1% of price about $1,455.
3. Budget marketing at the conservative level (about $1,600 solo, about $4,000 for three vans), inside one zone at a time. Go higher only after stops per day have risen (step 5).
4. Sequence with open slots: zone days and in-zone marketing first (lever A), pricing second once a zone has a waitlist (lever B). If the van is already full, reverse it: raise prices first and refill from the waitlist, with no hangers or ads ([full-van plan](../twelve-month-marketing-plans/mobile-plan.md#if-the-van-is-already-full-and-you-are-worn-out)). Fuel savings arrive on their own.
5. Re-measure after two grooming cycles (about 12 weeks). If stops per day have not moved by at least 0.2, the freed minutes are not being refilled: increase the neighbor asks, which are free until they work, and stop any paid channel that has brought no client.
