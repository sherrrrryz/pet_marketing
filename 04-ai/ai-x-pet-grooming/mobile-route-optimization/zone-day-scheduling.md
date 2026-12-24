---
title: Zone-day scheduling — design, capacity math and migrating existing clients
domain: ai
type: mobile-route-optimization
angle: zone-day-scheduling
applies_to: [mobile, multi-location]
revenue_lever: capacity
related: [_overview.md, routing-fundamentals.md, drive-time-economics.md, ai-assisted-territory-planning.md, prompts-and-templates.md, playbook.md, ../ai-booking-and-scheduling/waitlist-and-gap-filling.md, ../../../02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md, ../../../02-pet-grooming/capacity-scheduling/rebooking-cadence-and-standing-appointments.md, ../../../03-pet-marketing/rebooking-and-retention/standing-appointments.md, ../../../05-lead-conversion/general/waitlists-and-full-book/_overview.md, ../../../03-pet-marketing/mobile-route-density-marketing/zone-days.md, ../../../05-lead-conversion/pet-industry-specifics/mobile-groomer-lead-conversion/waitlist-by-zone.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Zone-day scheduling

A zone day is a rule: each part of your territory gets a fixed day, and clients there are only offered that day. It is the cheapest and largest routing improvement available to a mobile groomer, because it fixes day assignment (see [routing-fundamentals.md](routing-fundamentals.md)). The trade overview and a sample week are in [`route-planning-for-mobile.md`](../../../02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md). This file goes further: how to size zones so each day fills, how software enforces them, and how to move existing clients without losing them.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Step 1: size zones by weekly demand, not by area

A zone needs enough work to fill its day. The unit is **weekly slot demand**.

```
weekly demand of a client = dogs in household / weeks between visits
weekly demand of a zone   = sum over its clients
```

A 6-dog day needs a zone with weekly demand of about 6.

Worked example, solo van, 5 days, 30 slots a week, 150 active dogs:

| Cycle | Dogs | Weekly demand |
|---|---|---|
| 4 weeks | 60 | 15.0 |
| 6 weeks | 70 | 11.7 |
| 8 weeks | 20 | 2.5 |
| **Total** | **150** | **29.2 of 30 slots** |

Now by zip cluster (illustrative):

| Cluster | Dogs | Weekly demand | Verdict |
|---|---|---|---|
| North (2 zips) | 38 | 7.4 | One full day, 1.4 slots over. Send the overflow to the flex half-day |
| West (3 zips) | 31 | 6.1 | One day |
| Central (1 zip, condos) | 27 | 5.6 | One day, nearly full |
| South (2 zips) | 24 | 4.4 | One day, 1.6 slots open. Marketing goes here |
| East (2 zips) | 16 | 3.1 | Half a day. Pair with flex |
| Far outliers (5 zips) | 14 | 2.6 | Not a zone. Travel fee, alternate weeks, or release |

Rules of thumb (unsourced estimates):

- A zone under 3.0 weekly demand does not justify a weekly day. Give it every other week (see A/B weeks below) or share a day with the flex block.
- A zone over 7.0 needs splitting or a second day.
- Keep one half-day of flex capacity a week for reschedules, new-client first grooms (which run long) and weather.

## Step 2: choose a pattern

| Pattern | How it works | Best for |
|---|---|---|
| **Fixed weekly zones** | Mon North, Tue West, ... every week | Dense suburban book of 120+ dogs |
| **A/B weeks** | Thin zones get a day every other week: week A is East, week B is Far South | Rural or spread territories; books under 100 dogs |
| **Half-day zones** | Morning in one cluster, afternoon in the adjacent one | Small-footprint urban territories where zones are 10 minutes apart |
| **Anchor and fill** | Standing clients anchor each day; new bookings are only offered slots within X minutes of an anchor | Groomers who use software drive-time limits instead of drawn zones |
| **Seasonal zones** | A lake or snowbird community gets a day only in season | Vacation and retirement markets |

A/B weeks and cycle length interact. A zone served every 2 weeks can host clients on 4-, 6- and 8-week cycles with no conflict. A zone served every 3 weeks fits 6-week clients and forces 4-week clients onto 3 or 6. Stick to weekly or fortnightly zone days.

## Step 3: draw boundaries that match roads, not circles

- Use zip codes as the building block: every client record already has one, and booking software filters on it.
- Split a zip along a river, freeway or rail line if crossing it costs more than 10 minutes.
- Order the week so adjacent zones sit on adjacent days. A client who cannot do Tuesday in the West zone can then be offered Wednesday at the western edge of Central with little harm.
- Put the zone furthest from home on the day you have the most energy and the lightest traffic (often Tuesday or Wednesday; unsourced).
- Put the flex block on Friday afternoon or Saturday morning, when demand for one-off bookings is highest.

An LLM can do the first draft of this from an export of zip codes and dog counts: [ai-assisted-territory-planning.md](ai-assisted-territory-planning.md).

## Step 4: make the software enforce it

A rule that lives in your head breaks the first time a nice client asks for "any day but Monday." Three levels of enforcement:

| Level | How | Tools |
|---|---|---|
| 1. Human rule | Printed zone map on the dash; you or your booking assistant only offer the zone day | Any calendar |
| 2. Area-by-day setting | Booking software restricts each service area to chosen days | MoeGo markets assigning certain areas to certain days as part of its mobile routing ([MoeGo mobile grooming page](https://moego.pet/mobile-grooming)); its online-booking help article has an "area assignment restrictions" section whose detail I could not read from search results (unverified — check vendor site) |
| 3. Drive-limit filter | Slots are offered only if within a set drive time or distance of the neighbouring appointment | MoeGo Smart Scheduling: slot shown when the distance or the time limit is met; no availability shown otherwise ([setup](https://help.moego.pet/en/articles/11116740-mobile-grooming-setting-up-smart-scheduling), [online booking](https://help.moego.pet/en/articles/11116739-online-booking-mobile-grooming-setup)) |

At every level the bite, health, age and vaccine questions come before the slot. Levels 2 and 3 combine well: zones stop the worst days, the drive limit tightens clustering inside a zone. On a new or thin book, start with zones only; a strict drive limit on an empty calendar can show clients no availability at all, since there is no neighbouring appointment to be near except your start location.

If an AI receptionist or chat agent books for you, it needs the zone table in its instructions ("zip 30075 and 30076: Mondays only") and these lines: "Hurt or ill pet, or a mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: say go to a vet now and offer no day. Ask about bites, health, age and vaccines (a regular: any change in health, or any bite, since last time) before giving any day. Any bite or serious health problem: no booking, pass to me." See [`../ai-receptionist-and-phone/_overview.md`](../ai-receptionist-and-phone/_overview.md) and [`../../ai-x-marketing/ai-lead-capture-chat-and-dm/_overview.md`](../../ai-x-marketing/ai-lead-capture-chat-and-dm/_overview.md).

## Step 5: migrate existing clients

Do not announce a big-bang change. Move clients at their next rebooking over one full cycle (6-8 weeks).

| Client situation | Action |
|---|---|
| Already on the right day | Nothing. Convert to a standing appointment on that day |
| Wrong day, flexible | Offer the zone day at rebooking, same time of day |
| Wrong day, fixed constraint (works from home only Fridays) | Offer the flex block; if not possible, keep as an exception with a travel fee, after 30 to 60 days' notice and their written yes |
| Outside all zones, high value (2+ dogs, 4-week cycle, no hassle) | A/B-week day near them, or keep with a fee |
| Outside all zones, low value | Fee per the table in [drive-time-economics.md](drive-time-economics.md), or a warm referral to a groomer closer to them |

Expect to lose a few. With 150 dogs, if 40 need to move and 10% of those leave, that is 4 dogs, about 0.7 slots a week of demand, or roughly $3,700 a year of revenue at $110 (unsourced estimate of the loss rate). Against about $18,000 a year from the tighter route, it is a good trade, and the freed slots refill inside the zone.

Scripts for the move, the fee and the release are in [prompts-and-templates.md](prompts-and-templates.md).

## Step 6: keep zones full

A zone day that is 70% booked wastes more than a messy route.

- **Zone-first waitlist.** Tag waitlist entries with their zone. When a Thursday stop cancels, text the South-zone waitlist first (10 am to 7 pm, Monday to Saturday, clients with marketing consent only). The text asks "Any change in health, or any bite, since last time?" and ends "Reply STOP to opt out"; confirm only after the answer. MoeGo's waitlist for mobile ranks candidates by drive distance and time according to the sibling trade file; see [`../ai-booking-and-scheduling/waitlist-and-gap-filling.md`](../ai-booking-and-scheduling/waitlist-and-gap-filling.md).
- **Neighbour asks.** After every groom in a thin zone: "I'm on your street every other Thursday. If a neighbour wants in, you both get $20 off."
- **Marketing by zone.** Aim Nextdoor posts, door hangers and Google Business Profile posts at the zone with the lowest fill. See [`03-pet-marketing/google-business-profile-local-seo/_overview.md`](../../../03-pet-marketing/google-business-profile-local-seo/_overview.md).
- **Pull-forward.** If Thursday has a hole next week, offer a South-zone client due the week after a slot one week early (by text only if they agreed to marketing texts), and ask about any change in health, or any bite, before you confirm. Shortening a cycle by a week also adds revenue.

## When to break the rule

| Break it for | Do not break it for |
|---|---|
| A two-dog household that will take a standing slot in a thin zone day | A one-time groom across town |
| A client inside the zone who needs a different time on the same day | "Any day but your day" from a new client with no history |
| An existing client's elderly pet that needs a groom sooner (charge the fee they agreed to). A pet that seems ill or hurt goes to a vet, not onto the route | A discount shopper |
| Filling a same-day cancellation from an adjacent zone | Anything that removes the chance of a seventh dog |

## Zone review, once a quarter

1. Recompute weekly demand per zone from the client list.
2. Any zone over 7.0: split, add a half-day, or raise price in that zone first.
3. Any zone under 3.0 for two quarters: merge, move to A/B weeks, or stop marketing there.
4. Outlier clients: re-price or release.
5. Update the zone table everywhere it lives: booking software, AI agent instructions, website service-area page, voicemail.

Client-facing wording is in [zone days](../../../03-pet-marketing/mobile-route-density-marketing/zone-days.md); hold overflow in a [waitlist by zone](../../../05-lead-conversion/pet-industry-specifics/mobile-groomer-lead-conversion/waitlist-by-zone.md).

## How a groomer makes money with this

1. Export clients with zip, dogs and cycle length; compute weekly demand per zip (prompt in [ai-assisted-territory-planning.md](ai-assisted-territory-planning.md)).
2. Group zips into 4-5 zones near 6.0 weekly demand each, plus half a day of flex.
3. Switch on area-by-day or drive-limit rules in your booking software so new bookings cannot break the plan.
4. Move existing clients at rebooking over one cycle, using the scripts.
5. Point all new-client marketing at the thinnest zone until it reaches 85% fill.
6. Sell the freed slot: a seventh dog on your three densest days is about $14,400 a year net on the reference van, before paying yourself.
