---
title: Rebooking and win-back — documented examples and worked cases
domain: ai
type: ai-rebooking-and-winback
angle: examples-and-case-studies
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, metrics-and-benchmarks.md, revenue-model.md, winback-sequences.md, offer-strategy.md, groomer-departure-handover.md, ../../case-studies/, ../../ai-x-pet-grooming/no-show-prediction-and-prevention/examples-and-case-studies.md, ../../../01-marketing/lapsed-customer-reactivation/examples.md, ../../../01-marketing/lapsed-customer-reactivation/benchmarks.md, ../../../03-pet-marketing/rebooking-and-retention/metrics.md, ../../../03-pet-marketing/reminders-email-sms-winback/benchmarks.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Rebooking and win-back: examples and case studies

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What exists, stated plainly

I searched in December 2026 for documented cases of a groomer, or a comparable appointment business, measuring a rebooking or win-back result. The finding:

- **No independent, measured case study for pet grooming was found.** Every grooming example is a customer story published by a software vendor, with no baseline, method or control group.
- **Comparable businesses** (hair salons, veterinary practices, dental) offer platform data and trade-press stories, most of them vendor-sponsored.
- **Controlled trials** exist only in healthcare, and they test appointment reminders and recall notices, not commercial win-back.

So this file does three things: lists the real examples with the type of source labelled, says what can and cannot be concluded, and then gives four fully worked **hypothetical** cases showing how a result should be measured. Benchmarks already covered in [metrics-and-benchmarks.md](metrics-and-benchmarks.md) (Zenoti rebooking rates, e-commerce win-back rates) are not repeated.

## Real examples, by strength of source

### A. Grooming, vendor-published customer stories (treat as marketing)

| Business | What was reported | What is missing | Source |
|---|---|---|---|
| D.O.G. Nail Care Professionals, mobile nail care | Staff ask every client to book the next visit before leaving; an automated message goes out 30-45 days after the last visit; no discounts are used to prompt rebooking; loyal clients on 2, 4 or 6-week cycles get recurring slots. One targeted message to clients with no upcoming appointment and a last visit over 45 days ago added "almost 30" bookings in a day to a week that held about 220 | No holdout group, no conversion rate (the number messaged is not given), one day's observation | [MoeGo blog, Feb 24, 2026](https://www.moego.pet/blog/dog-nail-care-professionals-rebooking) |
| The Ruff Life Mobile Grooming, Long Island, NY (13 vans) | A 94% recurring-client rate, described as a 10% improvement, and a 30% rise in monthly revenue | No definition of "recurring", no time period, no baseline | [MoeGo blog, Jan 5, 2023](https://www.moego.pet/blog/the-ruff-life-booked-over-average-of-1000-appointments-a-month-with-moegos-online-booking) |
| Pampered Tails, Camarillo and West LA (2 salons, 11 vans) | An 83% recovery rate over 30 days at one salon from text and email follow-up of abandoned online bookings | This is recovery of unfinished bookings, not rebooking of past clients; no counts given | [MoeGo blog, Sept 14, 2023](https://www.moego.pet/blog/pampered-tails) |
| MoeGo product claim | A 30% lift in rebookings from its CRM tools | No customer, sample or method | [MoeGo CRM page](https://www.moego.pet/crm-roi) |

What is usable here is the practice, not the number. The D.O.G. Nail Care story describes a sound system: ask at the visit, automate one nudge timed to the cycle, filter precisely, offer recurring slots, and do not discount.

### B. Hair salons, trade press and vendor data

| Example | What was reported | Source type | Source |
|---|---|---|---|
| Headlines The Salon, Encinitas, CA | $21,000 of service sales in 2019 attributed to an automated overdue-client tool: a text or email when a client passes their usual interval, a second message two weeks later, then a personal call. One non-responder turned out to have had surgery and rebooked after a call | Trade article sponsored by the software vendor; attribution is the tool's own | [Salon Today, in partnership with Phorest, Feb 2020](https://www.salontoday.com/articles/how-these-salons-are-reclaiming-at-risk-clients) |
| I Design Salon, Hinsdale, IL | About 12 phone calls in the 20 minutes after a batch of overdue reminders; owners call anyone who ignores two reminders | Same sponsored article; anecdotal | Same |
| Be Inspired Salon, Madison, WI | More than 60% of a departed stylist's guests retained after a same-week email to every guest seen in the past year, a $20 shopping pass and personal apologies | Owner's self-report; the author sells a stylist-matching tool | [Salon Today, Dec 2018](https://www.salontoday.com/articles/three-strategies-to-recoup-guests-after-a-stylist-leaves-your-salon) |
| Phorest Consumer Insights Report 2025 | 71% of new salon clients do not return after a first visit (29% retained); survey of 716 salon guests in the UK and Ireland | Vendor survey reported by trade press; how a guest survey yields a retention rate is not explained | [Professional Beauty, Aug 2025](https://professionalbeauty.co.uk/only-29-percent-new-salon-clients-rebook-phorest-research) |

### C. Veterinary: forward booking

Forward booking (scheduling the next visit before the client leaves) is the veterinary name for prebooking.

- VetSuccess, which tracks about 2,500 practices, reported in 2020 that the average forward-booking rate had only recently reached double digits, and that practices working on it reach 18-21% a month. A consultant quoted in the same article says 40-50% is achievable and that he sees revenue rise once a practice reaches 30-35%, but also that no data directly links a forward-booking percentage to a revenue figure ([MWI Animal Health, July 2020](https://www.mwiah.com/our-insights/forward-booking-for-the-win)). Analytics-vendor data in a distributor's article; the revenue comments are opinion.
- A widely repeated comparison says about 5% of veterinary exams are forward-booked against 80% in dentistry, and that a 10-point increase would add about $40,000 a year to a typical hospital. Search summaries attribute it to a 2015 AAHA State of the Industry report as relayed by Veterinary Practice News; I did not open that article, and AAHA's own page on forward booking refused automated access. Treat it as **not verified first-hand**. A secondary review of the forward-booking surveys also reports being unable to trace the dental 80% to a primary source ([Ainora, 2026](https://ainora.lt/blog/veterinary-forward-booking), itself seen as a search summary).

### D. Dental and healthcare: recall and reminders

- Small randomized trials of dental recall reminders show mixed results: a postcard trial among Medicaid-enrolled children found no significant rise in preventive visits, and a UCSF pilot comparing text reminders with postcards for a 6-month exam found no significant difference (44% vs 47% attendance, fewer than 50 families per arm) ([UCSF eScholarship](https://escholarship.org/uc/item/76n223r6); both seen as search summaries, **not read first-hand**).
- For appointment reminders generally, the meta-analysis evidence (about a quarter fewer missed appointments) is summarized in [../../ai-x-pet-grooming/no-show-prediction-and-prevention/numbers-and-benchmarks.md](../../ai-x-pet-grooming/no-show-prediction-and-prevention/numbers-and-benchmarks.md).

## What the real evidence supports

1. **Asking at the visit beats messaging afterwards.** Every source that describes a working system starts there. Nobody has published a number that isolates it.
2. **Automated overdue messages produce bookings**, but every dollar figure comes from the tool's own attribution, which counts clients who would have come back anyway.
3. **A personal call recovers some clients a message cannot.** Two salons in section B describe it; the surgery example shows why.
4. **Discounts are not required.** The one grooming story that states a policy uses none.
5. **Nobody in this industry has published a holdout test.** That is the gap the hypothetical cases below show how to fill.

## Worked examples (hypothetical)

**These four cases are invented to show the method and the arithmetic. They are not real businesses and the results are not benchmarks.**

### Hypothetical 1: salon prebook push

*Setup.* Three groomers, 420 active dogs, 300 of them hair-coat dogs. $82 average ticket. Baseline from a 6-month export: 22% of visits end with a next appointment booked; hair-coat dogs average 8.1 weeks between grooms against a recommended 6.

*Action.* Groomers state the interval at pickup; the front desk offers two dates; a weekly tally by groomer goes on the wall. No software change.

*Result after six months.* Prebook rate 58%. Prebook kept rate 81%. Average hair-coat interval 7.0 weeks.

```
Visits per dog per year:  52 / 8.1 = 6.42   ->   52 / 7.0 = 7.43
Extra visits:             1.01 x 300 dogs   =  303 a year
Extra sales:              303 x $82         =  $24,846 a year
Kept after groomer pay,
  supplies and card fees: 303 x $35         =  about $10,600 a year
```

*How it was checked.* The interval was computed from completed visits only, on the same 300 dogs, same months a year apart to remove season. One groomer stayed at 31% prebook; her dogs' interval barely moved, which is the nearest thing to a control this shop has.

### Hypothetical 2: mobile win-back with a holdout

*Setup.* One van, $115 average ticket. 96 clients who agreed to marketing texts and have not opted out are 8 or more weeks overdue. Before sending, the owner sets aside every fifth name: 20 get nothing, 76 get the step-1 message from [winback-sequences.md](winback-sequences.md).

*Result at 30 days.*

```
Messaged:   14 of 76 completed a visit   = 18.4%
Holdout:     2 of 20 completed a visit   = 10.0%
Incremental: 8.4 points x 76             = 6.4 clients
Naive claim:  14 x $115                  = $1,610
True first-visit gain: 6.4 x $115        = $736 in sales, 6.4 x $99 = $634 kept
```

Sixty percent of returners rebooked. Over a year: 6.4 x 0.60 x 6 visits x $99 = about $2,280 kept after van costs, before paying yourself ($2,650 in sales).

*Lesson.* More than half of the "recovered" clients would have come back unprompted. The campaign still paid, but at under half the headline figure. With only 20 in the holdout, 2 returns could as easily have been 1 or 4; repeat the test across three campaigns before believing the exact number.

### Hypothetical 3: home groomer, discount versus value-add

*Setup.* Solo home-based groomer, $75 ticket.

| | Quarter 1: 20% off ($15) | Quarter 2: free nail grind (cost $3) |
|---|---|---|
| Lapsed clients messaged | 60 | 58 |
| Returned within 30 days | 9 (15%) | 7 (12%) |
| First-visit revenue | 9 x $60 = $540 | 7 x $75 = $525 |
| Offer cost | $135, plus $60 to 4 regulars who saw it and asked | $21 |
| Rebooked a second visit at full price | 3 of 9 (33%) | 5 of 7 (71%) |
| Year-one value of retained (6 visits x $75) | 3 x $450 = $1,350 | 5 x $450 = $2,250 |

*Lesson.* The discount won on response rate and lost on everything that followed. The number that decided it was the second-visit rate, which most owners never calculate. Samples this small are suggestive only.

### Hypothetical 4: a campaign that should not have run

*Setup.* Two-groomer salon booked five weeks out. The owner sends a "we miss you, $10 off" text to 140 lapsed clients. Twenty-two reply wanting appointments.

*Result.* The first open slots are five weeks away. Nine book; thirteen do not, and four reply with complaints. Three on-cycle regulars cannot get their usual week because returners took the slots. Opt-outs on the send: 2.1%.

```
Revenue from 9 returners:  9 x ($80 - $10)   = $630
Displaced regulars:        3 visits x $80    = -$240
Net:                       $390, plus 3 opt-outs and 4 annoyed contacts
```

*Lesson.* The shop was capacity-limited; the right move was a price increase and standing slots ([standing-appointments-and-closed-books.md](standing-appointments-and-closed-books.md)). Check the calendar before pressing send.

## How to turn your own results into a case you can trust

1. Write down the baseline before changing anything: prebook rate, average interval by coat group, count of lapsed clients.
2. Hold out a random 15-20% from any win-back send.
3. Count completed visits, not replies or bookings.
4. Follow returners to their second visit.
5. Record the dates, the message used and the offer. In six months you will have the only case study that applies to your shop.

## How a groomer makes money with this

1. Copy the practice from the real examples: ask at every visit, automate one cycle-timed nudge to clients who agreed to marketing texts and have not opted out (10am-7pm Monday to Saturday, no legal holidays, business name and STOP line), call the non-responders worth calling, skip the discount.
2. Ignore vendor percentages when choosing software; ask for the baseline and the method.
3. Run one holdout test on your next win-back send to opted-in clients. It costs a few delayed messages and tells you what the campaign is truly worth.
4. Track the second-visit rate of everyone you win back; it decides which offer to keep.
5. Check capacity first. A win-back sent into a full calendar costs money.
