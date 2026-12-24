---
title: What a mobile grooming unit costs to run per day, line by line
domain: pet-grooming
type: mobile-grooming-operations
angle: operating-costs-per-day
applies_to: [mobile, multi-location]
revenue_lever: cost
related: [./power-and-water-systems.md, ./maintenance-and-downtime.md, ./pricing-premium-and-minimums.md, ./territory-and-route-density.md, ../unit-economics/mobile-van-pnl-model.md, ../unit-economics/cost-structure-benchmarks.md, ../unit-economics/break-even-and-contribution-margin.md, ../insurance-liability/mobile-van-insurance.md, ../capacity-scheduling/route-planning-for-mobile.md, ../financial-management-taxes/taxes-us.md, ../canada-specifics/price-and-wage-benchmarks-cad.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Operating cost per day

This file answers one question: **what does it cost to roll the unit out of the driveway for one working day?** It covers vehicle and salon-system costs only. Groomer pay, supplies, card fees, software and marketing are in the [mobile van P&L](../unit-economics/mobile-van-pnl-model.md); do not add them twice.

## Inputs

Sourced inputs:

| Input | Value | Source |
|---|---|---|
| US regular gasoline | $3.32 a gallon (diesel $4.79) | EIA weekly average, 21 December 2026 ([EIA](https://www.eia.gov/petroleum/gasdiesel/)) |
| Generator burn, gasoline, 7 kW class | Onan QG 7000i: 0.3 gal/h at no load, 0.6 at half, 0.9 at full. Older QG 7000: 0.42, 0.73 and 1.22 | Cummins spec sheets ([QG 7000i](https://apelectric.com/content/PDF/Cummins/70hglca-8312_spec_sheet.pdf), [QG 7000](https://cdn.shopify.com/s/files/1/1163/1976/files/cummins_qg6500_specs.pdf)) |
| Insurance | General liability $780 a year (median, mobile groomers); commercial auto $2,942 (small businesses in general, including mobile groomers) | [Insureon](https://www.insureon.com/pet-care-business-insurance/mobile-pet-groomers/cost) |
| New van price | $120,965 to $140,853 | Wag'n Tails December 2026 starting prices ([Ultra](https://www.wagntails.com/all-vehicles/ultra-groom-van/), [Supreme](https://www.wagntails.com/all-vehicles/supreme-groom-van/)) |
| Resale evidence | 2018 to 2020 vans asked $41,800 to $101,200 | [UsedVending listings, December 2026](https://usedvending.com/i/2022-RAM-ProMaster-1500-Pet-Grooming-Truck-Mobile-Business-Unit-for-Sale-in-Maryland-/MD-MB-081M3) |
| IRS business mileage rate | 2026: 72.5 cents a mile to June 30, 76 cents from July 1 | [IRS](https://www.irs.gov/tax-professionals/standard-mileage-rates) |

My assumptions (unsourced estimates), the same as the P&L file except where noted: 240 working days, 60 miles a day, 14 mpg loaded, 6 generator hours at 0.75 gal/h, chassis maintenance $0.20 a mile new and $0.35 used, total insurance $4,500 including bailee and equipment cover, 5 dogs a day.

**Why 0.75 gallons an hour, when the P&L uses 1.0.** The summer-day load in [power and water](./power-and-water-systems.md) is about 14.5 kWh over 6 generator hours, or 2.4 kW: a third of a 7 kW generator's output. The spec sheets put that at roughly 0.5 gal/h (newer model) to 0.65 (older). I use 0.75 to leave room for age and short full-load peaks. One gallon an hour would mean running near full load all day. The difference is 360 gallons, about $1,190 a year. Your hour meter and fuel receipts beat both numbers.

## The day, line by line

| Line | New lithium van ($125,000) | Used generator van ($55,000) | New trailer ($36,000) + truck | House-call car |
|---|---|---|---|---|
| Driving fuel | 4.29 gal = $14.23 | $14.23 | 6 gal at 10 mpg towing = $19.92 | Inside the mileage rate |
| Generator fuel | none | 4.5 gal = $14.94 | 6 gal (larger open-frame unit at 1.0 gal/h, my estimate) = $19.92 | none |
| Overnight charging | about 10 kWh at $0.17 = $1.70 | none | none | none |
| Chassis or tow-vehicle maintenance | 60 mi × $0.20 = $12.00 | 60 × $0.35 = $21.00 | $9.00 | Inside the mileage rate |
| Salon systems (pumps, heater, A/C, dryer, table) | $2,000 a year = $8.33 | $4,000 a year = $16.67 | $1,800 a year = $7.50 | Kit replacement $5.56 |
| Generator service | none | $600 a year = $2.50 | $2.50 | none |
| Insurance | $4,500 a year = $18.75 | $18.75 | $4,000 a year = $16.67 | $780 a year = $3.25 |
| Depreciation | ($125,000 − $50,000) ÷ 7 years = $44.64 | ($55,000 − $25,000) ÷ 5 years = $25.00 | Trailer $12.50 + truck $14.88 | Inside the mileage rate |
| Water, dump fees | $0.50 | $0.50 | $0.50 | none |
| Parking, tolls, washing | $3.00 | $3.00 | $3.00 | none |
| Registration, licences | $2.50 | $2.50 | $2.50 | none |
| Car at the IRS rate | | | | 60 mi × $0.76 (rate from July 2026) = $45.60 |
| **Total per day** | **$105.65** | **$119.09** | **$108.89** | **$54.41** |
| Per dog | $21.13 at 5 dogs | $23.82 at 5 | $24.20 at 4.5 | $13.60 at 4 |
| Per year (240 days) | $25,356 | $28,582 | $26,134 | $13,058 |

**House-call groomers:** the $3.25 a day is general liability only. A personal car policy may not respond to business use, so ask your car insurer for written business-use cover before the first visit, and ask your liability insurer about pets in your care and equipment. Add what they quote.

Add finance on top. A $100,000 loan at 9% over 7 years is $1,609 a month, of which about $35,150 over the term is interest: roughly **$21 a working day** (my calculation; your rate will differ).

## What the table tells you

- **Depreciation is the biggest line on a new van and it is invisible.** $44.64 a day never leaves the bank until you replace the van. Bank it monthly ($893) or you will finance the next van from zero.
- **Generator against lithium is a $15.74 a day gap** in fuel and service: about $3,780 a year at 240 days. Wag'n Tails prices its larger Endura battery pack at $4,000 as an upgrade and claims its power system typically pays back in 1 to 2 years ([Wag'n Tails](https://wagntails.com/cleanpower-system/)); that is a seller's claim. The $4,000 only moves a lithium van to a bigger battery; it is not the price of converting a generator van. Get a full conversion quote before you count on any payback.
- **Only about $39 of the lithium van's $106 is variable** (fuel, mileage wear, salon wear, parking, charging). The other $66 (depreciation, insurance, registration) is spent whether the van works or not. That is why a no-show day or a down day hurts so much: see [maintenance and downtime](./maintenance-and-downtime.md).
- **Do not use the IRS rate to price a van.** The van's vehicle-only costs (fuel, chassis maintenance, auto insurance, depreciation) come to $83 a day, or $1.39 a mile at 60 miles: over 80% above the 76-cent rate. The standard rate is built for ordinary vehicles that drive far more miles. Which tax method to use is a question for your accountant ([taxes](../financial-management-taxes/taxes-us.md)).

## Sensitivity

| Change | Effect on a new lithium van |
|---|---|
| Generator burns 0.5 gal/h instead of 0.75 (generator van) | −$4.98 a day: −$1,195 a year |
| 100 miles a day instead of 60 | +$17.49 a day (fuel $9.49, wear $8.00): +$4,198 a year, before the lost grooming time |
| Gasoline $1.00 a gallon higher | +$4.29 a day driving; +$8.79 for a generator van ($2,110 a year) |
| Diesel Sprinter at 18 mpg and $4.79 | Driving fuel $15.97 a day: no saving over gas at these prices (mpg is my assumption) |
| Sell at $70,000 instead of $50,000 in year 7 | Depreciation falls to $32.74 a day |
| 200 working days instead of 240 | Fixed costs spread thinner: total rises to about $118.83 a day |
| 6 dogs a day instead of 5 | Cost per dog falls from $21.13 to about $17.61 (the day's cost barely moves) |

## Canada

Convert the fuel lines: 60 miles is 97 km, 14 mpg is 16.8 L/100 km, so about 16.3 L a day driving and 17 L for a generator. Kalibrate put the Canadian average at 128.1 cents a litre in December 2025 ([report](https://kalibrate.com/?p=18643)); a search excerpt shows 192.0 cents in May 2026 (page not opened), so check the current price. At CAD $1.50 a litre (my midpoint), driving fuel is about CAD $24 a day and generator fuel about CAD $26. Winter adds heating fuel and shore-power electricity to keep the plumbing warm overnight ([weather](./weather-winter-and-heat.md)). US-built vans bought in US dollars also raise the depreciation line in CAD terms.

## Your own sheet (10 minutes a month)

1. Pull the month's fuel, repairs, insurance, registration and dump fees from the bank feed.
2. Add depreciation: (price paid − expected resale) ÷ planned months of use.
3. Divide by days worked. That is cost per day.
4. Divide by dogs groomed. That is vehicle cost per dog.
5. Compare with the targets: **under $110 a day and under $22 a dog** for a van (my targets from the table above). If you are over, the cause is nearly always miles, an ageing van, or too few dogs, in that order.

## How a groomer makes money with this

1. Know the number. At about $106 to $119 a day, the unit costs $21 to $24 per dog before you pay yourself or buy shampoo. That is 20% to 22% of the $107 average ticket mobile groomers reported in 2023, and 17% to 19% of a $125 one ([pricing](./pricing-premium-and-minimums.md)).
2. Set the stop minimum and out-of-zone fee from cost, not from feel: see [pricing premium and minimums](./pricing-premium-and-minimums.md).
3. Cut miles before anything else. Forty fewer miles a day is worth about $4,200 a year in cost and far more in time ([territory](./territory-and-route-density.md)).
4. When replacing a generator van, price the lithium option against $3,780 a year of fuel and service.
5. Move $893 a month (or your own depreciation figure) into a van-replacement account from month one.
