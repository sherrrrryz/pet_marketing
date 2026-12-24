---
title: Listings and Marketplaces — Revenue Impact Estimate
domain: marketing
type: local-listings-marketplaces-directories
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, frameworks.md, benchmarks.md, metrics.md, lead-marketplaces.md, yelp.md, listing-management.md, ../customer-lifetime-value-unit-economics/standard-assumptions.md, ../customer-lifetime-value-unit-economics/clv-calculation.md, ../customer-lifetime-value-unit-economics/worked-models.md, ../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md, ../local-seo-google-business-profile/revenue-impact.md, ../marketing-budgeting-planning/roi-and-payback-rules.md, ../../02-pet-grooming/unit-economics/salon-pnl-model.md, ../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Revenue Impact Estimate

All scenarios are **hypothetical models**. Platform prices are sourced in [benchmarks.md](benchmarks.md); grooming inputs and conversion rates are unsourced estimates. Replace them with your own figures.

## Base assumptions

These are the shared [standard assumptions](../customer-lifetime-value-unit-economics/standard-assumptions.md). They are assumptions, not benchmarks.

| Input | Salon | Mobile |
|---|---|---|
| Average groom | $85 | $107 |
| Kept new clients who become regulars | 55% | 70% |
| First-year visits for a regular, first included | 7 | 8 |
| First-year revenue per kept new client | $365.50 | $631 |
| Contribution per visit | $33.89 (39.9%) | $38.45 after paying the owner a wage ($90.95 before) |
| First-year contribution per kept new client | $146 | $227 after the owner's wage ($537 before) |
| First-year revenue per regular | $595 | $856 |
| First-year contribution per regular | $237 | $308 after the owner's wage |
| **Most to pay per kept new client** | **$90** | **$146** |
| **The same ceiling per regular** (÷ share who become regulars) | **$164** | **$209** |

A **kept new client** had a dog groomed and paid. A **regular** is one who came back; in a 60-day test, a second visit is the early sign. Contribution is what is left after the costs of each visit. Rent and other fixed costs still come out of it. The ceilings ask for the money back within six months ([how they are set](../customer-lifetime-value-unit-economics/allowable-acquisition-cost.md)) and apply only while slots are open.

A fuller treatment of lifetime value, including churn, is in [../customer-lifetime-value-unit-economics/clv-calculation.md](../customer-lifetime-value-unit-economics/clv-calculation.md).

## Part 1 — Free listings

Costs: about 5 hours to set up and 20 minutes a month, roughly 9 hours in year one. At $40 an hour of owner time that is $360.

The client counts are assumptions. No source measures how many clients a completed listing brings.

| Scenario | Kept new clients per month from Yelp, Apple, Bing, Facebook, Nextdoor combined | First-year revenue from 12 months of clients (salon) | First-year contribution | Contribution by December 31* |
|---|---|---|---|---|
| Low (small town, little platform use) | 0.5 | $2,200 | $870 | $540 |
| Mid | 2 | $8,800 | $3,500 | $2,200 |
| High (dense metro, active Nextdoor, Yelp-heavy) | 4 | $17,500 | $7,000 | $4,300 |

*Clients join through the year, so only about $90 of each client's $146 arrives in the same calendar year. The rest comes the next year.

Against $360 of time, the low case returns about 1.5 times by December and 2.4 times over the clients' first years. The mid case returns about six times by December. For a mobile groomer multiply revenue by about 1.7 and contribution, after the owner's wage, by about 1.6.

The mid case needs about two open slots a week and the high case about four. Without them the gain is zero. These clients are separate from the Google gains in [the local SEO model](../local-seo-google-business-profile/revenue-impact.md), but both fill the same slots, so add the two only if you have room for both.

Part of this is recovered loss, not new demand: fixing wrong hours or phone numbers recovers people who had already chosen you (hypothetical case B1 in [examples.md](examples.md)).

## Part 2 — Pay-per-lead (Thumbtack-style)

Sensitivity of cost per regular to lead price and conversion. "Booking rate" here means first visits kept; if yours counts bookings, multiply it by your show rate.

| Lead price | Booking rate 25%, rebook 50% | Booking rate 40%, rebook 60% | Booking rate 50%, rebook 70% |
|---|---|---|---|
| $15 | $120 | $63 | $43 |
| $25 | $200 | $104 | $71 |
| $40 | $320 | $167 | $114 |
| $60 | $480 | $250 | $171 |

Against the ceilings per regular ($164 salon, $209 mobile, slots open):

- A salon can pay up to about $39 a lead with middling conversion and $57 with strong conversion.
- A mobile groomer can pay up to about $50 and $73 in the same two columns.
- Slow replies and broad targeting (left column) cut that to about $20 for a salon and $26 for a mobile groomer.

Thumbtack publishes no lead prices, and no reliable pet-grooming figure was found (see [lead-marketplaces.md](lead-marketplaces.md)). Read the price in your own account and use that row.

**Annual picture, mobile, middle column at $25 a lead**: $250 a month for 8 months while slots are open = $2,000, which buys 80 leads, 32 kept new clients ($62.50 each) and about 19 regulars ($104 each). This uses 60% rebooking, not the standard 70%, as a cautious guess that marketplace clients return less. Over their first 12 months those clients take about 166 grooms and bring $17,800 of revenue. Contribution is about $6,400 after the owner's wage, or **$4,400 after the leads**. Part of that lands in the next calendar year. It needs three to four open slots a week; switch paid sources off once the van is full.

## Part 3 — Percentage-fee booking marketplace

Fee at 20% (Rover's US rate outside California; see [lead-marketplaces.md](lead-marketplaces.md)). Marketplaces that charge only on the first visit are modeled in [booking-software-marketplaces.md](booking-software-marketplaces.md).

| | $70 home-based | $85 salon | $107 mobile |
|---|---|---|---|
| Fee per visit | $14 | $17 | $21.40 |
| Visits a year, regular | 7 | 7 | 8 |
| Fee per regular per year | $98 | $119 | $171 |
| Fee for 15 regulars per year | $1,470 | $1,785 | $2,568 |
| Contribution per regular per year, before the fee | $140 after owner's wage | $237 | $308 after owner's wage |
| Price needed on-platform to net the same | $87.50 | $106.25 | $133.75 |

Reading: cheap to start (little or no upfront cost, no charge for enquiries) and expensive to stay. It is a good bridge at launch and a poor permanent home unless the platform price is raised to absorb the fee. The fee takes half or more of what a regular contributes. Compare it with the one-time cost per regular of other channels: $119 every year for a salon versus roughly $70-$105 once for well-run leads.

## Part 4 — Yelp Ads

At the $150 monthly minimum ([yelp.md](yelp.md)):

| Estimated click price | Clicks | Kept first visits at 8% | Rebook 60% | Cost per regular |
|---|---|---|---|---|
| $3 | 50 | 4.0 | 2.4 | $63 |
| $5 | 30 | 2.4 | 1.4 | $104 |
| $8 | 19 | 1.5 | 0.9 | $167 |
| $12 | 12.5 | 1.0 | 0.6 | $250 |

Yelp shows an estimated click price for your category during setup; use that row. Above about $7 a click a salon is unlikely to pass ($90 × 8% = $7.20). The Upgrade Package at $180 a month ($2,160 a year) needs to protect or add about 15 kept new clients a year to break even on first-year contribution, and 24 to stay under the $90 ceiling.

## Part 5 — Listing-sync subscription

| | DIY | Subscription (one location) |
|---|---|---|
| Cash cost per year | $0 | $485-$720 |
| Time per year | About 4-5 hours | About 1-2 hours |
| Break-even | — | Must save 3-4 hours at an owner rate above $150 an hour, or prevent about three to five lost new clients a year ($146 each) |

One location: not worth it. Three or more: the time and error savings multiply and it usually is ([listing-management.md](listing-management.md)).

## Combined year-one view (hypothetical single salon, mid case)

| Item | Cost | Kept new clients (assumption) | First-year revenue | First-year contribution, before the cost |
|---|---|---|---|---|
| Free five listings | 9 hours | 24 | $8,800 | $3,500 |
| Yelp Ads, two 60-day tests at $5 a click | $600 | 9.6 | $3,500 | $1,400 |
| Lead marketplace | $0 (not used; one paid test at a time) | 0 | $0 | $0 |
| Sync tool | $0 (DIY) | — | — | — |
| **Total** | **$600 + 9 hours** | **about 34** | **$12,300** | **$4,900** |

After the $600 that leaves about **$4,300** of contribution over the clients' first 12 months. About $3,000 of the $4,900 arrives by December 31. It needs about three open slots a week. Some ad clicks come from people who would have found the free page, so treat the Yelp line as a best case.

For comparison, the same salon buying a rep-sold $450-a-month Yelp package, a $60-a-month sync tool and unmanaged leads at $200 a month would spend about $8,500 a year for a similar or smaller client gain.

## What limits the upside

- **Capacity**: a groomer does a fixed number of dogs a day. Once full, added demand has no value until prices rise or capacity is added ([../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md](../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md)).
- **Local platform use**: Yelp and Nextdoor activity varies sharply by area.
- **Retention**: every figure above assumes regulars. If your second-visit rate is low, fix rebooking first ([../retention-loyalty-memberships/rebooking-systems.md](../retention-loyalty-memberships/rebooking-systems.md)).

## How a groomer makes money with this

- If the free listings bring 0.5 to 4 new clients a month (an assumption), they are worth roughly $2,200-$17,500 of first-year revenue to a salon with open slots, of which it keeps about $900-$7,000 before rent. Do them first.
- Use the lead-price table with the price your own market shows; if your cell is above your ceiling per regular, do not start.
- Treat any percentage-fee platform as a bridge and set a platform-specific price that nets your normal rate.
- Keep total paid spend in this category under about $600-$2,000 a year for a single location, always in capped tests.
- Recheck the model whenever your average ticket or rebooking rate changes; a price increase raises the allowable cost and can turn a failing channel into a passing one.
