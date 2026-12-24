---
title: Dollar math for a grooming lead — formulas and assumptions
domain: lead-conversion
layer: pet-industry-specifics
type: groomer-dollar-math
angle: fundamentals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [value-of-a-lead.md, sensitivity-table.md, capacity-constrained-conversion.md, ../../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md, ../grooming-funnel-benchmarks/fundamentals.md, ../../../01-marketing/customer-lifetime-value-unit-economics/clv-calculation.md, ../../../01-marketing/customer-lifetime-value-unit-economics/contribution-margin.md, ../../../02-pet-grooming/recurring-revenue-programs/standing-appointments.md]
builds_on: [../../general/funnel-metrics-and-benchmarks/revenue-impact.md, ../../general/funnel-metrics-and-benchmarks/metric-definitions.md, ../../general/speed-to-lead/revenue-impact.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Formulas and assumptions

Layer 1 gives the general form: leads × conversion × value ([funnel revenue impact](../../general/funnel-metrics-and-benchmarks/revenue-impact.md), [speed-to-lead revenue impact](../../general/speed-to-lead/revenue-impact.md)). General lifetime-value method is in [01 CLV calculation](../../../01-marketing/customer-lifetime-value-unit-economics/clv-calculation.md). This file fixes the grooming version used by every model in this folder so that the four are comparable. All default inputs are `(unsourced estimate)`.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## The inputs

| Symbol | Input | How to get yours |
|---|---|---|
| L | New-client leads per month, split into phone and digital (text, DM, form, online booking) | Four-week tally |
| A | Share of new-client calls answered live | Call log |
| R | Share of missed new-client calls later reached (callback or text-back) | Call log |
| D | Share of digital leads you get into a two-way exchange | Inbox sample |
| B | Book rate: reached leads who book a first appointment | Tally |
| S | Show rate for first appointments | Appointment export |
| T | Average ticket, including add-ons, before tip | Software report |
| r | Regular rate: share of first-timers who settle into a cycle | Second-visit rate from the export, as a proxy |
| V | Visits per year for a regular | Export |
| k | Annual retention of regulars | Export; if unknown use 75–80% |
| m | Contribution margin on a groom | See below |
| n | Share of all inbound calls that are new-client inquiries | One-week tally |

Measurement methods are in [measuring in grooming software](../grooming-funnel-benchmarks/measuring-in-grooming-software.md).

## The formulas

**Funnel**

- Reached = phone × A + phone × (1 − A) × R + digital × D
- Booked = Reached × B
- Kept = Booked × S
- Lead-to-kept rate = Kept ÷ L

**Value of a new client, three horizons**

- First visit = T
- Year one = T × [1 + r × (V − 1)]
  A non-regular is worth one visit. A regular is worth V visits in the first twelve months.
- Three years = Year one + r × T × V × (k + k²)
  Regulars who are retained keep paying in years two and three.

Why stop at three years: dogs live longer, but owners move, groomers change jobs and prices change. Three years is long enough to show the recurring value and short enough to be believable. Why no discounting: at these horizons it changes the answer by a few percent, less than the error in any input.

**Value of a lead** = Lead-to-kept rate × value of a new client (at the horizon you choose).

**Cost of a missed new-client call** = (1 − R) × B × S × value of a new client.
The caller you never reach would otherwise have booked at rate B and shown at rate S.

**Cost of any missed call** = n × cost of a missed new-client call.
This ignores the smaller cost of annoying an existing client.

**Gain from +10 points of lead-to-kept** = L × 0.10 × value of a new client, per month.

## Worked once, with the salon inputs

Inputs: 60 phone leads and 30 digital; A 65%, R 30%, D 80%, B 60%, S 88%; T $85, r 55%, V 7, k 75%.

- Reached = 60 × 0.65 + 60 × 0.35 × 0.30 + 30 × 0.80 = 39 + 6.3 + 24 = 69.3
- Booked = 69.3 × 0.60 = 41.6; Kept = 41.6 × 0.88 = 36.6; lead-to-kept = 36.6 ÷ 90 = 40.7%
- Year one = $85 × (1 + 0.55 × 6) = $85 × 4.3 = $365.50
- Years two and three = 0.55 × $85 × 7 × (0.75 + 0.5625) = $327.25 × 1.3125 = $429.52
- Three years = $365.50 + $429.52 = **$795**
- Value of a lead = 0.407 × $795 = **$323**
- Missed new-client call = 0.70 × 0.60 × 0.88 × $795 = **$294**
- +10 points = 90 × 0.10 × $795 = $7,155 per month of leads

## Revenue is not profit

Use contribution margin when deciding what to spend. Contribution margin on a groom is the ticket minus what it costs to do that one extra groom:

| Business | Variable costs per groom `(unsourced estimate)` | Margin m used |
|---|---|---|
| Salon or chain with commissioned or hourly groomers | Groomer pay about 50% of ticket, supplies and card fees about 8% | 42% salon, 40% chain |
| Mobile owner-operator | Fuel, supplies, card fees, van wear about 40%; owner's own time not deducted | 60% |
| Home-based owner-operator | Supplies, utilities, card fees about 20%; owner's own time not deducted | 80% |

For owner-operators the margin looks high because their labour is the profit. That is the right figure when the question is "should I pay $30 to get this client", provided there is an empty slot to put the dog in. Method: [01 contribution margin](../../../01-marketing/customer-lifetime-value-unit-economics/contribution-margin.md). Grooming cost structure and contribution per dog are worked out properly in [02 break-even and contribution margin](../../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md); use your figure from there in place of these defaults.

## Reconciliation with 02-pet-grooming unit economics

The P&L models in [02 unit economics](../../../02-pet-grooming/unit-economics/_overview.md) and the lead models here were built separately. Both rest on `(unsourced estimate)` inputs. This is how they line up.

| | Salon: 02 / here | Van: 02 / here | Home: 02 / here |
|---|---|---|---|
| Ticket | $80 / $85 | $125 / $125 | $75 / $70 |
| Grooms a year | 4,320 / 4,680 | 1,200 / 1,300 | 1,150 / 1,040 |
| Contribution margin | 43% / 42% | 87% / 60% | 94% / 80% |
| Contribution per groom | $34.47 / $35.70 | $108.83 / $75.00 | $70.22 / $56.00 |

**Volume.** 02 allows for holidays: 240 working days for the salon and van, 230 for home. This folder uses 260. On 02's calendar, salon and van capacity here is 8% lower, so the book fills sooner. The home difference goes the other way because 02 assumes 5 dogs a day and this folder 4.

**Salon margin: no conflict.** Groomer pay of 50% here equals 02's 45% commission plus 12% payroll burden (45% × 1.12 = 50.4%).

**Van and home margins: a real difference.** 02 deducts only what one more dog costs: supplies, card fee, and for the van fuel and mileage. The 60% and 80% used here also absorb some costs that do not change with one more dog. They sit close to 02's *all-in* net to the owner, 65% for the van and 82% for home.

| Year-one margin per kept new client | Used here | With 02's margin | With 02's margin, after paying the owner a groomer's wage (50.4% of ticket) |
|---|---|---|---|
| Salon | $154 | $158 | Already deducted |
| Van | $443 | $642 | $271 |
| Home-based | $274 | $321 | $148 |

**Which to use**

- *Should I pay to fill an empty slot this month?* Use 02's contribution margin. The van is paid for whether or not the slot fills.
- *How much should I budget for leads all year?* Keep the lower margins here. They leave a cushion for fixed costs.
- *Is my own time worth it?* Use the last column. It is the honest ceiling for an owner who could be paid to groom elsewhere.

No figure in this folder has been changed. Revenue values ($365.50, $737.50, $343 in year one) do not depend on margin. If your ticket is $80 and not $85, multiply salon values by 80 ÷ 85 = 0.94. Once the book is full, neither margin applies to surplus leads: see [capacity-constrained conversion](capacity-constrained-conversion.md).

## The capacity caveat

The formulas assume you can serve every client you win. Often you cannot.

- A solo groomer doing 4 dogs a day, 5 days a week, has about 86 grooms a month. Regulars at 7 visits a year use 0.58 grooms a month each, so the book is full at about 148 regular dogs.
- At 80% retention that book loses about 30 regulars a year, 2.5 a month. Any leads beyond what replaces those do not add revenue at the current price; they add the *option* to raise price, choose better-fit dogs, or add capacity.

So the value of a lead falls into three cases:

| Your book | What an extra converted lead is worth |
|---|---|
| Has open slots most weeks | Full model value |
| Full, with turnover | Full value up to the replacement rate; beyond it, the value is in trading up (higher price, better fit, tighter route) |
| Full, with a waitlist | Little, unless you raise price or add a groomer; see [capacity signals to raise price](../../general/waitlists-and-full-book/capacity-signals-to-raise-price.md) |

Each model file includes a capacity check. Capacity arithmetic is in [02 capacity and scheduling](../../../02-pet-grooming/capacity-scheduling/_overview.md); standing appointments in [02 standing appointments](../../../02-pet-grooming/recurring-revenue-programs/standing-appointments.md).

## What the models leave out

Referrals from the new client (which raise value), multi-dog households (raise it), tips (the groomer's, not the business's), retail, seasonal clients who come twice a year, and price increases over three years. On balance the models are conservative for a business with open capacity and optimistic for one that is full.

## How a groomer makes money with this

- Fill in the input table with your own twelve numbers; where you do not know one, use the default and mark it to measure.
- Compute your three-year value of a new client first. For most groomers it is between $600 and $1,750, which changes how a $30 lead or a missed call looks.
- Check the capacity case you are in before spending on more leads. If you are full, the next dollar belongs in price, not ads.
