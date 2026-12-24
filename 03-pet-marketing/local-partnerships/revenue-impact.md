---
title: Local Partnerships Revenue Impact — Worked Dollar Model
domain: pet-marketing
type: local-partnerships
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, partnership-agreements-and-tracking.md, rescues-and-shelters.md, apartment-complexes-and-hoas.md, breeders.md, ../referral-programs/revenue-impact.md, ../paid-ads-for-groomers/_overview.md, ../rebooking-and-retention/_overview.md, ../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md, ../../02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md, ../../01-marketing/customer-lifetime-value-unit-economics/allowable-acquisition-cost.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Local Partnerships Revenue Impact: Worked Dollar Model

This is a model, not a forecast. No published data was found on how many clients a grooming business gets per partner, on voucher redemption rates, or on retention of partner-referred clients. Every input below is the author's planning assumption (unsourced estimate) unless linked, and is laid out so you can replace it with your own number from the tracking sheet in [partnership-agreements-and-tracking.md](partnership-agreements-and-tracking.md). Ticket and retention inputs match the sibling model in [../referral-programs/revenue-impact.md](../referral-programs/revenue-impact.md) so the two channels can be compared. They differ from the general reference in [../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md](../marketing-metrics-and-benchmarks/ltv-and-cac-worked-examples.md): the salon base uses a 60% regular share against 55% there, and the mobile base a $130 ticket and seven further visits against $125 and six, on the assumption that a client recommended by a trusted partner arrives better matched. The home-based case is slightly more cautious (60% against 65%). For a stricter test, rerun the base case with the reference inputs.

## Formulas

1. **Tracked partner clients** = active partners × new clients per partner per year
2. **Incremental clients** = tracked clients × incremental share (the fraction who would not have found you anyway)
3. **First-year revenue per client** = first ticket + (share who become regulars × further visits in year one × ticket)
4. **Contribution** = incremental clients × first-year revenue × contribution margin
5. **Cost** = first-visit offer cost on all tracked clients + partner gifts (never to a vet clinic) + printing + owner hours × hourly value
6. **Net gain** = contribution − cost

Contribution margin is the share of each grooming dollar left after costs that rise with each extra dog. A storefront paying about 50% commission keeps roughly 43% to 45%; owner-operators keep far more because their own labor is not a cash cost. See [../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md](../../02-pet-grooming/unit-economics/break-even-and-contribution-margin.md).

## Model A: independent salon (about 400 active clients, 2 to 3 groomers)

| Input | Conservative | Base | Strong |
|---|---|---|---|
| Active partners | 3 | 6 | 10 |
| New clients per partner per year | 4 | 8 | 12 |
| Incremental share | 75% | 80% | 85% |
| Ticket | $85 | $85 | $95 |
| Share who become regulars | 50% | 60% | 70% |
| Further visits in year one | 4 | 5 | 6 |
| Contribution margin | 45% | 45% | 45% |
| Average first-visit offer cost per tracked client | $15 | $15 | $15 |
| Gifts, lunches, staff-pet grooms (non-vet partners only) per partner per year | $50 | $75 | $100 |
| Printing | $60 | $100 | $150 |
| Owner hours per month at $30 an hour | 2 | 4 | 6 |

| Result | Conservative | Base | Strong |
|---|---|---|---|
| Tracked clients | 3 × 4 = 12 | 6 × 8 = 48 | 10 × 12 = 120 |
| Incremental clients | 12 × 75% = 9 | 48 × 80% = 38 | 120 × 85% = 102 |
| First-year revenue per client | $85 + 0.5 × 4 × $85 = $255 | $85 + 0.6 × 5 × $85 = $340 | $95 + 0.7 × 6 × $95 = $494 |
| Incremental revenue | 9 × $255 = $2,295 | 38 × $340 = $12,920 | 102 × $494 = $50,388 |
| Contribution at 45% | $1,033 | $5,814 | $22,675 |
| Offer cost | 12 × $15 = $180 | 48 × $15 = $720 | 120 × $15 = $1,800 |
| Gifts | 3 × $50 = $150 | 6 × $75 = $450 | 10 × $100 = $1,000 |
| Printing | $60 | $100 | $150 |
| Owner time | 24 h × $30 = $720 | 48 h × $30 = $1,440 | 72 h × $30 = $2,160 |
| Total cost | $1,110 | $2,710 | $5,110 |
| **Net gain, year one** | **−$77** | **$3,104** | **$17,565** |

**Reading it**

- The conservative case loses a little in year one. Three partners at four clients each do not repay the owner's time until those clients come back in year two. That is what level-1 "cards on the counter" partnerships look like.
- **Three-year view, base case.** Using the same retention assumption as the sibling model (75% of regulars retained each year, 6 visits a year), revenue per client over three years is $340 + $229.50 + $172.13 = $741.63. For 38 incremental clients: $28,182 revenue, $12,682 contribution, less the $2,710 acquisition cost = **$9,972** from one year's partner cohort.
- **Capacity check.** The strong case adds 120 clients averaging 5.2 visits in year one (1 + 0.7 × 6), about 624 grooms or 12 a week. Without that capacity, the strong case is not available.

### Break-even clients per partner (salon, base inputs)

- Cost of keeping one partner active: $75 in gifts + 8 hours × $30 = $315 a year
- Value of one tracked client: 80% × $340 × 45% − $15 offer = $122.40 − $15 = $107.40
- Break-even: $315 ÷ $107.40 = 2.9, so **about 3 clients a year per partner**

A partner sending fewer than three clients a year is costing you money unless it takes almost no time. This is the threshold used in the quarterly review.

## Model B: solo mobile groomer (one van, about 20% of slots open)

Mobile partnerships are worth more per client (higher ticket, shorter cycle) and, when the partner is an apartment community, HOA, employer or kennel, they also cut drive time.

| Input | Conservative | Base | Strong |
|---|---|---|---|
| Active partners | 2 | 4 | 6 |
| Tracked clients per year | 8 | 20 | 40 |
| Incremental share | 75% | 80% | 85% |
| Ticket | $130 | $130 | $145 |
| Share who become regulars | 50% | 65% | 75% |
| Further visits in year one | 5 | 7 | 8 |
| Contribution margin (owner-operator, before owner pay) | 85% | 85% | 85% |
| First-visit offer cost per tracked client | $20 | $20 | $20 |
| Gifts per partner | $50 | $75 | $100 |
| Printing | $60 | $100 | $150 |
| Owner hours per month at $40 an hour | 2 | 3 | 4 |

| Result | Conservative | Base | Strong |
|---|---|---|---|
| Incremental clients | 8 × 75% = 6 | 20 × 80% = 16 | 40 × 85% = 34 |
| First-year revenue per client | $130 + 0.5 × 5 × $130 = $455 | $130 + 0.65 × 7 × $130 = $721.50 | $145 + 0.75 × 8 × $145 = $1,015 |
| Incremental revenue | $2,730 | $11,544 | $34,510 |
| Contribution at 85% | $2,321 | $9,812 | $29,334 |
| Offer cost | $160 | $400 | $800 |
| Gifts | $100 | $300 | $600 |
| Printing | $60 | $100 | $150 |
| Owner time | 24 h × $40 = $960 | 36 h × $40 = $1,440 | 48 h × $40 = $1,920 |
| Total cost | $1,280 | $2,240 | $3,470 |
| **Net gain, year one** | **$1,041** | **$7,572** | **$25,864** |

**Density bonus (not in the table).** If two partner sites each give you one "building day" a month where the dogs are at one address, and each such day saves about 60 to 75 minutes of driving (four or five 15-minute legs), that time is roughly one extra groom per building day: 24 days × $130 × 85% = **$2,652** a year, provided you can fill the slot. See [apartment-complexes-and-hoas.md](apartment-complexes-and-hoas.md) and [../../02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md](../../02-pet-grooming/capacity-scheduling/route-planning-for-mobile.md).

**Capacity check.** The strong case adds 40 clients averaging 7 visits in year one (1 + 0.75 × 8), about 280 grooms, more than one full day a week for a van doing 5 to 6 dogs a day. A full van should use partner clients to replace distant or low-value stops and to support a price rise, not to add volume.

## Model C: home-based solo groomer (capped at 4 to 5 dogs a day)

One vet clinic and one trainer or breeder, base case only.

| Line | Arithmetic | Result |
|---|---|---|
| Tracked clients | 2 partners × 5 | 10 |
| Incremental clients | 10 × 80% | 8 |
| First-year revenue per client | $75 + 0.6 × 5 × $75 | $300 |
| Incremental revenue | 8 × $300 | $2,400 |
| Contribution at 90% (owner-operator, before owner pay) | $2,400 × 90% | $2,160 |
| Offer cost | 10 × $10 | $100 |
| Gifts (trainer or breeder only, nothing to the vet clinic) | 1 × $50 | $50 |
| Printing | | $40 |
| Owner time | 18 h × $30 | $540 |
| **Net gain, year one** | $2,160 − $730 | **$1,430** |

Conservative (5 tracked clients, same costs): 4 incremental × $300 × 90% = $1,080, less $680 = **$400**. Strong (20 tracked, 16 incremental, $85 ticket, 70% regulars, 6 visits: $85 + 0.7 × 6 × $85 = $442 per client): $7,072 × 90% = $6,365, less about $1,050 = **about $5,315**, which at 16 × 5.2 = 83 extra grooms is roughly 20 working days of capacity. For a home-based groomer who is already full, the gain comes from being able to choose: partner-referred clients on good cycles replace occasional ones.

## Multi-location operators

Run Model A per location and add two effects the model does not capture: (1) one agreement with a regional shelter, apartment operator or vet group can serve several locations, so the owner-time line is shared; (2) a franchise-scale version exists. Scenthound's "Clean Start" gives adopters from partner shelters a free basic service; a 2020 release put the total at more than 2,900 over ten years ([Franchising.com, 2020](https://www.franchising.com/news/20200708_ldquoscenthound_salutesrdquo_offers_free_grooming_.html)). No conversion figures were published.

## Comparing with other channels

Cost per tracked new client in the base cases: salon $2,710 ÷ 48 = **$56**; mobile $2,240 ÷ 20 = **$112**. More than half of each figure is the owner's own time valued at $30 to $40 an hour; cash cost per client is $1,270 ÷ 48 = $26 (salon) and $800 ÷ 20 = $40 (mobile). Compare with your paid-ad cost per new client ([../paid-ads-for-groomers/_overview.md](../paid-ads-for-groomers/_overview.md)) and your allowable acquisition cost ([../../01-marketing/customer-lifetime-value-unit-economics/allowable-acquisition-cost.md](../../01-marketing/customer-lifetime-value-unit-economics/allowable-acquisition-cost.md)).

## What moves the result most

| Lever | Effect in salon base case |
|---|---|
| Clients per partner from 8 to 12 (move partners from level 2 to level 3) | Tracked clients 72, incremental 58; contribution $8,874; cost rises $360 in offers; net about **$5,804** |
| Regular share from 60% to 70% (rebook before they leave) | First-year revenue per client $382.50; contribution 38 × $382.50 × 45% = $6,541; net **$3,831** |
| Halving owner time through fewer, better partners | Cost falls $720; net **$3,824** |
| Free first groom instead of a $15 add-on | Offer cost rises to about 48 × $47 = $2,256; net falls to about **$1,568** |

The order of priority follows: deepen existing partners, rebook referred clients on the day, keep first-visit offers modest, and prune partners who take time and send nobody.

## How a groomer makes money with this

1. Replace the inputs in the model for your business type with your own ticket, commission rate and realistic partner count. If the conservative case is negative, plan for fewer partners at a deeper level.
2. Use three clients a year (salon) as the minimum for keeping a partner active; calculate your own threshold with the break-even formula.
3. Check capacity before chasing the strong case; if you are full, use partner demand to raise prices or tighten your service area.
4. After two quarters, put your tracked numbers into the tables and compare cost per new client with your other channels.
5. Mobile groomers: count the drive-time saving from site days separately (about $2,650 a year in the example, if you fill the slot).
