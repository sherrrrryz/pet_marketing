---
title: Routing fundamentals for mobile and house-call groomers
domain: ai
type: mobile-route-optimization
angle: routing-fundamentals
applies_to: [mobile, multi-location]
revenue_lever: capacity
related: [_overview.md, drive-time-economics.md, zone-day-scheduling.md, tools-and-vendors.md, ai-assisted-territory-planning.md, ../ai-booking-and-scheduling/fundamentals.md, ../../../02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md, ../../../02-pet-grooming/capacity-scheduling/capacity-math-dogs-per-day.md, ../../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Routing fundamentals for mobile and house-call groomers

Route optimization software was built for delivery drivers with 80 short stops. A mobile groomer has 5 to 7 long stops with clients who were promised a time weeks ago. That difference decides which parts of "AI routing" are worth paying for and which are not. This file sets out the vocabulary and the one idea that matters most: **the money is in which client goes on which day, not in the order you drive them.**

The trade-side basics (stops-per-day formula, buffers, cold-climate notes) are in [`02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md`](../../../02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md). This file covers how the software and AI layer thinks.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The three routing decisions, ranked by payoff

| # | Decision | When it is made | Who or what makes it | Share of the achievable saving (unsourced estimate) |
|---|---|---|---|---|
| 1 | **Territory**: which addresses you serve at all | Once, reviewed quarterly | You, helped by a map and an LLM | 20-30% |
| 2 | **Day assignment**: which day each client lands on | Every time a booking is made | Booking rules (zone days, max drive time between stops) | 50-60% |
| 3 | **Sequence**: the order of today's stops | The evening before | A route optimizer, or your eyes on a map | 10-20% |

Most software demos show decision 3, because it makes a good animation. With six stops there are only 720 possible orders (6 x 5 x 4 x 3 x 2 x 1), and a person looking at six pins on a map usually picks an order within a few minutes of the best one (unsourced estimate). A delivery driver with 80 stops cannot do that, which is why delivery companies buy sequencing software.

Decisions 1 and 2 are where a groomer's day is won or lost. A day whose six dogs are spread across a 20-mile-wide metro cannot be rescued by any ordering. A day whose six dogs sit inside three adjacent zip codes is good in almost any order.

## Vocabulary you will meet in the tools

| Term | Plain meaning | Grooming example |
|---|---|---|
| Depot / start and end location | Where the van starts and finishes | Your driveway, a storage yard, or the dump-and-fill point. MoeGo lets you set both and says the start can be your home or wherever the van is parked ([MoeGo help](https://help.moego.pet/en/articles/11116740-mobile-grooming-setting-up-smart-scheduling)) |
| Leg | One drive between two stops | Home to stop 1 is a leg; six stops means seven legs with the drive home |
| Service time | Minutes at the stop | 75 minutes for a small full groom, 120 for a two-dog household |
| Time window | The range the client was promised | "Between 10:00 and 10:30" |
| TSP (travelling salesman problem) | Best order for one vehicle | Your Tuesday |
| VRP (vehicle routing problem) | Best split of stops across several vehicles, plus order | A three-van fleet |
| VRPTW | VRP with time windows | What a fleet actually has |
| Geocoding | Turning an address into a map point | Bad geocoding puts a client's pin in the wrong town |
| Service area / zone | A boundary on the map, often by zip code or drawn shape | "Mondays north of the river" |
| Clustering | Grouping addresses that are close together | The first step in designing zones |

## How grooming differs from delivery routing

1. **Few stops, long service time.** In a 10-hour day, 6 dogs at 75 minutes is 450 minutes of grooming. Driving is 100 to 185 minutes. The optimizer is working on roughly a fifth of the day.
2. **Appointments are promises.** A parcel can arrive any time. Mrs. Alvarez took the morning off for 9:00. An optimizer that reorders tomorrow's stops is asking you to move promised times, so it only helps if you quoted windows wide enough to move inside, or you run it before times are confirmed.
3. **Clients recur.** The same 150 to 200 dogs come back every 4 to 8 weeks. A good day assignment, once made, repeats all year. A bad one repeats too.
4. **Service time varies with the dog.** A matted doodle runs an hour over. Routing software treats service time as a fixed input; see [`../ai-booking-and-scheduling/appointment-duration-estimation.md`](../ai-booking-and-scheduling/appointment-duration-estimation.md).
5. **The vehicle has its own constraints.** Water tank, grey-water dump, generator fuel, where a van may legally park. No general optimizer knows these; you add them as extra stops or buffers.

## Where the optimization actually happens: the booking moment

The useful form of AI routing for a groomer is a **slot filter at booking time**: when a client asks for an appointment, the system only offers slots where the van will already be nearby.

MoeGo's Smart Scheduling works this way. You set a maximum driving distance or driving time from the previous appointment (and from your start and end locations), and a slot is suggested when at least one of those conditions is met ([MoeGo help: setting up](https://help.moego.pet/en/articles/11116740-mobile-grooming-setting-up-smart-scheduling)). With it switched on for online booking, a client sees only slots that fit the route; if none fit, no availability shows, and an out-of-area client can be sent to a request form instead ([MoeGo help: online booking for mobile](https://help.moego.pet/en/articles/11116739-online-booking-mobile-grooming-setup)).

That is decision 2 automated. It is worth more than any morning-of reordering, because it prevents the bad day from being built.

The simple version without software is a zone-day rule: "Thursdays are the south side." See [zone-day-scheduling.md](zone-day-scheduling.md).

## What a sequencing optimizer does and does not know

| It uses | It does not know |
|---|---|
| Addresses, turned into map points | That the gate code changed |
| Road network drive times, sometimes with typical traffic | That the school on Elm Street blocks the road at 3:00 |
| Service time per stop, if you enter it | That today's dog is matted |
| Time windows, if the tool supports them | That the client only said "morning" to be polite and is flexible |
| Start and end location | Where you can dump grey water or refill |
| | That stop 4 is a biter you prefer early while you are fresh |

So treat the output as a draft, and re-run the optimizer whenever a stop is added, moved or cancelled.

## Is this "AI"?

Mostly not in the ChatGPT sense, and that is fine.

- **Route solvers** are classical optimization math (heuristics for TSP and VRP). Vendors now label them "AI". They are reliable for what they do.
- **Large language models** (ChatGPT, Claude, Gemini) are poor route solvers on their own. They do not have live drive times and they guess. Academic tests of LLMs on routing problems found their answers often need code and checking to be trustworthy ([arXiv 2403.10795](https://arxiv.org/pdf/2403.10795.pdf)), and a route-software vendor's own write-up says a chatbot can manage a handful of stops in a familiar town but cannot handle time windows ([Maxoptra](https://maxoptra.com/can-chatgpt-plan-delivery-routes/), vendor view).
- **Where LLMs earn their place** is around the solver: clustering a client list into zones, writing the "your day is changing" texts, auditing a week of routes from a spreadsheet, and working out which neighbourhoods to market to. That is the subject of [ai-assisted-territory-planning.md](ai-assisted-territory-planning.md) and [prompts-and-templates.md](prompts-and-templates.md).

## The four numbers that describe a route

1. **Average leg minutes** = total drive minutes / number of legs. Under 15 is a good suburban target; advice aimed at mobile groomers puts the goal at 10 to 15 minutes between stops and warns that loose routing can push it past 30 ([Pulse RevOps](https://pulserevops.com/knowledge/q9566), a business blog, not a survey).
2. **Drive share of day** = drive minutes / door-to-door minutes. A solo groomer typically loses 60 to 90 minutes a day to driving according to the same source; that is 10-15% of a 10-hour day.
3. **Revenue per route hour** = day's revenue / door-to-door hours.
4. **Miles per dog** = day's miles / dogs groomed.

Formulas, targets and a tracking sheet are in [metrics.md](metrics.md).

## A quick self-test

Pull up last Tuesday. Answer four questions:

1. Did any leg cross a line you had already driven that day? (Crossing your own path usually means the order was wrong.)
2. Was any stop more than 15 minutes from every other stop that day? (That client is on the wrong day.)
3. Was any stop more than 25 minutes from home with no other stop near it? (That client may be outside your territory.)
4. Did you drive past a client's house on a day you were not grooming them? (Two clients on the same street are on different days.)

A "yes" to 1 is a sequencing fix, free and immediate. A "yes" to 2 or 4 is a day-assignment fix, made at the next rebooking. A "yes" to 3 is a territory decision.

## How a groomer makes money with this

1. Stop shopping for a route optimizer first. Fix day assignment first: it is 50-60% of the saving and needs only a rule.
2. If your grooming software has a booking-time drive limit (MoeGo Smart Scheduling does), turn it on and set a maximum of 15 minutes or 6 miles between stops as a starting point, then loosen it only if the calendar will not fill.
3. Quote arrival windows of 30 to 60 minutes, not exact times, so that the evening-before optimizer has room to reorder.
4. Run the four-question self-test on last week's five days and list every client who triggered question 2, 3 or 4. That list is your rebooking project; scripts are in [prompts-and-templates.md](prompts-and-templates.md).
5. Put dollar values on the result with [drive-time-economics.md](drive-time-economics.md) before paying for anything.
