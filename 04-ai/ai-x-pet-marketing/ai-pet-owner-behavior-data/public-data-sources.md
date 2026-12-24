---
title: Public data sources on pet owners - what is free, what costs money, what each is good for
domain: ai
type: ai-pet-owner-behavior-data
angle: public-data-sources
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, first-party-data-you-already-have.md, pet-owner-ai-adoption-stats.md, prompts-and-templates.md, ../../ai-x-marketing/ai-market-research/_overview.md, ../../tools-landscape/_overview.md, ../../../01-marketing/market-research-segmentation/demographic-data-sources.md, ../../../01-marketing/market-research-segmentation/local-market-sizing.md, ../../../03-pet-marketing/pet-owner-demographics-and-spending/ownership-statistics.md, ../../../06-skills/research-and-competitive-intelligence/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Public data sources on pet owners

General demographic sources are catalogued in [01-marketing: demographic-data-sources.md](../../../01-marketing/market-research-segmentation/demographic-data-sources.md), and the pet ownership and spending figures themselves are in [03-pet-marketing: pet-owner-demographics-and-spending](../../../03-pet-marketing/pet-owner-demographics-and-spending/fundamentals.md). This file is a buyer's guide: which sources a groomer should actually open, what they cost, how to pull them with an AI assistant, and which are not worth the money.

## Source table

| Source | What it gives | Cost (as of Dec 2026) | Freshness | Local detail | Worth it for a groomer? |
|---|---|---|---|---|---|
| **Census ACS 5-year** (data.census.gov) | Households, age, income, housing type, owner vs renter by ZIP code area | Free | Annual release; 5-year pooled, so slow to move | ZIP code tabulation area (ZCTA) | Yes. The core local source |
| **BLS Consumer Expenditure Survey** (also on FRED) | Household spending on pets by age, income, region | Free | Annual, lagged about a year | National and region only | Yes, for sizing; one number is enough |
| **Google Trends** | Relative search interest over time and by metro | Free | Near real time | State and metro | Yes, for seasonality and comparing terms |
| **Google Business Profile Performance** | Your own search terms, calls, directions | Free | Monthly | Your listing | Yes (first-party; see [first-party file](first-party-data-you-already-have.md)) |
| **Pew Research Center** | AI and technology use by age, high-quality method | Free | A few reports a year | National | Yes, as the reference for AI adoption |
| **BrightLocal research** | Local search and review behaviour, including AI | Free to read | Annual and mid-year | National | Yes. Vendor-run but transparent about sample |
| **SOCi, Yext, Yelp-commissioned surveys** | Local discovery and AI trust | Free (some behind email forms) | Annual | National | Read the summaries; vendor framing |
| **APPA State of the Industry / National Pet Owners Survey** | Ownership by species and generation, industry spend | Headlines free in press releases; full reports for members or purchase (price not confirmed in search results; unverified, check APPA) | Annual | National | Headlines only. Do not buy |
| **AVMA Pet Ownership and Demographics Sourcebook** | Pet population, owner demographics, acquisition, spending | Free to AVMA members; reported at $475 to nonmembers for the 2025 edition and $375 for 2024 (prices not verified: the [store page](https://ebusiness.avma.org/ProductCatalog/product.aspx?ID=2279) showed no product in Dec 2026; ask AVMA) | Annual | National, some regional | No, unless planning multiple locations. A vet contact who is a member can look things up |
| **HABRI research** | Human-animal bond studies including the 2026 AI and pet health study | Free summaries | Occasional | National | Read once |
| **Packaged Facts** | Paid market reports, e.g. US Pet Market Outlook 2026-2027 projecting a 3.9% annual growth rate 2025-2030 ([listing](https://www.marketresearch.com/Packaged-Facts-v768/Pet-Outlook-44876408/)) | Paid; typically thousands of dollars per report (unsourced estimate; price not in search results) | Annual | National | No. Trade press quotes the headlines |
| **City or county pet licensing records** | Licensed dogs by ZIP, sometimes breed | Often free on a city open-data portal or by records request; varies by city | Varies | Very local | Yes where available. Under-counts, since many dogs are unlicensed |
| **Trade press** (Pet Age, PetfoodIndustry, Global Pet Industry, dvm360) | Summaries of all the paid reports | Free, some registration | Weekly | National | Yes, 15 minutes a quarter |
| **Paid consumer data** (Esri, Claritas, data brokers) | Modelled pet ownership and spend by block group | Hundreds to thousands of dollars (unsourced estimate) | Annual | Block group | Only for site selection of a second location. See [site and territory selection](../../../01-marketing/market-research-segmentation/site-and-territory-selection.md) |

## How to use the three sources that matter locally

### 1. Census ACS: who lives in your ZIP codes

The Census Bureau publishes demographic tables for ZIP Code Tabulation Areas, its approximation of postal ZIP codes; on data.census.gov you choose "ZIP Code Tabulation Area" in the geography filter, and only the 5-year estimates cover them ([Census Bureau FAQ](https://www.census.gov/data/what-is-data-census-gov/guidance-for-data-users/frequently-asked-questions/how-can-i-find-data-for-zip-codes-on-data-census-gov.html)). Some postal ZIPs have no ZCTA.

Tables to pull for each ZIP you serve:

| Table | Content | Why |
|---|---|---|
| DP05 | Age and sex | Generational mix (see [generational-differences.md](generational-differences.md)) |
| S1901 | Household income distribution ([table page](https://data.census.gov/table/ACSST1Y2021.S1901)) | Share of households above $100k, your premium and mobile market |
| B19013 | Median household income | One-number comparison between ZIPs |
| DP04 | Housing: owner-occupied vs rented, single-family vs apartments | Homeowners in houses own more dogs and suit mobile grooming (direction supported by ownership data in the 03 file; size is an unsourced estimate) |

**Estimating dogs and grooming demand in a ZIP.** Multiply households by a dog-ownership rate, then by the share that pay for grooming. Census found a dog in 38% of homes in 2021 ([Census housing survey](../../../08-industry-data/pet-population-and-breeds/census-american-housing-survey-pets.md)). AVMA's 42.6% for 2025 ([dvm360](https://www.dvm360.com/view/avma-marks-national-pet-week-as-us-pet-ownership-reaches-77-5-million-households), read Dec 2026) is a fair high case. APPA's widely quoted 53% ([APPA release](https://americanpetproducts.org/news/u.s.-pet-industry-reaches-158-billion-in-2025-poised-for-continued-growth-in-2026)) comes from an online volunteer panel and overstates dog homes by about 39% against Census, so do not multiply by it ([why they differ](../../../08-industry-data/pet-population-and-breeds/appa-vs-avma-why-they-disagree.md)).

Worked example for one suburban ZIP with 12,000 households:

| Step | Low | High | Basis |
|---|---|---|---|
| Dog-owning households | 12,000 x 38% = 4,560 | 12,000 x 42.6% = 5,112 | Census 2021; AVMA 2025 |
| Use a professional groomer regularly | x 36% = 1,642 | x 36% = 1,840 | [Consumer Reports and NORC](../../../08-industry-data/pet-owner-demographics/consumer-reports-norc-2022-grooming.md), 2022 |
| Annual grooming spend per household | x $320 = $525,000 | x $480 = $883,000 | About 4 visits ([APPA, 2020](../../../08-industry-data/pet-owner-demographics/grooming-usage-rates.md)) or 6 visits (unsourced high case) x $80; one dog per home, so homes with two dogs add to it |

A solo mobile groomer at $110 x 6 dogs x 5 days x 48 weeks grosses $158,400. That is 18% to 30% of everything this one ZIP spends on grooming, and salons already hold most of it. So one ZIP will not fill a van. Plan on a cluster of four to six neighbouring ZIPs, at a 3% to 8% share of each, and drop any ZIP that is not next to another one.

### 2. Google Trends: when and what people search

Google Trends shows interest on a relative 0-100 scale, not search counts, and lets you drill from country to state to metro area in the US ([Google Trends Help](https://support.google.com/trends/answer/4355212)). Google itself cautions that it is not a polling tool.

Useful comparisons (run them yourself; no seasonality figures for grooming terms were found in research, so none are quoted here):

- "dog groomer near me" vs "mobile dog grooming" vs "cat groomer", 5 years, your state or metro: direction of each market.
- "dog grooming" over 5 years: look for the repeating peaks (many groomers report pre-holiday and early-summer peaks; unsourced) and schedule promotions for the troughs.
- "doodle grooming", "dog deshedding", "dog nail trim near me": demand for specific services you could feature.

For actual monthly search counts you need Google Ads Keyword Planner (free with an ads account) or a paid SEO tool; see [ai-for-local-seo](../../ai-x-marketing/ai-for-local-seo/_overview.md).

### 3. BLS: one spending number by age

Average annual household spending on pets in 2024 by age of the household reference person, from BLS Consumer Expenditure data on FRED: [25-34: $831](https://fred.stlouisfed.org/data/CXUPETSLB0403M); [35-44: $866](https://fred.stlouisfed.org/data/CXUPETSLB0404M); [55-64: $959](https://fred.stlouisfed.org/data/CXUPETSLB0406M); [65-74: $779](https://fred.stlouisfed.org/data/CXUPETSLB0408M); [75+: $714](https://fred.stlouisfed.org/data/CXUPETSLB0409M). These cover all households including those with no pet, and all pet spending, not grooming. Use them to rank age groups, not to forecast revenue.

## Letting an AI assistant fetch and combine these

AI research tools (ChatGPT, Gemini, Claude and Perplexity all have a search or "deep research" mode as of Dec 2026; plan limits unverified, see [tools-landscape](../../tools-landscape/_overview.md)) can pull Census figures and build the table above in minutes. They also misread tables and invent figures. Use this prompt and check two cells by hand.

```
Act as a market analyst for a dog grooming business.
ZIP codes I serve: [list].
1. From the latest Census ACS 5-year estimates, give for each ZIP:
   total households, median household income (B19013), share of
   households with income over $100k (S1901), share owner-occupied
   (DP04), share of population aged 25-44 and 65+ (DP05).
2. Give the direct data.census.gov link for every figure and the
   ACS vintage (years covered).
3. If you could not open a table, write "not retrieved" in that
   cell. Never estimate a Census figure.
4. Then, separately and labelled as my assumptions not data, apply
   dog ownership of 38% (low) and 42.6% (high) of households and a
   groomer-usage rate of 36%, and show
   estimated grooming households per ZIP.
5. Rank the ZIPs by estimated grooming households over $100k
   income.
```

Checks: open two of the links and confirm the numbers; confirm the vintage is the same for every ZIP; confirm it did not swap a postal ZIP for a neighbouring ZCTA.

## Reading survey sources without being fooled

| Check | Why it matters | Example from this folder |
|---|---|---|
| Who paid? | Sponsors ask questions that flatter their product | A pet food brand's survey is headlined "55% of pet owners ask AI for nutrition advice", yet only 43% of its sample had used AI for pet health or nutrition |
| Who was asked? | "Pet owners", "AI users" and "US adults" are different bases | ChatGPT's 31% is of AI users, not of consumers |
| What exactly was asked? | "Ever used" beats "used last month" every time | 45% ever used AI for local recommendations; 8% started there last time |
| How were they recruited? | Online opt-in panels over-represent the very online | Any survey run through a polling app |
| How big and when? | Under 500 gives wide error; AI figures age in months | A 2024 Gen Z search study still quoted in 2026 |
| Is it the original? | Trade summaries drop caveats | Most figures here were read from summaries; noted in each file |

## How a groomer makes money with this

1. **One hour, once:** pull the four Census tables for every ZIP you serve (or have an AI assistant do it and spot-check). Rank ZIPs by households over $100k. Compare with revenue by ZIP from your own export. A high-income ZIP next door that sends you few clients is the cheapest growth target you have: mailers, a Nextdoor presence, a vet partner there.
2. **Mobile:** use the ranking to choose which ZIPs get route days and which get a polite "not currently in our service area". Fewer, richer, closer ZIPs raise dogs per day. One extra dog a day at $110 across 240 working days is $26,400 a year in sales, about $22,600 after van costs and before paying yourself, if the demand is there to fill it.
3. **15 minutes a quarter:** Google Trends for your three main terms in your metro; move a promotion to the trough months.
4. **Spend $0 on paid reports.** The headlines a single shop needs usually appear free in trade press.
5. **Opening a second location or buying a franchise territory** is the one case for paid local data; even then, start with the free Census pull and your own revenue-by-ZIP map.
