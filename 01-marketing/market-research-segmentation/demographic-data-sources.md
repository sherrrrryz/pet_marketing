---
title: Demographic and pet-ownership data sources (US and Canada) with links
domain: marketing
type: market-research-segmentation
angle: demographic-data-sources
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [size-your-local-market-worksheet.md, local-market-sizing.md, tools-and-vendors.md, benchmarks.md, site-and-territory-selection.md, ../direct-mail-offline/mailing-lists-and-targeting.md, ../competitive-analysis/competitor-audit.md, ../../02-pet-grooming/unit-economics/canada-adjustments.md, ../../03-pet-marketing/]
sourcing: web-researched
last_updated: 2026-12-24
---

# Demographic and pet-ownership data sources

Everything needed to size a local grooming market is free. This file lists each source, what to pull from it, and its traps. Paid tools are in [tools-and-vendors.md](tools-and-vendors.md).

## 1. US Census Bureau — American Community Survey (ACS)

**Where:** data.census.gov. The site is live and free.

**Steps for one ZIP:**

1. Open data.census.gov and click **Explore Filters** (the button was called "Advanced Search" until a [2026 redesign](https://www.census.gov/data/what-is-data-census-gov/developmental-update.2026.html)).
2. Under Geographies choose **ZIP Code Tabulation Area**, then your state and ZIP. Do not pick "5-digit ZIP Code": that option returns business counts, not households ([Census FAQ](https://www.census.gov/data/what-is-data-census-gov/guidance-for-data-users/frequently-asked-questions/how-can-i-find-data-for-zip-codes-on-data-census-gov.html)).
3. Type the table ID in the search box, for example `B25003`, and open the table marked **ACS 5-Year Estimates Detailed Tables**, 2024.
4. Read the Estimate and the Margin of Error columns. Copy both.

**Shortcut:** put your ZIP at the end of this address: `https://data.census.gov/table/ACSDT5Y2024.B25003?g=860XX00US15237`. Swap `B25003` for `B19013` (income) or `B25024` (building type). My tools were refused by the site, so I checked the numbers in the Census Bureau's [bulk table files](https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/) and took the menu wording from the Census pages above; labels on screen may differ slightly.

The newest 5-year set is 2020-2024. The 2021-2025 set is expected in January 2027 (per search summary of [Novogradac](https://www.novoco.com/news/census-bureau-announces-january-2027-release-of-2021-2025-acs-data)).

**Use the 5-year estimates.** They are the ones published for ZCTAs and tracts, and they reach down to block groups ([Census ACS handbook, glossary](https://www.census.gov/content/dam/Census/library/publications/2020/acs/acs_general_handbook_2020_ch12.pdf)).

| What you need | Table ID |
|---|---|
| Total households, household type | DP02 or B11001 |
| Median household income, income brackets | DP03, S1901 or B19013 / B19001 |
| Owner vs renter, units in structure (single-family vs apartments) | DP04, B25003, B25024 |
| Age distribution | DP05 or B01001 |

**Traps**

- **ZCTA is not ZIP.** ZCTAs are Census-built areas that approximate USPS ZIP codes. Each census block is given the ZIP used by most of its addresses, and not every valid ZIP has a ZCTA ([Census Bureau ZCTA guidance](https://www.census.gov/programs-surveys/geography/guidance/geo-areas/zctas.html)). Check the ZCTA map against the streets you plan to serve.
- **Margins of error.** Every ACS estimate is published with a 90% margin of error ([Census ACS handbook, glossary](https://www.census.gov/content/dam/Census/library/publications/2020/acs/acs_general_handbook_2020_ch12.pdf)). In ZIP 15237 the household count is 18,250 plus or minus 620 (3%), but its 174 duplexes carry plus or minus 79 (45%). Totals are reliable; narrow slices are not. Add ZCTAs together before trusting a narrow slice.
- **Lag.** 5-year data averages 60 months, so a subdivision built last year is missing. Supplement with building-permit news and a drive through the area.
- The Census Bureau does not ask about pets in the ACS. Pet rates come from the sources in sections 5-7.

## 2. Census Business Builder (CBB)

**Where:** [census.gov/data/data-tools/cbb.html](https://www.census.gov/data/data-tools/cbb.html). Free and current: version 5.13 added 2023 business counts and 2025 building permits (same page, revised December 2026).

**Steps** ([Census instructions](https://www.census.gov/content/dam/Census/data/data-tools/cbb/cbb-overview-instructions.pdf)):

1. Open the tool and enter your county in the search box, or use My Location.
2. Pick the industry: search `812910`.
3. Open the map variables menu. Under "my customers" view households, income and housing; under "consumer spending" view the Esri estimates. Both go down to ZIP and tract.
4. Under "other businesses like mine" view establishments. **Set the map to county or city first.**
5. Use region view to combine your ZIPs, then create and download the report.

**What it will not do:** business counts are not shown by ZIP or tract, because Census suppresses small numbers ([Census tips sheet](https://www.census.gov/content/dam/Census/data/data-tools/cbb/cbb-tips-tricks.pdf)). For staffed competitors in one ZIP, use section 3.

NAICS 812910 is "Pet Care (except Veterinary) Services", covering grooming, boarding, training and sitting ([Census Bureau](https://www.census.gov/library/stories/2020/02/spending-on-pet-care-services-doubled-in-last-decade.html)). CBB is the fastest way to get a first map without learning table IDs.

## 3. Census business counts — competitors on paper

- **County Business Patterns / ZIP Code Business Patterns:** employer establishments by NAICS code, including by ZIP. On data.census.gov choose the geography "5-digit ZIP Code" and search `CB2300CBP 812910`; ZIPs with very few businesses may not appear ([what the file shows](../../08-industry-data/business-counts-and-employment/census-county-business-patterns.md)).
- **Nonemployer Statistics:** self-employed businesses with no payroll, at county level.

**The trap that matters most:** 162,773 US pet care businesses had no employees in 2024, against 25,551 staffed locations in 2023 ([Nonemployer Statistics](../../08-industry-data/business-counts-and-employment/census-nonemployer-statistics.md)). In 2017, 84% of US pet care service businesses were nonemployers, and the sector had over 100,000 businesses in total ([Census Bureau](https://www.census.gov/library/stories/2020/02/spending-on-pet-care-services-doubled-in-last-decade.html)). An employer-only count misses most solo and home-based groomers. Always finish with a Google Maps, Facebook and Nextdoor sweep ([../competitive-analysis/competitor-audit.md](../competitive-analysis/competitor-audit.md)). The same Census story reports that 42% of employer pet-care establishments offered grooming and 28% boarding in the 2012 Economic Census, so the NAICS count also includes many non-groomers.

## 4. Bureau of Labor Statistics (BLS)

| Program | Use | Link |
|---|---|---|
| Consumer Expenditure Survey | Average household spending on pets, $997 in 2025 ([FRED](https://fred.stlouisfed.org/series/CXUPETSLB0101M)), of which $93 was pet services ([income and region splits](../../08-industry-data/consumer-spending/bls-consumer-expenditure-survey.md)); a top-down check on market size. Pet care services were 9% of pet spending in 2021, behind vet services (35%) and food (33%). Gen X households spent the most on pet services: $92 a year in 2021 versus $70 for boomers and $67 for millennials, averaged across owners and non-owners | [BLS Economics Daily](https://www.bls.gov/opub/ted/2024/generation-x-outspent-baby-boomers-in-pet-care-services-from-2018-21.htm) |
| Occupational Outlook Handbook / OEWS | Local wages for animal caretakers, the occupation group that includes groomers. US median for animal caretakers was $35,360 in May 2025; 413,000 animal care and service jobs in 2025; 11% projected growth 2025-35 | [BLS OOH](https://www.bls.gov/ooh/personal-care-and-service/animal-care-and-service-workers.htm) |
| QCEW | Yearly count of staffed pet care locations, jobs and payroll in your county. Open the address with your five-digit county code at the end and find industry `812910`. Allegheny County, PA (42003) had 128 locations and 1,048 jobs in 2025. Compare counties in [our county table](../../08-industry-data/regional-and-state-data/pet-care-by-county.md) | [Example file](https://data.bls.gov/cew/data/api/2025/a/area/42003.csv) |

Local wages matter for market research because they indicate both what staff will cost and what the area's service prices can bear.

## 5. AVMA — pet ownership rates

**Where:** [AVMA US pet ownership statistics](https://www.avma.org/resources-tools/reports-statistics/us-pet-ownership-statistics) (headline figures free; the page did not load for automated fetching, so the figures below come from secondary coverage). The full 2025 Pet Ownership and Demographics Sourcebook is free to AVMA members and $475 for others (per search summary; the 2024 edition was $375).

- 2025: 42.6% of US households owned a dog and 32.6% a cat; 87.3 million dogs; 77.5 million households (58.6%) with any pet ([dvm360](https://www.dvm360.com/view/avma-marks-national-pet-week-as-us-pet-ownership-reaches-77-5-million-households)). The dog share was 45.5% a year earlier ([GlobalPETS](https://globalpetindustry.com/article/us-more-pets-but-less-spending-on-supplies-and-vet-visits)). Plans quoting 45.5% are out of date.
- Dog owners spent $1,740 on their pets in 2024, down from $1,852 (GlobalPETS).

## 6. APPA — ownership and industry spending

**Where:** [APPA industry trends and stats](https://americanpetproducts.org/industry-trends-and-stats).

- Total US pet industry spending: $158 billion in 2025. "Other services" (boarding, grooming, insurance, training, sitting, walking): $14.3 billion in 2025, projected $14.9 billion for 2026. 95 million households own a pet (same page).
- 71 million dog-owning households in 2025, or 53% of households (a survey of online volunteers; Census counted 38% in 2021); 51% of dog owners groom at home; spending on salon and mobile grooming declined in 2025 ([APPA 2026 Dog Report release](https://americanpetproducts.org/news/americas-dog-owners-are-becoming-smarter-spenders)).

**The surveys disagree.** Census 38%, AVMA 42.6%, APPA 53% of households with a dog. For a lease or loan decision use Census and show AVMA as the high case ([why they differ](../../08-industry-data/pet-population-and-breeds/appa-vs-avma-why-they-disagree.md)).

## 7. Other US sources

- **American Housing Survey (Census/HUD), 2021: the best dog-ownership rate.** 38% of households, 46.0% of owners and 25.2% of renters, 47% of detached houses and 11% of homes in buildings of 50+ units ([our tabulation](../../08-industry-data/pet-owner-demographics/census-ahs-2021-who-owns-dogs.md); the 38% is confirmed by [WellBeing International](https://wellbeingintl.org/?p=15576)). It has not asked about pets since.
- **Pew Research Center:** 62% of US adults own a pet; 71% in rural areas; partnered and married adults own at higher rates than never-married adults ([Pew, 2023](https://www.pewresearch.org/short-reads/2023/07/07/about-half-us-of-pet-owners-say-their-pets-are-as-much-a-part-of-their-family-as-a-human-member/)).
- **USPS EDDM tool:** household counts by carrier route with age, household-size and income filters drawn from Census data ([USPS](https://www.usps.com/business/every-door-direct-mail.htm)). Carrier routes are far smaller than ZIPs, which makes this the best free tool for neighborhood-level targeting. See [../direct-mail-offline/eddm-and-postcards.md](../direct-mail-offline/eddm-and-postcards.md).
- **Dog licenses by breed and ZIP.** The only free source that shows breed. See the table below.

### Where dog-license data is published

| Place | What you get | Checked December 2026 |
|---|---|---|
| Allegheny County, PA (Pittsburgh suburbs; city dogs excluded) | Breed, color, ZIP, license date; yearly and lifetime files | [Open and current](https://data.wprdc.org/dataset/allegheny-county-dog-licenses); 62,785 yearly licenses in the 2025 file |
| New York City | Breed, birth year, ZIP | [Open](https://data.cityofnewyork.us/resource/nu7n-tubp.json); 819,323 rows, but it stacks yearly extracts, so filter to one |
| Seattle | Species, breeds, ZIP | [Open](https://data.seattle.gov/resource/jguv-t9rb.json); 25,617 dogs |
| Louisville, KY | License records with ZIP, breed and **rabies vaccination date** | [Listed on data.gov](https://catalog.data.gov/dataset/louisville-metro-ky-animal-license-data-5-years-coverage-up-to-last-30-days-8a8fa) (per search summary; page returned an error when opened) |
| Toronto | Breed, first three postal characters | [Breed counts for Toronto, New York and Seattle](../../08-industry-data/pet-population-and-breeds/dog-license-open-data-nyc-seattle-toronto.md) |

**Rabies records.** Louisville is the only one I found with a vaccination field open to the public. Elsewhere, assume rabies certificates sit with the vet or county and are not downloadable.

**If your area is not listed:** search "[county] dog license open data". If nothing appears, email the county clerk, treasurer or animal services: "Please send the number of active dog licenses by ZIP code and breed for the last full year. I do not need names or addresses." Public-records rules and fees differ by state.

**Read licenses as a floor.** In ZIP 15237 the 5,635 licenses equal about 49% of the dogs the Census rates predict ([worked example](size-your-local-market-worksheet.md)). Use them for breed mix and for ranking ZIPs, not totals.

## 8. Canada

- **Statistics Canada Census Profile, 2021 Census:** population, households, income and dwellings; forward sortation area (FSA, the first three postal-code characters) is an available geography ([Statistics Canada](https://www12.statcan.gc.ca/census-recensement/2021/dp-pd/prof/about-apropos/about-apropos.cfm?Lang=E), per search summary). The next census is 2026, with results released over the following years.
- **CRA individual tax statistics by FSA:** income from tax filings at the same geography ([Canada Revenue Agency](https://www.canada.ca/en/revenue-agency/programs/about-canada-revenue-agency-cra/income-statistics-gst-hst-statistics/individual-tax-statistics-fsa.html), per search summary).
- **Statistics Canada on pets:** 21% of households owned a cat in 2023 (29% outside census metropolitan areas, 19% inside), and Canada had 6,687 pet care (except veterinary) business locations in December 2024 ([Statistics Canada](https://www.statcan.gc.ca/o1/en/plus/8382-cats-stats)). I found no Statistics Canada dog-ownership rate.
- **Canadian Animal Health Institute (CAHI):** biennial pet population survey run by Leger. The 2024 edition reports about 7.2 million dogs and 8.2 million cats, with pets in more than half of households ([CAHI](https://cahi-icsa.ca/canadian-pet-population-survey-highlights-the-importance-of-access-to-veterinary-care)). More Canadian sources: [industry-data Canada folder](../../08-industry-data/canada/_overview.md).

## Pull order (60 minutes)

1. CBB county map for NAICS 812910, then households and income by ZIP (10 min).
2. data.census.gov: DP02, DP03, DP04 for each ZCTA; copy households, median income, owner share, single-family share (20 min).
3. Google Maps sweep for groomers in and within 2 miles of the area (15 min).
4. USPS EDDM tool for route-level household counts in the best two ZIPs (10 min).
5. Paste into [size-your-local-market-worksheet.md](size-your-local-market-worksheet.md) (5 min).

## How a groomer makes money with this

- Replace gut feel with four numbers per ZIP: households, owner share, median income and competing groomers. Those four decide where to advertise first.
- Use the Census rate, not the APPA rate, in any plan a lender or landlord will read; a conservative, sourced model is more credible and protects you from an oversized lease.
- Use EDDM route data to mail only the carrier routes that match your best clients at $0.26 per piece postage ([USPS](https://www.usps.com/business/every-door-direct-mail.htm)) instead of blanketing a ZIP.
- Pull BLS wage data before setting pay or prices in a new territory so labor cost and price level are checked against the area.
