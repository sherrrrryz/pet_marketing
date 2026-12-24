---
title: Partnerships and Community Marketing — Revenue Impact Estimate
domain: marketing
type: partnerships-community-marketing
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [benchmarks.md, metrics.md, by-stage.md, chamber-bni-networking.md, ../customer-lifetime-value-unit-economics/clv-calculation.md, ../customer-lifetime-value-unit-economics/contribution-margin.md, ../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md, ../referrals-word-of-mouth/revenue-impact.md, ../growth-strategy-frameworks/growth-levers-equation.md, ../../02-pet-grooming/unit-economics/]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Revenue Impact Estimate

A hypothetical model, not a forecast. No published data on partner-referral yields for grooming businesses was found, so every input below is an unsourced estimate taken from the planning assumptions in [`benchmarks.md`](benchmarks.md). Replace the inputs with your own tracker numbers after one quarter. **Budget on the low case.** The base case is a goal, not an expectation.

Two rules keep the tables honest:

- **"First-12-month revenue" counts 12 months from each client's own first visit.** It is not calendar-year sales. If clients join evenly through the year, only about half of the return visits land in that year.
- **The discount is counted once,** as a cost. Revenue is shown at list price.

## The model

```
New clients per year   = active partners x new clients per partner per month x 12
First-12-month revenue = new clients x [ticket + regular rate x (visits per year - 1) x ticket]
Program cost           = client discounts + partner perks and materials + events + owner hours x hourly value
```

Shared inputs:

| Input | Low | Base | High |
|---|---|---|---|
| New clients per active partner per month | 0.3 | 1 | 2 |
| Share of partner-referred first-timers who become regulars | 45% | 55% | 65% |
| First-visit discount | $15 | $15 | $15 |
| Visits per year for a regular | 7 | 7 | 7 |

The ticket, 55% and 7 visits are the [standard example salon](../customer-lifetime-value-unit-economics/standard-assumptions.md). Mobile uses $107, 8 visits, and 60% / 70% / 80%.

Expected first-12-month revenue per new client at an $85 ticket: $85 + regular rate x 6 x $85 = **$315 low, $366 base, $417 high**. Mobile: **$556 / $631 / $706**.

## Scenario A: Home-based or solo groomer

4 active partners; ticket $85; owner time 2 hours a week in the first two months, then 1 hour a week (about 60 hours a year) valued at $30.

| | Low | Base | High |
|---|---|---|---|
| New clients per year | 14 | 48 | 96 |
| First-12-month revenue | $4,400 | $17,500 | $40,000 |
| Discounts | $210 | $720 | $1,440 |
| Materials, treats, perks | $400 | $400 | $400 |
| Owner time | $1,800 | $1,800 | $1,800 |
| **Total cost** | **$2,410** | **$2,920** | **$3,640** |
| Cost per new client | $172 | $61 | $38 |

**Capacity check.** A solo groomer doing 5 to 6 dogs a day serves roughly 250 to 350 regular clients in total (unsourced estimate; see [`../../02-pet-grooming/capacity-scheduling/`](../../02-pet-grooming/capacity-scheduling/)). The high case, about 62 new regulars in a year, cannot be absorbed by a groomer who is already 85% full. For a solo operator the real ceiling is open slots, not partner yield: at base case, four partners replace normal attrition and fill the book; beyond that the value shifts to selectivity and price ([`by-stage.md`](by-stage.md)).

## Scenario B: Independent salon, three groomers

10 active partners; ticket $85; a partner lead spending 2 hours a week (100 hours at $25) plus owner 30 hours at $40; two pet events a year at $700 each all-in, adding 8 new clients each in the base case (4 low, 12 high).

| | Low | Base | High |
|---|---|---|---|
| New clients from partners | 36 | 120 | 240 |
| New clients from events | 8 | 16 | 24 |
| Total new clients | 44 | 136 | 264 |
| First-12-month revenue | $13,800 | $49,700 | $110,000 |
| Discounts | $660 | $2,040 | $3,960 |
| Materials, perks, staff-dog grooms | $1,200 | $1,200 | $1,200 |
| Events | $1,400 | $1,400 | $1,400 |
| Chamber dues | $400 | $400 | $400 |
| Staff and owner time | $3,700 | $3,700 | $3,700 |
| **Total cost** | **$7,360** | **$8,740** | **$10,660** |
| Cost per new client | $167 | $64 | $40 |

At the base case, 136 new clients produce about 75 new regulars, worth roughly 75 x 7 x $85 = $44,600 a year in later years, before any leave. That is the same clients seen a year on, so do not add it to the $49,700. In calendar year one, expect about $30,600: 136 first visits ($11,560) plus half of the $38,100 of return visits.

## Scenario C: Mobile groomer, one van

5 active partners, two of them apartment communities with a monthly grooming day; ticket $107; owner time 70 hours at $40.

| | Low | Base | High |
|---|---|---|---|
| New clients per year | 18 | 60 | 120 |
| First-12-month revenue | $10,000 | $37,900 | $84,700 |
| Total cost (discounts, materials, insurance certificates, time) | $3,500 | $4,100 | $5,000 |
| Cost per new client | $194 | $68 | $42 |

**Route density** (another view of the same dogs, not an extra line): two building days a month at 6 dogs instead of 4 would be about 2 x 2 x $107 x 12 = $5,140 a year from the same working hours. Many of those dogs are the new clients already counted in the table, so do not add the two. The figure also assumes both days fill from month one; a small building may never reach six dogs ([dog-count math](../route-density-neighborhood-marketing/property-manager-pitch-and-proposal.md)).

## Scenario D: Multi-location (per location)

Use Scenario B per location, then add regional accounts. One property-management company with 10 pet-friendly communities, each yielding 1 new client a month across the nearest locations, adds 120 new clients a year, about $44,000 of first-12-month revenue at base assumptions, from a single relationship. At the low yield (0.3 a month, 45% regulars) it is 36 clients and about $11,300. Central cost: roughly 60 hours of a marketing manager's time plus kits.

## From revenue to profit

Revenue is not margin. Apply your own contribution margin from [`../customer-lifetime-value-unit-economics/contribution-margin.md`](../customer-lifetime-value-unit-economics/contribution-margin.md). Illustration: if a commissioned groomer is paid 50%, then payroll tax, supplies and card fees leave the salon about 40 cents of each new dollar ([working](../customer-lifetime-value-unit-economics/standard-assumptions.md)). For Scenario B:

| | Low | Base |
|---|---|---|
| Kept from first-12-month revenue at 40% | $5,500 | $19,800 |
| Program cost | $7,360 | $8,740 |
| Result | **Loses about $1,900** | Gains about $11,100 (2.3 to 1) |
| Same, on calendar-year sales only | Loses more | About $12,200 kept, 1.4 to 1 |

Later years improve because acquisition cost is not paid again. An owner-operator with no commission to pay keeps far more per dollar, but only if the slots were otherwise empty.

## Sensitivity: what moves the result most

1. **New clients per partner per month.** The range of 0.3 to 2 swamps everything else. It is driven by partner choice and by moving partners up the trust-transfer ladder ([`frameworks.md`](frameworks.md)).
2. **Regular rate.** Each 10 points is worth about $51 of first-12-month revenue per new client at an $85 ticket, and far more over the client's life. It is driven by first-visit experience and rebooking.
3. **Owner time.** In every scenario time is the largest cost. Packets and briefed staff produce clients without ongoing hours; scattered card drops and weekly networking meetings do not.
4. **Discount size.** Nearly irrelevant: doubling the offer to $30 adds only $15 per client.

## Compared with other channels

Set partner cost per new client beside your paid channels in [`../customer-lifetime-value-unit-economics/cac-and-payback.md`](../customer-lifetime-value-unit-economics/cac-and-payback.md) and client referrals in [`../referrals-word-of-mouth/revenue-impact.md`](../referrals-word-of-mouth/revenue-impact.md). Two differences to remember: partnership results arrive slowly (expect little in the first 60 days), and they persist after you stop spending, unlike ads.

## What the low case teaches

In every low case, cost per new client is $165 to $195, which is poor. The low case is what happens with card drops, no champions and no follow-up. The decision is therefore not "partnerships or not" but "do them properly or not at all". If after two quarters you are at the low-case yield, fix the mechanics ([`mistakes.md`](mistakes.md)) or reallocate the hours.

## How a groomer makes money with this

- Copy the scenario nearest your business into a spreadsheet and enter your ticket, capacity and hourly value.
- Set a base-case target (for example 4 active partners, 4 new clients a month) and a stop-loss (about 1 new client a month or fewer in total after two quarters means change approach).
- Put effort where the sensitivity is: partner selection and regular rate first, discounts last.
- If your book is nearly full, value partnerships by the price increase and selectivity they allow, not by client count.
