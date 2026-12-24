---
title: Offer matching — which segment gets which offer, and who gets no offer
domain: ai
type: ai-personalization-and-segmentation
angle: offer-matching
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [_overview.md, rfm-and-behavioral-segments.md, personalization-tokens-vs-generated-copy.md, metrics-and-revenue-impact.md, ../../ai-x-pet-marketing/ai-upsell-and-add-on-recommendations/_overview.md, ../../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md, ../../../03-pet-marketing/grooming-offers/discount-discipline.md, ../../../03-pet-marketing/grooming-offers/offer-math.md, ../../../02-pet-grooming/add-ons-upsells/add-on-catalog-with-margins.md, ../../../01-marketing/lapsed-customer-reactivation/win-back-offers.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Offer matching

Segmentation makes money in one of two ways: it gets a message to someone who would not otherwise have booked, or it stops you giving a discount to someone who would have booked anyway. In a grooming shop the second is usually the larger number, because most of the list is regulars.

Offer matching is the rule set that decides, for each segment, what you offer, through which channel, and when. AI helps in three places: building the first matrix, drafting the copy per cell, and reviewing results. It does not know your margins or your capacity, so you supply those.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The cost of the blanket promo

Assumptions for a 3-groomer salon (unsourced estimates): 650 active clients, $75 average ticket, a slow second week of January, a "15% off any groom this week" text to the whole list.

| | Blanket 15% off | Matched |
|---|---|---|
| Sent to | 650 | 140 (Stretchers + Lapsing, opted in, no future booking) |
| Bookings from the send | 60 | 24 |
| Of which would have booked anyway | 40 (regulars moving a visit forward) | 4 |
| Truly extra grooms | 20 | 20 |
| Discount given | 60 x $11.25 = $675 | Stretchers got a no-discount "coat check" message; 9 Lapsing clients redeemed $10 off = $90 |
| Extra revenue net of discount | 20 x $75 - $675 = $825 | 20 x $75 - $90 = $1,410 |

Same extra grooms, $585 more revenue (about half of it the owner's after commission), and the regulars did not learn that waiting produces a coupon. The "would have booked anyway" share is the assumption that drives the result; measure it with a holdout as described in [metrics-and-revenue-impact.md](metrics-and-revenue-impact.md). Background on why discounting regulars erodes price is in [discount-discipline.md](../../../03-pet-marketing/grooming-offers/discount-discipline.md).

## The offer ladder

Work down this list and stop at the first rung that is likely to work for the segment. Money off is the last rung, not the first.

| Rung | Offer type | Cost to you | Example |
|---|---|---|---|
| 1 | Relevance only | $0 | "Bella is at 7 weeks; doodle coats start to mat around now. I have Thursday 10:00. Any health change or bite since last visit? We'll confirm once you reply" |
| 2 | Access | $0 | First pick of December Saturdays; a held standing slot |
| 3 | Convenience | Small | Same-day sibling slot; pickup window; text-to-book |
| 4 | Added value | Product cost | Free nail grind ($3 of labor), blueberry facial, bandana |
| 5 | Add-on trial | Reduced margin on the add-on | $10 teeth brushing at $5, first time only |
| 6 | Conditional money off | Margin | $10 off if booked within 7 days, lapsed clients only |
| 7 | Open discount | Margin plus price anchoring | Avoid |

## The matrix

Segments are defined in [rfm-and-behavioral-segments.md](rfm-and-behavioral-segments.md). Every SMS and email here is marketing: send it only to clients opted in for that channel with no opt-out or open complaint on the day, texts 10am-7pm Monday to Saturday, no legal holidays, with your business name and "Reply STOP to opt out". Any message that names a time also asks "Any health change or bite since last visit?", and nothing is booked until a person has read the answer. Timing is expressed in cycle ratio (days since last visit divided by the pet's usual interval).

| Segment | Goal | Offer (rung) | Channel | Timing | Never send |
|---|---|---|---|---|---|
| Regulars | Protect and raise ticket | Standing slot, holiday early access (2); add-on trial matched to coat (5) | In person at checkout; SMS for access | Access offers 6 to 8 weeks before peak | Any base-price discount |
| High-ticket regulars | Keep, earn referrals | Personal thank-you, referral credit, membership invite (2) | Hand-written card or personal text | Twice a year | Mass promos |
| Stretchers | Shorten the cycle | Coat-condition reason plus a specific open slot (1) | SMS | As soon as they pass ratio 1.3 (the routine reminder at about 0.85 should prevent most of these) | Discount: most are late, not put off by the price |
| New, not returned | Second visit | Photo of the first groom plus "next visit by [date] keeps this length" (1); small added value (4) | SMS, then email | Day 2 (photo), ratio 0.7, ratio 1.0 | "We miss you" at week 3 |
| Occasional | One or two more visits a year | Seasonal: de-shed in spring, holiday tidy, summer cut (1, 4) | Email, SMS near season | 3 weeks before season | Monthly rebook nags |
| Lapsing | Win back | Step 1: reason and slot (1). Step 2, 10 days later: $10 off or free add-on, 7-day expiry (6 or 4) | SMS then email | Ratio 2.0, then 2.3 | The step 2 offer before step 1 |
| Lost | Last attempt, then clean list | One message: "Still grooming with us? Reply YES to stay on the list" (1) | Email preferred (cheap) | Once per client; check for new names quarterly | Repeated SMS promos |
| `discount_only` flag | Wean | Added value in place of money off (4); prepaid bundle | SMS | At normal cycle | Between-visit coupons |
| `flexible_day` flag | Fill cancellations | "Opening tomorrow 1:00, first YES gets it" (2); ask about any change in health, or any bite, before confirming | SMS | Same day | Anything if `no_show_risk` is also yes |
| `no_show_risk` flag | Protect capacity | Deposit link with booking; no incentives | SMS | At booking | Last-minute fill offers |
| `multi_pet` flag | Raise ticket per stop | Same-day second pet at a small bundle price (5 or 6), only if the second pet is not already a regular | SMS | With the rebook nudge | Separate messages per pet |

Add-on selection per pet (which add-on for which coat) belongs to [ai-upsell-and-add-on-recommendations](../../ai-x-pet-marketing/ai-upsell-and-add-on-recommendations/_overview.md); win-back sequence design is in [ai-rebooking-and-winback](../../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md).

## Break-even check for any incentive

Before a discount goes in the matrix, run one line of arithmetic:

`break-even incremental share = discount / (ticket - variable cost)`

With a $75 ticket, about $43 of variable cost when the groomer is on 45% commission, counting payroll tax, supplies and card fee (unsourced estimate; use your own from [unit-economics](../../../02-pet-grooming/unit-economics/)), and a $10 discount: 10 / 32 = 31%. More than 31% of redeemers must be clients who would not have come otherwise, or the offer loses money. For Lapsing clients that bar is easy to clear. For Regulars it is nearly impossible, which is the whole argument for the matrix.

If the shop is fully booked, the formula changes: an extra groom displaces another, so the only offers worth sending are those that raise ticket or swap a low-value slot for a high-value one. See [by-business-type.md](by-business-type.md).

## Prompt: build your own matrix

```
I run a [3-groomer dog grooming salon / mobile van / home salon].
Average ticket $[75]. Variable cost per groom about $[43].
Capacity: [467] grooms a month, currently [85]% full; slow days
are [Tuesday, Wednesday].
Add-ons and prices: [list]. Policies: [deposit, cancellation].

Here is my segment table (client count, 12-month revenue, average
ticket per segment): [paste].

Build an offer matrix with one row per segment: goal, offer,
channel, timing, and what never to send. Rules:
- Prefer offers that cost nothing: relevance, access, convenience.
- No base-price discount for Regulars or High-ticket regulars.
- For every offer with a cost, show the break-even incremental
  share using discount / (ticket - variable cost).
- Skip any segment with fewer than 25 clients and say so.
- Any message that names a time asks "Any health change or bite
  since last visit?" and says we confirm once they reply.
- Texts go only to clients who agreed to marketing texts, with the
  business name and "Reply STOP to opt out".
- Flag every number you assumed rather than calculated.
```

Then ask: "Which two rows would you cut if I only have 30 minutes a month?" The answer is usually the right place to start.

## Prompt: review last month's offers

```
Here are last month's sends: segment, number sent, number in the
holdout group, bookings within 14 days in each group, discount
redeemed. Calculate incremental bookings (sent rate minus holdout
rate, times number sent), net revenue after discounts, and tell me
which offers to keep, change or stop. Where a group is under 30
people, say the result is not reliable instead of drawing a
conclusion.
```

## Timing beats copy

Most of the lift comes from when the message arrives relative to the pet's own cycle, not from the wording. A reminder at ratio 0.85 with a real slot and the health question ("Thursday 10:00 or Saturday 2:00? Any health change or bite since last visit?") outperforms a clever message at ratio 1.6 (unsourced estimate from practice, not a study). If your software can only trigger on fixed days since last visit, set two rules: one for 6-week coats at day 35 and one for 10 to 12-week coats at day 63, both limited to opted-in clients with no future booking. That alone captures most of the benefit of cycle-based timing.

## How a groomer makes money with this

1. Write the matrix once, on one page. Start with four rows: Regulars, New-not-returned, Stretchers, Lapsing.
2. Remove Regulars from every discount send from now on. On a 650-client list this typically keeps several hundred dollars per promo.
3. Give Stretchers a reason and a specific slot, not a coupon.
4. Run Lapsing as two steps, with money only in step 2, and expire it in 7 days.
5. Apply the break-even line to every incentive before it goes out. For regular clients, all credits, bundles and discounts added together stay at 5% at most with commission groomers, or 10% for an owner who grooms and has empty slots.
6. Hold back 10 to 20% of each segment as a no-message group so you can see what the offer truly added.
