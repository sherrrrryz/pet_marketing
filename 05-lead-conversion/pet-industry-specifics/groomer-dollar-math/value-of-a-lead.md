---
title: What a grooming lead is worth
domain: lead-conversion
layer: pet-industry-specifics
type: groomer-dollar-math
angle: value-of-a-lead
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, sensitivity-table.md, ../grooming-funnel-benchmarks/by-lead-source.md, ../new-puppy-and-new-mover-triggers/lifetime-value-math.md, ../../../03-pet-marketing/paid-ads-for-groomers/_overview.md]
builds_on: [../../general/funnel-metrics-and-benchmarks/revenue-impact.md, ../../general/funnel-metrics-and-benchmarks/cost-per-booked-appointment.md, ../../general/lead-sources-and-intent/source-by-source-conversion.md]
sourcing: mixed
last_updated: 2026-12-24
---

# What a grooming lead is worth

The general idea (a lead is worth conversion rate × customer value) is in Layer 1 [funnel revenue impact](../../general/funnel-metrics-and-benchmarks/revenue-impact.md) and [cost per booked appointment](../../general/funnel-metrics-and-benchmarks/cost-per-booked-appointment.md). The grooming twist is that the customer value is mostly repeat visits, so a lead is worth far more than the first ticket suggests. Formulas and inputs are in [fundamentals.md](fundamentals.md); all model inputs are `(unsourced estimate)`.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Value per lead by business type

| | Home-based solo | Mobile, one van | Salon | 4-location chain |
|---|---|---|---|---|
| Lead-to-kept rate | 47.4% | 34.7% | 40.7% | 37.1% |
| First-visit ticket | $70 | $125 | $85 | $82 |
| Year-one revenue per new client | $343 | $738 | $366 | $308 |
| Three-year revenue per new client | $802 | $1,746 | $795 | $625 |
| **Lead value, first visit only** | $33 | $43 | $35 | $30 |
| **Lead value, year one** | $163 | $256 | $149 | $114 |
| **Lead value, three years** | $380 | $605 | $323 | $231 |
| Contribution margin used | 80% | 60% | 42% | 40% |
| **Lead value in margin, three years** | $304 | $363 | $136 | $93 |

Arithmetic for one column (salon): 0.407 × $85 = $35; 0.407 × $365.50 = $149; 0.407 × $795 = $323; $323 × 0.42 = $136.

Three things to notice:

1. **First-visit thinking undervalues a lead about ninefold.** A salon owner who thinks "that call was a $85 groom, maybe" is looking at a $35 expected value. The three-year figure is $323.
2. **Mobile leads are worth the most** even at the lowest conversion rate, because ticket, visit frequency and retention are all higher.
3. **Chain leads are worth the least per lead**, because fewer first-timers become regulars. The chain makes it up on volume, which is why consistency across locations matters more than any single call.

## Value per lead by source (salon)

Conversion and regular rates differ by source ([by lead source](../grooming-funnel-benchmarks/by-lead-source.md), all working estimates). Recomputing the salon client value for each regular rate, with T $85, V 7, k 75%:

| Source | Lead-to-kept | Regular rate | Three-year revenue per client | Three-year revenue per lead | Margin per lead (42%) |
|---|---|---|---|---|---|
| Client referral | 70% | 70% | $989 | $692 | $291 |
| Vet or trainer referral | 60% | 70% | $989 | $593 | $249 |
| Google profile call | 45% | 55% | $795 | $358 | $150 |
| Search ad or LSA | 35% | 55% | $795 | $278 | $117 |
| Instagram or Facebook DM | 25% | 55% | $795 | $199 | $83 |
| Marketplace (Thumbtack, Yelp quote) | 20% | 40% | $601 | $120 | $50 |

A referral lead is worth nearly six times a marketplace lead. That is the case for treating a "my neighbour uses you" call as the most valuable call of the day, and for the referral mechanics in other domains.

## What this lets you spend

**Rule of thumb:** pay up to the **year-one margin** per lead for a channel you want to pay back within twelve months; pay up to the **three-year margin** per lead only if you have cash, open capacity and good retention data.

| | Year-one margin per lead | Three-year margin per lead |
|---|---|---|
| Home-based solo | $130 | $304 |
| Mobile | $153 | $363 |
| Salon | $62 | $136 |
| Chain | $46 | $93 |

Year-one margin per lead is year-one lead value × margin (salon: $149 × 0.42 = $62). That is the break-even ceiling. A safer target, once you count the offer as well as the marketing, is one third of year-one margin per kept client ([trigger-offer ceiling](../new-puppy-and-new-mover-triggers/lifetime-value-math.md)).

Set against the sourced lead prices: "Animals & Pets" search leads average $31.50 ([LocaliQ 2026](https://localiq.com/blog/search-advertising-benchmarks/)) and one agency reports $17.12 per Local Services lead for mobile pet grooming ([99 Calls, Q1 2026](https://99calls.com/blog/lsa-cost-per-lead-by-industry-for-service-contractors)). At those prices:

- A salon buying search leads at $31.50 earns about $62 of year-one margin per lead, roughly 2:1, at model conversion. If its conversion were 20% instead of 41%, year-one margin per lead would be $31 and the ads would only break even in year one.
- A mobile groomer buying LSA leads at $17.12 earns about $153 of year-one margin per lead, roughly 9:1, **if the van has open slots**.

The real constraint for most groomers is not lead price. It is whether the lead gets answered and whether there is a slot.

## Value of the same lead at each stage

The further a lead gets, the more it is worth and the more it costs to lose (salon, three-year revenue):

| Stage reached | Probability of becoming a kept client | Expected value |
|---|---|---|
| Lead arrives | 40.7% | $323 |
| Reached (in conversation) | 60% × 88% = 52.8% | $420 |
| Booked | 88% | $700 |
| Kept first visit | 100% | $795 |
| Rebooked at pick-up (now very likely a regular) | — | approaching $1,376, the three-year value of a regular: $85 × 7 × (1 + 0.75 + 0.5625) |
| Left without rebooking | — | well below $795 |

Reading: a booked new client who no-shows without a follow-up is about $700 of expected three-year revenue lost, not $85. And the largest single step up in value happens at pick-up on visit one, which is why [first visit to standing appointment](../first-visit-to-standing-appointment/_overview.md) sits inside this domain.

## Special case: puppies

A puppy lead has a longer horizon and a higher regular rate if the first groom goes well. The worked version is in [new puppy lifetime value math](../new-puppy-and-new-mover-triggers/lifetime-value-math.md).

## How a groomer makes money with this

- Compute your own three-year value per lead and say it out loud to staff: "Every new caller is worth about $300 in revenue over three years." It changes how a ringing phone is treated.
- Rank your lead sources by margin per lead, not by number of leads. Put effort where the figure is highest: usually referrals and the Google profile.
- Pay for leads only while you have open slots. Year-one margin per lead is break-even; aim for about a third of it, check actual cost per lead monthly, and pause a source that goes over break-even. Ad set-up is in [03 paid ads for groomers](../../../03-pet-marketing/paid-ads-for-groomers/_overview.md).
- Treat a first-visit no-show as a $700 event (three-year revenue, not profit): call the same day, ask if the pet is all right, and rebook if so. If the pet is hurt or unwell, send them to their vet and do not offer a date.
