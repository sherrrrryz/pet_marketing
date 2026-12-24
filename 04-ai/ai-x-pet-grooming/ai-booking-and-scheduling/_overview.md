---
title: AI booking and scheduling for grooming businesses — overview
domain: ai
type: ai-booking-and-scheduling
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [fundamentals.md, playbook.md, smart-online-booking.md, appointment-duration-estimation.md, duration-analysis-worked-example.md, waitlist-and-gap-filling.md, groomer-dog-matching.md, overbooking-and-buffers.md, capacity-math.md, booking-from-google-and-ai-assistants.md, tools-and-vendors.md, prompts-and-templates.md, by-business-type.md, mistakes-and-failure-modes.md, metrics.md, revenue-impact.md, ../grooming-software-ai-features/_overview.md, ../no-show-prediction-and-prevention/_overview.md, ../mobile-route-optimization/_overview.md, ../ai-receptionist-and-phone/_overview.md, ../ai-dynamic-pricing-and-quoting/_overview.md, ../../../02-pet-grooming/capacity-scheduling/_overview.md, ../../../01-marketing/booking-funnel/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# AI booking and scheduling — overview

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What this type covers

How a grooming business uses software rules, optimization and AI assistants to (1) take the right bookings online, (2) give each dog the right number of minutes, (3) refill cancelled and empty time, (4) send each dog to the right groomer, and (5) be bookable from Google and AI assistants. It is the AI layer on top of the trade knowledge in [`02-pet-grooming/capacity-scheduling`](../../../02-pet-grooming/capacity-scheduling/_overview.md) and the funnel knowledge in [`01-marketing/booking-funnel`](../../../01-marketing/booking-funnel/_overview.md).

## Why it matters for revenue

A groomer sells roughly 400-450 bookable minutes a day. A flat-length calendar wastes some of them and overruns others. In a salon already booked a week ahead, the planning figure used here for correctly sized appointments is half a dog more per groomer per day: about $10,000 a year in revenue per groomer at an $80 ticket, of which the shop keeps about $4,300 after commission, supplies and card fees ([revenue-impact.md](revenue-impact.md)). A one-groomer example that gains a full dog is worked in [capacity-math.md](capacity-math.md). That is about the whole first-year planning figure for durations, buffers, gap filling and matching together, because they recover the same time; do not add them up. Being bookable where owners search helps only if you have open slots.

## The three findings to remember (December 2026)

1. **Most "AI scheduling" in grooming software is rules plus optimization, and that is fine.** The gains come from the durations and rules you enter. No vendor was found documenting a model that learns appointment length from your history ([tools-and-vendors.md](tools-and-vendors.md)).
2. **The best scheduling AI a small shop can buy is a $20/month general assistant plus its own time log.** It builds the duration table, the capacity model and the daily assignment check ([appointment-duration-estimation.md](appointment-duration-estimation.md)).
3. **Booking is moving onto Google and AI assistants.** Since November 16, 2026 Google's Ask Maps can look up or phone pet care businesses for open slots; a readable online calendar and a Book button help you appear in those answers ([booking-from-google-and-ai-assistants.md](booking-from-google-and-ai-assistants.md)).

## Map of this folder

| File | What it gives you |
|---|---|
| [fundamentals.md](fundamentals.md) | Rules vs optimization vs machine learning; the five-layer scheduling stack; why grooming is harder than a hair salon; glossary |
| [playbook.md](playbook.md) | A 30-day rollout in the right order, with a baseline table and a standing weekly rhythm |
| [smart-online-booking.md](smart-online-booking.md) | Booking rules by breed, size and coat; new-client intake questions; vaccine capture; exact MoeGo and Square settings |
| [new-client-intake-and-vaccine-capture.md](new-client-intake-and-vaccine-capture.md) | Sorting new-client requests by photo and answers; reading vaccine certificates in batches; prompts, limits and chase messages |
| [appointment-duration-estimation.md](appointment-duration-estimation.md) | How to build a duration table from your own history with a spreadsheet and an LLM; the prompt; median vs 80th percentile; loading it into software |
| [duration-analysis-worked-example.md](duration-analysis-worked-example.md) | The method run on a 60-dog sample log: spreadsheet formulas, the finished table, a re-booked week, and what it does to prices |
| [waitlist-and-gap-filling.md](waitlist-and-gap-filling.md) | What software waitlists really do; the standby list; a 15-minute fill routine; preventing calendar holes |
| [groomer-dog-matching.md](groomer-dog-matching.md) | Skills matrix; hard and soft constraints; daily assignment-check prompt; commission fairness |
| [overbooking-and-buffers.md](overbooking-and-buffers.md) | Pooled buffers, drop-off waves, and the arithmetic of when overbooking is and is not worth it |
| [capacity-math.md](capacity-math.md) | Bookable minutes, utilization, dogs per day and revenue per minute, with a worked day for salon, solo and mobile |
| [booking-from-google-and-ai-assistants.md](booking-from-google-and-ai-assistants.md) | Reserve with Google setup, AI Mode, Ask Maps and automated calls, ChatGPT and other assistants |
| [tools-and-vendors.md](tools-and-vendors.md) | What is verified, reported or unverified for each vendor, with dated prices and ten demo questions |
| [prompts-and-templates.md](prompts-and-templates.md) | Project setup prompt, menu and intake prompts, triage, client messages, weekly and monthly review prompts |
| [by-business-type.md](by-business-type.md) | Priorities, settings and dollar picture for salon, mobile, home-based and multi-location, and by stage |
| [mistakes-and-failure-modes.md](mistakes-and-failure-modes.md) | Twenty-five ways this goes wrong, with symptom, cause and fix |
| [metrics.md](metrics.md) | Twelve-number scorecard, how to get each number, and how to read them in pairs |
| [revenue-impact.md](revenue-impact.md) | Worked dollar math, costs, payback and sensitivity for each business type |

## Where to start

- **Full for weeks and not earning enough:** [AI for a full book](../ai-profit-from-a-full-book/_overview.md).
- **Holiday rush or empty winter weeks:** [seasonal planning](../ai-seasonal-peak-planning/_overview.md).
- **Booked out and running late:** [appointment-duration-estimation.md](appointment-duration-estimation.md), then [overbooking-and-buffers.md](overbooking-and-buffers.md).
- **Cancellations leaving holes:** [waitlist-and-gap-filling.md](waitlist-and-gap-filling.md).
- **New clients arriving as surprises:** [smart-online-booking.md](smart-online-booking.md).
- **Considering new software for its AI:** [tools-and-vendors.md](tools-and-vendors.md).
- **Want the whole sequence:** [playbook.md](playbook.md).
- **Not yet full:** scheduling is not your constraint; start with [ai-rebooking-and-winback](../../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md).

## Boundaries with neighbouring types

| Topic | Lives in |
|---|---|
| Full vendor-by-vendor AI feature matrix, MoeGo deep dive, switching | [grooming-software-ai-features](../grooming-software-ai-features/_overview.md) ([matrix](../grooming-software-ai-features/vendor-by-vendor-feature-matrix.md)) |
| Why clients no-show, risk scoring, deposits, reminders, backfill detail | [no-show-prediction-and-prevention](../no-show-prediction-and-prevention/_overview.md) |
| Routes, zones and drive time for vans | [mobile-route-optimization](../mobile-route-optimization/_overview.md) |
| AI that answers the phone and books | [ai-receptionist-and-phone](../ai-receptionist-and-phone/_overview.md) |
| Turning minutes into prices; matting fees; quotes | [ai-dynamic-pricing-and-quoting](../ai-dynamic-pricing-and-quoting/_overview.md) |
| When to prompt clients to rebook | [ai-rebooking-and-winback](../../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md) |
| Being recommended by AI search in the first place | [ai-search-and-aeo](../../ai-x-marketing/ai-search-and-aeo/_overview.md) |
| Texting consent, call recording, client-data privacy | [risks-and-compliance](../../risks-and-compliance/_overview.md) |

## Related knowledge in the other domains

| Need | File |
|---|---|
| Sourced time standards by breed and service (the non-AI baseline for your duration table) | [`02-pet-grooming/capacity-scheduling/time-standards-by-breed.md`](../../../02-pet-grooming/capacity-scheduling/time-standards-by-breed.md) |
| Dogs-per-day math and scheduling models from the trade side | [`capacity-math-dogs-per-day.md`](../../../02-pet-grooming/capacity-scheduling/capacity-math-dogs-per-day.md), [`scheduling-models.md`](../../../02-pet-grooming/capacity-scheduling/scheduling-models.md) |
| Buffer and overbooking rules; waitlists without AI | [`overbooking-and-buffer-rules.md`](../../../02-pet-grooming/capacity-scheduling/overbooking-and-buffer-rules.md), [`waitlists-and-fill-the-gaps.md`](../../../02-pet-grooming/capacity-scheduling/waitlists-and-fill-the-gaps.md) |
| Bather leverage | [`assistant-bather-leverage.md`](../../../02-pet-grooming/capacity-scheduling/assistant-bather-leverage.md) |
| Revenue per groomer per day benchmarks | [`02-pet-grooming/unit-economics/revenue-per-groomer-per-day.md`](../../../02-pet-grooming/unit-economics/revenue-per-groomer-per-day.md) |
| Price-per-hour method; breed/size/coat price matrix | [`price-per-hour-method.md`](../../../02-pet-grooming/pricing/price-per-hour-method.md), [`breed-size-coat-price-matrix.md`](../../../02-pet-grooming/pricing/breed-size-coat-price-matrix.md) |
| Commission math (matching affects pay) | [`02-pet-grooming/staffing-compensation/commission-rates-and-math.md`](../../../02-pet-grooming/staffing-compensation/commission-rates-and-math.md) |
| Deposits and policies | [`02-pet-grooming/no-shows-deposits/_overview.md`](../../../02-pet-grooming/no-shows-deposits/_overview.md) |
| Online booking UX, intake and waitlists as a marketing funnel | [`online-booking-ux.md`](../../../01-marketing/booking-funnel/online-booking-ux.md), [`new-client-intake.md`](../../../01-marketing/booking-funnel/new-client-intake.md), [`waitlist-and-gap-filling.md`](../../../01-marketing/booking-funnel/waitlist-and-gap-filling.md) |
| Google Business Profile setup for groomers | [`03-pet-marketing/google-business-profile-local-seo/gbp-setup-checklist.md`](../../../03-pet-marketing/google-business-profile-local-seo/gbp-setup-checklist.md) |
| Standing appointments | [`03-pet-marketing/rebooking-and-retention/standing-appointments.md`](../../../03-pet-marketing/rebooking-and-retention/standing-appointments.md) |
| Home-occupation and state grooming rules | [`zoning-and-home-occupation.md`](../../../02-pet-grooming/licensing-regulation/zoning-and-home-occupation.md), [`state-by-state-grooming-laws.md`](../../../02-pet-grooming/licensing-regulation/state-by-state-grooming-laws.md) |

## Sourcing note

Vendor features and prices were checked on vendor pages and help centers in December 2026 where reachable; review-aggregator figures are labelled "reported" and unconfirmed items "not verified". Durations, improvement sizes and targets not linked to a source are marked as unsourced estimates and are meant to be replaced by your own log.

## How a groomer makes money with this

- **Log real times for three weeks and build a duration table** with an AI assistant; load it into your service menu. Plan on half a dog more per groomer per day; one is a stretch target.
- **Tighten the booking page**: weight cap, service restrictions, eight intake questions (including bites, health and age), vaccine upload, request mode for new clients so a person reads the answers first.
- **Start a standby list and a 15-minute fill routine**, texting opted-in clients only; target a 50-70% refill rate on cancellation gaps.
- **Replace per-appointment padding with two pooled buffers** and place risky dogs beside them.
- **Turn on the Google Book button or booking link**, if new clients still have to answer your intake questions, and give the front desk a 20-second script for automated availability calls.
- **Track utilization, revenue per groomer paid hour and late-day rate monthly**; raise prices, with 30 to 60 days' notice, when utilization stays above 90% with a two-week backlog.
