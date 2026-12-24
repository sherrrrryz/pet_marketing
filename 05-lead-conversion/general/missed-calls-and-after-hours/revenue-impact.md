---
title: Missed calls and after hours — revenue impact
domain: lead-conversion
layer: general
type: missed-calls-and-after-hours
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [missed-call-data.md, fundamentals.md, answering-services-and-ai.md, ../speed-to-lead/revenue-impact.md, ../funnel-metrics-and-benchmarks/revenue-impact.md, ../../pet-industry-specifics/groomer-dollar-math/cost-of-a-missed-call.md, ../../pet-industry-specifics/groomer-dollar-math/sensitivity-table.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Missed calls and after hours — revenue impact

Vendor sites offer dramatic figures for what missed calls cost ("$126,000 a year") that have no traceable source ([missed-call data](missed-call-data.md)). This file builds the number from a call log and stated assumptions, then costs each fix. Behavior rates come from the measured sources where they exist; business figures (tickets, booking rates, call counts) are **unsourced estimates** to be replaced with your own. The grooming-specific version with separate salon, mobile and home-based models is the Layer 2 file [cost of a missed call](../../pet-industry-specifics/groomer-dollar-math/cost-of-a-missed-call.md).

## Step 1 — What one missed new-lead call is worth

```
Value of a missed new-lead call
  = chance the caller is NOT recovered
  × chance they would have booked if reached
  × expected first-year value of a booked new client
```

| Input | Base value | Basis |
|---|---|---|
| Not recovered with no system | 70% | About 15% leave a voicemail ([Quo](https://www.quo.com/blog/why-callers-dont-leave-voicemail/)), about 18% of first-time callers call again ([Quo](https://www.quo.com/blog/business-call-answer-rate/)), and some are called back; allowing for overlap, roughly 30% end up in a conversation (estimate) |
| Would have booked if reached | 60% | Unsourced estimate for new-client calls to an appointment business |
| Expected first-year revenue of a booked new client | $322 | 0.88 show × $85 × (1 + 0.55 × 6 more visits). Unsourced; [standard assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md) |

Value = 0.70 × 0.60 × $322 ≈ **$135 per missed new-lead call** in expected first-year revenue, of which about **$31** is first-visit revenue (0.70 × 0.60 × 0.88 × $85). (This $135 is revenue per missed call. By coincidence it equals the margin per booked client used elsewhere.)

A mobile operator ($701 per booked client, from the [mobile model](../../pet-industry-specifics/groomer-dollar-math/model-mobile.md)): 0.70 × 0.60 × $701 ≈ $294 per missed new-lead call.

## Step 2 — How many you miss

From the audit in [fundamentals](fundamentals.md). Example two-groomer salon:

| | Per week |
|---|---|
| Inbound calls in open hours | 52 |
| Answered live (60%) | 31 |
| Missed | 21 |
| …of which spam or existing clients | 9 |
| …unknown numbers, treated as new leads | 12 |
| After-hours calls from unknown numbers | 3 |
| **Missed new-lead calls** | **15** |

The 60% live-answer rate is close to platform data for small businesses (53% answered live across 38.9 million calls, [Quo](https://www.quo.com/blog/business-call-answer-rate/)).

## Step 3 — The annual cost

15 calls × $135 = **$2,025 a week**, about **$105,000 a year** in expected first-year revenue not captured; in first-visit revenue alone, 15 × $31 × 52 ≈ $24,000.

Read that with care:

- It is revenue, not profit. At a 42% margin it is about $44,000.
- It assumes capacity to serve the extra clients. Fifteen missed calls a week at these rates is about 6 lost bookings a week; a salon already booked three weeks out could not seat them all, and for that salon the real loss is smaller and the right response includes a waitlist and a price review ([waitlists and full book](../waitlists-and-full-book/_overview.md)).
- "Unknown number" overstates new leads; some are existing clients on a new phone, wrong numbers or sales calls. If only two-thirds are real leads, scale the result by two-thirds.

The point of the figure is the order of magnitude: for a business with open capacity, missed calls are usually worth tens of thousands of dollars a year, which justifies hours of setup and a modest monthly cost, and should be verified against your own log.

## Step 4 — What each fix recovers

Recovery rates for the fixes are estimates; no independent measurement exists ([missed-call data](missed-call-data.md)). Base case: 15 missed new-lead calls a week, 30% recovered with no system.

| Fix | Assumed total recovery | Extra conversations / week | Extra bookings / week (60%) | Expected first-year revenue / year | Monthly cost |
|---|---|---|---|---|---|
| None | 30% | — | — | — | $0 |
| New voicemail greeting + same-day call-back of every unknown number | 50% | 3.0 | 1.8 | $30,100 | Staff time, about 20 min a day |
| Above + missed-call text-back | 60% | 4.5 | 2.7 | $45,200 | $0–$50 |
| Above + phone backup at the two worst hours (fewer misses in the first place) | 70% equivalent | 6.0 | 3.6 | $60,300 | $0 |
| Above + AI receptionist or answering service for remaining overflow and after hours | 80% equivalent | 7.5 | 4.5 | $75,300 | About $50–$250 ([prices](answering-services-and-ai.md)) |

Arithmetic for the first row: 15 × (50% − 30%) = 3.0 conversations × 60% = 1.8 bookings × 52 × $322 = $30,139.

Two readings:

1. **The free steps do most of the work.** Going from 30% to 60% recovery costs almost nothing.
2. **Paid answering is judged on the margin.** Its gain here is the last row minus the one above: about 0.9 bookings a week, roughly $15,100 a year in expected first-year revenue ($6,300 in margin), against $600–$3,000 a year in fees. Still worthwhile at this call volume; at a quarter of it, only the cheapest plans pay.

## Sensitivity

Expected first-year revenue recovered per year from moving recovery from 30% to 60%, by weekly missed new-lead calls and booking rate once reached (value per booked client $322):

| Missed new-lead calls / week | 40% book | 60% book | 75% book |
|---|---|---|---|
| 3 | $6,000 | $9,000 | $11,300 |
| 8 | $16,100 | $24,100 | $30,100 |
| 15 | $30,100 | $45,200 | $56,500 |
| 30 | $60,300 | $90,400 | $113,000 |

Formula: calls × 0.30 × booking rate × 52 × $322. For a different client value, scale in proportion (for example × 0.23 for first-visit revenue only; × 2.18 for the $701 mobile value).

## Paid leads: the extra loss

If the missed call came from paid advertising, add what the lead cost. With Local Services Ads, a business-hours call unanswered for more than 20 seconds is itself billable ([Google](https://support.google.com/localservices/answer/7195435?hl=en)). At, say, $17–$50 a lead (the low end is one vendor's figure for mobile pet grooming, [99 Calls, Q1 2026](https://99calls.com/blog/lsa-cost-per-lead-by-industry-for-service-contractors); the range is otherwise an unsourced estimate), four missed paid calls a week is $3,500–$10,400 a year paid for nothing, before counting the lost bookings.

## Your own number in five lines

1. Missed calls from unknown numbers last week (open hours + after hours): ____
2. Share you believe are real new leads: ____%
3. Share currently recovered (voicemail returned, called again, called back): ____%
4. Booking rate when you do speak to a new caller: ____%
5. Expected first-year value of a booked new client: $____

Annual cost = (1) × (2) × [1 − (3)] × (4) × (5) × 52.

Example: 8 × 75% × (1 − 0.35) × 55% × $322 × 52 = about $35,900.

## Overlap with other estimates

Do not add this figure to the [speed-to-lead estimate](../speed-to-lead/revenue-impact.md) without care: that file covers message leads and this one covers calls, so the lead pools are separate, but both draw on the same spare capacity. The combined gain is capped by the appointments you can actually deliver.

## How a groomer makes money with this

- Fill in the five lines from a real week's call log. If the result is over about $10,000 a year, treat missed calls as the top conversion project.
- Do the free fixes first, in order: voicemail greeting, same-day call-back rule, missed-call text-back, phone backup at the worst two hours.
- After four weeks, re-count recovery. Buy an AI receptionist or answering plan only if enough missed new-lead calls remain that the margin on them, not the revenue, covers the fee. Recheck after two months and cancel if it does not.
- If you are fully booked, use the same data differently: a steady stream of new callers you cannot seat is evidence for a waitlist and a price increase, not for more answering capacity.
