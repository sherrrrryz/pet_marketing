---
title: Cost per booked appointment — the dollar chain from lead to customer
domain: lead-conversion
layer: general
type: funnel-metrics-and-benchmarks
angle: cost-per-booked-appointment
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [metric-definitions.md, benchmarks.md, show-rate.md, revenue-impact.md, ../lead-tracking-crm-pipeline/lead-source-attribution.md, ../first-time-offers-and-risk-reversal/offer-math.md, ../../pet-industry-specifics/groomer-dollar-math/value-of-a-lead.md, ../../pet-industry-specifics/groomer-dollar-math/model-salon.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Cost per booked appointment

Advertising platforms report cost per lead. A business earns nothing from a lead. This file walks the cost down the funnel to the numbers that matter: what you pay for an appointment that is **booked**, one that is **kept**, and a customer who **stays**. Formal definitions are in [metric-definitions.md](metric-definitions.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## The chain

```
Cost per lead (CPL)                = spend ÷ leads
Cost per booked appointment (CPBA) = CPL ÷ booking rate
Cost per kept appointment (CPKA)   = CPBA ÷ show rate
Customer acquisition cost (CAC)    = (spend + labor + tools + discounts) ÷ kept
Cost per client                    = CAC ÷ rebook rate
```

Each step divides by a rate below 1, so the cost only goes up. The size of each jump shows where the money is being lost.

## Worked example: one month of search ads

**Inputs**

| Input | Value | Basis |
|---|---|---|
| Ad spend | $945 | Chosen so that leads come out at a round number |
| Cost per lead | $31.50 | Animals & Pets average in the 2026 LocaliQ search benchmarks ([LocaliQ](https://localiq.com/blog/search-advertising-benchmarks/)) |
| Leads not a fit | 4 of 30 | Unsourced estimate |
| Booking rate (all leads) | 50% | Middle of the 40–60% ordinary range in [benchmarks.md](benchmarks.md) |
| Show rate, first appointments | 87% | 13 kept of 15 booked; the standard assumption is 88% |
| Rebook rate (becomes a regular) | 55% | [Standard assumption](standard-assumptions.md), unsourced estimate |
| First-visit ticket | $85 | Unsourced estimate (salon full-service average) |
| Contribution per visit | $35.70 | Standard assumption: 42% of the $85 ticket, unsourced estimate |
| First-year visits for a regular | 7 | Standard assumption, including the first visit; unsourced estimate |
| Lead-handling time | 12 minutes per lead at $18/hour | Unsourced estimate |
| Call tracking | $50/month | [CallRail entry plan](https://www.callrail.com/pricing) |
| New-client discount | $10 per first visit | Illustrative |

**Step 1: cost per lead**

$945 ÷ 30 leads = **$31.50**

**Step 2: cost per qualified lead**

30 − 4 not a fit = 26 qualified. $945 ÷ 26 = **$36.35**

**Step 3: cost per booked appointment**

30 × 50% = 15 booked. $945 ÷ 15 = **$63.00**
(Check: $31.50 ÷ 0.50 = $63.00.)

**Step 4: cost per kept appointment**

15 × 87% = 13 kept. $945 ÷ 13 = **$72.69**
(Check: $63.00 ÷ 0.867 = $72.69.)

**Step 5: fully loaded CAC**

| Cost | Calculation | Amount |
|---|---|---|
| Ad spend | | $945 |
| Lead-handling labor | 30 leads × 12 min = 6 hours × $18 | $108 |
| Call tracking | | $50 |
| New-client discounts | 13 × $10 | $130 |
| **Total** | | **$1,233** |

CAC = $1,233 ÷ 13 = **$94.85** per new customer.

**Step 6: cost per client**

13 × 55% = 7.15 become regulars. $1,233 ÷ 7.15 = **$172.45** per retained client.

### The chain at a glance

| Stage | Count | Cost each | Multiple of CPL |
|---|---|---|---|
| Lead | 30 | $31.50 | 1.0× |
| Qualified lead | 26 | $36.35 | 1.2× |
| Booked appointment | 15 | $63.00 | 2.0× |
| Kept appointment (media only) | 13 | $72.69 | 2.3× |
| New customer (fully loaded CAC) | 13 | $94.85 | 3.0× |
| Retained client | 7.15 | $172.45 | 5.5× |

A "$31.50 lead" is a $172 client. The platform dashboard shows only the first row.

## Is it worth it? Payback and first-year return

**The first visit does not pay for itself.** The first ticket is $85 − $10 discount = $75, and contribution is $25.70 ($35.70 less the discount). Against a cost of $84.85 before the discount, the first visit recovers under a third. The profit is in the repeat visits, which is why the rebook rate belongs in an acquisition calculation.

**Cohort contribution in year one**

- 13 first visits × $35.70 = $464 (the discount is already counted in CAC)
- 7.15 regulars × 6 further visits × $35.70 = $1,532
- Total contribution: **$1,996**
- Total acquisition cost: $1,233
- **Return: $1,996 ÷ $1,233 = 1.6× in the first year**

**Cohort revenue in year one**: (13 + 42.9) visits × $85 = $4,752, or **5.0× the ad spend**. Revenue multiples look impressive; contribution is the figure to decide with.

**Payback**: for a retained client, $172.45 ÷ $35.70 = 4.8 visits. At seven visits a year the client repays the acquisition cost at the fifth visit, roughly seven months in.

## Break-even: the most you can pay for a lead

Expected first-year contribution per kept first appointment:

$35.70 + (55% × 6 visits × $35.70) = $35.70 + $117.81 = **$153.51**

That is the ceiling for fully loaded CAC if you want to break even inside a year. Non-media costs here are ($108 + $50 + $130) ÷ 13 = $22.15 per new customer, so the ceiling for media cost per kept appointment is $153.51 − $22.15 = $131.36. Convert back to a lead:

Break-even CPL = $131.36 × booking rate × show rate = $131.36 × 0.50 × 0.87 = **$57.14**

At $31.50 per lead this funnel has room. But the ceiling moves with your conversion rates:

| Booking rate | Show rate | Break-even CPL (first-year contribution) |
|---|---|---|
| 30% | 80% | $31.53 |
| 40% | 85% | $44.66 |
| 50% | 87% | $57.14 |
| 60% | 90% | $70.93 |
| 70% | 92% | $84.60 |

(Each cell is $131.36 × booking rate × show rate. The table holds rebook rate, ticket and costs fixed.)

A business that books 70% of leads and gets 92% of them through the door can afford to pay more than two and a half times as much per lead as one at 30% and 80%. That is how better-converting competitors outbid you in ad auctions and still profit.

## Sensitivity: cost per kept appointment at a $31.50 CPL

| | Show 80% | Show 87% | Show 92% |
|---|---|---|---|
| **Booking 30%** | $131.25 | $120.69 | $114.13 |
| **Booking 40%** | $98.44 | $90.52 | $85.60 |
| **Booking 50%** | $78.75 | $72.41 | $68.48 |
| **Booking 60%** | $65.63 | $60.34 | $57.07 |
| **Booking 70%** | $56.25 | $51.72 | $48.91 |

(Formula: $31.50 ÷ (booking rate × show rate). The $72.41 cell differs from the $72.69 above because 13 kept of 15 booked is 86.7%, not exactly 87%.)

Moving booking rate from 40% to 60% cuts the cost of a kept appointment by a third without touching the ads.

## By source

The same chain run per source is what makes attribution worth doing ([../lead-tracking-crm-pipeline/lead-source-attribution.md](../lead-tracking-crm-pipeline/lead-source-attribution.md)). Large-sample data shows why CPL alone misleads: in Liine's 2025 data, Google Ads leads booked at 54% and Meta leads at 26% ([Liine](https://liine.com/healthcare-marketing-benchmark-report)). Apply those two rates to the same $30 lead and 87% show rate:

| Source | CPL | Booking rate | CPBA | CPKA |
|---|---|---|---|---|
| Search-type lead | $30 | 54% | $55.56 | $63.86 |
| Social-type lead | $30 | 26% | $115.38 | $132.63 |

The social lead would need to cost $14.44 or less to match. Liine also reports that practices optimising Google Ads for bookings instead of calls and clicks paid $225 per booking against $442, 49% less: feeding real booking outcomes back into the ad platform changes which clicks it buys.

## Common errors

- **Using the ad platform's lead count.** It includes existing clients and junk. Use your tracker's count of new leads.
- **Ignoring unpaid leads.** Organic, map and referral leads cost no media, but handling them costs labor. Calculate a blended CAC (all acquisition cost ÷ all new customers) as well as a paid-only one.
- **Stopping at booked.** No-shows are paid for and deliver nothing.
- **Comparing CAC with first-ticket revenue.** Compare with contribution, over a stated period.
- **Counting a discount twice, or not at all.** Put it in CAC or subtract it from contribution, not both.
- **Deciding on one month.** With 30 leads, the booking rate could be 35% or 65% by chance ([fundamentals.md](fundamentals.md)). Use a quarter.

## A blank worksheet

```
A  Ad / marketing spend this period            $______
B  New leads (from tracker, non-clients)        ______
C  Booked first appointments                    ______
D  Kept first appointments                      ______
E  Rebooked (second appointment made)           ______
F  Lead-handling labor (B × min ÷ 60 × wage)   $______
G  Tools (call tracking, texting, CRM)         $______
H  New-client discounts given (D × discount)   $______

Cost per lead               = A ÷ B            $______
Cost per booked appointment = A ÷ C            $______
Cost per kept appointment   = A ÷ D            $______
Fully loaded CAC            = (A+F+G+H) ÷ D    $______
Cost per client             = (A+F+G+H) ÷ E    $______

I  Contribution per visit                      $______
J  Further visits in year one per client        ______
First-year contribution per new customer
                            = I + (E÷D × J × I) $______
Return                      = that ÷ CAC         ______ ×
```

Grooming-specific inputs for this worksheet (tickets, cycles, groomer pay models) are in Layer 2: [../../pet-industry-specifics/groomer-dollar-math/value-of-a-lead.md](../../pet-industry-specifics/groomer-dollar-math/value-of-a-lead.md) and the model files beside it.

## How a groomer makes money with this

- Fill in the worksheet for last month. If you do not know C, D or E, that is the reason to start the tracker.
- Calculate your break-even CPL and never bid above it. At break-even you keep nothing in year one, so aim for about half of it, and set a spending limit before you start.
- Run the chain per source each month and move budget toward the lowest cost per kept appointment.
- Before raising ad spend, raise booking rate: every ten points cuts the cost of a kept appointment by 14–25% in the ranges above.
- Count the rebook in every acquisition decision. At a 55% rebook rate a new customer is worth about $154 of first-year contribution; at 35% only about $111, which leaves little over the $95 it cost to win them.
