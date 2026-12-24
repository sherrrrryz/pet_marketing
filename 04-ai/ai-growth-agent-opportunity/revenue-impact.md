---
title: AI growth agent for groomers - what it would be worth to a salon, a van and a home groomer
domain: ai
type: ai-growth-agent-opportunity
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, problem-and-jobs-to-be-done.md, pricing-and-unit-economics.md, product-concept-and-mvp.md, ../cost-and-roi/_overview.md, ../cost-and-roi/worked-examples-by-business-type.md, ../cost-and-roi/roi-formulas.md, ../ai-x-pet-marketing/ai-rebooking-and-winback/revenue-model.md, ../../02-pet-grooming/unit-economics/_overview.md, ../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md, ../../02-pet-grooming/no-shows-deposits/cost-of-no-shows-math.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md, ../../05-lead-conversion/pet-industry-specifics/groomer-dollar-math/_overview.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# What the agent would be worth, by business type

This file merges the `revenue-impact` and `by-business-type` angles. It is the value model behind the prices in [pricing-and-unit-economics.md](pricing-and-unit-economics.md): a builder cannot charge more than a fraction of what the agent earns, and a groomer should not pay more than that either.

No measured result exists for a product like this in grooming. Every rate below is an unsourced estimate, chosen to be conservative, and the method is the same one used in [cost-and-roi](../cost-and-roi/roi-formulas.md). Replace the rates with your own counts.

## Baselines (shared across the knowledge graph)

From [unit economics](../../02-pet-grooming/unit-economics/_overview.md) and [cost-and-roi](../cost-and-roi/_overview.md):

| | 3-groomer salon | Mobile van | Home-based solo |
|---|---|---|---|
| Revenue a month | $30,000 | $12,500 | $7,190 |
| Ticket x dogs a day | $80 x 18 | $125 x 5 | $75 x 5 |
| Dogs a month (revenue / ticket) | 375 | 100 | 96 |
| Contribution per extra dog | $34 | $109 | $70 |
| First-year value of a new client | $146 | $501 | $322 |

The salon figure of $146 per new client comes from the reviewed [01-marketing model](../../01-marketing/customer-lifetime-value-unit-economics/standard-assumptions.md). Other files here use $156. Using $156 would add about $21 a month to the salon total.

Contribution is what one more dog leaves after the groomer's pay, supplies and card fee. It is low in the salon because the model pays commission groomers about 56% of the ticket once payroll taxes are counted.

## Assumptions for the agent's effect

| Assumption | Value | Why this value |
|---|---|---|
| Net bookings per 100 rebooking texts, after subtracting clients who would have come back anyway | 8 | The MVP target in [product-concept-and-mvp.md](product-concept-and-mvp.md). Gross reply-and-book rates will look higher; the holdout removes the rest |
| Late cancellations and no-shows | 5% of appointments | Planning figure; yours is in your software. See [cost of no-shows](../../02-pet-grooming/no-shows-deposits/cost-of-no-shows-math.md) |
| Share of those slots the agent refills | 30% salon, 40% van and home | Vans and home groomers have tighter client relationships and smaller areas |
| Share of refilled slots that are truly extra | 50% with open slots; 100% with a full book and a waitlist | Many refills are regulars who come in early, so their later visit disappears. In a full book the date they free up can be sold again |
| New callers missed who never call back, a month | 16 salon, 14 van, 5 home | Count yours from the call log for 30 days |
| Extra share of those converted by a one-minute text reply | 15% | Conservative against vendor claims; most missed callers do not leave a voicemail |
| New clients who book and then turn up | 88% | Planning figure from 01-marketing |
| Extra add-on attach from a personalised offer in the confirmation (marketing consent needed) | 4% of appointments, $15 add-on ($20 for vans) | One extra add-on in 25 dogs |

## Salon: three groomers, at least one under-booked

| Job | Arithmetic | Monthly value |
|---|---|---|
| Rebooking drifting regulars | 60 texts x 8% = 4.8 grooms x $34 | $163 |
| Filling cancellations | 375 x 5% x 30% = 5.6 filled; half are extra = 2.8 x $34 | $96 |
| Replying to missed new enquiries | 16 x 15% x 88% = 2.1 new clients x $146 | $308 |
| Add-on offers | 375 x 4% = 15 x $15 x 37% kept after groomer pay, payroll tax, card fee and supplies | $83 |
| **Total** | | **$650 a month, about $7,800 a year** |

The range is wide: about **$233 a month** in a cautious case (3% net rebooking, 15% refill, 5% enquiry lift, 1% add-on) and **$1,069** in a strong one (12%, 45%, 25%, 8%). Approving messages takes about 20 minutes a week, worth roughly $43 a month at $30 an hour, and is not taken off the table.

Read it carefully:

- The enquiry row books each new client's full first-year value in the month they are won. It is not monthly cash: in the first calendar year about $1,400 of the $7,800 arrives after year end.
- The first two rows, which are the MVP, come to **$259 a month**. That is 2.6 times a $99 fee and only 1.7 times a $149 fee, before the owner's time. For a commission salon the MVP alone does not clear a three-times bar at either price. New enquiries are the largest single row.
- The ledger the owner sees will show ticket revenue: about 10.4 filled grooms x $80 = $832 plus two new clients. That is flattering: some of those dogs would have come later anyway. Contribution is the honest number.
- An owner who grooms personally keeps far more of each dog. If the recovered dogs land on the owner's own table, use about $70 per dog, and the MVP is worth roughly $533.
- For comparison, [cost-and-roi](../cost-and-roi/_overview.md) estimates about $15,200 a year from all AI-specific uses in the same salon on about $225 a month of tools. It covers more uses, and its largest line is an add-on script that needs no agent. It also notes that a 5% price rise is worth $10,759 a year on its own.

## Mobile van: owner-operator with about one open slot a day

| Job | Arithmetic | Monthly value |
|---|---|---|
| Rebooking drifting regulars | 20 texts x 8% = 1.6 grooms x $109 | $174 |
| Filling cancellations | 100 x 5% x 40% = 2 filled; half are extra = 1 x $109 | $109 |
| Replying to missed new enquiries | 14 x 15% x 88% = 1.85 new clients x $501 | $926 |
| Add-on offers | 100 x 4% = 4 x $20 x 85% kept | $68 |
| **Total** | | **$1,277 a month** |

At a $107 average ticket, which mobile groomers reported in a 2023 survey ([key numbers](../../08-industry-data/_key-numbers.md)), the same sum gives about **$1,077**. The van owner's own hours are unpaid in both figures.
- MVP rows only: $283 a month, 2.9 times a $99 fee.
- The enquiry row dominates because a van misses calls while driving and grooming, and each new client is worth $501 in the first year. It is real only while the van has open slots. At five dogs a day there are about 22 working days x 1 open slot = 22 slots a month; about two new clients a month on a six-week cycle fill that in roughly 16 months if they all stay, after which the value of this row falls toward zero and the right move is a price rise or a second van.
- A good agent for vans also has to respect geography. A recovered groom 25 minutes off route can cost more in drive time than it earns; see [mobile route density marketing](../../03-pet-marketing/mobile-route-density-marketing/_overview.md).

**Full-book van.** Only cancellations and add-ons apply, and with a waitlist every refill counts in full: $218 + $68 = $286 a month, about 2.9 times the fee, and many full vans already fill cancellations from a waitlist by hand. Marginal. A full van should not buy this.

## Home-based solo

| Job | With open capacity | Full book |
|---|---|---|
| Rebooking | 12 texts x 8% = 0.96 x $70 = $67 | $0 (no slot to put them in) |
| Cancellations | 96 x 5% x 40% = 1.9 filled; half are extra x $70 = $67 | All count: $134 |
| New enquiries | 5 x 15% x 88% = 0.66 x $322 = $213 | $0 |
| Add-ons | 96 x 4% = 3.8 x $15 x 90% = $52 | $52 |
| **Total a month** | **$399** | **$186** |

At a $39 fee the full-book case still returns 4.8 times, but in absolute terms it is $147 a month net for a groomer who could earn more by raising the price of 96 grooms by $3 (96 x $3 = $288 a month, with no software).

## Multi-location (four salons)

Per-location value is the salon figure, $650, so about $2,600 a month across four. Two things change:

- **Central enquiry handling adds value** when locations miss calls at different times and a caller can be offered the nearest open slot at any of them. Not quantified here; see [ai-multi-location-and-franchise-ops](../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/_overview.md).
- **The brief becomes management reporting:** rebook rate and client loss by location and by groomer. This is where a manager's time is saved.

## What the value implies for price

A common rule for small-business software is that the buyer needs to see roughly five to ten times the fee in results before it feels safe (unsourced rule of thumb). Applying ten percent to twenty percent of conservative monthly value:

| Business | Conservative monthly value | 10% to 20% of value | Proposed price |
|---|---|---|---|
| Salon, full product | $650 | $65 to $130 | $149 is above this range; it is 4.4 times covered in the base case, 1.6 times in the cautious one |
| Salon, MVP only | $259 | $26 to $52 | $99 is too much; discount or guarantee pilots |
| Van, open slots | $1,277 | $128 to $255 | $99 leaves a good margin of safety |
| Van, full book | $286 | $29 to $57 | Do not sell |
| Home, open capacity | $399 | $40 to $80 | $39 |
| Home, full book | $186 | $19 to $37 | $39 at most; expect churn |

## Sensitivity: which assumption matters most

Salon, full product, changing one input at a time:

| Change | New monthly value | Effect |
|---|---|---|
| Base case | $650 | |
| Net rebooking 4 per 100 instead of 8 | $568 | -$82 |
| Refill 15% of cancellations instead of 30% | $602 | -$48 |
| Only 8 missed new enquiries instead of 16 | $496 | -$154 |
| Enquiry conversion lift 8% instead of 15% | $506 | -$144 |
| Owner grooms the recovered dogs ($70 each) | $924 | +$274 |
| No open capacity at all | $274 (cancellations, counted in full, and add-ons) | -$376 |

Capacity and the count of missed enquiries move the result far more than message quality does. That is why the first screen of the product, and the first question in a sales call, should be about open slots and the call log.

## How a groomer makes money with this

Use this file as a calculator before buying any "AI agent", or to value the manual version.

1. **Write down four numbers from last month:** open slots, late cancellations and no-shows, new-caller calls you did not answer, and clients more than two weeks overdue that nobody contacted.
2. **Multiply as in your table above,** using your own contribution per dog ([break-even file](../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md)). Example for a van that missed 12 new callers and had 4 cancellations: (12 x 15% x 88% = 1.6 x $501 = $794) + (4 x 40% x half = 0.8 x $109 = $87) = about $880 a month of opportunity.
3. **Pay at most a fifth of that figure,** month to month, and only for a tool that reports named bookings. This is an estimate, so it needs more margin than the pilot's test, which is three times the fee in bookings you can name.
4. **If open slots are zero, stop.** Raise prices instead: [levers ranked](../../02-pet-grooming/unit-economics/levers-ranked-by-profit-impact.md).
5. **Capture the two free rows first.** Missed-call text-back and a weekly overdue list need no agent: [missed-call text-back](../no-code-workflows/missed-call-text-back.md), [rebooking reminder](../no-code-workflows/rebooking-reminder.md).
