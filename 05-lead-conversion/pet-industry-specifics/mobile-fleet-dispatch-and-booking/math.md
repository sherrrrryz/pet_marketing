---
title: Does a dispatcher pay? Fleet booking math
domain: lead-conversion
layer: pet-industry-specifics
type: mobile-fleet-dispatch-and-booking
angle: math
applies_to: [mobile, multi-location]
revenue_lever: acquisition
related: [_overview.md, tools.md, ../groomer-dollar-math/model-mobile.md, ../mobile-groomer-lead-conversion/benchmarks-and-math.md, ../../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md]
builds_on: [../../general/funnel-metrics-and-benchmarks/standard-assumptions.md, ../../general/funnel-metrics-and-benchmarks/revenue-impact.md, ../../general/speed-to-lead/revenue-impact.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Fleet booking math

This applies the Layer 1 [revenue-impact method](../../general/funnel-metrics-and-benchmarks/revenue-impact.md) and [standard assumptions](../../general/funnel-metrics-and-benchmarks/standard-assumptions.md) to a fleet, using the inputs of the [canonical mobile model](../groomer-dollar-math/model-mobile.md). **All inputs are `(unsourced estimate)` unless linked.** Replace them with your own.

## Inputs

| Input | Value | From |
|---|---|---|
| New leads per van per month | 40, half calls and half digital | Canonical |
| Calls answered live / missed calls recovered / digital reached | 40% / 35% / 85% | Canonical one-van habits |
| Same, with a staffed desk | 85% / 60% / 95% | Assumption for this file |
| Book rate of reached leads | 50% | Canonical |
| First-visit show rate | 95% | Canonical |
| Average ticket | $125 | Canonical |
| Year-one revenue per kept client | $737.50 | Canonical: $125 × (1 + 0.70 × 7) |
| Contribution margin, **employed** van | 30% | See below |

**Why 30% and not the canonical 60%.** The canonical figure is for an owner who grooms. An employed groomer costs about 50% commission plus 12% payroll cost on it (56%), and fuel, supplies and card fees take about another 14%. That leaves 30%, or **$37.50 a groom** and **$221.25 of year-one margin per kept client** ($737.50 × 0.30).

## What answering properly is worth

Three vans, 120 leads (60 calls, 60 digital):

| | Groomers answer | Desk answers |
|---|---|---|
| Calls answered live | 24 | 51 |
| Missed calls recovered | 12.6 | 5.4 |
| Digital reached | 51 | 57 |
| **Reached** | **87.6** | **113.4** |
| Booked at 50% | 43.8 | 56.7 |
| Kept at 95% | **41.6** | **53.9** |

That is 12.3 more kept clients a month with no change in selling skill. If a trained person also books 58% instead of 50%, the gain is 20.9.

| Fleet | Extra kept clients, reach only | Year-one margin | With 58% book rate | Year-one margin |
|---|---|---|---|---|
| 2 vans | 8.2 | $1,808 | 13.9 | $3,080 |
| 3 vans | 12.3 | $2,713 | 20.9 | $4,617 |
| 4 vans | 16.3 | $3,615 | 27.8 | $6,157 |
| 6 vans | 24.5 | $5,423 | 41.8 | $9,237 |

Margin is year-one value created by *one month* of leads, collected over the following twelve months.

## What the desk costs

Hourly rate × hours × 1.12 for payroll cost:

| Rate | Basis | Part-time, 20 hours a week | Full-time, 40 hours |
|---|---|---|---|
| $17.00 | Grooming dispatcher pay, assumed (unsourced estimate; [one closed Tucson listing](https://www.wayup.com/i-j-Aussie-Pet-Mobile-NW-Tucson-240650231548908/) started at $18.00) | $1,650 a month | $3,300 |
| $20.00 | Midpoint | $1,941 | $3,883 |
| $24.20 | Median for dispatchers, all industries ([O*NET, BLS 2025 data](https://www.onetonline.org/link/localwages/43-5032.00)) | $2,349 | $4,698 |

## Break-even

Kept new clients a month needed to cover the desk with year-one margin:

| Rate | Part-time | Full-time |
|---|---|---|
| $17.00 | 7.5 | 14.9 |
| $20.00 | 8.8 | 17.5 |
| $24.20 | 10.6 | 21.2 |

Reading the two tables together:

- **Two vans:** a part-timer at $17 roughly breaks even on reach alone (8.2 against 7.5) and pays clearly if they also sell.
- **Three vans:** a part-timer pays. A full-timer does not pay on reach alone (12.3 against 14.9) but does with a better book rate (20.9).
- **Four vans:** a full-timer at $17 pays on reach alone (16.3 against 14.9).
- **Six vans:** a full-timer pays at any of these rates.

First visits alone never cover it at small size. Twelve extra first grooms at $37.50 is about $460 a month against a $1,650 part-timer. The case rests on clients coming back, so check your own regular rate first.

## The second gain: tighter days

Dispatch also raises stops per van. If better assignment adds half a groom per van per working day, contribution is 0.5 × 21.67 days × $37.50 = about $406 per van a month: $1,219 for three vans and $2,438 for six.

The one published before-and-after is larger: 5.2 to 6.0 appointments per groomer per day over 10 vans, worth $320 per groomer a week by the company's account ([Upper](https://www.upperinc.com/success-stories/paws-and-suds/); vendor story, self-reported). That change came with routing software, so do not credit it all to a person, and do not add both gains until you have measured one.

## The capacity trap

All of this assumes the vans have room. Per the canonical model, a van is full at about 160 regular dogs and then needs only about 2.7 new regulars a month to replace churn. Three full vans need about eight.

| Your fleet | What the desk is worth |
|---|---|
| At least one van under 80% full | Full table value, up to the open slots |
| All full, no plan for another van | Replacement clients, better-placed stops, room to raise prices. Use a part-timer or answering tool |
| All full, new van ordered | Start the desk before the van arrives. Leads captured now shorten the ramp |

For the last case: a van that fills in a straight line runs half empty on average during its ramp. Half of 108 grooms at $125 is **$6,750 of unrealized revenue a month**. Bringing the full date forward by three months is worth about $20,000 of revenue, or $6,075 of contribution at 30%.

## Sensitivity: what would change the answer

| If… | Then |
|---|---|
| You pay 45% commission instead of 50% | Margin rises to about 35.6%, and break-evens fall by about 16% |
| Only 50% of first-timers become regulars | Year-one value falls to $562.50; break-evens rise by about 31% |
| Leads are 25 per van, not 40 | Gains fall by about 38%; three vans justify only a part-timer |
| Your groomers already answer 65% live | Most of the reach gain is gone; invest in follow-up instead |

## Fill in your own

1. Leads per month: ____ calls, ____ digital
2. Calls answered live now: ____%
3. Extra kept clients if a desk reached 85%: ____
4. Ticket × (1 + regular rate × (visits − 1)) = year-one value: $____
5. Margin after groomer pay, payroll cost, fuel, supplies and fees: ____%
6. Line 3 × line 4 × line 5 = $____ a month
7. Desk cost: $____ a month

Hire if line 6 beats line 7 **and** you have open slots for line 3.

## How a groomer makes money with this

- Count live-answered calls for two weeks before deciding; it is the input that moves the answer most.
- At two or three vans start with 20 hours a week in the hours leads arrive, not with a full-time wage.
- Train the desk to sell. Eight points of book rate is worth more at three vans ($1,904 a month) than half a groom a day ($1,219).
- Use your employed-van margin, not the owner-operator's, or you will hire too early.
- Set a stop rule. This margin arrives over 12 months but wages are due now, so set cash aside, and cut the hours if extra kept clients are below break-even after 90 days.
- Time the hire to a new van, when every extra client has a slot waiting.
