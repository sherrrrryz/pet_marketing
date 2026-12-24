---
title: Revenue math for meet-and-greets, tours and puppy intros
domain: lead-conversion
layer: pet-industry-specifics
type: meet-and-greets-and-salon-tours
angle: revenue-math
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, playbook.md, when-not-to-offer.md, puppy-intro-visits.md, ../groomer-dollar-math/_overview.md, ../grooming-funnel-benchmarks/_overview.md, ../first-groom-and-special-case-dogs/pricing-and-time-math.md, ../../../02-pet-grooming/unit-economics/_overview.md, ../../../02-pet-grooming/capacity-scheduling/_overview.md]
builds_on: [../../general/first-time-offers-and-risk-reversal/offer-math.md, ../../general/funnel-metrics-and-benchmarks/cost-per-booked-appointment.md, ../../general/trust-signals-at-decision-point/benchmarks.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Revenue math for meet-and-greets, tours and puppy intros

The Layer 1 [offer math](../../general/first-time-offers-and-risk-reversal/offer-math.md) compares what an offer costs with the clients it adds. A pre-booking visit is an offer whose cost is minutes, so the math is about capacity. This file works it through for a salon, a mobile groomer and a home-based groomer, and compares free, credited and discount alternatives.

**Sourcing note.** I found no published data on conversion rates for grooming meet-and-greets. Every rate below is an assumption, marked as an unsourced estimate, chosen to be conservative. The point of the file is the method; put in your own numbers after a month of tracking with the metrics in the [playbook](playbook.md). Client values here are revenue, not profit: keep about 42% ([standard assumptions](../../general/funnel-metrics-and-benchmarks/standard-assumptions.md)) before comparing them with a cost, and count them only if you have open slots.

## Inputs (example salon)

| Input | Value | Basis |
|---|---|---|
| Average first-groom ticket | $85 | unsourced estimate |
| Groomer time per groom | 2.0 hours | unsourced estimate |
| Revenue per groomer-hour | $42.50 | $85 ÷ 2 |
| Year-one revenue per **kept** new client | **$365.50** | [canonical salon model](../groomer-dollar-math/model-salon.md): $85 × (1 + 0.55 × 6) |
| Show rate for first grooms | 90% | unsourced estimate; the canonical 88% rounded up because the owner has met you |
| Visit length including prep and notes | 15 minutes | unsourced estimate |

## 1. What one visit costs

- If the visit displaces paid work: 0.25 h × $42.50 = **$10.63**.
- If it sits in dead time (a gap with no dog on the table, in the tub or in a dryer): close to **$0**.

That is why the [playbook](playbook.md) fixes visit slots in low-value minutes.

## 2. Break-even

How much must a visit raise the chance of booking to pay for itself?

- Against year-one revenue: $10.63 ÷ $329 per booking ($365.50 × 90% show) = **3.2 percentage points**.
- Against the first ticket alone: $10.63 ÷ $85 = **12.5 percentage points**.

So even counting nothing beyond the first groom, a visit covers its time if it moves a stalled lead's booking chance by one in eight. Counting only the 42% you keep, the two bars rise to about 8 and 30 points, so judge on the year, not the first ticket. For leads who would not otherwise book, the year-one bar is low. For leads who were going to book anyway, the visit adds cost and nothing else, which is the arithmetic behind [when not to offer](when-not-to-offer.md).

## 3. Monthly scenario: salon

40 new leads a month. 20 book directly. 20 stall after the quote.

**Without visits:** follow-up recovers 15% of the stalled 20 = **3** bookings.

**With visits offered to all 20 stalled leads:**

| Step | Rate (unsourced estimate) | Leads |
|---|---|---|
| Accept the visit | 50% | 10 |
| Turn up | 80% | 8 |
| Book at or after the visit | 70% | 5.6 |
| Keep the first appointment | 90% | 5.0 |
| The 10 who declined the visit: 15% book, 90% of those show | 13.5% | 1.4 |
| **Kept clients from stalled leads** | | **6.4** |

- Added kept clients: 6.4 − 2.7 (the 3 bookings above × 90%) = **3.7 a month**.
- Time: 10 scheduled visits × 15 min = 2.5 hours. Worst case, all displacing paid work: 2.5 × $42.50 = **$106**.
- Added first-visit revenue: 3.7 × $85 = **$315**.
- Added year-one revenue, first visits included: 3.7 × $365.50 = **$1,352** per month of leads, about **$16,200 a year**.
- Cost per added client: $106 ÷ 3.7 = **$29**, in time, not cash. Compare that with your ad cost per booked appointment ([cost per booked appointment](../../general/funnel-metrics-and-benchmarks/cost-per-booked-appointment.md)).

### Sensitivity

| Visit-to-booking rate | Kept clients from 8 held visits | Total from stalled | Added vs no visits | Year-one revenue added |
|---|---|---|---|---|
| 40% | 2.9 | 4.2 | 1.5 | $548 |
| 55% | 4.0 | 5.3 | 2.6 | $950 |
| 70% | 5.0 | 6.4 | 3.7 | $1,352 |
| 85% | 6.1 | 7.5 | 4.8 | $1,754 |

At a 40% close rate the practice still adds about $550 of year-one revenue for $106 of time. Below roughly 25%, stop and look at who is being offered visits and how they are run.

## 4. Visit versus a discount

The usual alternative for winning hesitant leads is money off. PetSmart, for example, offers new salon customers $20 off a first bath or groom ([PetSmart](https://services.petsmart.com/content/salon-welcome-package-faq)).

Suppose an independent matched it with $20 off for every new client, and that lifted total bookings from 23 to 26 a month (unsourced estimate).

| | $20 off for all new clients | Free visit for stalled leads |
|---|---|---|
| Added kept clients | 3 × 90% = 2.7 | 3.7 |
| Cost | 26 × 90% × $20 = **$468** cash margin | **$0–$106** of time |
| Cost per added client | $173 | $0–$29 |
| Effect on price expectation | Anchors the first visit $20 low | None |
| Who it attracts | Deal seekers | Careful owners |

A blanket discount is paid on every booking, including the 20 who would have booked at full price. A visit is spent only on leads who needed it. When discounts do make sense is covered in [when not to discount](../../general/first-time-offers-and-risk-reversal/when-not-to-discount.md).

## 5. Free versus a credited fee

A small fee credited to the first groom cuts no-shows and filters out the idly curious, at the cost of fewer takers.

| | Free | $20, credited to first groom |
|---|---|---|
| Stalled leads accepting (of 20) | 50% → 10 | 35% → 7 |
| Show rate | 80% → 8 | 95% → 6.65 |
| Book | 70% → 5.6 | 85% → 5.65 |
| Kept (90% / 95%) | 5.0 | 5.4 |
| Groomer time used | 2.5 h | 1.75 h |
| Fees kept from no-book visitors | $0 | about 1 × $20 |

All rates are unsourced estimates. With these, the two models produce nearly the same bookings, and the fee saves 45 minutes a month. Practical rule: **stay free while you are filling your book; switch to a credited fee when visit no-shows pass 25% or your calendar is more than about 85% full.**

## 6. Mobile groomer

Inputs (unsourced estimates): $125 per groom, 1.5 hours including driving, so $83 per hour. Year-one revenue per kept client is **$737.50** in the [canonical mobile model](../groomer-dollar-math/model-mobile.md).

| Visit type | Time | Cost | Break-even lift vs year-one revenue |
|---|---|---|---|
| Kerbside stop on a route day, already nearby | 10 min | $14 | 1.9 points |
| Special trip, 20 minutes each way | 50 min | $69 | 9.4 points |
| Video call from the van | 3 min | $4 | 0.5 points |

The on-route visit is worth doing for any hesitant lead. The special trip is justified only for a household likely to be worth well above average (several dogs, or a large doodle at $160 or more). Otherwise use the video call.

A mobile meet-and-greet also prevents a costly failure: arriving for a first groom and finding no legal parking, a dog you cannot safely handle alone, or a coat that needs twice the slot. One wasted 1.5-hour slot is $125 lost, the price of nine kerbside visits.

## 7. Home-based solo groomer

Inputs (unsourced estimates): 4 dogs a day at $70, about 8 new leads a month, 4 stall.

- Visits offered to 4, 2 accept and attend, 1.5 book: about **1 extra client a month** over follow-up alone.
- Time: 2 × 15 min = 30 minutes a month.
- Value: one kept new client is worth **$343** of year-one revenue in the [canonical home-based model](../groomer-dollar-math/model-home-based.md), for half an hour of time.

For a solo groomer with a short client list, each regular is 1–2% of annual revenue. The visit is also the screen that keeps unsafe dogs and unreasonable owners out of your home.

## 8. Puppy intro visits

A paid puppy intro is priced close to break-even on time, so its return is retention. Using the figures from [puppy intro visits](puppy-intro-visits.md) (unsourced estimates): a coated-breed adult who stays is worth $783 a year ($90 every six weeks). That is a regular's value, not the average of all first-timers, so the table multiplies it only by those who stay.

| Scenario | Share of puppy leads who become regulars | First-year value per 10 puppy leads |
|---|---|---|
| No puppy offer; first contact at 7 months, matted | 40% | 4 × $783 = $3,132 |
| $45 single intro, rebooked every 4 weeks | 60% | 6 × $783 = $4,698, plus intro fees 6 × $45 = $270 |
| $180 four-visit prepaid program | 50% take it, 90% of those stay; others 40% | (4.5 + 2) × $783 = $5,090, plus 5 × $180 = $900 |

The program's advantage is that prepaid visits are kept. At 80% yearly retention a puppy stays about five years on average, so each additional one is worth about $3,900 at today's prices ([lifetime value math](../new-puppy-and-new-mover-triggers/lifetime-value-math.md)), which is why a puppy lead is the one case to serve even when your book is full.

## 9. Your own worksheet

| Line | Your number |
|---|---|
| A. Revenue per groomer-hour | |
| B. Visit length in hours | |
| C. Cost per visit (A × B; 0 if in dead time) | |
| D. Year-one revenue per kept new client | |
| E. Visits scheduled this month | |
| F. Visits held | |
| G. Kept first grooms from those visits | |
| H. Bookings you would have had anyway (estimate 15% of E) | |
| I. Added clients (G − H) | |
| J. Value added after costs (I × D × 0.42) | |
| K. Cost (E × C) | |
| **Return (J ÷ K)** | |

If the return is under 3 to 1 after two months, tighten who gets the offer before dropping the practice.

## How a groomer makes money with this

- Calculate lines A to D once; they do not change month to month.
- Schedule visits only in dead time so line C is close to zero.
- Count scheduled, held and booked visits for 30 days and fill in the worksheet.
- Prefer a free visit for hesitant leads over a blanket new-client discount; in the example it adds more clients at a fraction of the cost.
- Add a credited fee once no-shows pass a quarter of scheduled visits or the book is nearly full.
- Mobile groomers: kerbside stops only on route days; video calls otherwise.
- Feed the results into your overall lead economics in [groomer dollar math](../groomer-dollar-math/_overview.md) and compare with [grooming funnel benchmarks](../grooming-funnel-benchmarks/_overview.md).
