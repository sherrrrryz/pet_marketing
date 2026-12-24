---
title: Lifecycle marketing metrics, benchmarks and revenue impact
domain: ai
type: ai-pet-lifecycle-marketing
angle: metrics-and-revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, fundamentals.md, playbook.md, by-business-type.md, ../ai-rebooking-and-winback/metrics-and-benchmarks.md, ../../cost-and-roi/_overview.md, ../../ai-x-marketing/ai-marketing-analytics-and-reporting/_overview.md, ../../../03-pet-marketing/rebooking-and-retention/metrics.md, ../../../03-pet-marketing/marketing-metrics-and-benchmarks/, ../../../01-marketing/customer-lifetime-value-unit-economics/cohort-analysis.md, ../../../05-lead-conversion/pet-industry-specifics/grooming-funnel-benchmarks/]
sourcing: mixed
last_updated: 2026-12-24
---

# Lifecycle marketing metrics, benchmarks and revenue impact

This file merges three standard angles (numbers and benchmarks, metrics, revenue impact) because for this type they are one table read three ways.

## What has a published benchmark and what does not

Be clear with yourself about which numbers are facts.

| Number | Value | Source and quality |
|---|---|---|
| US dog-owning households | 49 million, 38% (Census, 2021) | [Census housing survey](../../../08-industry-data/pet-population-and-breeds/census-american-housing-survey-pets.md). APPA says 71 million, 53%, from an online volunteer panel ([release](https://www.accessnewswire.com/newsroom/en/business-and-professional-services/more-bang-for-their-bark-new-appa-report-reveals-how-71-u.s.-mil-1194810)) |
| Shelter and rescue adoptions, dogs and cats, 2025 | 4.2 million | Shelter Animals Count ([via ASPCA](https://www.aspca.org/about-us/press-releases/shelter-animals-count-releases-2025-annual-data-report-marking-10-years)) |
| Share of Americans who moved, 2024 | About 11% (other Census series are lower) | [Point2Homes](https://www.point2homes.com/news/research/us-mobility-rates-reach-historical-low.html), secondary analysis |
| Dog-owning households with a dog aged 7+ | 52% (2022) | [Freedonia / Packaged Facts](https://freedoniagroup.com/blog/over-half-of-dog-cat-owners-have-senior-pets) |
| Median dog lifespan | 12.5 years (UK data) | [Scientific Reports 2024](https://www.nature.com/articles/s41598-023-50458-w.pdf) |
| Cognitive impairment signs | 28% at 11-12 years, 68% at 15-16 | [Neilson et al. 2001](https://pubmed.ncbi.nlm.nih.gov/11394831/) |
| Small-dog full groom, average on Bark's marketplace | About $62 (range $25-$100) | [Bark price guide](https://www.bark.com/en/us/pet-grooming/dog-grooming-price-guide-us), marketplace data |
| First-year professional grooming spend on a puppy | About $55-$170 | [Rover](https://www.rover.com/blog/new-puppy-cost/), date unclear |
| New mover postcard, all-in | From $0.96 a card | [Modern Postcard](https://www.modernpostcard.com/new-homebuyer-and-new-mover-program/new-mover-program), vendor price |
| EDDM Retail postage | $0.26 a piece | [USPS](https://www.usps.com/business/every-door-direct-mail.htm) |
| Direct mail prospect-list response | 2-4.4% (all response types) | ANA report, paywalled; via [secondary summary](https://www.mailpro.org/post/response-rate-benchmarks-for-direct-mail) |
| Puppy lead-to-first-visit rate, puppy 12-month retention, senior annual churn, partner referral rates for groomers | **No published benchmark found** | Use your own baseline; working targets below are unsourced estimates |

General grooming retention and rebooking benchmarks are in [rebooking-and-retention/metrics.md](../../../03-pet-marketing/rebooking-and-retention/metrics.md) and [grooming-funnel-benchmarks](../../../05-lead-conversion/pet-industry-specifics/grooming-funnel-benchmarks/).

## The stage KPIs

Twelve numbers. All can be computed from a client and appointment export; the prompt is at the end.

| # | KPI | Formula | Working target (unsourced estimate) | Act when |
|---|---|---|---|---|
| 1 | Data completeness | Active dogs with birth date / active dogs | 80%+ | Under 50%: fix intake before automating |
| 2 | Stage mix | Dogs per stage / active dogs | Know it; no target | Seniors over 50% with few puppies: your book is ageing out |
| 3 | Puppy lead to first visit | Puppy leads attending intro 1 / puppy leads | 70%+ | Under 50%: leads are being told to call back |
| 4 | Series completion | Puppies completing visit 3 / puppies attending visit 1 | 75%+ | Under 60%: rebook at checkout is failing or series is not prepaid |
| 5 | Puppy 12-month retention | Puppies with a visit in months 10-14 / puppies attending visit 1 | 70%+ | Under 50%: check the first full groom experience and the coat-change message |
| 6 | Adolescent interval | Median days between visits, dogs 5-14 months, curly/drop coats | 28-35 days | Over 45: shave-downs are coming |
| 7 | Senior retention | Seniors active a year ago and still active (excluding deceased) / seniors active a year ago | 85%+ | Under 75%: run the fading list weekly |
| 8 | Fading seniors | Seniors whose current gap is 30%+ above their own average | Under 10% of seniors | Over 15%: personal outreach this week |
| 9 | Comfort groom uptake | Seniors with a comfort service in last 6 months / seniors | 20-30% | Under 10%: groomers are not offering it |
| 10 | Life-event new clients | New clients with source = shelter, breeder, vet, trainer, mover, realtor | Rising; 20%+ of new clients | Zero from a source for 90 days: fix or cut |
| 11 | Cost per retained client by source | Source cost / clients from that source with 3+ visits | Under about $100 | Over $150 for two quarters: cut |
| 12 | Suppression errors | Messages sent to deceased or inactive pets | 0 | Any: stop sends and fix today |

Notes on reading them:

- Exclude deceased dogs from senior churn or the number will always look bad. Track deaths separately; it is your replacement requirement.
- Small counts mislead. A solo groomer with 12 puppies a year should look at KPI 3-5 annually, not monthly.
- KPI 2 is strategic. If 55% of a book is senior and 3% is under one year, revenue will fall in three to five years regardless of marketing quality.

## Monthly scorecard (one page)

```
Month: ______        Active dogs: ____     With birth date: ___%

STAGE MIX      puppy ___  adolescent ___  adult ___  senior ___  unknown ___

PUPPY          leads ___   attended intro 1 ___ (__%)   completed visit 3 ___
               turned 12 months this month ___   still active ___ (__%)
               standing appointments set ___

SENIOR         crossed threshold this month ___   milestone emails sent ___
               fading list ___   contacted ___   rebooked ___
               comfort grooms ___   avg minutes ___   deceased this month ___

NEW CLIENTS    total ___   shelter ___  breeder ___  vet ___  trainer ___
BY SOURCE      mover mail ___  realtor/leasing ___  other ___
               spend: mail $___  print $___  donated grooms $___

CHECKS         suppression test passed Y/N     messages sent per sequence ___
               one thing to fix next month: ____________________
```

## Revenue impact: three worked estimates

All conversion and retention changes are assumptions (unsourced estimates). The method is what to copy: baseline, change, overlap adjustment, cost.

### 3-groomer salon, about $420,000 a year, $75 ticket, about 700 active dogs

Every line is contribution: what the salon keeps after groomer commission, supplies and card fees, about 43% of groom revenue and about 50% of an add-on fee.

| Lever | Calculation | First-year value |
|---|---|---|
| Puppy funnel | 6 leads a month; first-visit rate 50% to 75%; 12-month retention 55% to 75%; $553 year-one revenue per retained puppy, $238 kept ([puppy-first-groom-funnel.md](puppy-first-groom-funnel.md)) | $4,900 |
| Senior track | Comfort fee $3,150 + fading recovery $2,900 + interval $1,080 ([senior-pet-care.md](senior-pet-care.md)) | $7,100 |
| Partners | Five partners at half the steady-state volume in [partner-referrals.md](partner-referrals.md) (ramp-up year) | $8,400 |
| Mover postcards | 100 cards a month, 12 new clients x $156 ([new-adopter-and-new-mover-targeting.md](new-adopter-and-new-mover-targeting.md)); about $720 after the $1,152 of postage below | $1,900 |
| Gross | | $22,300 |
| Overlap: about a third of partner puppies are already counted in the funnel line | | -$1,700 |
| Print, mail ($1,152 of it movers) and tools | | -$2,000 |
| Donated or discounted first visits | | -$1,800 |
| **Net contribution** | | **about $16,800** (from about $47,000 of extra revenue) |

Also 18 hours of setup and about 4 hours a month of your time. Each new client is counted at a full first year; those won late in the year pay part of it in year two, so cash inside the first 12 months is lower. The volume lines need about 60 extra grooms a month at maturity, roughly 13% more table time. With a full book they go to zero and only the comfort fee remains: use stage data to choose clients and raise prices instead. A realistic low case, with half the assumed lifts and slow partners, is about $6,500 after the same costs.

Second-year effect is larger than first-year: each retained puppy brings about $740 a year in revenue (about $320 kept) for years, and partner referrals reach steady state.

### Solo mobile van, about $172,000 a year, $110 ticket, about 180 active dogs

Kept per $110 stop: about $94 after fuel, supplies and card fee, before paying yourself.

| Lever | Calculation | Year one |
|---|---|---|
| Fading seniors recovered | 8 dogs x 8 visits x $94 | $6,000 |
| Senior comfort fee | 40 seniors x 8 visits x $15, less card fees | $4,650 |
| In-route puppies replacing dogs lost to age | 6 x 10.4 visits x $94 (protected, not added) | $5,900 |
| **Total protected or added** | | **about $16,500** |

The van is capacity-bound, so the first and third lines are real only where the slot would otherwise sit empty; with a waitlist behind you, only the $4,650 fee is new money. The less visible gain is drive time: replacing a lost senior with a puppy on the same street keeps route density.

### Home-based solo, about $91,000 a year, $70 ticket, about 150 active dogs

| Lever | Calculation | Year one |
|---|---|---|
| Swap four quarterly short coats for four curly-coat puppies | 4 x ($609 - $220), less $5 of supplies and card fee on 19 extra visits | $1,460 |
| Recover 5 fading seniors | 5 x 6 visits x $65 kept | $1,950 |
| Senior comfort fee | 25 seniors x 7 visits x $10, less card fees | $1,700 |
| **Total** | | **about $5,100**, before paying yourself; the first two lines need free slots |

Small in dollars, and nearly free: two hours of setup, no tools. For a home-based groomer the larger value is a book that renews itself as seniors age out.

## What moves the estimate most

| Input | If it is worse than assumed | Effect |
|---|---|---|
| Birth-date completeness | Under 50% | Senior and puppy triggers reach half the dogs; halve those lines |
| Puppy lead volume | 3 a month instead of 6 | Puppy line halves; partners matter more |
| Capacity | Already full | Growth lines go to zero; mix and price lines remain |
| Staff follow-through on personal senior texts | Not done | Fading recovery goes to zero; no automation replaces it |
| Partner maintenance | Cards not restocked | Referrals decay within about 3 months |

## Measuring it with an assistant

```
Attached are two CSVs with identifiers removed: pets (client_id, pet_id, breed,
weight_lb, birth_date, status, source, first_visit) and appointments (pet_id, date,
service, price, status). Today is [date].
Compute, showing arithmetic: (1) % of active pets with birth_date; (2) stage mix using
these rules [paste rules from fundamentals.md]; (3) of pets whose first visit was at
under 5 months and 12-16 months ago, % with a visit in the last 4 months; (4) median
days between visits for pets aged 5-14 months, by coat group; (5) of seniors active
12 months ago and not marked deceased, % with a visit in the last 4 months; (6) list
of seniors whose current gap exceeds their own average interval by 30% or more;
(7) new clients in the last 90 days by source with visits and revenue to date.
Flag any metric based on fewer than 20 pets as "too few to judge". Do not estimate
missing data.
```

Check one metric by hand each month; assistants make arithmetic and date-parsing errors on larger files. For recurring reporting see [ai-marketing-analytics-and-reporting](../../ai-x-marketing/ai-marketing-analytics-and-reporting/_overview.md) and [weekly-report.md](../../no-code-workflows/weekly-report.md).

## How a groomer makes money with this

1. Take a baseline now, before changing anything: KPIs 1, 2, 3, 5, 7 and 8.
2. Fill the scorecard on the first Monday of every month; it takes 30 minutes with the prompt above.
3. Set the stage mix against your plan: if under 5% of your dogs are under 14 months, make puppy acquisition this year's priority.
4. Judge sources on cost per retained client, with at least 20 clients, before cutting or scaling.
5. Re-run the revenue estimate with your own numbers after 90 days and replace every assumption you can with a measured figure.
6. If you are at capacity, read the result as a reason to raise prices and choose clients, not to add volume. See [pricing](../../../02-pet-grooming/pricing/).
