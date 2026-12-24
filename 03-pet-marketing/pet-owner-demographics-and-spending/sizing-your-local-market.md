---
title: Sizing Your Local Grooming Market - Step-by-Step Playbook
domain: pet-marketing
type: pet-owner-demographics-and-spending
angle: sizing-your-local-market
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, ownership-statistics.md, grooming-spend-and-usage.md, income-and-geography.md, canada.md, data-sources.md, revenue-impact.md, ../competitor-teardowns/_overview.md, ../marketing-budget-and-channel-mix/_overview.md, ../launch-and-grand-opening/_overview.md, ../../02-pet-grooming/salon-buildout-layout/site-selection-and-demographics.md, ../../02-pet-grooming/capacity-scheduling/capacity-math-dogs-per-day.md, ../../02-pet-grooming/unit-economics/revenue-per-groomer-per-day.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Sizing Your Local Market

A two-hour, free-data method to answer: how many paying grooming households are within reach, how many dollars is that, how much is already served, and what share do I need? The rates used here are sourced in [ownership-statistics.md](ownership-statistics.md) and [grooming-spend-and-usage.md](grooming-spend-and-usage.md).

## The formula

```
Paying households = Households x Dog rate x Usage rate
Local market ($)  = Paying households x Groomed dogs per household x Visits per year x Average ticket
Your share        = Your active client households / Paying households
```

| Input | Conservative | Base | Optimistic | Basis |
|---|---|---|---|---|
| Dog rate (US) | 0.38 | 0.38 | 0.426 | [Census housing survey](../../08-industry-data/pet-population-and-breeds/census-american-housing-survey-pets.md) for base and low; AVMA 2025 for high. APPA's 53% is not used ([why the surveys disagree](../../08-industry-data/pet-population-and-breeds/appa-vs-avma-why-they-disagree.md)) |
| Dog rate (Canada) | 0.30 | 0.34 | 0.38 | See [canada.md](canada.md) |
| Usage rate | 0.30 | 0.34 | 0.40 | APPA 2020 (30% salon use); Consumer Reports / NORC 2022 (36% regular use); 0.34 and 0.40 are judgments ([basis](grooming-spend-and-usage.md)) |
| Groomed dogs per paying household | 1.1 | 1.25 | 1.4 | Unsourced estimate; AVMA's 1.6 dogs per household is the ceiling |
| Paid visits per groomed dog per year | 3 | 4 | 5 | APPA's 2020 average is about 4; the range around it is an estimate (3.2 to 4.6 by income); replace with your own |
| Average ticket | your price list | | | Or national figures: median advertised $65.50 small, $95 large ([Groomer Locator, December 2026](https://groomerlocator.com/prices/)); medium $77 (Bark, 2025, method not stated, via [MoeGo](https://www.moego.pet/blog/how-much-is-dog-grooming)) |

For comparison, the AVMA's own community calculator, as reproduced by the California Department of Food and Agriculture, multiplies total households by 0.384 for dog-owning households and by 0.614 for the number of dogs, and estimates households as population divided by 2.6 ([CDFA copy of the AVMA calculator](https://www.cdfa.ca.gov/AHFSS/Animal_Health/eprs/docs/pet_ownership_calculator.pdf)). Its 0.384 is almost identical to the Census rate used here.

## Step 1: draw the service area

| Business type | Typical reach (unsourced rules of thumb) |
|---|---|
| Suburban salon | 10-15 minute drive; usually 3-6 zip codes |
| Urban salon | 10-15 minute walk or 5-10 minute drive; 1-3 zip codes |
| Home-based | 10-minute drive; 1-3 zip codes |
| Mobile | The zip codes you are willing to route, usually within 20-25 minutes of base |
| Multi-location | One trade area per store, no overlap |

Better than a rule of thumb: export client zip codes and take the set that holds 80% of your current revenue. That is your real trade area.

## Step 2: pull household data (US)

At [data.census.gov](https://data.census.gov/), search each ZIP Code Tabulation Area (type "ZCTA5 12345") and open the American Community Survey 5-year tables. The table IDs below are from my working knowledge of the ACS; confirm them in the search box.

| What | Table | Use |
|---|---|---|
| Total households | DP02 or B11001 | The base of the formula |
| Median household income and income bands | S1901 | Usage rate and spend multiplier |
| Owner- versus renter-occupied | DP04 or B25003 | Tiebreaker; homeowners spend about 2.5 times renters |
| Units in structure (detached, apartments) | DP04 | Dog-rate adjustment |
| Age of householder | S0101 or B25007 | Channel and message choice |

The Census Bureau's free Census Business Builder (cbb.census.gov; not fetched for this file) maps the same data with business counts by industry and can be quicker than table-by-table pulls.

### Canada

Use the Statistics Canada Census Profile (2021 Census) and search by forward sortation area, the first three characters of the postal code. Take private households, median total household income, and dwellings by structural type. Use the Canadian dog rates in the table above.

## Step 3: compute paying households and dollars

### Worked example: suburban salon, four zip codes

| Zip | Households | Median income | Dog rate | Usage | Paying households |
|---|---|---|---|---|---|
| 1 | 9,500 | $72,000 | 0.38 | 0.34 | 1,227 |
| 2 | 7,200 | $118,000 | 0.42 | 0.40 | 1,210 |
| 3 | 11,000 | $54,000 | 0.38 | 0.30 | 1,254 |
| 4 | 4,300 | $165,000 | 0.42 | 0.40 | 722 |
| **Total** | **32,000** | | | | **4,413** |

Dog rate is raised to 0.42 in the two zips that are mostly detached homes (my adjustment). Dollars, base case:

4,413 paying households x 1.25 groomed dogs x 4 visits x $77 average ticket = **$1.70 million a year**.

Conservative (38%, 30% usage everywhere, 1.1 dogs, 3 visits, $70): 32,000 x 0.38 x 0.30 x 1.1 x 3 x $70 = **$843,000**. Optimistic (42.6%, 40%, 1.4 dogs, 5 visits, $85): 32,000 x 0.426 x 0.40 x 1.4 x 5 x $85 = **$3.24 million**.

The range is wide on purpose. The base case is the planning number; the conservative case is the one to survive on.

## Step 4: count the supply

1. Search Google Maps for "dog groomer", "mobile dog grooming" and "pet grooming" across the area. List every result, including PetSmart, Petco, vet clinics that groom and home-based groomers.
2. Estimate groomers per business from their team page, photos or a phone call. If unknown, assume 2 for an independent salon, 3-4 for a big-box salon, 1 for mobile or home-based (unsourced estimates).
3. Capacity per full-time groomer: about 6 dogs a day x 5 days x 48 weeks = 1,440 grooms a year (unsourced estimate; see [02-pet-grooming capacity math](../../02-pet-grooming/capacity-scheduling/capacity-math-dogs-per-day.md)).
4. Demand in grooms: 4,413 x 1.25 x 4 = about 22,100 grooms a year.
5. Groomers the market supports: 22,100 / 1,440 = about 15.

| Result | Meaning |
|---|---|
| Counted groomers well below supported number | Under-served. Waiting lists elsewhere are your opening; advertise availability. |
| About equal | Balanced. Win on positioning and retention. |
| Counted well above | Saturated at current usage. Pick a niche (cats, large dogs, mobile, fear-free) or a different area. |

Treat 15 as a midpoint: the conservative inputs above support about 8 full-time groomers (12,038 grooms / 1,440) and the optimistic ones about 27. If you count 3 or 4 locally the area looks open; at 7 the cautious case has room for one more; if you count 30 it is crowded.

For official business counts, Census County Business Patterns and Nonemployer Statistics report NAICS 812910 (pet care except veterinary) by county; the category mixes grooming with boarding, training and sitting, and 84% of those businesses have no employees ([Census, 2017 data](https://www.census.gov/library/stories/2020/02/spending-on-pet-care-services-doubled-in-last-decade.html)). A hand count on Google Maps is more useful at zip level. Teardown method: [competitor-teardowns](../competitor-teardowns/_overview.md).

## Step 5: set a share target and back into marketing

| | Solo home-based | Mobile van | 3-groomer salon |
|---|---|---|---|
| Full book, active client households (unsourced estimates) | 250 | 300 | 1,000 |
| Share of 4,413 paying households needed | 5.7% | 6.8% | 22.7% |
| Read | Trivial; be picky | Trivial; choose zips for density | Meaningful; needs steady acquisition |

If you need under 10% of paying households, you do not need mass marketing. You need to be found and chosen by a few hundred of the right people: Google Business Profile, reviews and referrals ([google-business-profile-local-seo](../google-business-profile-local-seo/_overview.md), [reviews-and-reputation](../reviews-and-reputation/_overview.md), [referral-programs](../referral-programs/_overview.md)). If you need over 15%, budget for paid reach; see [marketing-budget-and-channel-mix](../marketing-budget-and-channel-mix/_overview.md).

## Step 6: find the gaps

Add two columns to the zip table: your active client households and your share.

| Zip | Paying households | Your clients | Your share | Action |
|---|---|---|---|---|
| 1 | 1,227 | 310 | 25% | Home turf. Retain and raise frequency. |
| 2 | 1,210 | 95 | 8% | High income, low share: top target. |
| 3 | 1,254 | 180 | 14% | Hold. Promote bath tier. |
| 4 | 722 | 15 | 2% | Highest income, almost untouched: test mailer and Nextdoor. |

## Spreadsheet template

Columns to paste into a sheet, one row per zip:

```
A Zip | B Households | C Median income | D % owner-occupied | E % detached
F Dog rate | G Usage rate | H Paying households (=B*F*G)
I Groomed dogs/HH | J Visits/yr | K Avg ticket | L Market $ (=H*I*J*K)
M My client HH | N My share (=M/H) | O My revenue | P My $ share (=O/L)
Q Competitor groomers | R Supported groomers (=H*I*J/1440) | S Gap (=R-Q)
```

## One-page market fact sheet

Fill this in and keep it with your business plan or lease application:

> **[Business Name] trade area, [year].** [N] zip codes, [N] households (US Census ACS [years]). Estimated dog-owning households: [low]-[high] (Census 38% to AVMA 42.6%). Estimated households paying for grooming: [low]-[high] (30-40% usage: APPA 2020, Consumer Reports / NORC 2022, and our judgment at the top). Estimated annual grooming spend: $[low]-$[high]. Competing groomers counted: [N] across [N] businesses. Market supports about [N] full-time groomers. [Business Name] serves [N] households, a [X]% share. Target: [X]% by [date].

## Common mistakes

- Multiplying households by the pet-ownership rate and stopping. Skipping the usage rate overstates the market about threefold.
- Using population where the formula needs households.
- Using APPA's 53% because it is the bigger number. It shows 39% more dog homes than the Census rate.
- Counting only storefront competitors and missing mobile and home-based groomers.
- Treating the output as precise. It is good to within a factor of two; that is enough to rank areas and spot gaps.

## How a groomer makes money with this

- Run steps 1-6 once, then update client counts every six months. The share table tells you exactly where the next marketing dollar goes.
- Before signing a lease or buying a second van, run the supply check with the conservative inputs. Open only where supported groomers exceed counted groomers by at least the number you will add. In the example the conservative inputs support about 8; if you count 7, there is room for one groomer, not a three-groomer salon.
- Put the fact sheet in front of landlords and lenders; a sourced range reads as competence.
- Home-based and mobile groomers: you need about 6% to 7% of paying households. Use the table to pick the two richest, closest zip codes and decline the rest.
- Salons: where share is under 10% in a high-income zip, run a 500-piece mailer or a tight-radius ad test there before spending citywide. The dollar case is in [revenue-impact.md](revenue-impact.md).
