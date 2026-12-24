---
title: Menu metrics and revenue impact — measuring whether the menu is working
domain: pet-grooming
type: service-menu
angle: menu-metrics-and-revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [./menu-architecture.md, ./time-and-price-per-service-benchmarks.md, ./menu-mistakes.md, ./menu-by-business-type.md, ../unit-economics/kpi-dashboard.md, ../unit-economics/levers-ranked-by-profit-impact.md, ../unit-economics/revenue-per-groomer-per-day.md, ../add-ons-upsells/attach-rate-benchmarks-and-targets.md, ../recurring-revenue-programs/metrics-ltv-and-rebook-rate.md, ../pricing/metrics-and-revenue-impact.md, ../capacity-scheduling/metrics.md, ../software-booking-systems/category-overview-and-must-have-features.md, ../../04-ai/]
sourcing: mixed
last_updated: 2026-12-24
---

# Menu metrics and revenue impact

A menu change is a bet. These are the numbers that show whether it paid, how to get them out of booking software, and a worked estimate of what a menu redesign is worth to a two-groomer salon, a mobile van and a home-based groomer.

No published industry benchmarks for menu-level metrics (tier mix, service mix) were found in research for this file. The targets below are unsourced estimates to start from; your own trend matters more than any outside number.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The eight menu metrics

| # | Metric | Formula | Starting target (unsourced) | Review |
|---|---|---|---|---|
| 1 | Revenue per hands-on hour, by service line | Line revenue / (groomer + bather hours on that line) | Every line at or above your hourly floor; spread between best and worst line under 30% | Quarterly |
| 2 | Average ticket | Service revenue / appointments | Rising faster than your price increases | Monthly |
| 3 | Service mix | Share of appointments and of revenue by line: bath, bath and tidy, full groom, walk-in, specialty | Know it; in a staffed salon push bath-only dogs toward 30-40% of appointments | Monthly |
| 4 | Tier mix | Share of core appointments at each tier | About 50% at the middle tier or above after launch; under 30% means the script or step is wrong | Monthly |
| 5 | Time variance | Actual minutes / standard minutes, by line | 0.9-1.1; anything over 1.2 is mispriced or misdescribed | Quarterly |
| 6 | Program enrollment | Clients on puppy, de-shed, nail club or standing schedules / active clients | Rising; standing schedule share is the key one | Monthly |
| 7 | Entry-service conversion | New walk-in or puppy clients who book a core service within 90 days / new entry clients | 10-20% for walk-in nails; 70%+ for puppy program | Quarterly |
| 8 | Dead lines | Lines sold fewer than 5 times in 90 days | Zero visible on the front menu | Quarterly |

Related metrics owned by other types: add-on attach rate (`../add-ons-upsells/attach-rate-benchmarks-and-targets.md`), rebook rate and lifetime value (`../recurring-revenue-programs/metrics-ltv-and-rebook-rate.md`), dogs per day and utilization (`../capacity-scheduling/metrics.md`), the overall dashboard (`../unit-economics/kpi-dashboard.md`).

## Getting the data

1. **Set the service catalog up to match the menu.** One software service per menu line and tier, with a default duration. If "full groom" is a single item with a typed-in price, none of the metrics above can be produced. See `../software-booking-systems/category-overview-and-must-have-features.md`.
2. **Capture time.** Use check-in and check-out status timestamps if your software has them. If not, run a paper time study for two weeks: one sheet per table with start and finish of bath, dry and finish work per dog.
3. **Export monthly.** Appointments by service with price charged, staff and duration into a spreadsheet; one pivot table by service line gives metrics 1-5.
4. **Tag entry clients.** Mark new clients by first service (walk-in nails, puppy program, first groom) so conversion can be counted.

A simple scheduling currency helps. Salon owners in [Groomer to Groomer (July 2023)](https://digital.groomertogroomer.com/issue/july-2023/make-scheduling-work-for-you/) describe booking in 30-minute units, 15 units to a 7.5-hour day, with a 90-minute groom counted as three units. If every menu line has a unit value, revenue per unit by line is metric 1 with no stopwatch.

## Reading the numbers: three patterns

**Pattern A: low revenue per hour on big dogs** (example hands-on times).
```
Small full groom    $80 / 1.25 h  = $64 / h
XL full groom       $139 / 2.75 h = $51 / h      <- 20% below
```
Action: raise XL by 20-25% or add time-based overage. Some XL clients may leave; that only pays if you have a waitlist to refill the slots.

**Pattern B: tier mix stuck at 85% base.**
Either the step is too large, the difference is not visible, or staff quote the base tier first. Listen to three check-ins. Change the script before changing the price (`./menu-architecture.md`).

**Pattern C: time variance of 1.4 on doodles.**
The line is described as a standard groom and delivered as a hand-scissor trim. Add length-based pricing (`./breed-standard-and-pet-trims.md`).

## Revenue impact: two-groomer salon with one bather

Baseline: 12 dogs a day (10 haircut, 2 bath), 250 days, flat menu.

```
Haircut dogs: 2,500 x $85                                   = $212,500
Bath dogs:      500 x $60                                   = $30,000
Baseline service revenue                                    = $242,500
```

Menu changes and their effect (assumptions are unsourced estimates; each links to its worked example). **These are extra sales, not profit:** groomer and bather pay, card fees and supplies still come out, here and in the van and home tables below.

| Change | Assumption | Extra sales a year |
|---|---|---|
| Tiers on core lines (`./menu-architecture.md`) | 13% lift on 60% of 3,000 dogs at an $81 average ticket | $18,950 |
| Per-hour repricing of large/XL and doodle line (`./bath-and-brush-vs-full-groom.md`) | 600 dogs x $15 | $9,000 |
| Length-based haircut pricing (`./breed-standard-and-pet-trims.md`) | 500 dogs x $20 | $10,000 |
| Bath and tidy at the midpoint (`./bath-and-brush-vs-full-groom.md`) | 60 clients x 5 extra visits x $65, mostly bather time | $19,500 |
| De-shed programs (`./de-shedding-programs.md`) | 30 regular bath clients x $370 additional each | $11,100 |
| Walk-in nails and nail club (`./nails-teeth-ears-express-services.md`) | 4 a day x $20 x 250 | $20,000 |
| Puppy and senior lines priced by time | 250 dogs x $20 | $5,000 |
| **Total** | | **$93,550** |

These rows overlap: one doodle can appear in the tier, size and length rows. Treat the total as a ceiling, not a forecast.

That is +39% on baseline service revenue. Not all of it arrives: discount it for client pushback and slow adoption. A realistic first-year capture of half is about $47,000, or +19% (the 50% is a guess, not a benchmark).

The first three and the last rows add revenue with almost no extra labor: about $43,000 in sales. If groomers earn 50% commission, expect to keep less than half of that. The middle three rows need extra labor: roughly 700-1,000 bather or front-desk hours a year (unsourced estimate), plus 15-20 groomer minutes for the trim on each bath-and-tidy visit. At roughly $19 per hour loaded cost (BLS median for animal caretakers of $35,360 a year in May 2025, [BLS](https://www.bls.gov/ooh/personal-care-and-service/animal-care-and-service-workers.htm) (search excerpt, page not opened), plus an estimated 12% payroll cost), the bather hours cost about $13,000-$19,000 against $50,600 of revenue, before the groomer's pay on those visits. That is a US$17 wage, below the legal minimum in many US places. In Canada use your provincial minimum in Canadian dollars.

How this compares with other levers is in `../unit-economics/levers-ranked-by-profit-impact.md`.

## Revenue impact: mobile van

Baseline: 5 stops and 5.5 dogs a day, 230 days, $115 average.

| Change | Assumption | Extra sales a year |
|---|---|---|
| All-inclusive pricing replaces base + optional add-ons | +$12 per dog on 1,265 dogs | $15,180 |
| Stop minimum and standing-schedule rate | 150 one-off visits x $20 | $3,000 |
| Senior and behavior time billed | 100 visits x $25 | $2,500 |
| Multi-pet stops promoted (0.5 more dogs a day, no extra stop) | 115 dogs x $105 | $12,075 |
| **Total** | | **$32,755 (+23%)** |

Baseline revenue is 1,265 x $115 = $145,475.

## Revenue impact: home-based solo

Baseline: 4 dogs a day, 220 days, $85 average = $74,800.

| Change | Assumption | Extra sales a year |
|---|---|---|
| Time-based pricing across the menu | Large and slow dogs corrected: +$10 average on 880 dogs | $8,800 |
| Specialty rate on stripping, scissor trims, behavior | 150 hours x $30 premium | $4,500 |
| Puppy program and bath-and-tidy fill midweek gaps | 60 visits x $75 | $4,500 |
| **Total** | | **$17,800 (+24%)** |

## 90-day menu test plan

| Week | Action |
|---|---|
| 0 | Record baseline metrics 1-4 from the last 90 days |
| 1 | Time study on every line; compute revenue per hour |
| 2 | Redesign: tiers, coat classes, length steps, programs; update software catalog |
| 3 | Train scripts; give current clients 30 to 60 days' notice of new prices, and get written agreement to any new kind of fee (how to announce: `../pricing/price-increase-playbook.md`) |
| 4-12 | Run it for new clients now, and for current clients only once their notice has ended; check tier mix and average ticket every two weeks; fix scripts before prices |
| 13 | Compare with baseline; remove dead lines; set the next quarter's one change |

Analysis of exports and forecasting can be partly automated; see `../../04-ai/`.

## How a groomer makes money with this

1. Rebuild the software service catalog so each menu line and tier is its own item with a duration.
2. Run a two-week time study and compute revenue per hands-on hour by line.
3. Fix the worst line first; change one or two things per quarter so that effects can be read.
4. Track average ticket, tier mix and service mix monthly on one page.
5. Count entry-service conversion every quarter and stop offering entry services that do not convert or pay for their own time.
6. Use the impact tables above to pick the changes worth the most in your business type, discount every estimate by half, then take off pay, card fees and supplies before planning cash.
