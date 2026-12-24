---
title: Email and SMS Revenue Impact Estimate
domain: marketing
type: email-sms-marketing
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [metrics.md, benchmarks.md, examples.md, core-automated-flows.md, sms-strategy.md, ../customer-lifetime-value-unit-economics/clv-calculation.md, ../customer-lifetime-value-unit-economics/contribution-margin.md, ../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md, ../marketing-budgeting-planning/roi-and-payback-rules.md, ../growth-strategy-frameworks/growth-levers-equation.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Revenue Impact Estimate

This file is a **model**, not a measurement. Every input is a hypothetical or an unsourced estimate; replace each with your own number. Three rules keep it honest:

- **One visit is counted once**, in one lever only.
- **The result is contribution, not revenue.** Contribution is what is left of the ticket after the groomer's pay, supplies and the card fee.
- **Added grooms need a free slot.** See [the capacity check](#the-capacity-check).

An earlier version showed $28,690 of revenue. It counted new clients in two levers, treated every refilled slot as new money and reported the total before groomer pay. The corrected base case is $17,725 of revenue and $6,959 of contribution.

## Baseline (hypothetical salon)

| Input | Value |
|---|---|
| Active clients | 600, of which 180 are new each year |
| Average ticket | $85 |
| Average visits per client per year | 6.5 |
| Annual grooming revenue | 600 x 6.5 x $85 = **$331,500** |
| Contribution per added groom | **$33.89**: $85 minus $45.75 groomer pay (50% commission plus payroll tax), $3.00 supplies, $2.36 card fee ([working](../customer-lifetime-value-unit-economics/contribution-margin.md)) |
| Contribution per $12 add-on | **$4.23**: $12 minus $6.46 pay, $0.31 card fee, $1.00 supplies (supplies unsourced) |
| Cancellations/no-shows per week | 5 |
| SMS marketing consent | 65% |

If your groomers are paid by the hour and would be on the clock anyway, an added groom keeps about $80 of the $85. If you groom alone you also keep about $80, but it costs you 1.5 to 2 hours of work.

## Lever 1: Rebook prompt (frequency), established clients only

- 40% of clients leave without a next appointment: 240 clients. About 30% of the list is new this year and belongs to Lever 3, which leaves 168.
- Without a prompt they drift from a 6-week to an 8-9 week rhythm, losing 1.5-2 visits a year.
- Text reaches 65% of them; half return to cycle and each gains 1.3 visits: 168 x 65% x 50% x 1.3 = 71 visits.
- Email reaches the other 59 at a lower rate (20%): 59 x 20% x 1.3 = 15 visits.
- **86 visits x $85 = $7,310 a year. Contribution $2,915.**

## Lever 2: Openings list (capacity recovery)

- 5 cancelled slots a week; baseline refill 1; with an openings list, 3. That is 100 extra filled slots over 50 weeks.
- Many takers are regulars who come today instead of in ten days. Their later visit disappears, so assume half the refills are new visits.
- **50 net visits x $85 = $4,250 a year. Contribution $1,695.**
- If you have a waitlist, the later slot is resold too and close to all 100 count: $3,389.

## Lever 3: Welcome flow (retention of new clients)

- 180 new clients a year; first-to-second visit conversion rises from 50% to 60%: 18 more retained clients.
- Each makes about 5 more visits in their first 12 months. New clients arrive all year, so only about half of those visits land in the first calendar year: 18 x 2.5 = 45.
- **45 visits x $85 = $3,825 in calendar year one. Contribution $1,525.** The rest arrives in year two.

## Lever 4: Add-on messages (ticket)

- 3,900 visits a year. Pre-visit add-on texts and newsletter education lift add-on attach by 5 points at a $12 average add-on: 195 add-ons.
- **195 x $12 = $2,340 a year. Contribution $825.**

## Lever 5: Price-change and demand-shaping communication (pricing)

Counted at zero, because the price does the work and the message only announces it. A $5 increase across 3,900 visits is $19,500 of revenue before any client loss. A salon paying 50% commission on the new price keeps about 44% of it, roughly $8,600; a solo owner keeps about 97%. See [../offers-pricing-psychology/price-increase-playbook.md](../offers-pricing-psychology/price-increase-playbook.md).

## Not counted here (owned by other types)

- No-show reduction from reminders: [../booking-funnel/reminders-and-confirmations.md](../booking-funnel/reminders-and-confirmations.md).
- Win-back revenue. A client past twice their interval belongs to that model, never to Lever 1: [../lapsed-customer-reactivation/](../lapsed-customer-reactivation/win-back-sequences.md).
- Newsletter and seasonal campaigns. Their bookings are mostly visits Levers 1 to 3 already count, or the same visit moved earlier. Adding campaign "attributed revenue" to this total counts it twice.
- Reviews and referrals triggered by messages: [../reviews-reputation/](../reviews-reputation/review-request-system.md), [../referrals-word-of-mouth/](../referrals-word-of-mouth/referral-program-design.md).

The same rule applies across folders. This model, [rebooking](../retention-loyalty-memberships/rebooking-systems.md), [win-back](../lapsed-customer-reactivation/win-back-sequences.md) and the [pet-marketing reminder model](../../03-pet-marketing/reminders-email-sms-winback/revenue-impact.md) describe many of the same visits. Pick one; do not add them.

## Total and cost

| Lever | Added visits | Revenue | Contribution |
|---|---|---|---|
| Rebook prompt | 86 | $7,310 | $2,915 |
| Openings list | 50 | $4,250 | $1,695 |
| Welcome flow | 45 | $3,825 | $1,525 |
| Add-on messages | none | $2,340 | $825 |
| **Total** | **181** | **$17,725** (5.3% of baseline) | **$6,959** (rounded) |

| Cost | Annual |
|---|---|
| Email tool + SMS volume beyond booking-software allowance (about $60/month) | $720 |
| 10DLC, year one: $19.50 plus 12 x $1.50 ([fees](deliverability-and-10dlc.md)) | about $40 |
| Owner/staff time: 3 hours a month at $40 | $1,440 |
| **Total** | **$2,200** |

**What the owner keeps: about $4,760 a year**, or $3.16 of contribution per $1 of cost. Rent and other fixed costs are not deducted, because these visits do not add to them.

## The capacity check

The model adds 181 grooms a year. Fifty use slots that were cancelled. The other 131, about 2.6 a week, need chairs that are free today.

- **Slack capacity:** the full estimate applies.
- **Full with a waitlist:** Levers 1 and 3 only change who sits in the chair, so count them at zero. Lever 2 rises to $3,389 and Lever 4 still works: about $4,210 of contribution, or $2,010 after costs. The bigger prize is price (Lever 5).
- See [../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md](../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md).

## Sensitivity (low / base / high)

| Lever | Low | Base | High |
|---|---|---|---|
| Rebook prompt (visits) | 40 | 86 | 140 |
| Openings (net visits) | 25 | 50 | 75 |
| Welcome flow (points of lift → visits) | 5 → 23 | 10 → 45 | 15 → 68 |
| Add-ons (points of attach → add-ons) | 2 → 78 | 5 → 195 | 8 → 312 |
| Revenue | $8,416 | $17,725 | $27,799 |
| Contribution | $3,312 | $6,959 | $10,911 |
| **After $2,200 of cost** | **$1,112** | **$4,759** | **$8,711** |

The low case barely pays for the staff time. The largest uncertainty is the rebook lever: regulars who would have booked anyway are not gains. Measure with on-cycle rate or a holdout ([metrics.md](metrics.md)).

## Scaling the model to other business types (hypothetical)

Added visits are scaled by client count from the salon's 181; add-ons are left out except for the four locations.

| Business | Active clients | Ticket | Added visits | Revenue | What is left |
|---|---|---|---|---|---|
| Home-based solo | 130 | $75 | 39 | $2,925 | About $2,730 before paying yourself for roughly 59 hours of grooming |
| Mobile, one van | 250 | $110 | 75 | $8,250 | About $7,000 before your own pay (after supplies, card fee and 12 miles a stop at 76 cents); about $3,100 if you value your time at $35 an hour |
| Salon | 600 | $85 | 181 | $17,725 | $6,959 contribution |
| Four locations | 2,400 | $85 | 724 | $70,900 | About $27,800 contribution, before a marketing manager's pay |

All rows are before messaging costs. A solo groomer who is already full gains nothing from added visits and should use messages for price and add-ons.

## Value of the list itself

Dividing the base-case total by 390 consented clients gives about $45 of revenue, or **$18 of contribution, per consented client per year**. It is a rough average, since email carries part of the result. It still beats the ten seconds it takes to ask for the checkbox, and it is what an avoidable opt-out costs each year.

## Payback

Setup takes roughly 10-15 hours once ([playbook.md](playbook.md)), about $480 of time at $40 an hour. At full run rate the base case brings in $580 of contribution a month against $183 of running cost, so setup is recovered in about six weeks. Lists and flows take time to build, so expect three to six months in practice (unsourced estimate). Rules for comparing channels: [../marketing-budgeting-planning/roi-and-payback-rules.md](../marketing-budgeting-planning/roi-and-payback-rules.md).

## How a groomer makes money with this

- Put your own five inputs (clients, ticket, visits per year, % leaving without rebooking, cancellations per week) into the lever formulas; it takes ten minutes and tells you which flow to build first.
- Use your own contribution per groom, not the ticket. At 50% commission an $85 groom adds about $34.
- If cancellations are frequent, start with the openings list. Count a refill as new money only if the client would not have come within the next two weeks.
- If the book is full, skip straight to the capacity check and use messaging to execute a price increase and add-on attach.
- Protect the asset: an opt-out costs about $18 of contribution a year, every year the client stays.
