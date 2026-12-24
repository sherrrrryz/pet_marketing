---
title: Capacity math for lead times
domain: lead-conversion
layer: pet-industry-specifics
type: lead-times-and-next-opening-problem
angle: capacity-math
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [fundamentals.md, new-client-slot-reservation.md, cancellation-list-playbook.md, bridging-services.md, ../groomer-dollar-math/value-of-a-lead.md, ../mobile-groomer-lead-conversion/benchmarks-and-math.md, ../../../02-pet-grooming/unit-economics/revenue-per-groomer-per-day.md, ../../../03-pet-marketing/price-increases-and-communication/how-much-and-when.md]
builds_on: [../../general/waitlists-and-full-book/capacity-signals-to-raise-price.md, ../../general/waitlists-and-full-book/fundamentals.md, ../../general/objection-handling/timing-and-availability-objections.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Capacity math for lead times

Layer 1 says a persistently full book is a signal to raise prices ([capacity-signals-to-raise-price](../../general/waitlists-and-full-book/capacity-signals-to-raise-price.md)). This file gives the grooming arithmetic behind that statement and behind the other tools in this type: why a lead time settles where it does, what lost leads really cost in three different situations, and how to decide between holding slots, adding capacity and raising the price. All figures are a model with stated assumptions; replace them with your own. Salon economics in general: [revenue per groomer per day](../../../02-pet-grooming/unit-economics/revenue-per-groomer-per-day.md).

## Model salon

One groomer, 8 dogs a day, 5 days, 50 weeks: **40 slots a week, 2,000 a year**. Ticket $85. Average cycle 6 weeks (8.7 visits a year; about $740 per regular per year). The cycle is stricter than the 7 visits in the [canonical salon model](../groomer-dollar-math/model-salon.md) because this file is about filling slots; with 7 visits you need more clients for the same full book. All unsourced estimates within the ranges used across this knowledge base.

## 1. Where lead time comes from

**Regular demand per week = active clients ÷ average cycle in weeks.**

| Active clients | Regular visits due per week | Slots left for new clients, of 40 |
|---|---|---|
| 200 | 33 | 7 |
| 220 | 37 | 3 |
| 240 | 40 | 0 |
| 260 | 43 | −3 (regulars themselves are being pushed out) |

At 240 clients on a 6-week cycle this groomer is exactly full. New clients can enter only through cancellations and attrition, however long they are willing to wait.

**Lead time is a queue.** If more new leads want slots each week than slots exist, the wait grows week by week until enough leads refuse to wait. A stable three-week lead time therefore means: *each week you are losing exactly the leads you have no room for, and the ones you lose are selected by impatience — not by you.* Every tool in this type is a way of choosing instead: by fit (held slots for fast-path leads), by flexibility (short-notice list), or by willingness to pay (price).

## 2. How much does a long wait cut conversion?

No published grooming data relates wait to booking rate. Measure it: for the next 50 new leads, log the wait you offered and whether they booked and showed. A plausible shape, **for illustration only** (unsourced assumptions):

| Wait offered | Share who book and show |
|---|---|
| 0–3 days | 65% |
| 4–7 days | 55% |
| 8–14 days | 40% |
| 15–21 days | 30% |
| 22+ days | 20% |

With 6 new leads a week, a three-week wait yields about 1.8 new clients a week; a path in within a week would yield about 3.3. Whether the missing 1.5 matter depends on which of three situations you are in.

## 3. Situation A — truly full and stable

240 clients, low cancellations, steady attrition of 20% a year (48 clients, about one a week).

- You need about 1 new regular a week to stand still. If 55% of first-timers become regulars, that is about 1.8 first visits a week.
- At a three-week wait you get about 1.8 starters a week. You are *just* replacing churn, with whoever was willing to wait.
- Converting more leads would not raise revenue this year: there is nowhere to put them.

**What the lost leads cost here:** not this year's revenue, but (a) the quality of the replacements and (b) the price you could be charging. Six leads a week for about one opening is a queue long enough to support a price increase.

**Price math.** $5 on 2,000 grooms = $10,000 a year; $10 = $20,000. Break-even on $85 → $95: you can lose 1 − 85 ÷ 95 = 10.5% of visits and take in the same revenue — 25 of 240 clients — and you have the queue to replace them at the new price. Michell Evans' rule in Groomer to Groomer: when business has been overflowing for six months or more, raise prices by $5–$10 across the board rather than a dollar or two ([Groomer to Groomer](https://www.groomertogroomer.com/waiting-list-woes/)). How to announce it: [03-pet-marketing: how much and when](../../../03-pet-marketing/price-increases-and-communication/how-much-and-when.md).

**Do:** hold 1–2 new-client slots for fast-path leads ([new-client-slot-reservation](new-client-slot-reservation.md)); raise prices once the two-month test in section 6 is met, with 30–60 days' notice; keep a short list.

## 4. Situation B — full on paper, leaking in practice

The calendar shows three weeks booked, but 3 slots a week open at short notice and 2 of them stay empty.

- Real utilization: 38 of 40 = 95%. Lost: 2 × $85 × 50 = **$8,500 a year**, while new leads are being told "three weeks".
- A worked short-notice list at an 80% fill rate recovers about $5,950 of it ([cancellation-list-playbook](cancellation-list-playbook.md)) and gets one or two new leads a week in early.
- Bridging services fill what remains ([bridging-services](bridging-services.md)).

This is the most common situation and the cheapest to fix. The symptom: you tell leads you are full, and you also have gaps most weeks.

**Do:** short-notice list first, bridging second, card-on-file and reminder policy to cut the openings ([deposits and card on file](../../../02-pet-grooming/no-shows-deposits/deposits-and-card-on-file.md)).

## 5. Situation C — adding capacity

You hire a second groomer, add a day, or a groomer's book has room. Now the speed at which leads convert *is* revenue.

New groomer at 30 slots a week needs 30 × 6 = 180 regulars to be full. During the ramp the chair is, on average, half empty: 15 slots × $85 = $1,275 a week unrealized.

| New regulars added per week | Weeks to fill | Unrealized revenue during ramp |
|---|---|---|
| 1.0 (1.8 starters × 55%) — three-week wait, old script | 180 | $229,500 |
| 1.8 (3.3 starters × 55%) — path in within a week | 100 | $127,500 |
| 2.75 (5 starters × 55%) — plus bridging and faster response | 65 | $83,500 |

(The table ignores attrition during the ramp and assumes a straight-line fill, so treat it as an order of magnitude.) Moving from the first row to the second is worth about $102,000 of revenue over the ramp, before groomer pay — and this is where the absurdity shows: a salon with a half-empty new groomer is often still quoting "three weeks" because leads ask for the owner or the calendar defaults to the senior groomer's book.

**Do:** route new leads to the groomer with space (script 12 in [scripts](scripts.md)); put most of that groomer's open slots on new-client hold; push lead response speed ([speed-to-lead](../../general/speed-to-lead/fundamentals.md)).

## 6. Hold, add or raise? A decision table

Measure new-client lead time every Monday ([fundamentals](fundamentals.md)) and count leads lost to the wait.

| Lead time for a new client | Unfilled short-notice openings | Leads lost to wait | Read | Action |
|---|---|---|---|---|
| Under 7 days | Any | Few | Not a capacity problem | Work on lead volume and conversion elsewhere |
| 1–3 weeks | 2+ a week | Some | Situation B | Short-notice list, bridging, no-show policy |
| 1–3 weeks | Few | 2+ a week | Mild Situation A | Hold 1–2 slots; scripts; no price rise yet, but track the wait |
| More than 3 weeks, for two months running outside the holiday and spring rushes | Few | Many | Situation A | Announce a $5–$10 rise now, with 30–60 days' notice to existing clients; hold 2 slots; consider capacity |
| 6+ weeks, for 6+ months | Few | Most | Severe A | Larger increase (same notice) or a higher new-client price; hire a bather only if the sums below work; hire a groomer if you can find one |
| Long for one groomer, short for another | — | — | Situation C | Route by availability; holds on the open book |

Other capacity levers before hiring a groomer, from Michell Evans' list: support staff (bathers, reception) so groomers groom; limits on the size or type of new clients; minimum visit frequency for heavy coats; separate hours for cats ([Groomer to Groomer](https://www.groomertogroomer.com/waiting-list-woes/)). A bather who lets one groomer finish one more dog a day adds 250 slots a year: about $21,000 of revenue at $85. **That alone does not pay for the bather**, who costs about $25,000 a year at 25 hours a week. An owner who grooms needs about 1.2 extra dogs a day to break even, and a salon paying commission needs more ([sums](../solo-groomer-hands-busy-problem/hiring-first-help.md)).

## 7. What is a held slot worth against a pre-booked regular?

A fair worry: "If I hold a slot for a new client, a regular cannot book it." At exactly full, a held slot does not reduce dogs groomed; it changes who gets the slot. Compare the marginal clients:

- The regular displaced is the last one in — at the margin, the client who books latest, comes least often or was about to leave anyway.
- The new client admitted is the best of this week's leads, chosen by you, at today's price.

If old clients are on old prices, the difference is direct: a legacy client at $70 on an 8-week cycle is worth 6.5 × $70 = $455 a year; a new doodle at $150 on a 6-week cycle is worth $1,305. One such swap brings in $850 more a year, but a doodle takes longer, so compare revenue per hour before you count it as a gain.

## 8. One-page worksheet

1. Slots per week: ____
2. Active clients (seen in last 12 months, on a cycle): ____ ÷ average cycle weeks ____ = regular visits due per week ____
3. Slack = line 1 − line 2: ____ (zero or negative = full)
4. New leads per week: ____; lost to wait: ____
5. Short-notice openings per week: ____; filled: ____
6. Clients lost last 12 months: ____; new regulars gained: ____
7. New-client lead time today: ____ days; six months ago: ____
8. Last price increase: ____ months ago

Read: line 5 unfilled ≥ 2 → Situation B. Line 3 ≤ 0 and line 7 > 21 days for two months, outside the rushes → raise prices. Line 6 gained < lost → hold slots. Any groomer with slack while another has none → route leads.

## How a groomer makes money with this

1. Fill in the worksheet; it takes 20 minutes with your booking software's reports.
2. Decide which situation you are in. Most salons that say "we're booked for three weeks" are in B.
3. In B: short-notice list and bridging — roughly $6,000–$8,500 a year in sales for a solo groomer in this model.
4. In A, once new clients have waited more than three weeks for two months running, not counting the holiday and spring rushes: raise prices by $5–$10, with 30–60 days' notice to existing clients; $10,000–$20,000 a year in sales on 2,000 grooms, before groomer commission, with a queue to replace anyone who leaves.
5. In C: route every new lead to the open book; each extra new regular a week shortens the ramp by months.
6. Re-measure lead time every Monday and redo the worksheet quarterly.
