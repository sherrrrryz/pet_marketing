---
title: Capacity and Scheduling by Business Type
domain: pet-grooming
type: capacity-scheduling
angle: capacity-by-business-type
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [capacity-math-dogs-per-day.md, scheduling-models.md, assistant-bather-leverage.md, route-planning-for-mobile.md, ../business-models/model-comparison-matrix.md, ../home-based-grooming/capacity-limits-and-growth-path.md, ../mobile-grooming-operations/territory-and-route-density.md, ../scaling-multi-location/centralization.md, ../unit-economics/salon-pnl-model.md, ../unit-economics/mobile-van-pnl-model.md, ../unit-economics/home-based-solo-pnl-model.md, ../salon-buildout-layout/layout-and-workflow.md, ../cat-grooming/economics.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Capacity and Scheduling by Business Type

Each business type has a different binding constraint. Pulling the wrong lever (a mobile groomer trying to groom faster instead of driving less; a salon adding groomers to a one-dryer room) wastes effort. This file names the constraint for each and the order in which to attack it.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Summary

| | Storefront salon | Mobile van | Home-based solo | Multi-location |
|---|---|---|---|---|
| Binding constraint | Bather and dryer throughput, then skilled groomers | Drive time and day length | One body; zoning limits on traffic | Consistency of booking rules; staff coverage |
| Natural model | Block or slot-based, with bathers | One-on-one on zone days | Staggered or one-on-one | Slot-based with category caps, central booking |
| Realistic dogs per groomer per day | 4-6 alone, 7-8 sharing a bather, up to 10 with one support person each | 5-7 | 4-6 | 5-10 depending on support |
| Typical price position vs salon | Baseline | 20-30% above, per a vendor, no data shown ([MoeGo x Paragon, Oct 2025](https://www.moego.pet/blog/paragon-guide)) | Baseline to open, then +10% to +30% (unsourced estimate) | Baseline, sometimes membership-led |
| First lever | Bather with a new pay split | Zones and multi-pet stops | Standing cycles and price | Unit codes and front-desk booking rules |
| Second lever | Front desk to free groomers | Stop time, arrival routine | Part-time bather if zoning permits employees | Utilisation balancing across sites |

Dogs-per-day ranges: the top of the supported range comes from a shop doing up to 30 to 40 dogs with 4 groomers, 2 bathers and 2 dryers ([Groomer to Groomer, July 2023](https://digital.groomertogroomer.com/issue/july-2023/make-scheduling-work-for-you/)); mobile from a vendor case study at 5.2 to 6.0 ([Upper](https://www.upperinc.com/success-stories/paws-and-suds/)) and a 7-dog sample day ([MoeGo x Paragon](https://www.moego.pet/blog/paragon-guide)); the rest are unsourced estimates.

## Storefront salon

**What limits you.** Count stations: tubs, high-velocity dryers, tables, kennels. The smallest count, multiplied by its hourly throughput, is the shop's ceiling. On the [bottleneck file's](../daily-operations-sops/tub-and-dryer-bottleneck.md) average dog, one tub handles about 29 a day, one drying table 16 and one bather 11, so the bather or the dryer usually binds before the tub.

**Scheduling.** Two blocks a day or slot-based booking with caps per groomer by size and service category ([`scheduling-models.md`](scheduling-models.md)). Use a code system (size 1 to 4 plus C/R/B) so reception can book weeks ahead without asking a groomer; the shop that publishes this method says it can take three to five more bath-only dogs than haircut dogs a day ([Groomer to Groomer, July 2023](https://digital.groomertogroomer.com/issue/july-2023/make-scheduling-work-for-you/)).

**Before you add dogs,** ask your insurer in writing whether the policy limits how many pets can be on site. Going over a limit can leave a claim unpaid.

**Order of moves.**
1. Unit table and daily caps per groomer.
2. Bather on a block morning ([`assistant-bather-leverage.md`](assistant-bather-leverage.md)).
3. Second dryer, then second tub, if dogs are waiting wet. Before ordering, have an electrician check the circuits; a tub also needs a plumber, any permit and the landlord's consent.
4. Front desk: one columnist estimates one to two more dogs per groomer per day when phones and cleaning come off the groomers ([Groomer to Groomer, Feb 2018](https://www.groomertogroomer.com/more-pets-more-profit-getting-your-employees-to-pull-their-own-weight/)).
5. Extended hours (early drop-off, one evening) before a second site: the rent is already paid. Count the extra wages and any overtime first.

**Worked example.** Three groomers alone at 6 dogs each: 18 dogs, $1,350 at $75. Add two bathers and a second dryer: about 26 dogs, $1,950. The $600 of extra revenue is not the gain. On the pay figures in the [bather file](assistant-bather-leverage.md) ($15 an hour, below the $17.00 caretaker median from [BLS](https://www.bls.gov/ooh/personal-care-and-service/animal-care-and-service-workers.htm)), two bathers cost $269 a day loaded. On an unchanged 50% commission the shop ends up about $45 a day worse off after supplies. At 45% it is about $64 a day better off, or $15,400 a year, with each groomer earning about $67 a day more.

## Mobile van

**What limits you.** Minutes between driveways, plus water and power. A van carries a finite fresh-water tank; heavy double coats use more, so a day of five Huskies may need a mid-day refill that a day of five Yorkies does not ([`../mobile-grooming-operations/power-and-water-systems.md`](../mobile-grooming-operations/power-and-water-systems.md)).

**Scheduling.** Zone days, loops, arrival windows, first-visit buffers of 15 to 20 minutes ([`route-planning-for-mobile.md`](route-planning-for-mobile.md)).

**Heat stop, whatever the route says:** stop at 85°F inside the van, at 80°F for flat-faced, old, overweight or unwell dogs, or when the air conditioning fails ([rules](../mobile-grooming-operations/weather-winter-and-heat.md)).

**Order of moves.**
1. Zones by weekday.
2. Multi-pet and neighbour stacking.
3. Minimum stop charge so a nail-only stop cannot occupy a route position ([`../mobile-grooming-operations/pricing-premium-and-minimums.md`](../mobile-grooming-operations/pricing-premium-and-minimums.md)).
4. Standing cycles by street.
5. Price, once every zone day is above 85% full.

**Do not** try to match salon volume. Five dogs at $125 ($625) beats seven at $85 ($595) with two fewer coats on your body. The $125 is the labelled assumption in the [van P&L](../unit-economics/mobile-van-pnl-model.md). Mobile groomers in a 2023 survey reported an average of $107 ([Wag'n Tails](https://wagntails.com/breaking-down-mobile-dog-grooming-prices/)); at that price five dogs earn $535, and it takes six to win.

## Home-based solo

**What limits you.** One groomer, usually one tub, and local rules. Many home-occupation rules cap client visits per day, employees who do not live in the home, parking and signage. These vary by city, county and HOA in the US and by municipality in Canada: check locally before planning capacity ([`../home-based-grooming/zoning-hoa-and-permits.md`](../home-based-grooming/zoning-hoa-and-permits.md)). If your permit allows, say, eight client trips a day, that is four dogs (drop-off and pickup each count) unless owners wait.

**Scheduling.** Staggered with gaps wide enough that cars do not overlap in the driveway, or one-on-one with the owner returning at a set time. Avoid all-day holding: barking is the fastest route to a neighbour complaint ([`../home-based-grooming/neighbors-parking-and-noise.md`](../home-based-grooming/neighbors-parking-and-noise.md)).

**Order of moves.**
1. Fill with standing 4-to-6-week clients; at 4 to 5 dogs a day, 4 days a week, you need only about 65 to 120 active dogs ([`rebooking-cadence-and-standing-appointments.md`](rebooking-cadence-and-standing-appointments.md)).
2. Price as one-on-one, low-stress grooming rather than as the cheap option; capacity is too small to compete on price.
3. Shift the mix toward higher revenue per unit (small coated breeds on short cycles) and cap big double coats.
4. When booked out 4+ weeks: raise price, then consider the growth path in [`../home-based-grooming/capacity-limits-and-growth-path.md`](../home-based-grooming/capacity-limits-and-growth-path.md).

**Worked example.** 4.5 dogs a day, 4 days a week, 46 weeks, $85 average: about $70,400 gross. Moving to 5 dogs at $95 without adding a day: $87,400. The extra half dog comes from maintained coats on shorter cycles, not from working faster.

## Multi-location

**What limits you.** Variation. The same Goldendoodle is booked at 2 hours in one shop and 3.5 in another; one site is booked out five weeks while another sits at 60% (illustration).

**Scheduling.**
- One time-standard table and one code system across all sites ([`time-standards-by-breed.md`](time-standards-by-breed.md)), with per-groomer multipliers.
- Central or shared booking that can see every site's openings and offer the client the nearest alternative. Booking tools can suggest an alternate groomer or time when a slot is unavailable ([MoeGo, Aug 2025](https://www.moego.pet/blog/book-by-slot)).
- A shared waitlist across sites within driving distance; Gingr, for example, allows waitlist alerts for one location or all ([Gingr](https://www.gingrapp.com/blog/how-gingrs-waitlist-feature-keeps-you-fully-booked)).
- Floating bather or groomer who covers sick days, scheduled to the busiest site by default.

**Order of moves.**
1. Standardise units and booking rules.
2. Weekly utilisation report by site and by groomer ([`metrics.md`](metrics.md)).
3. Move demand before moving staff: offer waitlisted clients the under-used site, after asking about any change in health, or any bite, since last time (new pet: hurt or ill now, bites, health, medicines, age, vaccines).
4. Differential pricing: the site booked 5 weeks out is underpriced ([`../pricing/pricing-by-business-type.md`](../pricing/pricing-by-business-type.md)).
5. Centralise phones ([`../scaling-multi-location/centralization.md`](../scaling-multi-location/centralization.md)).

For a mobile fleet the equivalent is territory design: each van owns zones, and dispatch fills holes by proximity. The vendor case study cited above reports scheduling conflicts falling from 8 to 12 a week to none after central routing ([Upper](https://www.upperinc.com/success-stories/paws-and-suds/); self-reported).

## Cats, briefly

Cat grooming is almost always one-on-one, early in the day, with no dogs barking nearby. Book cats as a block on a quiet morning or a cat-only day rather than scattering them; see [`../cat-grooming/cat-only-vs-mixed-salon.md`](../cat-grooming/cat-only-vs-mixed-salon.md).

## US and Canada differences

The mechanics are the same. What differs: Canadian winters cut mobile capacity for several months and concentrate double-coat demand in spring ([`../canada-specifics/climate-and-seasonality.md`](../canada-specifics/climate-and-seasonality.md)); home-occupation rules are municipal in both countries; and labour standards on breaks and overtime are set by state or province. Check locally.

## How a groomer makes money with this

1. Find your column in the summary table and write down your binding constraint in one sentence.
2. Do the first lever for your type this month; ignore the others until it is done.
3. Salon: count stations and find the smallest. Mobile: measure average leg time. Home-based: read your permit's trip limit. Multi-location: compare booked minutes for the same breed across sites.
4. Recalculate dogs per groomer per day and revenue per table hour after 30 days ([`metrics.md`](metrics.md)).
5. When the first lever is exhausted and you are still booked out 4+ weeks, raise prices, with 30 to 60 days' notice, before adding fixed cost.
