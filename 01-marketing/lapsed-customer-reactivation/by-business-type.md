---
title: Lapsed Customer Reactivation — By Business Type
domain: marketing
type: lapsed-customer-reactivation
angle: by-business-type
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [win-back-sequences.md, database-reactivation-campaign.md, revenue-impact.md, ../franchise-multi-location-marketing/marketing-ops-and-governance.md, ../franchise-multi-location-marketing/brand-vs-local-split.md, ../growth-strategy-frameworks/capacity-vs-demand-diagnosis.md, ../competitive-analysis/big-box-and-franchise-competitors.md, ../../02-pet-grooming/, ../../03-pet-marketing/]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# By Business Type

The logic is the same everywhere: segment by interval, remind first, ask why, offer last, stop on schedule. What changes is list size, who makes contact, how much is automated and which constraint binds. Figures in this file are unsourced estimates unless linked.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Quick comparison

| | Independent salon | Mobile | Home-based solo | Multi-location |
|---|---|---|---|---|
| Typical lapsed list | 150-400 | 50-150 | 20-80 | 250+ per location |
| Binding constraint | Front-desk attention | Route density and drive time | Owner's hours | Consistency and data quality |
| Best first channel | Automated SMS signed by the groomer | Personal text tied to a route day | Personal text or call | Automated SMS + email, centrally run |
| Who calls | Owner or lead groomer | The groomer | The groomer | Location manager |
| Offer style | Add-on, then small credit | Route convenience; rarely discount | Almost never discount | Standardized ladder with local discretion |
| Biggest risk | Nobody owns it | Reactivating clients outside the efficient route | Over-filling a book that is already full | Blasting stale lists; legal exposure at scale |

## Independent salon (1 location, 2-6 groomers)

**What is different:** enough clients to need automation, few enough that the owner still knows many dogs by name. Clients are often attached to a specific groomer, so both the lapse and the win-back are personal.

**Do:**
- Run Sequence A automatically and assign the weekly at-risk review to a named front-desk person ([`playbook.md`](playbook.md)).
- Produce a per-groomer lapsed list. Each groomer sends five personal texts a week to their own overdue clients who gave written marketing consent, from the salon's number with a STOP line (phone the others [you may call](phone-win-back-call-guide.md)); consider counting reactivations in any retention bonus ([`../upsell-cross-sell-average-ticket/staff-incentives.md`](../upsell-cross-sell-average-ticket/staff-incentives.md)).
- When a groomer leaves, treat that book as an emergency segment within the week, with the departure script in [`scripts-and-templates.md`](scripts-and-templates.md). Check what any employment agreement says about client contact and get advice locally if a dispute is likely.
- Use walk-in services (nail trims, face-feet-fanny tidy) as a low-commitment way back in for at-risk clients. Ask at the door about any change in health, or any bite, since last time.

**Watch for:** front desk too busy to answer replies on send day; a public promo code leaking to active clients.

## Mobile groomer (van or house-call)

**What is different:** every appointment carries drive time, so *where* a lapsed client lives matters as much as how valuable they were. Tickets are higher and lists are smaller, so each recovery is worth more.

**Do:**
- Add a **zone or route-day** column to the segmentation. Reactivate by zone: "I'm in [neighborhood] on Tuesdays and have one opening. Any change in [Pet]'s health, or any bite, since last time?"
- Prioritize lapsed clients who sit on or next to existing route days. A recovered client two streets from a current stop adds revenue with almost no added drive time; one 25 minutes off-route may not be worth winning back at the old price.
- Lead with convenience, which is what they originally paid for: no drop-off, no kennel, one-on-one.
- For price-reason lapses, offer a longer interval with a maintenance plan rather than a lower price, or point them kindly to a salon and stay on good terms.
- Use weather and season: mud season, shedding season and pre-holiday weeks are natural reasons to write.
- Keep contact personal. With 50-150 lapsed clients, individually typed texts and a dozen calls cover the list. Hand-typed texts still need written marketing consent, and calls have [time limits](phone-win-back-call-guide.md).

**Watch for:** accepting reactivations that fragment the route; under-charging for a badly overgrown coat when you only have one slot that day.

## Home-based solo groomer

**What is different:** the book is often full, the list is small, the relationship is close, and local rules may cap client traffic at a residence (zoning and home-occupation rules vary by city and county; check locally — see [`../../02-pet-grooming/`](../../02-pet-grooming/)).

**Do:**
- Treat reactivation as **selection**, not volume. From 40 lapsed clients, choose the 10-15 you most want: easy dogs, on-time owners, short cycles, good tippers.
- Contact them one at a time, by name, as yourself. A handwritten note, or a two-line text to someone who agreed to texts, beats any template.
- Skip discounts. Your offer is access: "I've had a Thursday morning open up and thought of [Pet] first. Any change in [Pet]'s health, or any bite, since last time?"
- Use reactivation to prepare for a price increase or to replace clients you plan to release: fill the slot before you open it.
- Keep a short waitlist of returned-interest clients for cancellations ([`../booking-funnel/waitlist-and-gap-filling.md`](../booking-funnel/waitlist-and-gap-filling.md)).

**Watch for:** saying yes to everyone who replies and ending up overbooked; mixing personal and business texting so that opt-outs and consent are not tracked.

## Multi-location group or franchise

**What is different:** thousands of records, uneven data quality across locations, staff turnover, and enough volume that automation, testing and compliance all need central ownership.

**Do:**
- **Centralize the engine, localize the voice.** Head office runs segmentation, sequences, suppression and reporting; messages go out under the local salon's name and, where data allows, the local groomer's name ([`../franchise-multi-location-marketing/brand-vs-local-split.md`](../franchise-multi-location-marketing/brand-vs-local-split.md)).
- **One suppression list across all locations.** Honor an opt-out at one location group-wide. How opt-outs apply across affiliates is still an open question at the FCC ([DLA Piper](https://www.dlapiper.com/en/insights/publications/2026/10/fcc-tcpa-rule)). Have counsel review the consent language and the sequence once; the per-message statutory damages scale with list size.
- **Dashboard per location and per groomer:** lapsed share, lapse inflow, reactivation rate, second-visit rate ([`metrics.md`](metrics.md)). Rank locations; investigate outliers.
- **Run holdouts.** You have the sample sizes a single shop lacks: withhold 10% and measure true lift for each offer tier.
- **Cross-location recovery:** a client who moved across town may be near another of your locations. A "moved?" reply should trigger an introduction to the nearer shop.
- **Closed or relocated locations:** treat the whole client base as an event-triggered segment with a transfer offer to the nearest location.
- **Automate mail:** monthly triggered postcard drops for B4 and C2 from the CRM.
- Give location managers a small discretionary budget (for example five make-good grooms a month) for service-reason win-backs.

**Watch for:** head office sending a discount blast that undercuts local pricing; duplicate records causing a client with a booking at one location to receive "we miss you" from another; a one-size interval applied across very different client mixes.

Franchisees should check the franchise agreement and brand standards before running their own offers; some systems restrict discounting and require approved copy ([`../franchise-multi-location-marketing/marketing-ops-and-governance.md`](../franchise-multi-location-marketing/marketing-ops-and-governance.md)).

## Competitive context that applies to all four

Lapsed clients of an independent often land at a big-box salon or a membership-based chain because of availability or a first-visit deal. Your win-back message should lead with what those cannot match — the same groomer every time, notes on this particular dog, a direct phone number — and not try to out-discount them. See [`../competitive-analysis/big-box-and-franchise-competitors.md`](../competitive-analysis/big-box-and-franchise-competitors.md).

## How a groomer makes money with this

- **Salon:** hand each groomer their own overdue list on Monday, already cut to clients with written marketing consent and without dogs 12 or older or ill, and ask for five personal texts with a STOP line. At a 20% return rate that is one booking a week per groomer, and perhaps half are extra. Two extra clients a month is about $194 of contribution over their next 12 months ([math](revenue-impact.md)).
- **Mobile:** sort lapsed clients by route day and fill gaps next to existing stops first; you add revenue without adding miles.
- **Home-based:** choose the ten former clients you would most like back and write to them personally; then raise prices or release your least-fitting clients once those slots are actually booked.
- **Multi-location:** build the central sequence once, suppress globally, and publish a monthly per-location league table; the gap between your best and worst location on reactivation and second-visit rate shows where the money is.
