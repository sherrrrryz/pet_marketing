---
title: Standard assumptions — what a new client is worth
domain: lead-conversion
layer: general
type: funnel-metrics-and-benchmarks
angle: standard-assumptions
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [revenue-impact.md, ../speed-to-lead/revenue-impact.md, ../follow-up-cadences/revenue-impact.md, ../phone-call-handling/fundamentals.md, ../../pet-industry-specifics/groomer-dollar-math/fundamentals.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Standard assumptions: what a new client is worth

Worked examples in this domain use one model for a new client's first year, from [groomer dollar math](../../pet-industry-specifics/groomer-dollar-math/fundamentals.md). All inputs are `(unsourced estimate)`: illustrations, not benchmarks. Use your own numbers for any spending decision.

## The model (salon, $85 ticket)

| Line | Value | How |
|---|---|---|
| Share of first-timers who become regulars | 55% | |
| Regular's first-year visits, including the first | 7 | $595 |
| First-year revenue, **kept** client | $365.50 | $85 × (1 + 0.55 × 6) |
| First-appointment show rate | 88% | |
| First-year revenue, **booked** client | **$322** | 0.88 × $365.50 |
| First-year margin, booked client | $135 | 42% of $322 |

## Files that use a different figure on purpose

- **$350 per kept client.** The leak-diagnosis, front-desk training and testing files use the salon's own 52% rebook count from [worked examples](../funnel-leak-diagnosis/worked-examples.md): $85 + 52% × $510 = $350. The mobile and home-based examples there use their own counts too ($834 and $385).
- **First-visit revenue only.** Some booking-page examples stop at the first visit and say so.

## How the canonical inputs compare with published numbers

Checked on 2026-12-24 against [08 key numbers](../../../08-industry-data/_key-numbers.md).

| Input | Ours | Published | Verdict |
|---|---|---|---|
| Salon ticket | $85 | Advertised full groom: $65.50 small dog, $95 large dog (Dec 2026). $103.70 average on one software platform (2024, boarding and daycare mixed in) | Fits a mixed book. Mostly small dogs: use $65.50, and year one is $282. Mostly large: $95 and $409 |
| Mobile ticket | $125 | $107 per pet reported (2023); about $180 a stop at one franchise (2025) | Reasonable today, on the high side per pet. At $107, year one is $631, not $738 |
| Visits a year | 4.3 on average (55% regulars at 7, the rest at 1) | About 4 a year among owners who use a groomer (2020, weak source) | Agrees. Do not give *every* client 7 visits |
| First-visit show rate | 88% | **None published for grooming.** Hair and beauty salons report 1% to 4% no-shows | Our guess for new clients only. Count your own |
| Share who become regulars | 55% | None published | Our guess. Count your own |

## Rescaling a figure from another file

New result = old result × (your value ÷ the file's value).

Example: a file shows 4 extra clients × $322 = $1,288 a month. If your own booked client is worth $250, it is $1,288 × (250 ÷ 322) = $1,000.

## Plug in your own numbers

| Line | Input | Canonical salon default | Yours | Where to find it |
|---|---|---|---|---|
| T | Average ticket before tip | $85 | ____ | Software sales report |
| r | Share of first-timers who become regulars | 55% | ____ | Second-visit rate |
| V | First-year visits for a regular, including the first | 7 | ____ | Visit history |
| S | First-appointment show rate | 88% | ____ | Appointment export |
| A | **Year-one value, kept client** = T × [1 + r × (V − 1)] | $365.50 | ____ | |
| B | **Year-one value, booked client** = S × A | $322 | ____ | |
| m | Contribution margin | 42% | ____ | Ticket minus cost of one extra groom |
| C | **Year-one margin, booked client** = B × m | $135 | ____ | |

Use **B** for revenue illustrations and **C** as the ceiling on what to spend to win one booking. For three-year value and missed-call cost, continue in the [canonical model](../../pet-industry-specifics/groomer-dollar-math/fundamentals.md).

Year-one value per kept client by business type, from [value of a lead](../../pet-industry-specifics/groomer-dollar-math/value-of-a-lead.md): home-based $343, mobile $738, salon $366, four-location chain $308.

## Rules for using any of these

- Never add first-visit revenue to a yearly figure that already includes it.
- Say whether the unit is a lead, a booked client or a kept client.
- Revenue is not profit. Apply margin before comparing with a cost.
- If your book is full, an extra client may be worth little unless you raise price or add capacity.

## How a groomer makes money with this

- Fill in T, r, V and S from your own records this week.
- Write B and C on the front-desk scorecard so everyone knows what a booking is worth.
- Before buying a tool, ad or answering service, divide its monthly cost by C: that is how many extra bookings a month it must produce to pay back within a year.
- Recheck r and V every six months.
