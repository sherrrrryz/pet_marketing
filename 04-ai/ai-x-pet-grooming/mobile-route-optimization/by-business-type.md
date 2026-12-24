---
title: Route optimization by business type — solo van, house-call, fleet, salon with a van, franchise
domain: ai
type: mobile-route-optimization
angle: by-business-type
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, drive-time-economics.md, zone-day-scheduling.md, tools-and-vendors.md, playbook.md, ../ai-multi-location-and-franchise-ops/_overview.md, ../ai-hiring-and-staffing/_overview.md, ../../../02-pet-grooming/capacity-scheduling/capacity-by-business-type.md, ../../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md, ../../../02-pet-grooming/unit-economics/home-based-solo-pnl-model.md, ../../../02-pet-grooming/pricing/mobile-and-house-call-pricing.md, ../../../02-pet-grooming/mobile-grooming-operations/scaling-a-fleet.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Route optimization by business type

Routing matters a great deal to some grooming businesses and not at all to others. This file says which is which, what each type should do, and what it is worth. Figures are worked from stated assumptions; where a number is my estimate it is marked.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Summary

| Business type | Does routing matter? | Main lever | Typical tool | Realistic annual value |
|---|---|---|---|---|
| Solo mobile van | Yes, a lot | Zone days + booking-time drive limit | Grooming software routing or Google Maps | $4,000 (fuel and hours only) to about $18,000 (with a 7th dog 3 days a week) |
| House-call groomer (car, grooms in the client's home) | Yes | Zones + setup-time discipline | Google Maps, Spoke free tier | $3,000-$12,000 (unsourced estimate) |
| Small fleet, 2-5 vans | Yes, and dispatch gets hard | Territory per van + multi-van scheduling | Grooming software multi-van; fleet optimizer optional | Per van as above, plus fewer cross-town rescues |
| Large fleet or franchise, 6+ vans | Yes, core operations | VRP with time windows, territory design, KPIs per groomer | Fleet optimizer fed from the booking system | Vendor case: about $320 a week per groomer ([Upper](https://www.upperinc.com/success-stories/paws-and-suds/), self-reported) |
| Salon with pickup/delivery or one add-on van | Somewhat | Batch pickups by zone and time band | Google Maps | Small; protects groomer time |
| Home-based solo, clients come to you | No | — | — | $0. Spend the effort on [booking and gap filling](../ai-booking-and-scheduling/waitlist-and-gap-filling.md) instead |
| Fixed-location salon | No | — | — | $0 |

## Solo mobile van

Reference: $110 a groom, 6 dogs a day, 240 days, $158,400 a year.

- **Priority order:** zone days, then booking-time drive limit, then evening-before ordering.
- **Tooling:** whatever your grooming software includes. On MoeGo, booking-time Smart Schedule is in Basic at $49 a month; automatic ordering needs Growth at $99 ([Software Advice](https://www.softwareadvice.com/pet-grooming/moego-profile/)). No software: zones on paper.
- **The trap:** saying yes to every new inquiry while building the book. Each "just this once" client becomes a permanent 25-minute leg every six weeks.
- **Launch stage:** with under 60 dogs you cannot fill five zone days. Run two or three zone days on A/B weeks and market only inside them. It is easier to start zoned than to migrate later.
- **Full book:** use zone demand to decide price increases. A zone over 7.0 weekly demand gets the increase first.

Worked value: from [drive-time-economics.md](drive-time-economics.md), 85 minutes and 35 miles a day saved; $3,700 in vehicle cost plus either 340 hours or about $14,400 from a seventh dog three days a week.

## House-call groomer (no van)

You drive a car and groom in the client's kitchen, bathroom or garage with a portable table and dryer.

| Difference from a van | Consequence |
|---|---|
| Car at 28-35 mpg (unsourced estimate) | Per-mile cost is roughly half a van's; the IRS rate, 72.5 cents to June 30, 2026 and 76 cents from July 1 ([IRS](https://www.irs.gov/tax-professionals/standard-mileage-rates)), is closer to true cost for a car than for a van |
| 10-20 minutes of carry-in, setup and cleanup per stop (unsourced estimate) | Per-stop overhead rivals drive time. Multi-pet homes are worth even more |
| Lower ticket than a van in many markets | Each saved hour is worth less in dollars, so fees for outliers matter more |
| No water or dump constraints | Sequencing is simpler |
| Apartment and condo access | Parking and elevator time belong in the service-time estimate |

Worked example (assumptions): $85 a groom, 5 dogs a day, 240 days = $102,000. Scattered day: 150 drive minutes. Zoned: 85. Saving 65 minutes a day. A sixth dog needs about 95 minutes (60 groom + 20 setup + 15 leg), so the saved time alone does not buy one; combined with trimming setup by 5 minutes a stop (25 minutes), it does on some days. One extra dog two days a week is 96 x $85 = $8,160 a year of revenue, about $7,700 after supplies and card fees and before paying yourself. Fuel saving is small, about $600 (27 miles a day at roughly $0.10 a mile in fuel).

Action: zone days plus a standard kit layout that cuts setup time. Pricing: [`mobile-and-house-call-pricing.md`](../../../02-pet-grooming/pricing/mobile-and-house-call-pricing.md).

## Small fleet, 2-5 vans

New problems appear with the second van:

1. **Which van gets the booking?** Give each van whole zones. Overlap creates two vans passing each other.
2. **Groomer continuity.** Clients want the same groomer. Territory-per-van delivers that as a side effect.
3. **Uneven days.** One van finishes at 3:00, another at 6:30. Balance zone demand across vans quarterly.
4. **Sick days.** Decide in advance which stops the other van absorbs (multi-dog homes, 4-week clients) and which get moved.
5. **Start locations.** A groomer who takes the van home starts in a different place than the yard. Zones should bend toward where each van sleeps.

Tooling: grooming software with multi-van scheduling handles this for most small fleets. A separate fleet optimizer at about $35-$49 a driver a month ([OptimoRoute via G2](https://www.g2.com/products/optimoroute/pricing)) is worth a trial if you reassign stops between vans more than twice a week.

Money, 3 vans with hired groomers on 45% commission (assumption): a seventh dog three days a week per van is 432 grooms x $110 = $47,520 revenue; after commission and about $10 a dog in supplies and fees, about $21,800 to the owner before payroll tax on that commission (about $2,000), plus roughly $11,000 in fuel and wear across three vans. Owner economics per van: [`mobile-van-pnl-model.md`](../../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md).

People side: route quality is a retention tool. An 11-hour day with two or three hours of driving is hard to keep a groomer in (my view, no data). Share the metrics and let groomers flag bad legs. See [`ai-hiring-and-staffing`](../ai-hiring-and-staffing/_overview.md).

## Large fleet or franchise, 6+ vans

- **Territory design becomes a real optimization task.** Use a fleet optimizer's territory or multi-day planning, or hire it done once. An LLM zip table ([ai-assisted-territory-planning.md](ai-assisted-territory-planning.md)) is still a good first pass and a check on the vendor's output.
- **Integration matters more than algorithm quality.** The Upper case study describes an office manager exporting appointments from the booking tool and importing them into the router every morning ([Upper](https://www.upperinc.com/success-stories/paws-and-suds/)). That works at 10 vans with an office manager; price that labour in, or prefer a booking system with native routing. Integration patterns: [`data-and-integrations`](../../data-and-integrations/_overview.md).
- **Franchise territories** are usually defined by contract (zip lists or population). Route zones sit inside the contractual territory; never route into a neighbouring franchisee's zips. Check your franchise agreement.
- **KPIs per groomer:** average leg, on-time arrival rate, revenue per route hour, miles per dog. Dashboards and roll-ups: [`ai-multi-location-and-franchise-ops`](../ai-multi-location-and-franchise-ops/_overview.md).
- **GPS tracking of employee vans** raises notice and consent questions that differ by state. Two-line rule: tell employees in writing, track only company vehicles during work hours, and check your state's rules; see [`risks-and-compliance`](../../risks-and-compliance/_overview.md).

## Salon with pickup/delivery, or a salon adding one van

- **Pickup/delivery:** batch by zone and time band (all north-side pickups 8:00-8:45). Charge a fee that covers driver minutes at your loaded labour rate plus per-mile cost. Do not send a groomer; a groomer driving earns you nothing at the table.
- **Adding a van to a salon:** use the salon's client list to seed zones. Clients more than 15 minutes from the salon and multi-pet or elderly-pet households are the natural first van clients. The zip-table prompt run on the salon list shows whether one area already holds a day's demand.
- A 3-groomer salon at about $35,000 a month should treat a van as a separate P&L with its own zone plan, not as overflow.

## Home-based solo and fixed salons

Nothing here applies unless you offer pickup. Your equivalent problem is gaps between appointments, not miles: [`ai-booking-and-scheduling`](../ai-booking-and-scheduling/fundamentals.md) and [`no-show-prediction-and-prevention`](../no-show-prediction-and-prevention/_overview.md).

One useful borrow: a home-based groomer deciding whether to go mobile can run the zip table on the existing client list to see how dense a route would be before buying a van.

## By geography

| Territory | Pattern | Note |
|---|---|---|
| Dense urban | Half-day zones; parking is the constraint | Legs are short already; gains come from multi-pet buildings |
| Suburban | Fixed weekly zones | The reference case |
| Rural / small towns | A/B weeks; one town per day | A seventh dog rarely fits. Charge for distance; value is fuel and hours |
| Seasonal (snowbird, lake, ski) | Seasonal zones | Rebuild the zone table at each season change |
| Snow belt, Canada | Winter leg padding of 5-10 minutes (unsourced estimate) | Fewer stops on storm days; see the trade file on [route planning](../../../02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md) |

For two vans or more, see [scaling a fleet](../../../02-pet-grooming/mobile-grooming-operations/scaling-a-fleet.md).

## How a groomer makes money with this

1. Find your row in the summary table. If routing is "No," stop here and work on gap filling.
2. Solo van and house-call: run the [playbook](playbook.md); expect $4,000-$18,000 a year depending on whether demand exists for the extra slot.
3. Small fleet: assign whole zones per van this month, then balance zone demand across vans each quarter.
4. Large fleet: fix the booking-to-router data flow before comparing optimizers.
5. Salon considering a van: run the zip table on your current clients first; launch only if one area already shows 5+ weekly slots of demand.
