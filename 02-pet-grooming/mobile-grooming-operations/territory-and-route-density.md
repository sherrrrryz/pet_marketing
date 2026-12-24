---
title: Territory design and route density math for a mobile groomer
domain: pet-grooming
type: mobile-grooming-operations
angle: territory-and-route-density
applies_to: [mobile, multi-location]
revenue_lever: capacity
related: [../capacity-scheduling/route-planning-for-mobile.md, ../capacity-scheduling/capacity-math-dogs-per-day.md, ../capacity-scheduling/rebooking-cadence-and-standing-appointments.md, ./pricing-premium-and-minimums.md, ./operating-costs-per-day.md, ./scaling-a-fleet.md, ./scripts-checklists-and-metrics.md, ../unit-economics/mobile-van-pnl-model.md, ../licensing-regulation/mobile-specific-rules.md, ../customer-types-expectations/client-segments.md, ../../03-pet-marketing/, ../../04-ai/]
sourcing: mixed
last_updated: 2026-12-24
---

# Territory and route density

Daily routing (stop order, zone days, buffers, the stops-per-day formula) is covered in [route planning for mobile](../capacity-scheduling/route-planning-for-mobile.md). This file is one level up: **how big the territory should be, where its edges go, and what each client's location is worth.** Numbers are my planning estimates unless a source is linked.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The only evidence I found

A San Diego fleet of 10 vans reported that average drive time between appointments fell from 25 to 12 minutes after re-routing, and appointments per groomer rose from 5.2 to 6.0 a day, worth about $320 a week per groomer ([Upper case study](https://www.upperinc.com/success-stories/paws-and-suds/)). It is a software vendor's customer story, so treat it as a plausible upper case. MoeGo, also a vendor, claims route optimisation lifts revenue per van 15% to 20% and sets a target of 6 to 8 appointments per van per day ([MoeGo](https://www.moego.pet/blog/mobile-pet-grooming-growth?hsLang=en)); most solo groomers doing full grooms will land at 5 to 6. Set a daily dog limit you can keep without rushing, and spend saved driving time inside it.

## Step 1: how many dogs fill one van

```
active dogs needed = dogs per day × days per week × average weeks between visits
```

| Average rebooking interval | Dogs needed for 5 a day, 5 days a week |
|---|---|
| 4 weeks | 100 |
| 6 weeks | 150 |
| 8 weeks | 200 |

At about 1.3 dogs per client household (unsourced estimate), a 6-week book is roughly 115 households. **A full van is a small number of households.** That is the central fact of territory design: you do not need a metro area, you need 115 households close together.

## Step 2: how small the territory can be

Split the week into five day-zones ([zone days](../capacity-scheduling/route-planning-for-mobile.md)). Each zone needs 30 dogs on a 6-week cycle (5 per visit day), about 23 households.

A rough check that a zone can supply them (all three percentages are unsourced planning assumptions; replace with local data):

| Step | Assumption | Result for a zone of 5,000 households |
|---|---|---|
| Dog-owning households | 45% | 2,250 |
| Use a professional groomer regularly and will pay a mobile premium | 5% | 112 |
| Your share of those | 20% | 22 households |

So each day-zone should hold at least about 5,000 households with suitable income and driveways, and the whole territory about 25,000. In suburban North America that is often a handful of adjacent zip or postal codes, 10 to 15 minutes across each. Start there. A 40-minute-radius "service area" is the most expensive decision new mobile groomers make.

## Step 3: what a minute is worth

Using the [P&L model](../unit-economics/mobile-van-pnl-model.md) day ($625 revenue) and the 510 route minutes in the route-planning file, **one route minute brings in about $1.23 of sales** (about $1.07 after supplies, fees and running costs), and only if a waiting client fills it (about $1.05 if your average ticket is the $107 in the 2023 mobile survey; see [pricing](./pricing-premium-and-minimums.md)). Use that number for every territory decision.

| Decision | Math | Answer |
|---|---|---|
| Client 10 minutes outside the zone | 20 extra minutes round trip × $1.23 | $25 out-of-zone fee, or decline |
| Home base 25 minutes from the nearest zone | 50 dead minutes a day × $1.23 × 240 days | $14,760 a year: move the van, or move the zones |
| A client who adds 22 minutes each way to a zone day, on a 6-week cycle | 44 min × 8.7 visits × $1.23 | $471 a year of route time against $1,087 of revenue |
| Winter adds 5 minutes to each of 5 legs for 16 weeks | 25 min × 80 days × $1.23 | $2,460 of capacity; tighten zones or price for it |

## Step 4: draw the edges

- **Use barriers as borders.** Rivers, bridges, rail crossings, school zones and the one arterial that jams at 3 pm. A zone should never need a crossing twice in a day.
- **Put the base inside or on the edge of the densest zone.** If you live far out, look at paid storage with a power outlet inside the territory. At $14,760 a year of dead time, $200 to $300 a month of storage can be cheap (storage cost is an unsourced estimate). The $14,760 is sales, and only if waitlisted clients fill the freed time, so check your waitlist before signing, and ask your insurer about overnight storage there.
- **Mark fill and dump.** If you dump at home, the last stop of each day should be the one nearest home.
- **Check each municipality.** Several cities on one route can mean several business licences and different wastewater rules ([mobile-specific rules](../licensing-regulation/mobile-specific-rules.md)). A border that follows a city line can save a licence.
- **Note where the van does not fit.** Gated communities, HOAs that ban commercial vehicles or generators, steep driveways, condo towers with no surface parking. A 10-foot-tall van cannot enter most parking structures. Either exclude those blocks or serve them house-call style.

## Step 5: prune and fill

Once a quarter, export clients with addresses and sort by "minutes this stop adds to its zone day".

1. **Worst 10%**: move them to the day you are already nearby, add the out-of-zone fee (30 to 60 days' notice and their written agreement first), or refer them out. Script in [scripts and checklists](./scripts-checklists-and-metrics.md).
2. **Thin zones** (fewer than 4 dogs on the day): fill from the waitlist by proximity (check bites, health, age and vaccines first), or merge the zone with a neighbour on alternate cycles (north week A, far-north week B).
3. **Dense pockets** (3 or more clients on one street): put them on the same cycle and day so the street becomes a single long stop. Neighbour and building tactics are in the route-planning file; acquisition tactics for a street or HOA belong in [`03-pet-marketing`](../../03-pet-marketing/).

## Worked example: shrinking a territory

A solo groomer covers a 35-minute radius, averages 24 minutes between stops and 4.6 dogs a day at $125: $575 a day, $138,000 a year. She redraws five zones of about 12 minutes across, moves 18 outlying clients onto a six-weekly "satellite day" with a $25 fee, and loses 9 who decline.

- Lost revenue: 9 clients × 8.7 visits × $125 = $9,788.
- New average leg: 13 minutes; using the stops formula in the route-planning file, capacity rises to about 5.8 dogs. She fills to 5.5 from the waitlist over three months.
- New revenue: 5.5 × $125 × 240 = $165,000, plus satellite fees 18 × 8.7 × $25 = $3,915.
- Net gain in sales: about $30,900 a year. After about $16 a dog of supplies, fees and running costs on 216 more dogs, about **$27,400** is left for her, with about 25 fewer miles a day ($2,600 a year less fuel and wear at the rates in [operating costs](./operating-costs-per-day.md)).

The gain only arrives if there is demand to refill the freed slots; without a waitlist, shrink gradually.

## When a territory needs a second van

**These signals say demand is strong. They do not prove a second van pays.** A hired-groomer van needs about 105 dogs on a 6-week cycle just to break even, so 30 waitlisted dogs are not enough on their own ([the sum](./scaling-a-fleet.md#the-stages)).

Signals, in order of reliability: one zone booked beyond a full cycle (new clients quoted 6+ weeks) for three months running; 30 or more waitlisted dogs inside existing zones; you are declining in-zone requests weekly. Give van two the **densest two or three zones**, not "the other side of town": density is what makes a hired groomer's day profitable ([scaling a fleet](./scaling-a-fleet.md)).

## Metrics

| Metric | Target for a full-groom van (my targets) |
|---|---|
| Average minutes between stops | under 15 |
| Miles per dog | under 12 |
| Share of stops inside the day's zone | over 90% |
| Dogs per day | 5 to 6 |
| Revenue per route hour | $70 or more |
| Dead-head minutes (base to first stop, last stop to base) | under 40 a day |

## How a groomer makes money with this

1. Count your active dogs. If you have 150 on a 6-week cycle and still feel stretched, the problem is geography, not demand.
2. Redraw to five zones of 10 to 15 minutes across and publish zone days. Ask new clients about bites, health, age and vaccines first. Once a person clears the answers, offer only their zone's day.
3. Price distance at $1.23 a minute: a $25 fee for 10 minutes out, or a monthly satellite day.
4. Prune the worst 10% of stops each quarter and refill from the waitlist by proximity.
5. Fix the dead-head: where the van sleeps can be worth $10,000 or more a year in sales, if you refill the time.
6. Track minutes between stops weekly; every minute off the average leg is worth roughly $1,850 a year of sales per van, if refilled, at a $125 ticket, or $1,600 at $107, on the [route-planning](../capacity-scheduling/route-planning-for-mobile.md) arithmetic.
