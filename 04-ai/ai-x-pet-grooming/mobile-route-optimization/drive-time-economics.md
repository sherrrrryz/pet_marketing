---
title: Drive-time economics — what a route minute and a route mile are worth
domain: ai
type: mobile-route-optimization
angle: drive-time-economics
applies_to: [mobile, multi-location]
revenue_lever: capacity
related: [_overview.md, routing-fundamentals.md, zone-day-scheduling.md, metrics.md, tools-and-vendors.md, ../../cost-and-roi/_overview.md, ../../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md, ../../../02-pet-grooming/pricing/mobile-and-house-call-pricing.md, ../../../02-pet-grooming/pricing/surcharges-and-fees.md, ../../../02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md, ../../../02-pet-grooming/mobile-grooming-operations/operating-costs-per-day.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Drive-time economics

This file is the numbers and revenue-impact file for the type: what driving costs, what a better route is worth, how to price an out-of-zone stop, and whether routing software pays for itself. All dollar math uses one reference van so you can swap in your own figures.

## Reference van (assumptions)

| Item | Value | Basis |
|---|---|---|
| Average ticket | $110 per groom | Assumption, close to the $107 per pet reported by 354 mobile groomers in a 2023 survey ([Wag'n Tails](https://wagntails.com/breaking-down-mobile-dog-grooming-prices/)) |
| Dogs per day | 6 | One bookkeeping guide calls 4-6 a day workable for a solo operator with one van, so 6 is the top of that range ([Beancount.io](https://beancount.io/blog/2026/06/01/mobile-pet-grooming-business-bookkeeping-van-route-per-stop-revenue-section-179-care-custody-control-bite-liability-add-on-services-pet-per-day-kpi-guide)) |
| Working days | 240 a year (5 days x 48 weeks) | Assumption |
| Revenue | $660 a day, $158,400 a year | Arithmetic |
| Stop time | 75 minutes average | Assumption |
| Fixed non-driving overhead | 45 minutes a day (load, dump, refill, lunch) | Assumption |
| Average road speed | 25 mph door to door | Assumption, suburban |
| Fuel economy | 14 mpg, gasoline | Same assumption as [`mobile-van-pnl-model.md`](../../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md) |

## What a mile costs

| Component | Per mile | Basis |
|---|---|---|
| Fuel, gasoline van | $0.24 | $3.34 a gallon national average for regular on Dec 21, 2026 ([AAA](https://gasprices.aaa.com/?sf91744861=1)) / 14 mpg |
| Fuel, diesel van at 16 mpg | $0.31 | Diesel was about $5.02 a gallon on the same AAA page; 16 mpg is an assumption for a loaded Sprinter-type van |
| Maintenance, tires, wear | $0.20 | Assumption used in the sibling P&L model (range $0.15-$0.25) |
| **Variable cost, gasoline van** | **$0.44** | Sum |
| IRS standard rate (includes depreciation and insurance) | $0.725 to June 30, 2026; $0.76 from July 1 | [IRS standard mileage rates](https://www.irs.gov/tax-professionals/standard-mileage-rates) |

Use $0.44 for "what does this detour cost me today" and the IRS rate for tax. Diesel owners: diesel prices swung a lot in late 2026 (AAA showed about $5.38 on Dec 10 and $5.02 on Dec 21), so re-run your own number monthly.

## What a minute is worth

A saved drive minute is worth nothing by itself. It becomes money in one of three ways:

| What you do with saved minutes | Value |
|---|---|
| Add a dog (needs about 85-90 minutes: a 75-minute stop plus a short leg) | $110 of revenue per added dog, about $100 after supplies and card fees |
| Finish earlier | Your time; also the thing that keeps mobile groomers from burning out |
| Nothing (the gaps are scattered and unusable) | $0 |

So the goal is not "save 12 minutes on each leg." It is "free one whole 90-minute block on enough days to sell it."

For quoting purposes you still need a per-minute rate. Use revenue per door-to-door minute on a well-run day: $660 / 595 minutes = **$1.11 a minute, about $66 an hour**.

## Scattered day vs zoned day

Six stops means seven legs: home to first stop, five between stops, last stop to home.

| | Scattered | Zoned |
|---|---|---|
| Home-to-zone legs (2) | 30 min each | 25 min each |
| Between-stop legs (5) | 25 min each | 10 min each |
| **Drive minutes** | **185** | **100** |
| Miles at 25 mph | 77 | 42 |
| Grooming minutes | 450 | 450 |
| Overhead | 45 | 45 |
| Door-to-door day | 680 min (11 h 20) | 595 min (9 h 55) |
| Revenue per route hour | $58 | $67 |
| Vehicle variable cost | $34 | $18 |

The between-stop figures bracket what published advice describes: a 10-15 minute target and 30-plus minutes when routing is loose ([Pulse RevOps](https://pulserevops.com/knowledge/q9566), business blog). The zoned day saves 85 minutes and 35 miles.

### Annual value, three ways to spend it

| Choice | Math | Per year |
|---|---|---|
| A. Go home 85 minutes earlier | 85 min x 240 days | 340 hours back, plus $3,700 fuel and wear (35 mi x $0.44 x 240) |
| B. Add a 7th dog on 3 days of 5 | 144 days x $110, less about $10 a day in product and card fees | about $14,400 net, plus the $3,700 |
| C. Add a 7th dog every day | 240 x $110, less $10 a day | about $24,000 net, plus the $3,700 |

Option B is the realistic planning number: **roughly $18,000 a year for one van, before paying yourself**, with the same 11-hour day you were already working on scattered days. It only arrives if you have demand for the extra slot inside the right zone. If your book is not full, the first-year gain is option A.

A vendor case study gives a comparable result: Upper, a routing-software company, reports that a 10-van San Diego mobile groomer saw 15% more appointments per groomer, 52% less average drive time and about $320 a week more revenue per groomer ([Upper customer story](https://www.upperinc.com/success-stories/paws-and-suds/)). That is a vendor's self-reported customer story with no published method; $320 a week over 48 weeks is $15,360, close to option B. I found no independent study of routing gains in grooming.

## Pricing an out-of-zone stop

When a client sits outside the day's cluster, price the detour instead of absorbing it.

```
travel fee = (extra drive minutes x $1.11) + (extra miles x $0.44)
```

| Detour (round trip, compared with staying in the cluster) | Extra miles at 25 mph | Fee by formula | Charge |
|---|---|---|---|
| 10 min | 4 | $13 | $15 |
| 20 min | 8 | $26 | $25 |
| 36 min | 15 | $47 | $45 |
| 50 min | 21 | $65 | Decline, or offer the day you are nearby |

Rules:

- A fee recovers the cost of the detour. It does not recover the lost seventh dog. If the detour is what stops you fitting another groom, the real cost is $110, and the answer is "I'm in your area on Thursdays."
- Trade advice is to shrink the marketing area first and use a mileage fee for the exceptions ([Groomer to Groomer](https://www.groomertogroomer.com/4-biggest-challenges-of-mobile-grooming/)).
- Software can apply this automatically. MoeGo lets you attach a flat or percentage surcharge to a zip code or zone so it is added when a client from that area books ([MoeGo help: vary pricing by zones](https://help.moego.pet/en/articles/12606300-vary-pricing-by-zones)).
- Fee design and wording: [`02-pet-grooming/pricing/surcharges-and-fees.md`](../../../02-pet-grooming/pricing/surcharges-and-fees.md) and [`mobile-and-house-call-pricing.md`](../../../02-pet-grooming/pricing/mobile-and-house-call-pricing.md).

## The value of a two-dog driveway and a neighbour

| Stop type | Minutes used | Revenue | Revenue per minute |
|---|---|---|---|
| Single dog, 10-minute leg | 85 | $110 | $1.29 |
| Single dog, 25-minute leg | 100 | $110 | $1.10 |
| Two dogs, one household, second dog $10 off | 130 (2 x 60 grooming, one leg) | $210 | $1.62 |
| Next-door neighbours, zero leg between them | 160 (2 x 75 + one 10-minute leg in) | $220 | $1.38 |

A multi-pet discount of $10 still leaves that stop 25% more productive per minute than a single dog with a short leg. A referral credit of $20 to get the next-door neighbour pays back on the first visit. Referral mechanics: [`03-pet-marketing/referral-programs/_overview.md`](../../../03-pet-marketing/referral-programs/_overview.md).

## Does routing software pay?

| Option (prices as of Dec 2026; see [tools-and-vendors.md](tools-and-vendors.md)) | Annual cost | Break-even |
|---|---|---|
| Zone days on paper plus free Google Maps | $0 | Immediate |
| MoeGo Growth instead of Basic (adds route optimization; Smart Schedule is already in Basic) | $600 more a year ($50 a month difference) | 6 extra grooms a year, or about 1,360 fewer miles |
| Stand-alone route app at about $20-$40 a month | $240-$480 | 3-5 extra grooms a year |
| Fleet optimizer for 3 vans at about $35-$49 a driver a month | $1,260-$1,760 | 25-35 extra grooms a year across the fleet (you keep about $50 each after a hired groomer's 45% commission) |

At these prices the software is not the risk. The risk is paying for a sequencer while the calendar still lets any client book any day; then you get a perfectly ordered bad route.

## Sensitivity: when the numbers are smaller

| Situation | Effect |
|---|---|
| Dense urban territory, legs already under 12 minutes | Little left to save; maybe 15-25 minutes a day. Skip paid tools |
| Rural territory, clients 20+ minutes apart by nature | Zones save the most here, but the seventh dog may never fit. Value is mostly fuel and hours |
| Book under 80% full | No demand for the freed slot yet. Use the time for marketing in your thinnest zone |
| Price at $150+ per groom | Revenue in the "add a dog" rows scales up 36%, the net about 40% |
| Hired groomer on commission | The extra dog nets the owner less (commission comes out), and shorter hours go to the groomer unless you pay by the hour. Fuel savings are all the owner's |

Replace the assumptions with your own figures from [operating costs per day](../../../02-pet-grooming/mobile-grooming-operations/operating-costs-per-day.md).

## How a groomer makes money with this

1. Fill in the reference table with your own ticket, dogs a day and mpg. Work out your per-minute rate (day's revenue / door-to-door minutes) and per-mile cost. Write both on a card in the van.
2. Time last week's legs. If between-stop legs average over 15 minutes, you likely have 60+ minutes a day to recover.
3. Decide in advance how you will spend the saved time: a seventh dog on your three fullest zone days, or a shorter day. Set the booking rules to match.
4. Publish a travel-fee table using the formula above, and a hard line (for example 20 minutes of detour) beyond which you only offer the zone day.
5. Offer a small multi-pet discount and a neighbour referral credit; both raise revenue per minute more than any optimizer.
6. Only then choose a tool, and pick the cheapest one that enforces day assignment at booking.
