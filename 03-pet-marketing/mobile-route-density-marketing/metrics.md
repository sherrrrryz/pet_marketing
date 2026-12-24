---
title: Route-Density Metrics — What to Track and What Good Looks Like
domain: pet-marketing
type: mobile-route-density-marketing
angle: metrics
applies_to: [mobile, multi-location]
revenue_lever: capacity
related: [route-density-economics.md, revenue-impact.md, mistakes.md, ../marketing-metrics-and-benchmarks/_overview.md, ../grooming-marketing-software-stack/_overview.md, ../../02-pet-grooming/capacity-scheduling/metrics.md, ../../02-pet-grooming/unit-economics/kpi-dashboard.md, ../../02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md, ../../01-marketing/customer-lifetime-value-unit-economics/cac-and-payback.md, ../../04-ai/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Metrics

General capacity KPIs are in [`../../02-pet-grooming/capacity-scheduling/metrics.md`](../../02-pet-grooming/capacity-scheduling/metrics.md) and the business-wide dashboard in [`kpi-dashboard.md`](../../02-pet-grooming/unit-economics/kpi-dashboard.md). This file adds the numbers that tell you whether your *marketing* is producing density.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The eight numbers

| # | Metric | Formula | Target | Basis for target |
|---|---|---|---|---|
| 1 | Drive minutes per leg | Between-stop drive minutes / legs | Under 15; best zones under 10 | One published case moved from 25 to 12 ([Upper](https://www.upperinc.com/success-stories/paws-and-suds/), vendor-reported); target is my rule of thumb |
| 2 | Stops per van-day | Stops / days worked | About 6 for a solo groomer | Steady-state figure from [Beancount, 2026](https://beancount.io/blog/2026/06/01/mobile-pet-grooming-business-bookkeeping-van-route-per-stop-revenue-section-179-care-custody-control-bite-liability-add-on-services-pet-per-day-kpi-guide); the Upper case reported 5.2 rising to 6.0 |
| 3 | Revenue per route hour | Day's service revenue / (first-stop arrival to last-stop departure, hours) | Above $80; aim for $90+ | Under $80 per chargeable hour is the warning line in [Beancount](https://beancount.io/blog/2026/06/01/mobile-pet-grooming-business-bookkeeping-van-route-per-stop-revenue-section-179-care-custody-control-bite-liability-add-on-services-pet-per-day-kpi-guide) |
| 4 | Zone fill | Booked stops on a zone day / stops that day can hold | 85% to 95% | My rule of thumb; above 90% for two cycles triggers pricing |
| 5 | Cluster rate | Stops with another same-day stop under 5 min away / all stops | 40%+ in a mature zone | Unsourced estimate |
| 6 | In-zone share of new clients | New clients inside a zone and on its day / all new clients | 90%+ | Unsourced estimate |
| 7 | Zone waitlist ratio | Waitlisted households in zone / active clients in zone | 10% triggers a price rise | See [waitlists-and-premium-pricing.md](waitlists-and-premium-pricing.md) |
| 8 | Cost per in-zone client, by channel | Channel spend in the zone / new in-zone clients from it | Under about $180 for an owner-operator, if the client stays; $90 for an untested channel | 5:1 on first-year contribution, [route-density-economics.md](route-density-economics.md) |

Supporting numbers worth a monthly look, with targets from the same bookkeeping guide: recurring revenue from booked-ahead clients at 80% or more, cancellations and no-shows flagged above 5%, add-on attach rate of 50% to 75% on a mature route ([Beancount](https://beancount.io/blog/2026/06/01/mobile-pet-grooming-business-bookkeeping-van-route-per-stop-revenue-section-179-care-custody-control-bite-liability-add-on-services-pet-per-day-kpi-guide)). These are one author's targets, not survey benchmarks. I found no operator-survey benchmark for average drive minutes between stops or for revenue per van-day; the nearest hard data are franchise per-van sales, such as Zoomin Groomin's 2025 average of $171,789 per van ([1851 Franchise](https://1851franchise.com/zoomin-groomin-franchise-costs-fees-profit-data-2732889)).

## Derived numbers

- **Route-minute value** = average ticket / (average stop minutes + average leg minutes). Used to price fees and discounts.
- **Neighbor conversion** = neighbor introductions that booked / asks made. Track asks; the ask rate is the part you control.
- **Zone demand index** = (active clients + waitlist) / households in zone. Compare zones to decide where the next marketing sprint goes. Household counts per carrier route come from the USPS EDDM tool ([USPS](https://www.usps.com/business/every-door-direct-mail.htm)).
- **Out-of-zone revenue share** = revenue from out-of-zone stops / total revenue. Should fall each quarter; the travel fee should make what remains pay its way.

## Where the data comes from

| Data | Source |
|---|---|
| Stops, revenue, client address, zone | Booking software export. Platforms with a service-area field (MoeGo can filter its waitlist by service area, [MoeGo help](https://help.moego.pet/en/articles/14011383-grooming-calendar-waitlist)) make zone reporting easier |
| Drive time | Map view in the scheduler, or Google Maps Timeline, or simply note odometer and clock at each stop for one week per quarter |
| Lead source by zone | One QR code / text keyword / promo code per zone and per channel; ask "how did you hear about us" on the booking form |
| Asks made | A tally on the day sheet |
| Household counts | USPS EDDM tool or census data |

A spreadsheet is enough. An AI assistant can turn an appointment export into the table below in minutes. Remove names, phone numbers and street addresses first, and keep only the ZIP code; see [`../../04-ai/`](../../04-ai/_taxonomy.md).

## Weekly sheet (one row per zone day)

| Zone day | Stops | Capacity | Fill | Drive min | Legs | Min/leg | Revenue | Route hours | $/route hr | Clustered stops | New in-zone | New out-of-zone | Waitlist | Asks | Intros booked |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mon Lakeside | 6 | 6 | 100% | 48 | 5 | 9.6 | $810 | 8.3 | $97.59 | 4 | 1 | 0 | 5 | 6 | 1 |
| Tue North Hills | 5 | 6 | 83% | 88 | 4 | 22.0 | $640 | 8.0 | $80.00 | 0 | 0 | 1 | 0 | 5 | 0 |

Reading the example (illustrative numbers): Lakeside is full, tight and has a waitlist equal to roughly 15% of a 33-client zone, so it gets a new-client price rise. North Hills has a spare slot and 22-minute legs, so it gets the next 6-week marketing sprint ([hyperlocal-targeting.md](hyperlocal-targeting.md)) and the out-of-zone newcomer should have been waitlisted or charged a fee.

## The 30-minute baseline audit

1. Export the last four weeks of appointments with addresses.
2. For each day, list stops in order and get drive minutes from a maps app.
3. Compute metrics 1 to 3 per day and overall.
4. Tag each client with a zone or "out"; compute fill per zone day (metric 4) and out-of-zone revenue share.
5. List the ten longest legs and the client that caused each.
6. Write down three numbers as your baseline: minutes per leg, stops per day, revenue per route hour. Re-measure after each grooming cycle.

## Monthly and quarterly

- **Monthly:** metrics 4 to 8 per zone; cost per in-zone client by channel; decide which zone gets the next sprint and which gets a price change.
- **Quarterly:** re-draw zone boundaries if a cluster has grown outside them; review the exceptions list; compare revenue per route hour by zone and move your best new-client slots to the best zones.

## Fleet additions

- Report metrics 1 to 4 per van and per groomer. A van consistently under 5 stops a day with legs above 20 minutes has a territory problem, not a groomer problem.
- Track on-time arrival and "where is my groomer" calls; in the Upper case those calls fell from 15 to 20 a day to 2 to 3 after routes tightened and arrival notifications went out ([Upper](https://www.upperinc.com/success-stories/paws-and-suds/), vendor-reported).
- Tie any groomer bonus to rebook rate, with complaints and injuries as a stop. Do not pay for stops per day: it rewards rushing dogs and driving fast; see [`../staff-marketing-incentives/_overview.md`](../staff-marketing-incentives/_overview.md).

## How a groomer makes money with this

1. Do the 30-minute audit once. Most groomers have never seen their minutes per leg.
2. Put three numbers on the dashboard: minutes per leg, stops per day, revenue per route hour. A move from 22 to 12 minutes per leg is about 0.6 more dogs a day, roughly $18,000 a year at $125, or an hour back ([route-density-economics.md](route-density-economics.md)).
3. Use zone fill and waitlist ratio as switches: under 85% means market the zone, over 90% with a waitlist means raise the new-client price.
4. Kill any channel whose cost per in-zone client stays above your allowable figure after three cycles; double the one that is cheapest.
