---
title: Route Planning for Mobile Groomers — Drive Time, Stops per Day and Zone Days
domain: pet-grooming
type: capacity-scheduling
angle: route-planning-for-mobile
applies_to: [mobile]
revenue_lever: capacity
related: [capacity-math-dogs-per-day.md, overbooking-and-buffer-rules.md, waitlists-and-fill-the-gaps.md, ../mobile-grooming-operations/territory-and-route-density.md, ../mobile-grooming-operations/operating-costs-per-day.md, ../mobile-grooming-operations/pricing-premium-and-minimums.md, ../pricing/mobile-and-house-call-pricing.md, ../unit-economics/mobile-van-pnl-model.md, ../seasonality/weather-and-mobile.md, ../canada-specifics/climate-and-seasonality.md, ../../04-ai/]
sourcing: mixed
last_updated: 2026-12-24
---

# Route Planning for Mobile Groomers

A mobile groomer is one-on-one by definition, so the only capacity levers are stop length and the minutes between stops. Trade writers put it bluntly: mobile groomers generally do fewer dogs a day than salon groomers and must plan routes to cut driving ([Groomer to Groomer, Nov 2024](https://digital.groomertogroomer.com/issue/november-2024/the-mobile-grooming-model-what-to-consider-before-you-hit-the-road/)). The higher price per dog pays for that; the route decides whether it pays enough.

**The van's temperature overrides the route.** Stop and take the dog indoors at 85°F inside, at 80°F for flat-faced, old, overweight or unwell dogs, or when the air conditioning fails ([heat rules](../mobile-grooming-operations/weather-winter-and-heat.md)). On hot days book at-risk dogs first thing and plan fewer stops. Never leave a dog alone in the van.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The stops-per-day formula

```
stops per day = (day length - lunch - load/dump/refill) / (stop time + drive time)
```

Reference day from a Paragon x MoeGo guide (Oct 2025): load at 7:30, first stop 8:00, lunch 1:00 to 1:30, home about 6:00; six stops and seven dogs, with single-dog stops of 1 hour 15 minutes and a two-dog household at 2 hours ([MoeGo](https://www.moego.pet/blog/paragon-guide)).

**If you employ the groomer,** five of these days run past 40 hours if loading and driving count as paid time, as they usually do. Check overtime rules first. After overtime a hired van leaves the owner only about $7,000 to $24,000 a year ([van P&L](../unit-economics/mobile-van-pnl-model.md)).

Take a 10-hour door-to-door day (600 minutes), less 30 for lunch and 60 for loading, water, waste and the drive home: 510 route minutes.

| Avg drive between stops | Stop + drive (75-min stop) | Stops per day | Daily revenue at $125* | At $107* |
|---|---|---|---|---|
| 30 min | 105 | 4.9 | $607 | $520 |
| 25 min | 100 | 5.1 | $638 | $546 |
| 20 min | 95 | 5.4 | $671 | $574 |
| 12 min | 87 | 5.9 | $733 | $627 |
| 8 min | 83 | 6.1 | $768 | $657 |

*$125 is the labelled assumption in the [van P&L](../unit-economics/mobile-van-pnl-model.md). $107 is the average price per pet that mobile groomers reported in a 2023 survey of 354 ([Wag'n Tails](https://wagntails.com/breaking-down-mobile-dog-grooming-prices/)). That page also gives a "true" average of $130, repeated in the MoeGo guide, but its own daily figures ($661 for 7 dogs) do not support it. The guide's own 7-dog day is priced at $75 a groom, or $525.

The 75-minute stop suits small grooms. A 30 lb doodle at 120 hands-on minutes takes two hours or more, so a doodle-heavy route runs 3 to 4 stops.

The stop counts are close to the one published before/after I found: a San Diego fleet of 10 vans reported going from 5.2 to 6.0 appointments per groomer per day when average drive time fell from 25 to 12 minutes, worth about $320 a week per groomer ([Upper case study](https://www.upperinc.com/success-stories/paws-and-suds/)). That is a routing-software vendor's own customer story, self-reported and undated; treat it as plausible, not proven.

Cutting 13 minutes of driving between each of five legs returns about 65 minutes, which is most of one more dog. Over 240 working days, 0.8 more dogs is about $24,000 a year per van at $125, or $20,500 at $107 (revenue, before supplies and pay). Upper's own $320 a week is about $15,400 over 48 weeks, so treat $15,000 to $24,000 in sales as the range.

## Zone days: the main tool

Assign each part of the territory a fixed day and visit it once. Software supports this directly; MoeGo, for example, has a "certain area by certain days" setting and a route optimiser ([MoeGo guide](https://www.moego.pet/blog/paragon-guide)).

Example for a solo van in a mid-size metro:

| Day | Zone | Rule |
|---|---|---|
| Mon | North suburbs | All stops inside one zip cluster |
| Tue | West side | |
| Wed | Central / condos | Multi-pet buildings |
| Thu | South | |
| Fri | East + flex | Overflow, reschedules, new-client trials |

Rules of thumb (unsourced estimates unless linked):

- Target under 15 minutes average between stops, and no leg over 25.
- Never cross your own path: order stops as a loop that ends nearest home or the dump/fill point.
- Ask new clients about hurt or ill now, bites, health, medicines, age and vaccines first. Then offer only the day their zone is served. If they cannot do that day, they go on the waitlist for it rather than breaking the route.
- Travel fees: tell the client before booking. An existing client needs 30 to 60 days' notice and must agree to the new fee in writing.
- Outside-zone requests pay a travel fee that covers the full detour at your hourly rate ([`../mobile-grooming-operations/pricing-premium-and-minimums.md`](../mobile-grooming-operations/pricing-premium-and-minimums.md)).

## Density beats distance

The best stop is the one with no drive. The Paragon x MoeGo guide recommends targeting multi-pet homes, apartments and condos for exactly that reason ([source](https://www.moego.pet/blog/paragon-guide)).

- **Two dogs, one driveway**: a 2-hour stop replaces 75 + 15 + 75 = 165 minutes, saving 45.
- **Neighbour stacking**: when you book a client, ask them to pass your number to a neighbour, then offer both the same day. Ask the new client about bites, health, age and vaccines before you confirm ([`scripts-and-templates.md`](scripts-and-templates.md)).
- **Standing cycles by street**: put neighbours on the same 4- or 6-week rotation so they always land on the same day ([`rebooking-cadence-and-standing-appointments.md`](rebooking-cadence-and-standing-appointments.md)).
- **Waitlist fills by proximity**: when a stop cancels, fill from the nearest waiting client, not the longest-waiting. Ask about any change in health, or any bite, since last time, before you confirm. MoeGo's waitlist for mobile ranks suggestions by shortest driving distance and time for this reason ([MoeGo help](https://help.moego.pet/en/articles/14011383-grooming-calendar-waitlist)).

## Per-stop overhead and buffers

- Aim to have the pet aboard within 10 minutes of arrival; shoreline power hookup (only into a GFCI-protected outlet) or strapping down a table can add 5 to 10 minutes ([MoeGo guide](https://www.moego.pet/blog/paragon-guide)).
- Build a 15 to 20 minute buffer into each new client's first appointment and tighten it once you know the dog and the driveway ([same source](https://www.moego.pet/blog/paragon-guide)).
- Quote arrival windows (for example 10:00 to 10:30), not exact times.
- If you are behind, call or text the next client early, well before the window closes ([Groomer to Groomer, Nov 2024](https://digital.groomertogroomer.com/issue/november-2024/the-mobile-grooming-model-what-to-consider-before-you-hit-the-road/)).
- Collect at booking: gate codes, parking, where the van can legally stand, HOA or strata rules on commercial vehicles and generators. Rules vary by city and association: check locally ([`../licensing-regulation/mobile-specific-rules.md`](../licensing-regulation/mobile-specific-rules.md)).

## What driving costs beyond time

| | Rate | Source |
|---|---|---|
| US, 2026 business standard mileage rate | 72.5 cents per mile to June 30; 76 cents from July 1 | [IRS](https://www.irs.gov/tax-professionals/standard-mileage-rates) |
| Canada, 2026 tax-exempt allowance limit, provinces | CAD 0.73 per km for the first 5,000 km, 0.67 after | [Department of Finance Canada](https://www.canada.ca/en/department-finance/news/2026/01/government-announces-the-2026-automobile-deduction-limits-and-expense-benefit-rates-for-businesses.html) |
| Canada, territories | CAD 0.77 / 0.71 per km | Same source |

These rates are tax and reimbursement figures built for passenger vehicles; a converted grooming van with a generator costs more per mile (unsourced estimate; real van costs are in [`../mobile-grooming-operations/operating-costs-per-day.md`](../mobile-grooming-operations/operating-costs-per-day.md)). Even at the IRS rate, a route that is 15 miles shorter per day saves about $11 a day, roughly $2,600 a year. The recovered time in the example above is worth about six to nine times that in revenue.

## Canada and cold-climate notes

- Winter legs run longer and driveways may be unploughed; add 5 to 10 minutes per leg December to March and drop one stop on ordinary snow days (unsourced estimate). In a storm, or when officials advise against travel, do not drive: cancel the route and charge no fee.
- Water systems and tanks need freeze protection; plan heated overnight parking and allow morning warm-up in the loading time. Never run the engine, a generator or a fuel heater inside a garage, even with the door open: carbon monoxide kills people and pets.
- Demand concentrates in spring coat-blow and pre-holiday weeks; widen the day rather than the territory. See [`../canada-specifics/climate-and-seasonality.md`](../canada-specifics/climate-and-seasonality.md) and [`../seasonality/weather-and-mobile.md`](../seasonality/weather-and-mobile.md).

## Tools

General route optimisers (Upper, Zeo, Circuit, Google Maps multi-stop) and grooming platforms with built-in routing (MoeGo's Smart Schedule is one) all reorder stops and show drive time. Vendor comparison and pricing: [`../software-booking-systems/`](../software-booking-systems/vendor-comparison.md). A paper map with five coloured zones is enough to start. AI-assisted routing: [`../../04-ai/`](../../04-ai/).

## Weekly route review (15 minutes)

1. Total drive minutes divided by legs: is the average under 15?
2. Longest three legs: which client caused each, and can they move day or pay a travel fee?
3. Stops per day against target.
4. Revenue per route hour: day's revenue divided by door-to-door hours.
5. Any zone day under 80% full: that is where new-client marketing goes ([`../../03-pet-marketing/`](../../03-pet-marketing/)).

## How a groomer makes money with this

1. Log last week's drive minutes per leg. If the average is above 20, you likely have one more dog a day hiding in the route.
2. Draw 4 or 5 zones, assign days, and move existing clients at their next rebooking using the script in [`scripts-and-templates.md`](scripts-and-templates.md). Expect to lose a few; replace them inside the zone.
3. Introduce an out-of-zone travel fee (notice and written agreement for existing clients) and a multi-pet same-stop price that is still above your hourly target.
4. Ask every client for one neighbour introduction; offer both households adjacent slots.
5. When the van is over 85% full in every zone for a quarter, raise prices (30 to 60 days' notice) before adding a second van. Van two needs about 105 dogs of its own on a 6-week cycle just to break even ([`../mobile-grooming-operations/scaling-a-fleet.md`](../mobile-grooming-operations/scaling-a-fleet.md)).
