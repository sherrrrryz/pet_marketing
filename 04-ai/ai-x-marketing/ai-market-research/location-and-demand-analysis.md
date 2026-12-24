---
title: Location and local demand analysis with AI
domain: ai
type: ai-market-research
angle: location-and-demand-analysis
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, deep-research-tools.md, competitor-and-price-scan.md, by-business-type.md, ../../ai-x-pet-grooming/mobile-route-optimization/_overview.md, ../../ai-x-pet-grooming/ai-business-planning-and-finance/_overview.md, ../../../01-marketing/market-research-segmentation/local-market-sizing.md, ../../../01-marketing/market-research-segmentation/site-and-territory-selection.md, ../../../01-marketing/market-research-segmentation/demographic-data-sources.md, ../../../03-pet-marketing/pet-owner-demographics-and-spending/ownership-statistics.md, ../../../03-pet-marketing/mobile-route-density-marketing/route-density-economics.md, ../../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md, ../../../03-pet-marketing/pet-owner-demographics-and-spending/sizing-your-local-market.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Location and local demand analysis with AI

Demand sizing answers: how many groomable dogs are in this area, how many grooms a year is that, how much of it is already served, and is the remainder enough for me? The arithmetic is simple. The risk is bad inputs. Use AI for the arithmetic, the table building and the sanity checks; get the inputs from the sources below yourself.

## The formula

```
Households in area
  x share of households that own a dog
  x dogs per dog-owning household
  = dogs in area
  x share professionally groomed
  x grooms per dog per year
  = grooms per year in area
  x average ticket
  = local grooming spend per year
```

This is the same approach animal-services agencies use: the California Department of Food and Agriculture's pet ownership calculator multiplies local household counts by national ownership rates and pets per household, and notes that state or regional values can be substituted ([CDFA calculator](https://www.cdfa.ca.gov/AHFSS/Animal_Health/eprs/docs/pet_ownership_calculator.pdf)).

## Where each input comes from

| Input | Source | Value to start with | Confidence |
|---|---|---|---|
| Households by ZIP or tract | US Census American Community Survey 5-year data at data.census.gov, or Census Business Builder, a free Census tool with demographic maps and industry data ([Census Bureau](https://www.census.gov/topics/business-economy/small-business/about/powerful-data.html)) | Look up, do not ask AI to recall | High |
| Share of households with a dog | Census counted 38% of homes in 2021, from a random sample of addresses ([Census housing survey](../../../08-industry-data/pet-population-and-breeds/census-american-housing-survey-pets.md); owners 46%, renters 25%). AVMA reports 42.6% for 2025 ([dvm360](https://www.dvm360.com/view/avma-marks-national-pet-week-as-us-pet-ownership-reaches-77-5-million-households), read Dec 2026). APPA says 53% ([APPA, July 2026](https://americanpetproducts.org/news/americas-dog-owners-are-becoming-smarter-spenders)); AVMA and APPA both use online volunteer panels, which attract pet owners ([why they differ](../../../08-industry-data/pet-population-and-breeds/appa-vs-avma-why-they-disagree.md)) | 38% low, 42.6% high. Never 53% in a calculation: it adds 39% more dog homes than Census found | High for 38% |
| Dogs per dog-owning household | [Census housing survey](../../../08-industry-data/pet-population-and-breeds/census-american-housing-survey-pets.md), 2021 | 1.54 | High |
| Share professionally groomed | 36% of dog owners use a groomer regularly ([Consumer Reports and NORC](../../../08-industry-data/pet-owner-demographics/consumer-reports-norc-2022-grooming.md), 2022, national random-sample panel). APPA reports 51% of owners groom at home and that salon and mobile spending fell in 2025 ([APPA](https://americanpetproducts.org/news/americas-dog-owners-are-becoming-smarter-spenders)) | 36% | High nationally; your area may differ |
| Grooms per groomed dog per year | About 4 a year among owners who use one ([APPA, 2020](../../../08-industry-data/pet-owner-demographics/grooming-usage-rates.md)) | 4 low, 6 high for an area heavy in doodles and drop coats (the 6 is an unsourced estimate) | Low. This is now the weakest input |
| Average ticket | Your own, or your price scan | Yours | High |

Notes on Census lookups: ZIP-level data comes as ZCTAs (ZIP Code Tabulation Areas), available only in the 5-year estimates, and a ZCTA does not always match the USPS ZIP exactly ([Fresno State library guide](https://guides.library.fresnostate.edu/census/zipcodes)). Tables worth pulling: total households, tenure (owner vs renter; commonly table B25003) and median household income (B19013). Confirm the table IDs on the site.

Local adjustments an assistant can help you reason about, but cannot measure:

- Owner-occupied single-family areas tend to have more and larger dogs than apartment-heavy areas (unsourced generalization). Shade the ownership rate up or down a few points.
- Higher-income areas groom more often and tolerate higher tickets. Use this to pick between your low and high case, not to invent a multiplier.
- Doodle and small drop-coat density drives frequency. Your own client list by ZIP is the best evidence you have.

## Worked example: a salon's catchment

Assumptions: three ZIPs within a 12-minute drive, 12,000 households in total (from data.census.gov), average ticket $80.

| Step | Low case | High case |
|---|---|---|
| Households | 12,000 | 12,000 |
| x dog-owning share | 38% = 4,560 | 42.6% = 5,112 |
| x 1.54 dogs | 7,022 dogs | 7,872 dogs |
| x share professionally groomed | 36% = 2,528 | 36% = 2,834 |
| x grooms per year | 4 = 10,112 | 6 = 17,004 |
| x $80 | $809,000 | $1,360,000 |

The high case is 1.7 times the low one, and that is the honest answer. Now compare with supply. The price scan found six competitors with an estimated 11 working groomers between them. At 6 dogs a day and 240 days, one groomer does about 1,440 grooms a year, so competitor supply is roughly 11 x 1,440 = 15,840 grooms. Add your own salon's actual volume, 450 grooms a month x 12 = 5,400, for about 21,200 in total.

Reading: about 21,000 grooms a year of supply is more than even the high demand case of 17,000. Either this market is full, or an estimate is off. The two likeliest errors are that competitors do not fill 6 dogs a day per groomer, and that some of their clients drive in from outside the three ZIPs. The tie-breaker is observed behaviour: call all six and ask for the next opening. If most can take you this week, do not add capacity here. If most are booked two to three weeks out, the formula is missing demand. Wait times beat formulas.

## Prompt: build the model from your inputs

```
Act as a market analyst. I will give you inputs; do not look anything up and do
not change my inputs. Build a low/base/high table for annual grooming demand in
my area using:
- Households by ZIP: [ZIP: number, ZIP: number ...] (source: ACS 5-year, year ___)
- Dog-owning household share: low 38%, base 38%, high 42.6%
- Dogs per dog-owning household: 1.54
- Share professionally groomed: 36% in every case
- Grooms per groomed dog per year: low 4, base 5, high 6
- Average ticket: $___
Then: compare with local supply of ___ groomers at ___ grooms/year each.
Show every multiplication. State which single input moves the result most,
and what local evidence (wait times, my own client count by ZIP) I should
collect to narrow the range.
```

## Mobile: density, not total demand

A mobile van does not need a big market. At 6 dogs a day, 5 days a week, 48 weeks, a van does 1,440 grooms a year. With clients on a 6-week cycle (about 8.7 visits a year), that is roughly 165 dogs. Even the low case above has about 2,528 professionally groomed dogs in three ZIPs. The question for mobile is how close together those 165 dogs are.

Use AI on your own data:

1. Export appointments with date, price and ZIP only. Leave out names and street addresses.
2. Prompt: "Here are my last 90 days of appointments with date and ZIP. Count grooms and revenue per ZIP, and show for each working day how many different ZIPs I visited. Rank ZIPs by grooms. Which two ZIPs would I drop if I wanted fewer than three ZIPs per day?"
3. Compute penetration per ZIP: your dogs divided by the base-case groomed dogs. A ZIP where you already have 2% and get referrals is worth concentrated marketing; a ZIP 25 minutes away with three clients is a candidate to drop or surcharge.

Dollar math: at $110 per groom, cutting 45 minutes of daily driving and filling it with one more dog two days a week adds 2 x $110 x 48 = $10,560 a year of revenue, about $9,000 after fuel and supplies. Route economics are in [route-density-economics.md](../../../03-pet-marketing/mobile-route-density-marketing/route-density-economics.md); routing software in [mobile-route-optimization](../../ai-x-pet-grooming/mobile-route-optimization/_overview.md).

## Second location or first lease

Run the formula for each candidate site's 10-12 minute catchment and add four checks:

| Check | How | AI help |
|---|---|---|
| Competitor count and wait times | Maps search plus calls | Tabulate, as in the price scan |
| Search demand | Google Keyword Planner or Google Trends for "dog groomer near me" by metro (model knowledge; granularity is limited below metro level) | Interpret exports you paste |
| Where your current clients come from | Client ZIP export | Count how many already drive from the new area: these are cannibalized, not new |
| Zoning and licensing | City planning office | Deep research can find the ordinance; verify with the city. See [02-pet-grooming licensing](../../../02-pet-grooming/licensing-regulation/zoning-and-home-occupation.md) |

Break-even test: if the site needs $22,000 a month to cover rent, two groomers' pay, supplies, card fees and overhead (your figure; leave any of these out and the break-even is too low), at $80 that is 275 grooms a month or 3,300 a year. Against the low-case demand of about 10,100 grooms in the example (12,000 x 38% x 1.54 x 36% x 4), that is a 33% share, which is a lot for a new entrant in a market with six competitors. Against a catchment twice the size with the same competitor count, it is 16%. A share requirement above roughly 15% in year two should make you cautious (unsourced rule of thumb). Break-even method: [break-even-and-contribution-margin.md](../../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md).

National context only: IBISWorld counts roughly 193,000-199,000 pet grooming and boarding businesses in the US in 2026, with its own pages disagreeing on the figure ([IBISWorld](https://www.ibisworld.com/industry-statistics/number-of-businesses/pet-grooming-boarding-united-states/)). It says nothing about your three ZIPs.

## What AI gets wrong here

- Asked for "households in ZIP 12345" from memory, an assistant may return a plausible wrong number. Look it up or make it cite the Census table and open the link.
- It will happily multiply five uncertain inputs and report a single figure to the dollar. Insist on low and high cases.
- It treats national averages as local facts. A retirement community and a student district with the same household count are different markets.

A worked method for pet households is in [sizing your local market](../../../03-pet-marketing/pet-owner-demographics-and-spending/sizing-your-local-market.md).

## How a groomer makes money with this

- Before signing a lease or buying a second van, spend one hour on the formula with real Census household counts and a low/high case. If the share you need is above about 15% of low-case demand, renegotiate or look elsewhere. Check permits first, and sign only if you can leave when a permit is refused.
- Mobile and house-call: rank ZIPs by grooms per trip and penetration; concentrate marketing in the top two and drop or surcharge the bottom one (a new surcharge needs 30 to 60 days' notice and the client's written agreement). One extra dog two days a week is about $10,500 a year of revenue at $110, about $9,000 after fuel and supplies.
- Salons: map current clients by ZIP against estimated groomed dogs. Low-penetration ZIPs inside your drive-time ring are where door hangers, Nextdoor and local ads should go first.
- Trust competitor wait times over any formula. Booked-out competitors mean unmet demand.
