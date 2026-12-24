---
title: Local market sizing — a worked ZIP-cluster example with step-by-step math
domain: marketing
type: market-research-segmentation
angle: local-market-sizing
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [size-your-local-market-worksheet.md, demographic-data-sources.md, site-and-territory-selection.md, benchmarks.md, scripts-and-templates.md, ../competitive-analysis/competitor-audit.md, ../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md, ../marketing-budgeting-planning/budget-sizing.md, ../../02-pet-grooming/capacity-scheduling/capacity-math-dogs-per-day.md, ../../02-pet-grooming/pricing/us-canada-price-benchmarks.md, ../../03-pet-marketing/]
sourcing: mixed
last_updated: 2026-12-24
---

# Local market sizing: how many grooming dollars are in your ZIP codes

A market size answers three questions before you sign a lease, buy a van or set an ad budget: how many dog households are within reach, how many dollars they spend on professional grooming each year, and what share you need to fill your book. This file walks through the math on a **hypothetical** three-ZIP cluster. Every local input can be pulled free in about an hour (see [demographic-data-sources.md](demographic-data-sources.md)); a fill-in version with one real ZIP code worked through is in [size-your-local-market-worksheet.md](size-your-local-market-worksheet.md), and the spreadsheet layout is in [scripts-and-templates.md](scripts-and-templates.md). A county-level method built from Census receipts is in the [industry-data sizing guide](../../08-industry-data/_how-to-size-your-local-market.md).

## The chain of multiplication

```
Households
  x dog-ownership rate            = dog households
  x share using a pro groomer     = grooming households
  x dogs groomed per household    = dogs in the market
  x paid visits per dog per year  = annual visits
  x average ticket                = annual grooming dollars
```

Each link is an estimate. Run a low, base and high case, then check the result against a top-down number built from different data.

## The inputs and where they come from

| Input | National reference value | Source |
|---|---|---|
| Households by ZIP (ZCTA) | local | ACS 5-year, table DP02 or B11001 on data.census.gov |
| Owner vs renter split | local | ACS table DP04 or B25003 |
| Dog-owning share of households | 38% (2021); 46.0% of owners, 25.2% of renters | Census American Housing Survey, confirmed at 38% by [WellBeing International](https://wellbeingintl.org/?p=15576); the tenure split is [our tabulation of the Census file](../../08-industry-data/pet-population-and-breeds/census-american-housing-survey-pets.md). High cases: AVMA 42.6% for 2025 ([dvm360](https://www.dvm360.com/view/avma-marks-national-pet-week-as-us-pet-ownership-reaches-77-5-million-households)) and APPA 53% ([APPA](https://americanpetproducts.org/news/americas-dog-owners-are-becoming-smarter-spenders)). [Why they differ](../../08-industry-data/pet-population-and-breeds/appa-vs-avma-why-they-disagree.md) |
| Share of dog owners using a professional groomer | 36% "on a regular basis"; 30% used a full-service salon in a year | [Consumer Reports / NORC, January 2022](https://article.images.consumerreports.org/prod/content/dam/surveys/Consumer_Reports_Pets_20_February_2022), 1,768 dog owners, probability panel; [APPA survey quoted in Frontiers, 2022](https://www.frontiersin.org/articles/10.3389/fvets.2022.827348/full). [All usage surveys compared](../../08-industry-data/pet-owner-demographics/grooming-usage-rates.md) |
| Paid visits per dog per year | about 4; 3.2 in homes under $45,000, 4.6 at $125,000 and over | APPA survey quoted in [Frontiers, 2022](https://www.frontiersin.org/articles/10.3389/fvets.2022.827348/full) |
| Dogs per dog household | 1.54 | Census 2021, [our tabulation](../../08-industry-data/pet-population-and-breeds/census-american-housing-survey-pets.md) |
| Average ticket | $75 | unsourced estimate; replace with your own price list |

## Worked example (hypothetical): the "Maple Ridge" cluster

Three adjoining ZCTAs. All local numbers below are invented for illustration.

### Step 1. Households and tenure

| ZCTA | Households | Owner-occupied | Renter-occupied |
|---|---|---|---|
| A (suburban single-family) | 12,400 | 72% | 28% |
| B (mixed) | 9,800 | 55% | 45% |
| C (apartments near downtown) | 7,300 | 38% | 62% |
| **Total** | **29,500** | | |

### Step 2. Dog households, adjusted for tenure

Homeowners keep dogs far more often than renters, so one flat rate overstates apartment ZIPs and understates single-family ZIPs. Rates used: 46.0% of owner households and 25.2% of renter households ([Census American Housing Survey 2021, our tabulation](../../08-industry-data/pet-population-and-breeds/census-american-housing-survey-pets.md)). Building type is a second way to do it: 47% of detached houses against 11% of homes in buildings of 50 or more units ([same survey](../../08-industry-data/pet-owner-demographics/census-ahs-2021-who-owns-dogs.md)).

- A: 12,400 x (0.72 x 0.460 + 0.28 x 0.252) = 12,400 x 0.4018 = **4,982**
- B: 9,800 x (0.55 x 0.460 + 0.45 x 0.252) = 9,800 x 0.3664 = **3,591**
- C: 7,300 x (0.38 x 0.460 + 0.62 x 0.252) = 7,300 x 0.3310 = **2,417**
- Total dog households: **10,990** (37.3% of households)

### Step 3. Three cases for demand

Assumption: a household that pays for grooming has 1.2 dogs groomed on average (unsourced estimate, below the 1.54 dogs-per-household figure because not every dog in the home is a grooming breed).

| | Low | Base | High |
|---|---|---|---|
| Share using a pro groomer | 30% | 36% | 40% |
| Grooming households | 3,297 | 3,956 | 4,396 |
| Dogs groomed (x 1.2) | 3,956 | 4,747 | 5,275 |
| Visits per dog per year | 3.2 | 4 | 4.6 |
| Annual visits | 12,659 | 18,988 | 24,265 |
| Average ticket | $65 | $75 | $85 |
| **Annual grooming dollars** | **$822,800** | **$1,424,100** | **$2,062,500** |

### Step 4. Top-down cross-check

Two independent checks, both built from spending data instead of ownership surveys.

**Check A — APPA industry totals.** APPA reports $14.3 billion in 2025 for "other services" (boarding, grooming, insurance, training, sitting, walking) ([APPA](https://americanpetproducts.org/industry-trends-and-stats)). Spread over all 129.2 million US households ([Census ACS 2020-2024, table B25003](https://data.census.gov/table/ACSDT5Y2024.B25003)), that is about $111 per household. 29,500 x $111 = about **$3.27 million** for all non-vet services. Divide by *all* households: multiplying APPA's dollars per APPA pet household by AVMA's lower pet-household rate mixes two surveys and understates the total.

**Check B — BLS Consumer Expenditure Survey.** The average US household spent $93 on pet services in 2025, out of $997 on pets ([FRED for the $997](https://fred.stlouisfed.org/series/CXUPETSLB0101M); the $93 item is recorded in [our BLS file](../../08-industry-data/consumer-spending/bls-consumer-expenditure-survey.md), and I could not re-open the BLS series on the day of this check). 29,500 x $93 = about **$2.74 million** for all pet services.

**Reconcile.** Grooming is only part of those totals. In the 2022 Economic Census it was 29.5% of receipts at pet care businesses with staff ([our Census file](../../08-industry-data/market-size-and-growth/census-economic-census-grooming-revenue.md)). Applying that share gives about $0.96 million (A) and $0.81 million (B), against a bottom-up low case of $0.82 million and base case of $1.42 million. The share is measured on pet care businesses only, so grooming sold by pet stores and vet clinics is under-represented and household surveys undercount services; the true figure may sit above both checks. **Plan on about $0.8 million and treat $1.4 million as upside.** Do not adjust an input to make the two methods meet.

### Step 5. Supply check

Count working groomers, not storefronts (see [../competitive-analysis/competitor-audit.md](../competitive-analysis/competitor-audit.md)). Hypothetical count: 6 salons, 2 big-box salons and 3 mobile vans employing 14 full-time-equivalent groomers. At 6 dogs a day and 250 days (unsourced estimate; see [capacity math](../../02-pet-grooming/capacity-scheduling/capacity-math-dogs-per-day.md)), capacity is 14 x 1,500 = 21,000 grooms a year against demand of 12,659 (low) to 18,988 (base). On paper the market has more capacity than demand, so a new shop must win clients from someone. Many groomers do not run at full capacity, so confirm with a field signal: call five competitors and ask for the next available Saturday. If most are booked two or more weeks out, demand exceeds working supply whatever the model says.

### Step 6. What share do you need?

One full-time groomer needs about 1,500 grooms a year.

- Households needed at the national average of 4 visits: 1,500 / (1.2 dogs x 4 visits) = **313 households**
- Households needed if you keep clients at 5 visits (your own cadence, not a market average): 1,500 / (1.2 x 5) = **250 households**
- Share of dog households: 313 / 10,990 = **2.8%**, or 250 / 10,990 = 2.3%
- Share of visits: 1,500 / 12,659 = 11.8% (low case) or 1,500 / 18,988 = 7.9% (base)
- Revenue at $75: 1,500 x $75 = **$112,500**

The gap between 313 and 250 is what rebooking is worth: 63 fewer clients to find for the same full calendar.

A four-groomer salon needs 1,000 to 1,250 households, or 9.1% to 11.4% of dog households, and 47% of low-case visits. That works only if competitors are turning people away or the salon pulls from neighboring ZIPs, which is the cue to widen the trade area before signing.

## Reading the result

| Finding | Decision |
|---|---|
| You need under 3% of dog households | Demand is not the constraint; focus on conversion and retention |
| You need 5-10% | Viable with strong positioning; budget for 12-18 months to fill (unsourced estimate) |
| You need over 10% | Widen the territory, niche up in price, or pick another site |
| Low-case dollars per groomer in market under $80,000 | Oversupplied; expect price pressure |

## Limits

- National rates hide local swings. Pew found 71% of rural adults own a pet versus 62% overall ([Pew Research, 2023](https://www.pewresearch.org/short-reads/2023/07/07/about-half-us-of-pet-owners-say-their-pets-are-as-much-a-part-of-their-family-as-a-human-member/)), but rural owners are not necessarily heavier grooming buyers.
- ZCTAs approximate ZIP codes and do not match them one-to-one ([Census Bureau](https://www.census.gov/programs-surveys/geography/guidance/geo-areas/zctas.html)).
- Breed mix drives grooming demand more than dog count. A ZIP full of doodles and shih tzus is worth far more than one full of labs. No national free dataset gives breed by ZIP, but some cities and counties publish dog licenses by breed and ZIP; see the list in [demographic-data-sources.md](demographic-data-sources.md).
- Canada: swap in Statistics Canada Census Profile data by forward sortation area; see [demographic-data-sources.md](demographic-data-sources.md).

## How a groomer makes money with this

1. Pull households and owner/renter split for your 3-6 ZCTAs tonight and run the chain with the low-case inputs. It takes under an hour.
2. Divide your annual capacity by low-case annual visits. If you need more than 25% of those visits, or more than 10% of dog households, add ZIPs or rethink the site before spending on a lease or wrap.
3. Rank ZIPs by dog households per competitor groomer and put the first ad dollars, EDDM routes and door hangers in the top one.
4. Use the dollars-per-ZIP figure to cap ad spend: a ZIP worth $400,000 a year in grooming cannot justify the same budget as one worth $1.2 million.
5. Re-run the model each year with new ACS data and your own client counts by ZIP to see where your penetration is lowest.
