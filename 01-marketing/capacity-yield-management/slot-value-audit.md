---
title: Slot-Value Audit: Find Peak and Dead Hours From a Booking Export
domain: marketing
type: capacity-yield-management
angle: slot-value-audit
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [playbook.md, metrics.md, peak-and-off-peak-pricing.md, ../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md, ../growth-strategy-frameworks/capacity-vs-demand-diagnosis.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Slot-value audit

Two hours with a booking export tells you which hours to price up, which to fill, and the lowest price worth accepting in each. The example shop is hypothetical and is reused across this folder: two groomers, Tuesday to Saturday, 80 groomer-hours and 60 slots a week, $85 average ticket.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Step 1: export 8-12 weeks

Leave out holiday weeks. You need one row per appointment:

| Column | Field | Notes |
|---|---|---|
| A | Appointment date | |
| B | Start time | |
| C | Groomer | |
| D | Service and size | |
| E | Hands-on minutes | Actual if you have it, booked if not |
| F | Service revenue | Before tax and tip |
| G | Status | Completed, No-show, Late cancel |
| H | Date booked | For lead time |

If the software exports only a calendar, type one typical week by hand. It takes about 30 minutes and already shows the pattern.

Use **hands-on** minutes. If a 2-hour visit includes 40 minutes of drying while the groomer works on another dog, counting the full 2 hours makes the table look over 100% full.

## Step 2: add three columns

In Excel or Google Sheets, on row 2:

```
I  Day        =TEXT(A2,"ddd")
J  Half       =IF(HOUR(B2)<12,"AM","PM")
K  Lead days  =A2-H2
```

## Step 3: build the grid

List each day and half in columns N and O and the available groomer-hours for the whole export period in P (hours per week x weeks). Then:

```
Q  Worked hours     =SUMIFS(E:E,I:I,N2,J:J,O2,G:G,"Completed")/60
R  Revenue          =SUMIFS(F:F,I:I,N2,J:J,O2,G:G,"Completed")
S  Utilization      =Q2/P2
T  $ per available  =R2/P2
U  $ per worked     =R2/Q2
V  Average lead     =AVERAGEIFS(K:K,I:I,N2,J:J,O2)
W  Missed           =COUNTIFS(I:I,N2,J:J,O2,G:G,"No-show")+COUNTIFS(I:I,N2,J:J,O2,G:G,"Late cancel")
```

Available hours means groomers on shift, not hours the door was open. If one groomer is off on Wednesdays, Wednesday has half the hours.

## Step 4: read it

Hypothetical week; each cell has 8 groomer-hours and 6 slots.

| Cell | Grooms | Utilization | Revenue | $ per available hour | Reading |
|---|---|---|---|---|---|
| Tue AM | 4 | 67% | $350 | $43.75 | Middling |
| Tue PM | 3 | 50% | $235 | $29.38 | Dead |
| Wed AM | 4 | 67% | $345 | $43.13 | Middling |
| Wed PM | 3 | 50% | $240 | $30.00 | Dead |
| Thu AM | 5 | 83% | $430 | $53.75 | Healthy |
| Thu PM | 3 | 50% | $250 | $31.25 | Dead |
| Fri AM | 6 | 100% | $530 | $66.25 | Peak |
| Fri PM | 5 | 83% | $435 | $54.38 | Healthy |
| Sat AM | 6 | 100% | $480 | $60.00 | **Peak with weak mix** |
| Sat PM | 6 | 100% | $530 | $66.25 | Peak |
| **Week** | **45** | **75%** | **$3,825** | **$47.81** | |

Three things stand out:

1. The shop feels full but 15 of its 60 slots are empty, worth $1,275 a week at the average ticket.
2. The dead time is weekday afternoons, not "midweek". A "Tuesday to Thursday" discount would also cut the price of Thursday mornings, which already sell.
3. Saturday morning is as full as Saturday afternoon but earns $50 less. Cheaper jobs are sitting in prime time, so moving or repricing them costs no extra hours.

## Where to draw the lines

This folder uses over 90% as peak and under 65% as soft. Those are working thresholds, not research findings. For comparison, a Cornell team working with Fairmont restaurants called hours above 80% occupancy hot and below 50% cold, then limited promotions and tested premium prices in the hot hours and aimed offers at the cold ones ([case study](https://ecommons.cornell.edu/server/api/core/bitstreams/32b3d931-6298-47d5-b729-b0786916d16b/content)).

Check two more signals before calling a cell a peak:

- **It fills early.** The average booking is made more than 10 days ahead.
- **You turn people away.** Your log shows requests for that time you could not meet.

A cell that is 95% full only because of same-day calls is not scarce. A price rise there may simply empty it.

## Step 5: give each slot a floor price

The value of an open slot is the chance it sells at full price multiplied by what you keep from the sale.

Hypothetical: $85 ticket, 50% commission, $7.50 for supplies and card fees, so the shop keeps $35.

| Slot | Chance it sells at full price | Expected value | Accept a $70 groom that keeps $27.50? |
|---|---|---|---|
| Saturday 10:00, two weeks out | 97% | $33.95 | No |
| Thursday 9:00, one week out | 83% | $29.05 | No, wait |
| Wednesday 14:00, tomorrow | 25% | $8.75 | Yes |

Use the cell's utilization as the first estimate of the chance, and lower it as the day approaches. An owner who grooms and pays no commission keeps $77.50 on $85 and $62.50 on $70, so the same comparison applies with bigger numbers.

This gives a rule staff can follow: **no reduced price on a peak cell at any time; reduced prices or perks on a soft cell only inside 48 hours.** For regular clients use a small perk, or at most 5% off if you pay commission; keep deeper cuts for one-off new-client offers. Limit the short-notice offer to a text list of clients who gave written marketing consent ([rules](../legal-compliance/tcpa-sms-and-calls.md)), so regulars do not learn to wait for it.

## Step 6: write one action per cell

| Reading | Action | File |
|---|---|---|
| Peak, good mix | Raise the peak price, with 30 to 60 days' notice to clients | [peak and off-peak pricing](peak-and-off-peak-pricing.md) |
| Peak, weak mix | Reprice or move low-yield jobs | [trimming low-yield clients](trimming-low-yield-clients.md) |
| Healthy | Leave alone | |
| Dead | Steer, standing slots, perks | [demand shaping](demand-shaping.md) |
| Every cell over 90% | Follow the decision sequence | [when fully booked](when-you-are-fully-booked.md) |
| Every cell under 65% | This is a demand problem | [capacity vs demand](../growth-strategy-frameworks/capacity-vs-demand-diagnosis.md) |

## Mobile version

Replace the half-day with the route day. Available hours run from the first departure to the last return, driving included. Add drive minutes per stop. Two days with equal revenue can differ by an hour or more of unpaid driving; fix those with [zone pricing](zone-and-route-pricing.md).

## Common errors

- Counting no-shows as worked hours, which hides the leak.
- Mixing full grooms with walk-in nail trims. Leave out services under 15 minutes.
- Judging from one busy month.
- Averaging two groomers when one is full and the other is new. Run the grid per groomer as well.

## How a groomer makes money with this

- Export the bookings this week and fill the ten-cell grid.
- Circle the highest-earning and lowest-earning cells. The gap is your target: lifting the three dead afternoons in the example from 3 to 4 grooms adds 3 x $85 = $255 a week, about $12,750 in sales over 50 weeks. At $35 kept per groom, that is about $5,250.
- Post the floor rule at the front desk so nobody discounts a peak slot.
- Repeat every quarter.
