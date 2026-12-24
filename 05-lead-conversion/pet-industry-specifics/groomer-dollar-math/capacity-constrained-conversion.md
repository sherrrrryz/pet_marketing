---
title: Capacity-constrained conversion — what a lead is worth when the book is full
domain: lead-conversion
layer: pet-industry-specifics
type: groomer-dollar-math
angle: capacity-constrained-conversion
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [fundamentals.md, value-of-a-lead.md, model-salon.md, model-mobile.md, model-home-based.md, ../lead-times-and-next-opening-problem/capacity-math.md, ../lead-times-and-next-opening-problem/new-client-slot-reservation.md, ../grooming-lead-qualification-and-declines/_overview.md, ../../../03-pet-marketing/price-increases-and-communication/how-much-and-when.md, ../../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md]
builds_on: [../../general/funnel-metrics-and-benchmarks/capacity-adjusted-funnel.md, ../../general/waitlists-and-full-book/capacity-signals-to-raise-price.md, ../../general/funnel-metrics-and-benchmarks/standard-assumptions.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Capacity-constrained conversion

[Value of a lead](value-of-a-lead.md) says a salon lead is worth $323 over three years. That assumes an empty table for the dog. Layer 1 explains how a full calendar changes every funnel metric ([capacity-adjusted funnel](../../general/funnel-metrics-and-benchmarks/capacity-adjusted-funnel.md)), and [capacity math for lead times](../lead-times-and-next-opening-problem/capacity-math.md) helps you decide whether you are really full. This file prices the lead once you are: how many you need, what the surplus is worth, and how to turn it into money through price and client mix.

All inputs are the `(unsourced estimate)` figures from the [model files](fundamentals.md); the salon set is the canonical one in [standard assumptions](../../general/funnel-metrics-and-benchmarks/standard-assumptions.md). Capacity is slots per day × 5 days × 52 weeks.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Step 1: how many leads a full book needs

A full book is a bath with the plug out. Regulars leave; first visits refill it. In a steady state:

**Kept first visits needed per month = monthly slots ÷ [1 + r × V ÷ (1 − k)]**

r is the share of first-timers who become regulars, V visits a year, k annual retention. The bracket counts the slots each kept first-timer eventually fills. For the salon it is 1 + 0.55 × 7 ÷ 0.25 = 16.4.

| | Home-based solo | One van | Salon, 3 groomers |
|---|---|---|---|
| Slots a month | 86.7 | 108.3 | 390 |
| Slots filled per kept first visit | 23.75 | 29.0 | 16.4 |
| **Kept first visits needed a month** | 3.7 | 3.7 | 23.8 |
| Regulars on the full book | 142 | 157 | 628 |
| Lead-to-kept rate | 47.4% | 34.7% | 40.7% |
| **Leads needed a month** | **7.7** | **10.8** | **58.5** |
| Leads arriving in the model | 20 | 40 | 90 |
| **Surplus leads a month** | **12.3** | **29.2** | **31.5** |

(The model files give slightly higher regular counts because they leave out the slots first-timers use.)

Once full, the salon needs 58 of its 90 leads. The van needs about 11 of 40.

## Step 2: what each lead is worth

| Lead | Worth at today's price | Why |
|---|---|---|
| One of the 58 the salon needs | $323 over three years | Without it a slot goes empty |
| One of the 32 surplus | About $0 | It displaces another dog paying the same |
| Average of all 90 | $210 | 58.5 ÷ 90 × $323 |

Averages: home-based $146 instead of $380; van $163 instead of $605.

**Consequences**

- **Stop paying for surplus.** If 20 of the salon's 90 leads come from ads at $31.50 each (the LocaliQ average in [value of a lead](value-of-a-lead.md)), pausing them leaves 70, still above 58.5. Saving: $630 a month, **$7,560 a year**.
- **Ten more points of conversion add no visits.** The $39,474 a year in the [salon model](model-salon.md) is real only with open tables.
- **Keep answering anyway.** The surplus gives you the right to raise prices and choose dogs. Stop answering and that right goes too.
- **Retention changes the need quickly.** If it slips from 75% to 70%, the salon needs 28.2 kept first visits and 69 leads.

## Step 3: displacement

When every slot is taken, a new client pushes out another booking. The gain is only the difference:

**Gain = (revenue per hour of the new dog − revenue per hour of the displaced dog) × hours used**

Compare per hour, never per ticket. A giant double coat at $180 looks better than a Shih Tzu at $85. It takes 3.5 hours: $51 an hour, against $68 for 1.25 hours. Over six visits the giant uses 21 hours and brings in $1,080. The same 21 hours of Shih Tzus bring in $1,428. Taking the "big ticket" costs $348 a year.

## Step 4: use surplus on price first

**How far can conversion fall before you have an empty table?** Floor = kept first visits needed ÷ leads. For the salon, 23.8 ÷ 90 = 26.4% lead-to-kept, against 40.7% now. In terms of book rate on reached leads, that is a fall from **60% to 39%**.

Now suppose a $10 rise ($85 to $95) also makes regulars less loyal, taking retention from 75% to 70%. The salon needs 28.2 kept first visits, a lead-to-kept rate of 31.3% and a book rate of 46%. Quoting $95, can you still book 46 of every 100 leads you talk to? If so, the salon stays full.

| $10 rise, still full | Grooms a year | Added revenue | Added to the owner |
|---|---|---|---|
| Salon (groomers on 50% commission, 3% card fees) | 4,680 | $46,800 | 47% = **$21,996** |
| Van, owner-operator | 1,300 | $13,000 | 97% = **$12,610** |

Compare that with the $0 those surplus leads were earning. The thresholds for when to raise are in Layer 1 [capacity signals](../../general/waitlists-and-full-book/capacity-signals-to-raise-price.md); how much and how to announce it, in [03 price increases](../../../03-pet-marketing/price-increases-and-communication/how-much-and-when.md).

**Order of operations**

1. New clients pay the new price from today. No announcement is needed. Honor visits already booked at a quoted price and written quotes under 30 days old.
2. Watch book rate for 30 quotes. If it stays above your floor, continue.
3. Move existing clients to the new price with 30 to 60 days' notice.

## Step 5: then use it on client mix

Rank regulars by revenue per hands-on hour ([groom time log](../grooming-price-ranges-that-convert/groom-time-log.md)) and look at the bottom ten. One worked case: a doodle still on a 2021 price of $110, taking 2.25 hours, seven visits a year.

| Option | Revenue a year | Change |
|---|---|---|
| Leave it | 7 × $110 = $770 | — |
| Raise to $160 and the client stays | 7 × $160 = $1,120 | **+$350** |
| Raise to $160, the client leaves, refill from surplus with 5% of slots lost in the handover | 7 × $160 × 0.95 = $1,064 | **+$294** |

You gain either way, so you do not need to dismiss anyone. Quote the right price and let the client decide. This holds only while there is a surplus, and a replacement is less certain than a known regular: 45% of first-timers do not stay. Do five at a time, not fifty.

Use the same ranking on incoming leads. Ask about bites, health, age, vaccines and mats first; a pet that is sore, unwell or tightly matted goes to a vet, not a waitlist. Then, when full, offer the next opening by fit:

| Priority | Lead | Why |
|---|---|---|
| 1 | Will commit to a 4–8 week standing slot at the current price | Fills 6–12 slots with no further selling |
| 2 | Referred by a good client, or a second dog in a current household | Higher chance of staying |
| 3 | Fits an awkward slot (Tuesday 1 pm; two streets from a stop) | No displacement at all |
| 4 | One-off, or more than six months overdue | Range price, waitlist, once you have asked about the coat and skin |

Wording for a polite no or a referral is in [lead qualification and declines](../grooming-lead-qualification-and-declines/_overview.md).

## When this file does not apply

- You have two or more empty slots a week. You are not full; you have a gap-filling problem.
- One groomer is full and another is not. Route leads to the open book, where they carry full value.
- You are about to add a table, a van or a bather (get your insurer's written yes first). Surplus leads become full-value leads the day it opens. For the salon, 31.5 surplus leads × 40.7% = 12.8 first visits a month waiting for the new hire.
- It is December. Seasonal fullness is not eight weeks of sustained demand.

## Your worksheet

```
Slots a month ______  r ____  V ____  k ____
Slots per kept first visit = 1 + r × V ÷ (1 − k) = ______
Kept first visits needed = slots ÷ that = ______
Leads needed = needed ÷ lead-to-kept rate = ______
Surplus = leads arriving − leads needed = ______
Book-rate floor = current book rate × leads needed ÷ leads arriving = ____%
```

A negative surplus means every lead has full value: go back to conversion.

## How a groomer makes money with this

1. Fill in the worksheet from last quarter's numbers. Twenty minutes.
2. If the surplus is positive, pause paid leads this week. If new clients have also waited more than three weeks for two months running, raise the new-client price by $5–$10.
3. Write your book-rate floor beside the phone. Hearing "no" more often is fine until you reach it.
4. Re-price your five lowest revenue-per-hour regulars each month, with 30 to 60 days' notice.
5. Redo the worksheet every quarter and whenever a groomer joins or leaves.
