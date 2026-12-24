---
title: Worked Density Model — One Van at Three Densities
domain: marketing
type: route-density-neighborhood-marketing
angle: worked-density-model
applies_to: [mobile, multi-location]
revenue_lever: capacity
related: [density-benchmarks-by-trade.md, route-density-economics.md, territory-expansion.md, ../../02-pet-grooming/mobile-grooming-operations/operating-costs-per-day.md, ../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md, ../capacity-yield-management/zone-and-route-pricing.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Worked density model

This is a hypothetical van on one full day, using whole dogs instead of averages. It shows something the averages hide: density pays in steps, and part of the gain has to be sold on purpose.

## Inputs (replace with yours)

| Input | Value | Basis |
|---|---|---|
| Route minutes, first arrival to last departure | 510 (8.5 hours) | Assumption, same as the [economics file](route-density-economics.md) |
| Minutes on site per dog | 75 | Assumption |
| Ticket | $107 | Average price per pet reported in a [2023 survey of 354 mobile groomers](../../08-industry-data/trade-surveys/wagntails-mobile-economic-impact-survey-2023.md). The van maker's widely repeated $130 has no published basis and does not fit the survey's own daily takings. Use your own ticket |
| Short service (bath and tidy, small dog) | 30 minutes, $60 | Assumption |
| Commute, base to first stop and back | 20 miles, outside the 510 minutes | Assumption |
| Fuel | $3.32 a gallon at 14 mpg = $0.237 a mile | Gas price from [EIA](https://www.eia.gov/petroleum/gasdiesel/) as recorded in [operating costs](../../02-pet-grooming/mobile-grooming-operations/operating-costs-per-day.md); mpg is an assumption |
| Chassis wear | $0.20 a mile | Assumption from the same file |
| Supplies and card fees | 10% of revenue | Unsourced estimate |
| Working days | 240 | Assumption |

## One day at three densities

| | Scattered | Zoned | Clustered |
|---|---|---|---|
| What it looks like | Any address in the metro | One area per weekday | 2 or 3 streets or buildings per day |
| Average leg | 25 min, 12 miles | 12 min, 5 miles | 5 min, 1.5 miles |
| Full grooms | 5 | 6 | 6 |
| Short services sold | 0 | 0 | 1 |
| Drive minutes between stops | 100 | 60 | 30 |
| Drive share of the day | 20% | 12% | 6% |
| Minutes used of 510 | 475 | 510 | 510 |
| Miles, with commute | 68 | 45 | 29 |
| Revenue | $535 | $642 | $702 |
| **Revenue per van hour** (÷ 8.5) | **$63** | **$76** | **$83** |
| Fuel | $16.13 | $10.67 | $6.88 |
| Chassis wear | $13.60 | $9.00 | $5.80 |
| Supplies and card fees | $54 | $64 | $70 |
| Left for pay, fixed costs and profit | $452 | $558 | $619 |
| Per van hour | $53 | $66 | $73 |

Over 240 full days, revenue is $128,400, $154,080 and $168,480.

## What the model says

- **Scattered to zoned is the big step: about +$25,700 a year.** It is one more dog a day, and mostly takes scheduling, not advertising. Do it first. It is the end point for a van with enough requests to choose from; in the first weeks one extra stop a *week* is realistic.
- **Zoned to clustered is worth +$14,400, only if you sell the leftover time.** Shorter legs free 35 minutes with six dogs, which is not enough for a seventh. Leave it empty and revenue stays at $642. Fill it with a short service for a neighbor, an add-on on each dog, or an earlier finish.
- **Fuel is a side benefit.** Scattered to clustered saves about $9 a day in fuel, or $2,200 a year, against about $40,100 of revenue.
- **Demand is the condition.** With empty slots, scattered stops still beat no stops. The table applies once you have enough requests to choose.

## The leftover-minutes menu

| Free time at the end of a clustered day | Sell |
|---|---|
| 10-15 min | Teeth, nail grind or de-shed add-ons on dogs already booked |
| 20-30 min | A neighbor's nail trim or small bath, at your [stop minimum](../capacity-yield-management/zone-and-route-pricing.md) |
| 45 min | A small-breed groom you know runs fast |
| 75 min or more | A seventh dog. In this model it needs grooms to average about 69 minutes at 5-minute legs |

Check for the seventh dog: seven stops and six 5-minute legs leave 480 minutes, or 68.6 a dog.

## Sensitivity: change one input

| Change | Stops at 25-min legs | At 12-min legs | At 5-min legs |
|---|---|---|---|
| 60 minutes on site | 6.3 | 7.3 | 7.9 |
| 75 minutes (base) | 5.4 | 6.0 | 6.4 |
| 90 minutes on site | 4.7 | 5.1 | 5.4 |

These are long-run averages from the formula in the [benchmarks file](density-benchmarks-by-trade.md); a real day rounds down. A groomer of large doodles at 90 minutes gains less than one dog from density and should look to price first.

## Hired groomer version

If the groomer earns 45% commission (unsourced estimate), that comes off revenue. The day leaves about $211 scattered, $269 zoned and $303 clustered to cover the van's fixed costs. With [fixed costs of about $66 a day](../../02-pet-grooming/mobile-grooming-operations/operating-costs-per-day.md) before office time and marketing, all three clear it, but the zoned day leaves about $58 more. That is why a second van should take dense zones ([territory expansion](territory-expansion.md)).

## Build your own in 15 minutes

1. Take last week's full days only. Write first arrival, last departure, dogs, and minutes and miles between stops.
2. Revenue per van hour = service revenue ÷ hours from first arrival to last departure.
3. Find your column. If your leg is above 18 minutes, plan for "zoned" before "clustered".
4. Count unused minutes at the end of each day. If there are 30 or more on most days, sell a short service before buying leads.

## How a groomer makes money with this

- Zone the week first. In this model that is worth nearly twice what the last step to dense clusters is worth.
- Create one 30-minute, $60 service that you offer only to neighbors on a route day.
- Set a floor from your own column, for example $75 a van hour, and price or decline any booking that drags a full day below it.
