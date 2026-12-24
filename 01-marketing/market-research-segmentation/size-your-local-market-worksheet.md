---
title: Size your local market — a fill-in worksheet with one real ZIP code worked through
domain: marketing
type: market-research-segmentation
angle: size-your-local-market-worksheet
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [local-market-sizing.md, demographic-data-sources.md, site-and-territory-selection.md, scripts-and-templates.md, ../competitive-analysis/competitor-audit.md, ../../08-industry-data/_how-to-size-your-local-market.md, ../../03-pet-marketing/pet-owner-demographics-and-spending/sizing-your-local-market.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Size your local market: the worksheet

About 45 minutes for one ZIP. You go from households, to dogs, to grooms, to the share you can realistically win. Do each ZIP you serve, then add them up.

**Worked example:** ZIP 15237, in the northern suburbs of Pittsburgh, Pennsylvania. **Answer: about $430,000 to $970,000 a year in grooming, room for perhaps 4 to 9 full-time groomers in total, and not enough on its own for a new three-chair salon.**

Every line carries a label:

- **FACT**: a published figure for this ZIP or a national survey, with its source.
- **SURVEY**: a national habit applied to your ZIP. Your area may differ.
- **ASSUMPTION**: a judgement nobody publishes. Replace it with your own number.

The reasoning behind the method is in [local-market-sizing.md](local-market-sizing.md). For a whole county, use the [industry-data guide](../../08-industry-data/_how-to-size-your-local-market.md).

## Step 1. Households

Look up table B25003 for your ZIP ([click-by-click steps](demographic-data-sources.md)).

| Line | ZIP 15237 | Label | Yours |
|---|---|---|---|
| A. Households | 18,250 (plus or minus 620) | FACT | ______ |
| B. Owner homes | 13,991 | FACT | ______ |
| C. Renter homes | 4,259 | FACT | ______ |
| Median household income (table B19013) | $109,895, against $80,734 for the US | FACT | ______ |

Source: Census Bureau, American Community Survey 2020-2024, [table B25003](https://data.census.gov/table/ACSDT5Y2024.B25003?g=860XX00US15237) and [B19013](https://data.census.gov/table/ACSDT5Y2024.B19013?g=860XX00US15237), read from the [Census bulk files](https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/).

## Step 2. Homes with a dog

| Line | Math | ZIP 15237 | Label | Yours |
|---|---|---|---|---|
| D. Owner homes with a dog | B x 0.460 | 6,436 | SURVEY | ______ |
| E. Renter homes with a dog | C x 0.252 | 1,073 | SURVEY | ______ |
| **F. Dog homes** | D + E | **7,509** (41% of homes) | | ______ |

The rates come from the Census Bureau's 2021 housing survey ([our tabulation](../../08-industry-data/pet-population-and-breeds/census-american-housing-survey-pets.md)).

**For the low case**, use your region's rate if it is lower. The Mid-Atlantic rate is 31.7% ([regional table](../../08-industry-data/pet-owner-demographics/census-ahs-2021-who-owns-dogs.md)): 18,250 x 0.317 = **5,785 dog homes**.

### Check it against dog licenses, if your county posts them

Allegheny County publishes licenses by breed and ZIP ([open data](https://data.wprdc.org/dataset/allegheny-county-dog-licenses)). My count for owners in 15237:

| | Count | Label |
|---|---|---|
| Yearly licenses, 2025 file | 2,706 | FACT |
| Lifetime licenses, all years | 2,929 | FACT |
| Total | 5,635 | |
| Dogs the model predicts: 7,509 x 1.54 per home | 11,564 | SURVEY |
| Licensed share | 49% | |

Licenses are a floor: many dogs are never licensed. A licensed share above 100% would mean the dog-home estimate is too low. Lifetime files also keep some dogs that have died.

The breed list is the bonus. About 1,250 of the 5,635 (22%) are breeds or crosses that need regular haircuts: doodles and poodle crosses, Yorkies, Shih Tzus, schnauzers, spaniels, bichons, Havanese and similar. That is my grouping. Another 13% are listed only as "mixed" or have no breed, so the real share is higher.

## Step 3. Homes that pay, and grooms a year

| Line | Low | Base | High | Label |
|---|---|---|---|---|
| F. Dog homes | 5,785 | 7,509 | 7,509 | from step 2 |
| G. Share using a groomer | 30% | 36% | 40% | SURVEY |
| H. Paying homes (F x G) | 1,736 | 2,703 | 3,004 | |
| I. Dogs groomed per paying home | 1.2 | 1.2 | 1.2 | ASSUMPTION |
| J. Dogs groomed (H x I) | 2,083 | 3,244 | 3,605 | |
| K. Visits per dog per year | 3.2 | 4 | 4.6 | SURVEY |
| **L. Grooms a year** (J x K) | **6,666** | **12,976** | **16,583** | |
| M. Average ticket | $65 | $75 | $85 | ASSUMPTION: use your own |
| **N. Dollars a year** (L x M) | **$433,000** | **$973,000** | **$1,410,000** | |
| Yours | ______ | ______ | ______ | |

- **36%** is the share of dog owners who use a groomer regularly ([Consumer Reports / NORC, 2022](https://article.images.consumerreports.org/prod/content/dam/surveys/Consumer_Reports_Pets_20_February_2022)). **30%** used a full-service salon in APPA's survey, and the visit counts are from the same place: about 4 on average, 3.2 in homes under $45,000 and 4.6 at $125,000 and over ([Frontiers in Veterinary Science, 2022](https://www.frontiersin.org/articles/10.3389/fvets.2022.827348/full)). **40%** is a high-case ASSUMPTION at the top of [published usage rates](../../08-industry-data/pet-owner-demographics/grooming-usage-rates.md).

## Step 4. Check it against real spending

| Line | Math | ZIP 15237 | Label | Yours |
|---|---|---|---|---|
| O. Pet services spending | A x $93 | $1.70 million | SURVEY | ______ |
| **P. Grooming part** | O x 29.5% | **$501,000** | SURVEY | ______ |

The $93 is the national average per household in 2025 ([BLS figures](../../08-industry-data/consumer-spending/bls-consumer-expenditure-survey.md)). The 29.5% is grooming's share of receipts at staffed pet care businesses in 2022 ([Census figures](../../08-industry-data/market-size-and-growth/census-economic-census-grooming-revenue.md)).

**Reading it.** $501,000 falls between the low and base cases. This ZIP earns 36% more than the national median, so its true figure is probably above the national-average check. Plan on the low case, hope for the base, ignore the high. Never change an input to make the two methods match.

## Step 5. Who is already serving them?

Count groomers, not shops, with the [competitor audit](../competitive-analysis/competitor-audit.md). I did not count competitors in 15237, so the count below is a **made-up 6** to show the math.

| Line | Low | Base | Label | Yours |
|---|---|---|---|---|
| Q. Groomers the ZIP can keep busy (L / 1,500) | 4.4 | 8.7 | 1,500 grooms a year each is an ASSUMPTION | ______ |
| R. Groomers there now | 6 | 6 | HYPOTHETICAL | ______ |
| S. Room for more (Q - R) | -1.6 | +2.7 | | ______ |
| T. Even split if you join: L / (R + 1) | 952 grooms | 1,854 grooms, capped at your 1,500 | | ______ |

Then call five of them and ask for the next Saturday opening. Mostly two weeks or more: trust the base case. Openings this week: trust the low case.

## Step 6. Your realistic share

| | Solo groomer | Three-chair salon |
|---|---|---|
| U. Grooms a year when full (ASSUMPTION) | 1,500 | 4,500 |
| V. Client homes needed: U / (1.2 x 4 visits) | 313 | 938 |
| W. Share of dog homes (V / F base) | 4.2% | 12.5% |
| X. Share of low-case grooms (U / L low) | 23% | 68% |
| X. Share of base-case grooms (U / L base) | 12% | 35% |
| Revenue when full at $75 | $112,500 | $337,500 |

| Share of low-case grooms you need | What to do |
|---|---|
| Under 10% | Go. Finding clients will not be the hard part |
| 10% to 25% | Go only with a clear edge, or add ZIPs |
| Over 25% | Add ZIPs, start with fewer chairs, or choose another place |

These cut-offs are rules of thumb (unsourced estimates).

**Verdict for 15237:**

- **Solo or home-based:** workable. An even split gives 952 grooms ($61,900 at $65) in the low case and a full book ($112,500 at $75) in the base case. Adding one similar ZIP next door roughly halves the share needed.
- **Three chairs:** not from this ZIP alone. It would need 68% of low-case grooms. Add at least three neighboring ZIPs of the same size to bring that near 17%, and re-run the sheet with their real figures.
- **Better than more clients: more visits.** At 6 visits instead of 4, a solo needs 208 homes, not 313.

## Blank version to copy

```
ZIP ________   Date ________
A Households ______  B Owners ______  C Renters ______
F Dog homes = B x 0.460 + C x 0.252 = ______   (low: A x regional rate = ______)
H Paying homes = F x 0.30 / 0.36 = ______ / ______
J Dogs = H x 1.2 = ______ / ______
L Grooms = J x 3.2 / 4 = ______ / ______
N Dollars = L x my ticket $____ = ______ / ______
P Check = A x $93 x 0.295 = ______
R Groomers there now ______   T Even split = L / (R + 1) = ______ / ______
V Homes I need = my yearly grooms ______ / (1.2 x my visits per dog ____) = ______
X Share of low-case grooms = my yearly grooms / L low = ______%
Decision: ______________________________
```

## What this cannot tell you

- **Your ZIP's own habits.** Ownership, use and visit rates are national or regional. Nobody publishes them by ZIP.
- **People who cross the line.** Clients drive between ZIPs, so size the whole drive-time area, not one ZIP.
- **Next year.** The Census figures average 2020 to 2024. Rates for dogs are from 2021 and visits from 2020.
- **Canada.** Use household counts by forward sortation area and a 30% to 38% dog rate ([basis](../../08-industry-data/canada/cahi-pet-population-survey.md)).

## How a groomer makes money with this

1. **Run your best three ZIPs tonight** and rank them by low-case dollars per groomer already there. Put the next postcard or ad in the top one.
2. **Before a lease, test the worst case.** If you need more than 25% of low-case grooms, negotiate for fewer chairs or a shorter term. One chair you do not build is one groomer's guaranteed pay you do not owe.
3. **Raise visits before buying leads.** 100 clients moving from 4 to 6 visits at $75 is $15,000 a year with no new homes to find.
4. **Use the breed list.** If your county posts licenses, advertise to the ZIP with the most haircut breeds. In 15237 the licensed ones alone, at 6 visits and $75, would be worth $562,500 a year to all groomers combined.
