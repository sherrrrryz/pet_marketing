---
title: Modeling the annual price increase with AI — break-even math and worked scenarios
domain: ai
type: ai-dynamic-pricing-and-quoting
angle: price-increase-modeling
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [_overview.md, pricing-analysis-prompts.md, fairness-and-customer-backlash.md, metrics-and-revenue-impact.md, ../../../02-pet-grooming/pricing/price-increase-playbook.md, ../../../03-pet-marketing/price-increases-and-communication/how-much-and-when.md, ../../../03-pet-marketing/price-increases-and-communication/announcement-templates.md, ../../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md, ../../../01-marketing/offers-pricing-psychology/price-increase-playbook.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Modeling the annual price increase with AI

How much to raise, when, and how to announce it are covered in [../../../02-pet-grooming/pricing/price-increase-playbook.md](../../../02-pet-grooming/pricing/price-increase-playbook.md) and [../../../03-pet-marketing/price-increases-and-communication/_overview.md](../../../03-pet-marketing/price-increases-and-communication/_overview.md). This file covers the part AI makes cheap: running the numbers per segment and per client before you commit.

## Context for the size of the increase

The BLS pet-services price index was up 4.0% year over year in November 2026 ([BLS series and working](../../../08-industry-data/prices-and-inflation/bls-cpi-pet-services.md)) and ran at 6.6% in April 2026 ([April](https://www.petfoodindustry.com/15825313), site refused our check). The index blends grooming with other pet services, so use it as a rough yardstick: with an increase below about 4% in 2026-27 your prices fall behind the pet-services average.

I searched for data on how many clients groomers lose after an increase and found none: only trade-press opinion that losses are smaller than owners fear (for example a Groomer to Groomer column, [groomertogroomer.com](https://www.groomertogroomer.com/?p=57589)). So the model below does not predict churn. It tells you how much churn you can absorb, and you judge whether that is likely.

## The break-even formula

```
break-even client loss % = extra margin per groom / new margin per groom
```

Margin per groom = price minus the costs that disappear if that groom does not happen (commission, supplies, card fees, fuel for mobile). Rent and software do not count.

If lost slots are refilled from a waitlist, the break-even is irrelevant: you keep the full gain. The formula is the worst case where nobody replaces a lost client.

## Three worked baselines

Assumptions are mine and illustrative; replace them with your numbers.

| | 3-groomer salon | Solo mobile van | Home-based solo |
|---|---|---|---|
| Grooms per year | 5,388 (449/month) | 1,500 (6/day, 5 days, 50 weeks) | 1,250 (5/day, 5 days, 50 weeks) |
| Average ticket | $78 | $110 | $70 |
| Annual revenue | $420,264 | $165,000 | $87,500 |
| Variable cost per groom | 50% commission + $3 supplies = $42 | $12 (fuel, supplies, card fees) | $6 |
| Owner margin per groom | $36 | $98 | $64 |
| Increase tested | 8% (+$6.24) | 10% (+$11) | $5 (7.1%) |
| Owner's extra margin per groom | $3.12 (half goes to groomer commission) | $10.67 (after 3% card fee) | $4.85 |
| New margin per groom | $39.12 | $108.67 | $68.85 |
| **Break-even loss** | **8.0%** | **9.8%** | **7.0%** |
| Owner gain per year at 0% loss | $16,811 | $16,005 | $6,063 |
| Owner gain at 3% loss, not refilled | $10,487 | $11,115 | $3,481 |

Reading the salon column: an 8% increase raises revenue $33,621 a year, but a commission groomer on 50% takes half. The owner's gain is $16,811 and each of three groomers gets about a $5,600 raise. The column leaves out card fees (about 2.6%) and payroll taxes and workers' comp on the commission (about 12%); with them the owner keeps closer to $13,900. The raise helps you keep groomers. The share of visits you can lose before you are worse off is about the size of the increase in all three businesses; what is smaller in a commission salon is the owner's dollars. If you want more of the increase to reach the owner, the lever is the commission structure, not the price; see [../../../02-pet-grooming/staffing-compensation/](../../../02-pet-grooming/staffing-compensation/).

Reading the mobile column: losing 5% of clients (75 grooms a year) and not replacing them still nets about +$7,900 and frees 12.5 working days.

## Flat versus targeted increase (salon example)

A flat 8% treats the $87-an-hour dog and the $56-an-hour dog the same. A targeted increase puts the dollars where the time is. Segment data comes from prompt 1 in [pricing-analysis-prompts.md](pricing-analysis-prompts.md).

| Segment | Grooms/mo | Now | Rev/groomer-hr now | Flat 8% | Targeted | Rev/groomer-hr after | Extra/mo (targeted) |
|---|---|---|---|---|---|---|---|
| Small, short coat (40 min) | 120 | $58 | $87 | $62.64 | $60 (+3%) | $90 | $240 |
| Small, drop/curly (60 min) | 110 | $74 | $74 | $79.92 | $80 (+8%) | $80 | $660 |
| Medium (55 min) | 90 | $78 | $85 | $84.24 | $83 (+6%) | $91 | $450 |
| Doodle / std poodle (110 min) | 70 | $102 | $56 | $110.16 | $118 (+16%) | $64 | $1,120 |
| Large double coat (80 min) | 59 | $98 | $74 | $105.84 | $108 (+10%) | $81 | $590 |
| **Total** | 449 | $35,042 | $73 | +$2,803 | | $80 | **+$3,060** |

The targeted version raises 9% more money than the flat one, and it asks least of the 120 small short-coat clients, who are the easiest for a competitor to poach. The doodle is still the lowest earner per hour at $64; closing the rest takes a second step next year or a time-based doodle price.

Risk concentrates in one segment, so model it there. If 10% of doodle clients leave (7 grooms a month at $118) and are not replaced: lost revenue $826, but those 7 grooms free 12.8 groomer-hours, which at the shop's new $80 an hour is worth $1,027 if refilled with average dogs. A salon with a waitlist comes out ahead when a low-yield slot is vacated.

## The scenario prompt

Paste after the standing instruction in [pricing-analysis-prompts.md](pricing-analysis-prompts.md), with your file attached.

```
I am planning a price increase effective [date]. Model three options on last
12 months' volumes:
A. Flat [8]% on every service.
B. Targeted: [paste your segment table with new prices].
C. Targeted as in B, but any client visiting every 6 weeks or less is capped
   at +[6]%.

My variable cost per groom is [commission % + $ supplies + card fee %].

For each option show:
1. Added revenue per month and per year, and the owner's share after
   variable costs.
2. Break-even client loss % overall and per segment, using
   extra margin / new margin.
3. A sensitivity table: owner's net gain if 0, 3, 5, 8, 12% of appointments
   are lost and not refilled, and the same if lost slots are refilled at the
   shop average ticket.
4. Distribution of the increase per pet in dollars per visit and per year:
   how many pets see under $3, $3-6, $6-10, $10-15, over $15 per visit.
5. The 25 pets with the largest annual increase, with visits per year, so I
   can review them by hand.
Compute with code. Show row counts.
```

Item 4 is the one owners skip. An increase that looks like 8% on average can be $22 a visit for one client who comes monthly: $264 a year. You want to see those names before they see the invoice.

## Follow-up prompts

**Round and tidy:**

```
Round option [B] to prices ending in 0 or 5. Show the effect of rounding on
total revenue. Flag any cell where rounding pushed the increase above 15%.
```

**Per-client notice list (no AI needed for the send, only for the list):**

```
Produce a table: pet_id, current price for usual service, new price, dollar
change, next booked date. Sort by next booked date. Mark pets whose next
appointment falls before the effective date.
```

Merge that table with names back inside your own software or spreadsheet, not in the AI tool.

**Draft the notice:** use the templates in [../../../03-pet-marketing/price-increases-and-communication/announcement-templates.md](../../../03-pet-marketing/price-increases-and-communication/announcement-templates.md). Give the AI your template plus the reason for the increase and ask for a version under 90 words. Do not let it invent reasons; "rising costs of supplies, insurance and wages" must be true for you.

## After the increase: measure, do not guess

Run this 90 days after the effective date:

```
Compare the 90 days after [date] with the same 90 days a year earlier:
appointments, revenue, average ticket, revenue per groomer-hour, and the
count of clients with 3+ visits in the prior year who have not visited or
booked since the increase. Split the last number by segment and by size of
their increase.
```

Normal lapse exists without any increase, so compare the lapse count with the same period last year. If lapse among clients with the largest increases is no higher than among the rest, you underpriced the step.

## How a groomer makes money with this

- Compute your break-even loss before anything else. In the three examples here it is 7-10%, close to the size of the increase itself.
- Replace the flat percentage with a targeted table. In the example it adds $257 a month over flat and protects the easiest-to-lose clients.
- Review the top-25 list by hand and cap or phase the increases you judge risky. That takes about 20 minutes.
- Announce 30 days ahead, apply on a fixed date, and rerun the 90-day check.
- Put the date of next year's review in the calendar now. A 5% step every year is easier on clients than 15% every third year.
