---
title: Client Experience Revenue Impact — Worked Dollar Model
domain: pet-marketing
type: client-experience-as-marketing
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [fundamentals.md, first-visit-playbook.md, pickup-moment.md, pet-milestones-and-gifts.md, complaint-recovery.md, feedback-and-nps.md, ../rebooking-and-retention/revenue-impact.md, ../referral-programs/revenue-impact.md, ../marketing-budget-and-channel-mix/_overview.md, ../../01-marketing/customer-lifetime-value-unit-economics/clv-calculation.md, ../../02-pet-grooming/pricing/us-canada-price-benchmarks.md, ../../02-pet-grooming/unit-economics/salon-pnl-model.md, ../../02-pet-grooming/unit-economics/mobile-van-pnl-model.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Client Experience Revenue Impact: Worked Dollar Model

This is a model, not a forecast. No published study was found that measures the revenue effect of experience design in grooming, so every lift below is a planning assumption marked (unsourced estimate). The value of the file is the structure: replace each input with your own number.

The inputs differ from the shared reference in [../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md) in three places. The salon's word-of-mouth clients become regulars at 60%, not 55%, to match the referral model. The mobile ticket is $110, not $125, and further visits in year one are five, not six, which keeps the mobile case cautious. At the reference mobile inputs the gains would be larger.

## The four levers

| # | Lever | What changes | Driven by |
|---|---|---|---|
| 1 | First-visit conversion | More new clients come back for visit two and become regulars | [first-visit-playbook.md](first-visit-playbook.md) |
| 2 | Regular-client churn | Fewer existing clients drift away each year | [pickup-moment.md](pickup-moment.md), [report-cards-and-photo-updates.md](report-cards-and-photo-updates.md), [pet-milestones-and-gifts.md](pet-milestones-and-gifts.md) |
| 3 | Word of mouth | More new clients arrive by recommendation and reviews | All of the above, plus [feedback-and-nps.md](feedback-and-nps.md) |
| 4 | Recovery | Fewer clients lost after a problem visit | [complaint-recovery.md](complaint-recovery.md) |

**Formulas**

1. Lever 1 revenue = new clients per year × lift in second-visit rate × further visits in year one × ticket
2. Lever 2 revenue = active clients × reduction in annual churn × half a year of visits × ticket (a client who would have left is assumed to have left mid-year)
3. Lever 3 revenue = extra word-of-mouth clients × first-year revenue per new client
4. Lever 4 revenue = problem visits per year × extra share saved × half a year of visits × ticket
5. Net gain = total added revenue × contribution margin − program cost

Contribution margin is the share of each grooming dollar left after costs that rise with each groom. Cost structures: [../../02-pet-grooming/unit-economics/salon-pnl-model.md](../../02-pet-grooming/unit-economics/salon-pnl-model.md).

**The one sourced anchor.** In Boulevard's dataset of 11 million+ appointments at hair and beauty businesses, [45% of first-time clients returned at average salons and 70% at top-decile salons](https://www.salontoday.com/1088748/boulevard-report-reveals-top-performing-salons-retain-56-more-first-time-visitor) (2022 to 2023). That 25-point spread between average and best is the reason the cases below test lifts of 5, 10 and 20 points. It is not grooming data. Qualtrics' finding that consumers [cut spending after 47% of bad experiences](https://www.qualtrics.com/articles/customer-experience/3-trillion-risk-due-bad-customer-experiences-2026/) (2025, cross-industry) is the reason a problem visit is treated as roughly a coin flip in lever 4.

## Model A: independent salon

**Fixed assumptions**

| Input | Value | Basis |
|---|---|---|
| Active clients | 400 | Same example salon as [../referral-programs/revenue-impact.md](../referral-programs/revenue-impact.md) (unsourced estimate) |
| New clients per year | 240 (20 a month) | Unsourced estimate |
| Ticket | $85 | Planning figure used across this domain; price data in [../../02-pet-grooming/pricing/us-canada-price-benchmarks.md](../../02-pet-grooming/pricing/us-canada-price-benchmarks.md) |
| Visits per regular per year | 6 | Unsourced estimate (8- to 9-week cycle) |
| Further visits in year one for a new regular | 5 | Unsourced estimate |
| Share of word-of-mouth arrivals who become regulars | 60% | Same as the referral model |
| Problem visits | 1.5% of 2,400 grooms = 36 | Unsourced estimate |
| Contribution margin | 45% | The [shared salon figure](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md), at 45% commission; about 40% at 50% commission |

**Program cost (the same in every case, because you pay it whether or not it works)**

| Item | Arithmetic | Cost |
|---|---|---|
| Extra 15 minutes per new-client visit | 240 × 0.25 h = 60 h × $20 | $1,200 |
| New-client welcome kit (care card, instant photo, bandana) | 240 × $3 | $720 |
| Report card and photo text, 1.5 minutes per groom | 2,400 × 1.5 ÷ 60 = 60 h × $20 | $1,200 |
| Milestones: 400 birthday bandanas at $1.10, 240 first-groom prints at $1.25, 15 sympathy cards at $8 | $440 + $300 + $120 | $860 |
| Goodwill budget for recovery | 36 × $25 | $900 |
| **Total** | | **$4,880** |

Labor is valued at $20 an hour (unsourced estimate). Unit prices for bandanas and instant film are from retail listings cited in [pickup-moment.md](pickup-moment.md). Feedback surveys are assumed free (Google Forms, existing texting).

**Case assumptions (all unsourced estimates)**

| Input | Conservative | Base | Strong |
|---|---|---|---|
| Lift in second-visit rate | +5 points | +10 points | +20 points |
| Reduction in annual churn of regulars | 1 point | 2 points | 4 points |
| Extra word-of-mouth clients per 100 active clients | 1 | 3 | 5 |
| Extra share of problem visits saved | 10% | 20% | 30% |

**Arithmetic**

| Line | Conservative | Base | Strong |
|---|---|---|---|
| Lever 1: extra regulars | 240 × 0.05 = 12 | 240 × 0.10 = 24 | 240 × 0.20 = 48 |
| Lever 1 revenue (× 5 × $85 = $425) | $5,100 | $10,200 | $20,400 |
| Lever 2: clients kept | 400 × 0.01 = 4 | 8 | 16 |
| Lever 2 revenue (× 3 × $85 = $255) | $1,020 | $2,040 | $4,080 |
| Lever 3: extra clients | 4 | 12 | 20 |
| Lever 3 revenue (× [$85 + 0.6 × 5 × $85] = $340) | $1,360 | $4,080 | $6,800 |
| Lever 4: clients saved | 36 × 0.10 = 3.6 | 7.2 | 10.8 |
| Lever 4 revenue (× $255) | $918 | $1,836 | $2,754 |
| **Added first-year revenue** | **$8,398** | **$18,156** | **$34,034** |
| Contribution at 45% | $3,779 | $8,170 | $15,315 |
| Program cost | $4,880 | $4,880 | $4,880 |
| **Net gain, year one** | **−$1,101** | **$3,290** | **$10,435** |

**Reading it**

- **Lever 1 is more than half of the gain in every case.** The first visit is where to put the first hour of effort.
- **The conservative case loses money in year one.** A full program of kits, bandanas and labor does not pay if it barely moves behavior. Two responses:
  - *Words-only version.* Drop the welcome kit and milestone items ($1,580). Cost falls to $3,300 and the conservative net becomes $3,779 − $3,300 = **$479**. Scripts and calls first, objects later.
  - *Owner-operator with open slots.* If the owner grooms and the added visits fill empty chair time, almost all of the ticket is contribution and the labor lines are the owner's own time. At a 90% margin and $2,480 of cash cost (kit, milestones, goodwill): conservative $8,398 × 0.9 − $2,480 = **$5,078**; base $18,156 × 0.9 − $2,480 = **$13,860**.
- **Year two is where it compounds.** The 24 extra regulars in the base case, at 75% annual retention (unsourced estimate) and 6 visits, bring 24 × 0.75 × 6 × $85 = **$9,180** in year two with no further acquisition effort, or $4,131 of contribution at 45%.
- **Capacity check.** The base case adds about 24 × 5 + 8 × 3 + 12 × 4 + 7.2 × 3 ≈ 214 grooms a year, roughly 4 a week. The strong case adds about 400, or 8 a week. If you are already full, the payoff from experience is pricing power, not volume: see [../price-increases-and-communication/revenue-impact.md](../price-increases-and-communication/revenue-impact.md).

**Sensitivity: second-visit lift only, everything else at base**

| Lift | Extra regulars | Lever 1 revenue | Total added revenue | Net at 45% |
|---|---|---|---|---|
| 0 points | 0 | $0 | $7,956 | $3,580 − $4,880 = **−$1,300** |
| 5 points | 12 | $5,100 | $13,056 | $5,875 − $4,880 = **$995** |
| 10 points | 24 | $10,200 | $18,156 | **$3,290** |
| 15 points | 36 | $15,300 | $23,256 | $10,465 − $4,880 = **$5,585** |

Break-even on the full program needs roughly a 3-point lift in second-visit rate if the other levers perform at base.

## Model B: solo mobile groomer

**Fixed assumptions:** 150 active clients; 72 new clients a year (6 a month); ticket $110 (unsourced estimate; mobile pricing in [../../02-pet-grooming/pricing/mobile-and-house-call-pricing.md](../../02-pet-grooming/pricing/mobile-and-house-call-pricing.md)); 7 visits a year per regular; 5 further visits in year one; problem visits 1.5% of 1,050 grooms ≈ 16; contribution margin 85% (owner-operator; fuel, supplies and card fees about 15%, as in the referral model).

**Program cost**

| Item | Arithmetic | Cash | Owner time |
|---|---|---|---|
| Extra 15 minutes per new client | 72 × 0.25 h | $0 | 18 h |
| Welcome kit | 72 × $3 | $216 | |
| Report card and photo text | 1,050 × 1.5 ÷ 60 | $0 | 26 h |
| Milestones: 150 bandanas at $1.10, 72 prints at $1.25, 6 sympathy cards at $8 | $165 + $90 + $48 | $303 | |
| Goodwill budget | 16 × $25 | $400 | |
| **Total** | | **$919** | **about 44 h** |

**Case assumptions (unsourced estimates):** second-visit lift +5 / +10 / +15 points (a mobile groomer usually starts from a higher base, so the strong case is capped lower); churn reduction 1 / 2 / 4 points; extra word-of-mouth clients per 100 active 2 / 5 / 8 (neighbors see the van and the handover); extra problem visits saved 10% / 20% / 30%.

| Line | Conservative | Base | Strong |
|---|---|---|---|
| Lever 1: extra regulars × (5 × $110 = $550) | 3.6 → $1,980 | 7.2 → $3,960 | 10.8 → $5,940 |
| Lever 2: clients kept × (3.5 × $110 = $385) | 1.5 → $578 | 3 → $1,155 | 6 → $2,310 |
| Lever 3: extra clients × ($110 + 0.6 × 5 × $110 = $440) | 3 → $1,320 | 7.5 → $3,300 | 12 → $5,280 |
| Lever 4: clients saved × $385 | 1.6 → $616 | 3.2 → $1,232 | 4.8 → $1,848 |
| **Added first-year revenue** | **$4,494** | **$9,647** | **$15,378** |
| Contribution at 85% | $3,819 | $8,200 | $13,071 |
| Cash cost | $919 | $919 | $919 |
| **Net cash gain, year one** | **$2,900** | **$7,281** | **$12,152** |
| Extra grooms to do, at 1.5 hours each | 41 → 61 h | 88 → 132 h | 140 → 210 h |
| Net per hour of owner time (44 h plus the extra grooms) | $28 | $41 | $48 |

**Reading it**

- The honest comparison for a solo operator is time. Forty-four hours spent grooming at roughly one $110 groom per 1.5 hours (unsourced estimate) would bring in about 29 grooms, or $3,227 of revenue: about $62 an hour after the same 15% of costs, more than any case above. So if the van is fully booked, this does not pay as extra volume, because there are no slots for the added grooms. Use it to hold clients through a price rise. If there are open slots, experience work beats idle time in every case.
- Much of the 44 hours is not really extra. Write report-card texts only once the dog is off the table and out from under the dryer; in a van, dictate them when parked. Never write one with a pet on the table, in the tub or under a dryer. If the true added time is half, the base case rises from $41 to about $47 an hour.
- Capacity: the base case adds about 88 grooms a year, under 2 a week.

## Home-based and multi-location

- **Home-based solo.** Use Model B with your own ticket and no fuel cost. With 100 active clients at $70, the base case scales to roughly 100/150 × ($70/$110) × $9,647 ≈ **$4,100** of added revenue (rough scaling, same assumptions).
- **Multi-location.** Run Model A per location. Five salons at base is 5 × $3,290 = **$16,450** net in year one at commission-level margins, before central costs for training and a survey tool. The larger prize is closing the gap between the best and worst location: if one site converts 60% of first-timers and another 40%, bringing the weaker site halfway (10 points) is the base case for that site, with no new idea required, only the stronger site's routine copied.

## What this model leaves out

- Higher average ticket from report-card recommendations (see [../add-ons-and-upsells/revenue-impact.md](../add-ons-and-upsells/revenue-impact.md)).
- The effect of more and better reviews on new-client volume from Google; ranking and conversion effects are discussed in [../google-business-profile-local-seo/ranking-factors.md](../google-business-profile-local-seo/ranking-factors.md).
- Price-increase tolerance among clients who feel well looked after.
- Double counting risk: lever 3 overlaps with a formal referral program. If you run both, do not add the two models together; use the larger.

## Measure your own

Before starting, record for the last 12 months: new clients, share who made a second visit within 12 weeks, active clients, clients lost, complaints, and how new clients heard of you. Re-measure after two quarters. If the second-visit rate has not moved by at least 3 points, the first-visit routine is not being done, or not being done by everyone.

## How a groomer makes money with this

- Calculate your first-to-second-visit rate today. Each point is worth new clients per year × 0.01 × 5 visits × your ticket; for the example salon that is 240 × 0.01 × $425 = **$1,020 per point per year** in sales, or about $460 after groomer pay and other per-groom costs.
- Start with the words-only version: consultation, mid-groom text, seven-step handover, day-2 check-in, call-first rule. It costs time, not cash, and carries most of the gain.
- Add physical items only after the second-visit rate has moved, and only those that get photographed.
- If you are fully booked, use the stronger experience to support a price increase instead of chasing volume.
- Multi-location owners: rank sites by second-visit rate and copy the best site's routine to the worst before spending on anything new.
