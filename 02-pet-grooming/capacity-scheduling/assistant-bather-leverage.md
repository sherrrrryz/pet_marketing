---
title: Bather and Assistant Leverage — What a Bather Adds in Dogs and Dollars
domain: pet-grooming
type: capacity-scheduling
angle: assistant-bather-leverage
applies_to: [salon, home-based, multi-location]
revenue_lever: capacity
related: [capacity-math-dogs-per-day.md, scheduling-models.md, time-standards-by-breed.md, ../staffing-compensation/bather-and-reception-pay.md, ../staffing-compensation/commission-rates-and-math.md, ../hiring-training-retention/bather-to-groomer-apprenticeship.md, ../unit-economics/salon-pnl-model.md, ../daily-operations-sops/bathing-and-drying-efficiency.md, ../legal-structure-employment-law/employment-law-basics.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Bather and Assistant Leverage

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The principle

The scarcest resource in a salon is the person who can do a haircut. Every minute that person spends shampooing, drying, answering the phone or mopping is sold at haircut cost and bought at bather value. One trade article states it plainly: haircutters, as the highest skill level, should not bathe or dry when they could be grooming more dogs ([Groomer to Groomer, July 2023](https://digital.groomertogroomer.com/issue/july-2023/make-scheduling-work-for-you/)).

## How much time a bather takes off the groomer

Paragon's Melissa Verplank says that with a bather, half of a small-to-medium dog's time is in the bath and dry area ([Paragon](https://paragonpetschool.com/2025/04/28/time-money-in-a-pet-grooming-salon/) (search excerpt, page not opened)). On a 60 to 80 minute small-dog groom, that is 30 to 40 minutes handed off. On a double coat the share is probably higher, because drying dominates (unsourced estimate).

Sourced reference point for a fully supported team: one shop does "up to" 30 to 40 dogs a day with 4 full-time groomers, 2 full-time bathers and 2 full-time dryers. That is at most 7.5 to 10 dogs per groomer, against roughly 5 to 6 for an unsupported groomer ([Groomer to Groomer, July 2023](https://digital.groomertogroomer.com/issue/july-2023/make-scheduling-work-for-you/); the solo comparison is my estimate). That shop has one support person per groomer.

## Capacity model (assumptions stated)

- Table day: 450 minutes for each person.
- Average dog alone: 80 minutes all-in, so 5.6 a day, rounded to 6. That is the reference groomer in [`../staffing-compensation/`](../staffing-compensation/_overview.md), and it assumes some baths in the mix: a day of nothing but Shih Tzus at 75 hands-on minutes is nearer 5.
- Same dog when a bather does bath and dry: 40 groomer minutes. The [bottleneck file](../daily-operations-sops/tub-and-dryer-bottleneck.md) uses 50, because its groomer also does nails and checkout, so both are shown.
- Bather: 40 minutes per dog including tub clean-down, so 11 dogs a day maximum (the bottleneck file reaches the same 11).
- **Check your local minimum wage first.** $15 is below it in many states and, in Canadian dollars, in most provinces. Use the legal rate or higher in your own math.
- Ticket $75. Bather $15 an hour plus 12% burden, the figures in [`../staffing-compensation/bather-and-reception-pay.md`](../staffing-compensation/bather-and-reception-pay.md): 8 hours x $15 x 1.12 = $134 a day. At $17.00, about the median for animal caretakers ($35,360 a year, [BLS, May 2025](https://www.bls.gov/ooh/personal-care-and-service/animal-care-and-service-workers.htm)), it is $152.
- The same 12% burden applies to groomer commission. Supplies and card fees: $5 per extra dog (unsourced estimate).

| Setup | Dogs per day, 40-minute finish | Dogs per day, 50-minute finish |
|---|---|---|
| 1 groomer alone | 6 | 6 |
| 1 groomer + 1 bather | 10 | 9 |
| 2 groomers alone | 12 | 12 |
| 2 groomers + 1 shared bather | 16 | 15 |

(Shared-bather row: 11 prepped dogs at 40 minutes use 440 of the groomers' 900 minutes, and the other 460 cover about 5 self-bathed dogs. At 50 minutes they use 550, which leaves room for about 4.)

So one bather adds 3 to 4 dogs a day in either setup, if the demand exists. What differs is who captures the gain.

## Dollar math, three cases

**Case 1: owner is the groomer.**

| | Solo | With bather, +4 dogs | With bather, +3 dogs |
|---|---|---|---|
| Revenue | $450 | $750 | $675 |
| Bather | $0 | $134 | $134 |
| Supplies on extra dogs | $0 | $20 | $15 |
| Left for the owner | $450 | $596 | $526 |

Plus $76 to $146 a day, about $18,000 to $35,000 over 240 days, and the owner does 9 or 10 finishes instead of 6 full grooms. This is the clearest win.

**Cases 2 and 3: two employed groomers, one shared bather, +4 dogs.**

| | No bather, 50% | Bather, still 50% | Bather, 45% on all dogs |
|---|---|---|---|
| Revenue | $900 | $1,200 | $1,200 |
| Groomer commission, loaded | $504 | $672 | $605 |
| Bather, loaded | $0 | $134 | $134 |
| Left for the shop | $396 (44%) | $394 (33%) | $461 (38%) |
| After $5 supplies per extra dog | $396 | $374 | $441 |
| Each groomer's gross pay | $225 | $300 | $270 |

At an unchanged 50% the shop takes on a hire and a training burden to end up about $22 a day worse off. This is the commission trap. At 45% each groomer earns $45 a day more and the shop gains about $45, or $10,800 a year; with only three extra dogs that falls to about $13 a day. Columnist Michell Evans's guardrail is never to pay out more than 50% of a service in total across groomer and bather ([Groomer to Groomer, March 2020](https://www.groomertogroomer.com/bather-blunders/)). Case 3 still breaks it at 55% before payroll taxes, which tells you the real answer: at a $75 ticket, a bather barely pays in a commission shop. It pays when at least one of these is true:

1. **Prices are higher.** At a $95 ticket, Case 3 gains the shop about $98 a day instead of $45.
2. **The bather sells dogs that need no groomer.** Short-coated baths, bath-between-grooms, bath-and-tidy dogs and cats can go wholly to the bather ([Groomer to Groomer, March 2020](https://www.groomertogroomer.com/bather-blunders/)). Three $50 bath dogs a day is $150 of revenue with zero groomer minutes, which covers the wage on its own.
3. **The groomers were turning dogs away.** Extra capacity only becomes revenue if the demand exists. Check weeks booked out first ([`metrics.md`](metrics.md)).
4. **The bather is a future groomer.** The wage is partly a training investment ([`../hiring-training-retention/bather-to-groomer-apprenticeship.md`](../hiring-training-retention/bather-to-groomer-apprenticeship.md)).

Bather pay options (hourly, or 30% to 35% commission on bath-only work as Evans suggests) and the employment-law side are in [`../staffing-compensation/`](../staffing-compensation/bather-and-reception-pay.md) and [`../legal-structure-employment-law/employment-law-basics.md`](../legal-structure-employment-law/employment-law-basics.md). Minimum wage and commission rules vary by state and province: check locally. Every employee, on commission or not, must reach minimum wage in each workweek, and overtime is owed where the law requires it. Change a commission rate only for future work, with written notice, never for grooms already done. Pay no bonus for speed or dog count, because it rewards rushing an animal.

## Ratios

| Team | Workable ratio | Note |
|---|---|---|
| 1 groomer | 1 part-time bather, mornings | Block the morning, groomer finishes all afternoon |
| 2 groomers | 1 full-time bather | The model above |
| 3-4 groomers | 2 bathers, or 2 bathers + 1 dryer | Add drying stations first, then a second tub. Before ordering either, have an electrician check the circuits; a tub also needs a plumber, any permit and the landlord's consent |
| 4+ groomers, high volume | 1 support per groomer | Matches the 4/2/2 shop cited above |

Ratios are unsourced estimates except the last. The physical limit is usually the dryer: on the [bottleneck file's](../daily-operations-sops/tub-and-dryer-bottleneck.md) numbers one tub serves about 29 dogs a day but one drying table only 16.

## The other assistant: front desk

A receptionist or office manager who takes check-in, phones, checkout and cleaning off the groomers is worth one to two more dogs per groomer per day in one columnist's estimate, in a six-groomer shop ([Groomer to Groomer, Feb 2018](https://www.groomertogroomer.com/more-pets-more-profit-getting-your-employees-to-pull-their-own-weight/)). The gain is smaller than it looks. At $17.82 an hour a receptionist costs about $160 a day loaded ([source](../staffing-compensation/bather-and-reception-pay.md)). At 45% commission the shop keeps about $32 of each extra $75 dog after supplies. Four groomers doing one more dog each bring in $129, a loss of $31 a day; two more each bring in $258, a gain of $98. Break-even is five extra dogs a day.

## Scheduling the bather

Common failure, per Evans: the bather is booked too many dogs in too little time and everyone's day collapses ([source](https://www.groomertogroomer.com/bather-blunders/)). Rules:

- Give the bather their own column in the calendar with their own unit cap (11 small dogs in the model above; Evans's example of a Shepherd bath is a full hour).
- Sequence by drying time: longest coat in the tub first, short coats last.
- Unknown-temperament and dematting dogs go last in the bather's block. No bath and no clipping, vet first, if a mat circles a leg, tail, ear or neck, or there are open sores, swelling, a bad smell or maggots. Otherwise get the owner's written yes to the matting plan and price before the bath.
- The bather stays with every wet, drying or tethered dog. No solo lift over 30 lb.
- Stagger groomer start times 30 to 45 minutes behind the bather so the first finish dog is ready when the groomer is.
- Have a no-bather day plan: which dogs get moved, who calls, and a standing rule that groomers' books are capped at solo capacity until 8 am confirmation that the bather is in.

## When to hire: the trigger

**Before anyone starts work, even part-time or on trial:** set up payroll, have [workers' compensation](../insurance-liability/workers-comp-and-bites.md) in force where it is required, and get your insurer's written yes. At home, check that your permit and landlord allow an employee. Price these costs too: only the wage and a 12% burden are in the math above.

Hire a bather when all three hold for 6 to 8 weeks (unsourced rule of thumb): groomers are booked out 3+ weeks; you are declining or delaying bath-only dogs; and your own version of the math above leaves the shop ahead after groomer pay, burden and supplies.

## How a groomer makes money with this

1. Run your own version of the table: your ticket, your local bather wage, your commission plan. If the shop keeps less than before, fix the pay plan before you hire.
2. If you are an owner-groomer booked out 3+ weeks, hire a part-time morning bather first (payroll and workers' compensation in place) and move to block mornings.
3. Open bath-only and bath-and-tidy slots that go straight to the bather; market them to existing clients as between-groom maintenance ([`../recurring-revenue-programs/maintenance-schedule-by-coat.md`](../recurring-revenue-programs/maintenance-schedule-by-coat.md)).
4. Before a second bather, price a second dryer and tub, or a front-desk hire; compare added dogs per dollar.
5. Measure dogs per groomer per day for four weeks before and after. If it has not risen by at least 1.5, the problem is workflow, not headcount.
