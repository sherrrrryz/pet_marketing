---
title: "Revenue impact of fixing the journey"
domain: pet-marketing
type: customer-journey-and-booking-triggers
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [journey-map.md, metrics.md, ../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Revenue impact of fixing the journey

Annual run-rate model for one salon. All inputs are (unsourced estimate); LTV method: [worked examples](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md). That file's salon base case uses six visits a year and a 55% second-visit rate. This model starts lower, at 5.5 visits and 50%, because it describes a salon with leaks still to fix.

## Baseline

$85 ticket; 600 active pets at 5.5 visits (3,300 visits, $280,500); 20 new pets a month (240 a year) with a 50% second-visit rate; 30 booking inquiries a month go unanswered.

## Three levers

1. **Inquiry:** recover some unanswered inquiries. Each recovered regular adds 5.5 x $85 = $467.50.
2. **Second visit:** raise the rate on 240 new pets.
3. **Cycle:** add visits per active pet through due-date prompts and rebooking.

| Lever | Conservative | Base | Strong |
|---|---|---|---|
| New regulars from inquiries (per month) | 1 | 2 | 4 |
| Value per year (x 12 x $467.50) | $5,610 | $11,220 | $22,440 |
| Second-visit rate | 50 to 55% | 50 to 60% | 50 to 68% |
| Extra regulars x $467.50 | 12 = $5,610 | 24 = $11,220 | 43 = $20,103 |
| Added visits per active pet | +0.1 | +0.25 | +0.5 |
| Value (x 600 x $85) | $5,100 | $12,750 | $25,500 |
| **Total annual run rate** | **$16,320** | **$35,190** | **$68,043** |

## Cautions

- This is run rate once the changes have worked for a year; year one is perhaps half because clients accumulate gradually.
- Regulars attrit (about 25% a year in the salon base case of the LTV file).
- **Capacity cap:** the base case adds about 414 visits a year (132 from 24 inquiry regulars, 132 from 24 second-visit regulars, 150 from shorter cycles). At 1.5 hours that is about 620 groomer hours, or roughly 40% of one full-time groomer. If you are full, take the value as price or better mix instead.
- Contribution with commissioned groomers is about 45% of revenue: roughly $15,800 in the base case.

## Costs

Mostly time, plus software you may already own. A text-back and reminder tool might run $30 to $150 a month.

## Year one, not run rate

New regulars join month by month, so on average they are present for half the year.

| Base-case lever | Run rate | Year one | Why |
|---|---|---|---|
| Inquiries | $11,220 | $5,610 | Clients added evenly through the year |
| Second visit | $11,220 | $5,610 | Same |
| Cycle | $12,750 | $6,375 | Prompts take about two quarters to reach every pet |
| **Total** | **$35,190** | **$17,595** | |
| Contribution at 45% | $15,836 | $7,918 | |

A $100-a-month tool costs $1,200, so in the base case it is repaid in the first year several times over. In the conservative case, year-one contribution is about $3,670 ($16,320 x 50% x 45%), which still covers it.

## Mobile and home-based versions

| Line | Mobile, $125, 7 visits | Home-based, $75, 6 visits |
|---|---|---|
| One more regular a month from inquiries | 12 x $875 = $10,500 | 12 x $450 = $5,400 |
| Six more second-visit regulars a year | 6 x $875 = $5,250 | 6 x $450 = $2,700 |
| Extra visits from prompts | 170 pets x 0.2 x $125 = $4,250 | 200 pets x 0.25 x $75 = $3,750 |
| **Run rate** | **$20,000** | **$11,850** |
| Visits added | 160 | 158 |
| Hours needed | 320 at 2 hours with driving | 237 at 1.5 hours |
| Left at 85% / 90%, before paying yourself for those hours | $17,000 | $10,665 |

A solo groomer with 1,500 table hours cannot absorb 320 more unless a fifth of the diary is empty. If it is full, use the extra demand to raise prices or choose better stops ([customer segments](../customer-segments-and-high-value-clients/_overview.md)).

## Which lever first?

| Your situation | Start with | Reason |
|---|---|---|
| Under 30% leave with a date | Cycle and rebooking | Free, and touches every visit |
| Rebooking fine, half of new pets vanish | Second visit | You already paid to win them |
| Phone rings out while you groom | Inquiry | Demand exists; see [missed calls](../../05-lead-conversion/general/missed-calls-and-after-hours/_overview.md) |
| Book full three weeks out | None of these | Price and mix come first |

Do not add this model to the ones for reminders, rebooking or phone handling elsewhere in this domain. They count many of the same visits.

## How a groomer makes money with this

- Check free hours first; do not generate demand you cannot seat.
- Start with rebooking (no spend), then second visit, then inquiry recovery.
- Measure each lever with [metrics.md](metrics.md) so you keep what works.
