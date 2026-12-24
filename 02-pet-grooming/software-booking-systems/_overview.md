---
title: Software and booking systems for grooming businesses — overview
domain: pet-grooming
type: software-booking-systems
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./category-overview-and-must-have-features.md, ./vendor-comparison.md, ./pricing-of-software.md, ./payments-and-processing-fees.md, ./surcharging-and-cash-discount-rules.md, ./online-booking-pros-and-cons.md, ./migration-playbook.md, ./software-by-business-type.md, ./roi.md, ./mistakes-and-failure-modes.md, ./scripts-and-templates.md, ../no-shows-deposits/software-implementation.md, ../capacity-scheduling/, ../recurring-revenue-programs/, ../staffing-compensation/, ../unit-economics/kpi-dashboard.md, ../canada-specifics/suppliers-and-software-availability.md, ../../03-pet-marketing/website-and-online-booking-conversion/, ../../04-ai/ai-x-pet-grooming/grooming-software-ai-features/, ../../04-ai/]
sourcing: mixed
last_updated: 2026-12-24
---

# Software and booking systems: overview

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What this type covers

The software a grooming business runs on: the calendar, the client and pet record, reminders and texting, deposits and card on file, online booking, point of sale, memberships, commission reports and the payment processing underneath all of it. It covers what to require, what vendors publish as prices, what card acceptance really costs, how to switch systems and how to tell whether the tool is paying for itself.

Out of scope and linked instead: how the no-show features are configured vendor by vendor (`../no-shows-deposits/software-implementation.md`), booking-page conversion and marketing automation (`../../03-pet-marketing/`), and AI features, AI receptionists and AI routing (`../../04-ai/ai-x-pet-grooming/`).

## Why it matters for revenue

Software does not groom dogs. It earns its place in four ways: fewer empty slots (reminders, card on file), time returned to the table (fewer calls), higher tickets (add-on prompts, automatic membership billing) and more bookings (after-hours requests, rebook nudges). It also carries a quiet cost: card processing at roughly 3% of US card sales. The models in `./roi.md` put the net gain at about $10 to $313 a month for a solo groomer and $390 to $1,200 for a four-groomer salon, depending on whether saved hours are used. These are models, not measured results.

## Evidence labels used in this folder

- **Page seen:** read on the vendor's or agency's own page, December 2026.
- **Search excerpt:** the page could not be opened; the figure comes from a search-result summary of the linked page. Lower confidence, often stale.
- **(unsourced estimate):** the author's working assumption.

## Key takeaways

1. **Five features are the floor:** calendar by groomer with breed-based durations, reminders with reply-to-confirm, deposits and card on file, a real per-pet record with alerts, and two-way texting from a business number. Everything else is situational (`./category-overview-and-must-have-features.md`).
2. **Published subscription prices run from $0 to about $240 a month per site or van.** Pages seen: Square Appointments Free $0, Plus $49, Premium $149 per location ([Square](https://squareup.com/us/en/appointments/pricing)); MoeGo mobile $49 / $99 / $159 per van ([MoeGo](https://www.moego.pet/pricing)); Pawfinity $65 flat with unlimited staff ([Pawfinity](https://www.pawfinity.com/pricing/)); Groomer.io $79 flat with unlimited texting ([Groomer.io](https://help.groomer.io/pricing)); DaySmart Pet $29 to $219 depending on users ([DaySmart](https://www.daysmart.com/pet/pricing/)); Gingr Spa $109 ([Gingr](https://www.gingrapp.com/pricing)). Full table in `./vendor-comparison.md`.
3. **Processing outweighs the subscription.** A salon charging $20,000 a month on cards pays about $611 (3.06% effective) on Square's free-plan rates, and about $720 (3.60%) on the rates in MoeGo's help article: a $1,305-a-year gap ([Square](https://squareup.com/us/en/appointments/pricing), [MoeGo help](https://help.moego.pet/en/articles/11271883-moego-pay-processing-fee-by-client); math in `./payments-and-processing-fees.md`).
4. **The fixed fee punishes small tickets.** A $20 nail trim costs 3.35% to 5.4% to process; an $80 groom 2.8% to 3.5%. Bundle or prepay small services.
5. **Canada has a cheaper rail.** Interac debit at 0.75% + 7¢ versus 2.5% for in-person credit ([Square Canada](https://squareup.com/ca/en/payments/our-fees)) brings a typical mix to about 1.8% effective.
6. **Surcharging is capped and patchy:** 3% ceiling under Visa rules and never above your cost; credit only, never debit; prohibited in Connecticut ([DCP](https://portal.ct.gov/dcp/legal/credit-card-surcharge)), Massachusetts ([statute](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXX/Chapter140D/Section28A)), Puerto Rico and Maine ([statute](https://legislature.maine.gov/statutes/9-A/title9-Asec8-509.html)); get local advice first in Texas, California and Florida; 2% in Colorado and Oklahoma; capped at 2.4% in Canada ([FCAC](https://www.canada.ca/en/financial-consumer-agency/services/merchants/credit-fees-merchant.html)) and prohibited in Quebec ([OPC](https://www.opc.gouv.qc.ca/en/consumer/topic/price-discount/advertised-price/debit-credit-card/)). If you do surcharge, tell your processor 30 days ahead and post the fee at the entrance, the till and on the receipt. A 3% price increase recovers more in the model only where the owner keeps the whole rise. With groomers on commission, about half of it goes to them and it recovers a little less than a surcharge (`./surcharging-and-cash-discount-rules.md`).
7. **Online booking needs two lanes:** instant rebooking for known dogs once the owner confirms no change in health and no bite since last time, request-with-photos plus a deposit for new clients. Open calendars are how a matted doodle lands in a 60-minute slot (`./online-booking-pros-and-cons.md`).
8. **Switching costs about $1,300 to $2,800** including owner time, and cards on file usually do not migrate. Switch only when the conservative gain pays back within six months, in a slow fortnight (`./migration-playbook.md`, `./roi.md`). Stop membership billing in the old system before the new one bills, or clients pay twice. Load the opt-out list and consent records before the new system sends anything, and keep marketing, review and rebook texts off until you have checked them.

## File map

| File | What it gives you |
|---|---|
| `_overview.md` | This page |
| `category-overview-and-must-have-features.md` | The three product families; twelve features ranked by money; buying notes; non-feature requirements |
| `vendor-comparison.md` | Price and fit tables for 14 products (MoeGo, Groomer.io, Pawfinity, DaySmart Pet/123Pet, PetLinx, Groomsoft, Gingr, PetExec, Kennel Connection, Revelation Pets, Time To Pet, Square Appointments, Vagaro, Acuity), with evidence level; shortlists; Canadian availability |
| `pricing-of-software.md` | The four cost layers; five pricing models; published add-on prices; all-in cost tables for solo, mobile, salon and fleet |
| `payments-and-processing-fees.md` | Published rates; three worked effective-rate examples (US Square, US MoeGo Pay, Canada); small-ticket and tip math; lock-in questions |
| `surcharging-and-cash-discount-rules.md` | Surcharge vs cash discount vs dual pricing; card-network caps; US state table; Canada and Quebec; dollar comparison with a price increase |
| `online-booking-pros-and-cons.md` | Pros and cons for grooming; two-lane set-up; seven-question new-client form; menu and calendar rules |
| `migration-playbook.md` | What moves and what does not; six-week checklist; card re-collection; cost of switching |
| `software-by-business-type.md` | Requirements, budgets and shortlists for home-based, mobile, salon, booth-rental and multi-location |
| `roi.md` | Payback models for solo, salon and mobile; switching payback; metrics table; 90-day review (covers the metrics and revenue-impact angles) |
| `mistakes-and-failure-modes.md` | 25 mistakes with symptom, cost and fix; ten-point self-audit |
| `scripts-and-templates.md` | Vendor email, demo scorecard, trial test, booking-page wording, request replies, switch announcements, card-fee signs, staff rules |

Changes from the taxonomy's planned angles: `payments-and-processing-fees` was split to add `surcharging-and-cash-discount-rules`; `mistakes-and-failure-modes` and `scripts-and-templates` were added as standard angles; metrics and revenue impact are inside `roi.md`.

## What is thin or unverified

- PetExec publishes no price; aggregator figures only. Vagaro's US prices come from competitors' pages (its own page served Canadian prices).
- Processing rates are unpublished for Gingr, Pawfinity, Groomer.io and DaySmart.
- No independent, grooming-specific data on online-booking share or software ROI was found; vendor claims are labelled as such.
- Surcharge status in Texas, California, Florida and Kansas rests on one payment vendor's October 2026 summary. Mastercard's own rule pages could not be opened.
- Canadian availability (Interac, CAD billing, French) is confirmed for Interac only at Square; the rest is in `./vendor-comparison.md`.

## How a groomer makes money with this

1. **This week:** score your current system against the five floor features and run the ten-point audit in `./mistakes-and-failure-modes.md`. Fix durations, reply-to-confirm and card on file before anything else. Charge a stored card only if the client signed the policy and the card authorization. A person checks each no-show charge first: waive the first miss, then 50% at most, nothing for an ill pet, and no such fee in Quebec.
2. **This month:** compute your effective processing rate (fees ÷ card volume). Above about 3.3% in the US, change the channel mix or re-quote.
3. **Before buying or switching:** email three vendors the questions in `./scripts-and-templates.md`, build the all-in cost row from `./pricing-of-software.md`, and model payback with `./roi.md`.
4. **If you take online bookings:** move new clients to request-with-photos and a deposit.
5. **Every Monday:** look at five numbers: no-show rate, rebook rate, utilisation, average ticket, card-on-file coverage.
