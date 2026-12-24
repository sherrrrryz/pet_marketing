---
title: Mobile route optimization — overview
domain: ai
type: mobile-route-optimization
angle: overview
applies_to: [mobile, multi-location]
revenue_lever: capacity
related: [routing-fundamentals.md, drive-time-economics.md, zone-day-scheduling.md, tools-and-vendors.md, ai-assisted-territory-planning.md, playbook.md, prompts-and-templates.md, by-business-type.md, mistakes-and-failure-modes.md, metrics.md, ../ai-booking-and-scheduling/fundamentals.md, ../grooming-software-ai-features/_overview.md, ../../../02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md, ../../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md, ../../../02-pet-grooming/pricing/mobile-and-house-call-pricing.md, ../../../05-lead-conversion/pet-industry-specifics/mobile-groomer-lead-conversion/_overview.md, ../../../02-pet-grooming/mobile-grooming-operations/territory-and-route-density.md, ../../../03-pet-marketing/mobile-route-density-marketing/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Mobile route optimization — overview

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What this type is

Route and territory optimization for groomers who travel to the client: mobile vans, house-call groomers and multi-van fleets. It covers three decisions (where you serve, which day each client gets, and the order of each day's stops) and the software and AI that help with each: routing inside grooming software such as MoeGo, stand-alone optimizers such as OptimoRoute, Routific, Route4Me and Spoke, free Google Maps, and general chat assistants used for zone design and client communication.

It does not apply to fixed salons or home-based groomers whose clients come to them, except for pickup/delivery services.

## Why it matters for revenue

A mobile groomer sells a fixed number of hours, and driving is the largest block of unsold time in the day. On a reference van ($110 a groom, 6 dogs a day, 240 days), moving from a scattered day to a zoned day cuts driving from about 185 to about 100 minutes and from 77 to 42 miles. That is worth roughly $3,700 a year in fuel and wear, plus either 340 hours back or, if demand exists, a seventh dog three days a week at about $14,400 a year net, before paying yourself. Derivation: [drive-time-economics.md](drive-time-economics.md).

Two findings shape everything in this folder:

1. **Most of the gain comes from day assignment, not from clever ordering.** Six stops have only 720 possible orders and a person with a map gets close to the best one. What cannot be fixed on the day is a calendar that put six dogs in six different parts of town. The useful automation is a booking-time filter that only offers slots near existing stops, and a zone-day rule.
2. **Language models are poor route solvers and good territory planners.** A chat assistant does not know real drive times. It is useful for clustering a client list into zones, scoring outlier clients, writing the move and travel-fee messages, and auditing a logged week.

Evidence quality is modest. I found one vendor-published mobile-grooming case study, vendor help pages, business blogs and review-site pricing. No independent study of routing gains in grooming turned up. Dollar figures here are worked from stated assumptions.

## Files in this folder

| File | What it contains |
|---|---|
| [routing-fundamentals.md](routing-fundamentals.md) | The three routing decisions ranked by payoff, vocabulary (TSP, VRP, time windows), how grooming differs from delivery routing, what optimizers and LLMs can and cannot do, a four-question self-test |
| [drive-time-economics.md](drive-time-economics.md) | Cost per mile and value per minute, scattered vs zoned day math, annual value three ways, travel-fee formula and table, multi-pet and neighbour math, software break-even, sensitivity |
| [zone-day-scheduling.md](zone-day-scheduling.md) | Sizing zones by weekly slot demand, zone patterns (weekly, A/B weeks, half-day), boundary rules, software enforcement levels, migrating existing clients, keeping zones full, quarterly review |
| [tools-and-vendors.md](tools-and-vendors.md) | MoeGo routing features and tiers, other grooming platforms, Spoke, Zeo, Upper, OptimoRoute, Routific, Route4Me with dated prices, Google Maps and My Maps limits, what chat assistants are good for, buying checklist |
| [ai-assisted-territory-planning.md](ai-assisted-territory-planning.md) | Privacy-safe client export, zone-table prompt, map check in Google My Maps, outlier scoring prompt, thin-zone marketing prompt, second-van signals |
| [playbook.md](playbook.md) | 30-day sequence: measure, design, enforce, optimize; evening-before routine; same-day change rules; day-30 and day-90 scorecard; fleet add-on |
| [prompts-and-templates.md](prompts-and-templates.md) | Route-audit prompt, sequence-check prompt, travel-fee prompt, AI-receptionist rules block, ten client scripts (move day, fee, release, waitlist, neighbour, late), website wording, fleet route card |
| [by-business-type.md](by-business-type.md) | Solo van, house-call, small fleet, large fleet and franchise, salon with pickup or an add-on van, home-based; value and tooling for each; geography notes |
| [mistakes-and-failure-modes.md](mistakes-and-failure-modes.md) | Fourteen failure modes with symptom, cost and fix; where routing software is not worth it; early-warning table |
| [metrics.md](metrics.md) | Nine route metrics with formulas and targets, data collection, daily log, weekly scorecard, metric-to-dollar table, payback formula, fleet metrics |

No separate `revenue-impact.md` or `numbers-and-benchmarks.md`: both would repeat [drive-time-economics.md](drive-time-economics.md) and [metrics.md](metrics.md).

## The three highest-payoff actions

1. **Assign zone days and enforce them at booking.** Size each zone to about six weekly slots of demand, switch on area-by-day or drive-limit rules in your booking software (or tape the zone table to the dash), and move existing clients at their next rebooking. This is where the roughly 85 minutes a day comes from. Start: [zone-day-scheduling.md](zone-day-scheduling.md).
2. **Sell the freed block.** Decide in advance that saved time becomes a seventh dog on your densest days or a shorter day. Scattered ten-minute savings are worth nothing; one contiguous 90-minute block is worth $110. Math: [drive-time-economics.md](drive-time-economics.md).
3. **Price or release outliers.** Use the travel-fee formula (road minutes x your per-minute rate, plus miles x your per-mile cost) and the outlier-scoring prompt. A one-dog client with a 36-minute detour costs about $405 a year in detours on $953 of revenue, though only about $57 of that is cash for fuel and wear; the rest is road time, which costs you money only when a paying dog would have filled it. Method: [ai-assisted-territory-planning.md](ai-assisted-territory-planning.md).

Spend $0 until week 1 of the [playbook](playbook.md) shows your between-stop legs average over about 15 minutes.

## Where AI is not worth it here

- Paying for a sequencing app for a 5-7 stop day when the calendar is already zoned.
- Asking a chatbot to order stops from addresses alone.
- Any routing spend when legs already average under 12 minutes, or when the book is under half full (the constraint is demand).

## Neighbouring types

Within `04-ai/`:

- [`ai-booking-and-scheduling`](../ai-booking-and-scheduling/fundamentals.md): duration estimates, buffers, waitlist and gap filling that feed the route.
- [`grooming-software-ai-features`](../grooming-software-ai-features/_overview.md): the source of truth for MoeGo and other platform features and prices.
- [`ai-receptionist-and-phone`](../ai-receptionist-and-phone/_overview.md) and [`ai-lead-capture-chat-and-dm`](../../ai-x-marketing/ai-lead-capture-chat-and-dm/_overview.md): agents that must be given the zone table.
- [`no-show-prediction-and-prevention`](../no-show-prediction-and-prevention/_overview.md): a no-show on a route costs the slot and the drive.
- [`ai-dynamic-pricing-and-quoting`](../ai-dynamic-pricing-and-quoting/_overview.md): zone surcharges and travel fees in quotes.
- [`ai-multi-location-and-franchise-ops`](../ai-multi-location-and-franchise-ops/_overview.md): fleet KPIs and territories.
- [`ai-market-research`](../../ai-x-marketing/ai-market-research/_overview.md): sizing demand by zip.
- [`tools-landscape`](../../tools-landscape/_overview.md), [`cost-and-roi`](../../cost-and-roi/_overview.md), [`no-code-workflows`](../../no-code-workflows/_overview.md), [`prompt-library`](../../prompt-library/_overview.md), [`risks-and-compliance`](../../risks-and-compliance/_overview.md).

Other domains:

- [`02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md`](../../../02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md): the trade-side basics this type builds on.
- [`02-pet-grooming/unit-economics/mobile-van-pnl-model.md`](../../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md): full van P&L.
- [`02-pet-grooming/pricing/mobile-and-house-call-pricing.md`](../../../02-pet-grooming/pricing/mobile-and-house-call-pricing.md) and [`surcharges-and-fees.md`](../../../02-pet-grooming/pricing/surcharges-and-fees.md): travel-fee design.
- [`03-pet-marketing/referral-programs`](../../../03-pet-marketing/referral-programs/_overview.md): neighbour referrals that build density.
- [`05-lead-conversion/pet-industry-specifics/mobile-groomer-lead-conversion`](../../../05-lead-conversion/pet-industry-specifics/mobile-groomer-lead-conversion/_overview.md): converting mobile inquiries, including the zip-first question.

The trade basics are in [territory and route density](../../../02-pet-grooming/mobile-grooming-operations/territory-and-route-density.md); filling the zones is in [mobile route density marketing](../../../03-pet-marketing/mobile-route-density-marketing/_overview.md).

## How a groomer makes money with this

1. Log one week of legs and miles ([metrics.md](metrics.md)). If between-stop legs average over 15 minutes, continue; if under 12, stop.
2. Build the zone table from your client export with the prompt in [ai-assisted-territory-planning.md](ai-assisted-territory-planning.md), then assign days.
3. Enforce zones in your booking software and in any AI agent that books for you.
4. Migrate clients at rebooking with the scripts in [prompts-and-templates.md](prompts-and-templates.md); charge travel fees to outliers after 30-60 days' notice and their written agreement.
5. Sell the freed block as a seventh dog on dense days: about $14,400 a year net on the reference van before paying yourself, plus about $3,700 in vehicle savings.
6. Review the scorecard every Friday and the zone table every quarter.
