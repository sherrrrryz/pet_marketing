---
title: Listings and Marketplaces — Metrics and How to Measure
domain: marketing
type: local-listings-marketplaces-directories
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, frameworks.md, benchmarks.md, revenue-impact.md, scripts-and-templates.md, ../marketing-analytics-attribution/how-did-you-hear.md, ../marketing-analytics-attribution/utm-conventions.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../marketing-analytics-attribution/call-and-booking-attribution.md, ../customer-lifetime-value-unit-economics/cac-and-payback.md, ../customer-lifetime-value-unit-economics/cohort-analysis.md, ../local-seo-google-business-profile/metrics.md, ../../02-pet-grooming/unit-economics/kpi-dashboard.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Metrics and How to Measure

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The one number that decides paid platforms

**Cost per regular = platform spend in the period ÷ new clients from that platform who completed a second visit.**

Compare it with your **allowable cost** (the most you will pay for a new client ÷ the share who become regulars; derivation in [frameworks.md](frameworks.md) and [../customer-lifetime-value-unit-economics/allowable-acquisition-cost.md](../customer-lifetime-value-unit-economics/allowable-acquisition-cost.md)).

For percentage-fee platforms, use the annual version: **fees paid per client per year**.

## Metric tree

| Level | Metric | Formula | Where it comes from |
|---|---|---|---|
| Health | Listing accuracy score | Correct fields ÷ fields checked across the core six listings | Quarterly audit, master sheet |
| Health | Message response time | Median minutes to first reply in open hours | Platform inboxes (Yelp and Thumbtack display it) |
| Health | Review reply rate | Reviews replied to ÷ reviews received | Each platform |
| Reach | Listing views | Views per month per platform | Yelp, Apple Business, Bing, Facebook and Nextdoor dashboards |
| Action | Calls, website taps, direction taps, messages | Count per month per platform | Same dashboards; tagged links in analytics |
| Reputation | Nextdoor Faves; Facebook Recommendations; Yelp recommended review count and rating | Count, monthly change | Each platform |
| Result | New clients by source | Count per month | Intake question |
| Result | Lead-to-booking rate | Bookings ÷ leads | Paid-test log |
| Result | Second-visit rate by source | Clients with a second visit within 10 weeks ÷ new clients | Booking software |
| Money | Cost per lead | Spend ÷ leads | Platform billing |
| Money | Cost per new client | Spend ÷ first bookings | Log |
| Money | **Cost per regular** | Spend ÷ rebooked clients | Log |
| Money | Fee share | Platform fees ÷ platform-sourced revenue | Platform payouts |

## How to capture source

1. **Intake question** on the new-client form with fixed options (template in [scripts-and-templates.md](scripts-and-templates.md)). Ask at the first booking, not later. Method and its limits: [../marketing-analytics-attribution/how-did-you-hear.md](../marketing-analytics-attribution/how-did-you-hear.md).
2. **Tagged booking links**: a different UTM on the link in each listing, e.g. `utm_source=apple&utm_medium=listing` ([../marketing-analytics-attribution/utm-conventions.md](../marketing-analytics-attribution/utm-conventions.md)).
3. **Platform inbox and lead records** for marketplaces: each lead is already attributed.
4. **Store the source on the client record** in the booking software so second-visit rate can be cut by source ([../marketing-automation-crm/booking-software-as-crm.md](../marketing-automation-crm/booking-software-as-crm.md)).

Avoid separate tracking phone numbers on public listings; they break NAP consistency ([../local-seo-google-business-profile/citations-and-nap.md](../local-seo-google-business-profile/citations-and-nap.md)).

Expect disagreement between sources. A client may see you on Nextdoor, check Yelp, then book from Google. Record what they say, use it directionally, and do not try for precision ([../marketing-analytics-attribution/attribution-models-and-limits.md](../marketing-analytics-attribution/attribution-models-and-limits.md)).

## Monthly scorecard (10 minutes)

| Platform | Views | Calls + taps + messages | New clients (intake) | Spend | Rebooked from last month's new | Cost per regular (rolling 60 days) | Action |
|---|---|---|---|---|---|---|---|
| Yelp | | | | | | | |
| Apple Maps | | | | $0 | | — | |
| Bing | | | | $0 | | — | |
| Facebook | | | | $0 | | — | |
| Nextdoor | | | | $0 | | — | |
| Thumbtack | | | | | | | |
| Rover / other | | | | | | | |

Fill "Action" with one word: keep, fix, test, pause, cancel.

## Targets and thresholds

No public grooming-specific benchmarks exist for most of these; the values below are unsourced starting targets to be replaced by your own history.

| Metric | Starting target | If below |
|---|---|---|
| Listing accuracy | 100% | Fix the same day |
| Response time in open hours | Under 15 minutes | Reroute notifications; saved replies |
| Review reply rate | 100% within 48 hours | Weekly reminder |
| Lead-to-booking rate (lead platforms) | 30-50% | Faster replies; narrower targeting; clearer quote |
| Second-visit rate, marketplace clients | 50%+ | Rebook at checkout; check which services attract one-offers |
| Cost per regular | Under allowable (e.g. $164 in the worked example) | Pause at day 60 |
| Fee share on booking marketplaces | Covered by a platform-specific price | Raise platform rates |
| New Nextdoor Faves | 3-5 a month | Ask at pickup; add link to post-visit message |

## Small-number caution

A single-location groomer may get 3-8 clients a month from this whole category. With counts that small, one good or bad month means little. Use rolling 60- or 90-day windows and decide on totals, not weekly swings. Guidance on testing with small samples is in [../experimentation-testing/small-sample-testing.md](../experimentation-testing/small-sample-testing.md).

## Worked example (hypothetical)

Sixty days, salon:

| Source | Spend | New clients | Rebooked | Cost per regular |
|---|---|---|---|---|
| Yelp (free page + $150/mo ads) | $300 | 5 | 3 | $100 |
| Apple Maps | $0 | 3 | 2 | $0 |
| Nextdoor (free) | $0 | 4 | 4 | $0 |
| Facebook | $0 | 2 | 1 | $0 |
| Thumbtack | $180 | 3 | 1 | $180 |

Reading: Nextdoor clients rebook best and cost nothing, so the Fave ask gets more effort. Thumbtack misses the $164 ceiling and only one of three came back, so it is paused; with counts this small, one more rebooking would have made it $90. Yelp Ads pass at $100, on only five clients; run one more 60-day cycle while slots are open, then decide. Of the five Yelp clients, check how many would have come from the free page anyway by comparing with the two months before ads.

## Multi-location

Report the same scorecard per location, plus a roll-up: accuracy score by location, response time by location, cost per regular by market. Central teams should watch for one location with a dead inbox or wrong hours; averages hide it.

## How a groomer makes money with this

- Start the intake question and tagged links today; they cost nothing and make every later decision possible.
- Fill the scorecard on the first of each month and write one action per row.
- Cancel any paid platform that misses your allowable cost per regular for 60 days; redirect the money or simply keep it.
- Put more effort behind whichever free source shows the best second-visit rate; for many neighborhood businesses that will be Nextdoor or referrals (unsourced estimate).
