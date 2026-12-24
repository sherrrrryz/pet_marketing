---
title: Paid Social Revenue Impact Estimate
domain: marketing
type: paid-social
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [examples.md, benchmarks.md, metrics.md, frameworks.md, ../customer-lifetime-value-unit-economics/clv-calculation.md, ../customer-lifetime-value-unit-economics/allowable-acquisition-cost.md, ../customer-lifetime-value-unit-economics/cac-and-payback.md, ../paid-search/revenue-impact.md, ../marketing-budgeting-planning/roi-and-payback-rules.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Revenue Impact

A model, not a promise. Inputs marked (assumed) are unsourced planning estimates. Client value figures come from the salon model in [allowable-acquisition-cost.md](../customer-lifetime-value-unit-economics/allowable-acquisition-cost.md): a kept new client is worth $365.50 of revenue and $146 of contribution in the first 12 months, and $537 of contribution over a lifetime; allowable acquisition cost is $90 on a six-month payback. Contribution is after 50% groomer commission, payroll tax, supplies and card fees, but before rent. It is not owner profit. All are [standard assumptions](../customer-lifetime-value-unit-economics/standard-assumptions.md), not benchmarks.

## The equation

```
New clients per month = spend ÷ CPL × lead-to-kept-visit rate
Cost per new client   = CPL ÷ lead-to-kept-visit rate (+ offer + fees per client)
Lifetime return       = new clients × CLV
```

## Base case: salon, $600 a month, cold lead campaign

| Line | Hoped-for CPL | Published CPL | Basis |
|---|---|---|---|
| Spend | $600 | $600 | Assumed |
| CPL | $22 | $38.09 | $22 is an optimistic assumption with no source. $38.09 is Personal Services, the nearest category; no pet figure exists ([LocaliQ 2026](https://localiq.com/blog/facebook-advertising-benchmarks/)) |
| Leads | 27.3 | 15.8 | Calculation |
| Lead-to-kept-visit | 28% | 28% | Assumed |
| Kept new clients | 7.6 | 4.4 | Calculation |
| First-visit offer | $15 each | $15 each | Assumed |
| Total cost, ads plus offers | $715 | $666 | Calculation |
| **Cost per new client** | **$94** | **$151** | Ceiling is $90 |
| First-year revenue | $2,791 | $1,612 | × $365.50 |
| First-year contribution | $1,115 | $644 | × $146 |
| **First-year contribution minus cost** | **+$400** | **−$22** | Before rent |
| Lifetime contribution minus cost | +$3,386 | +$1,702 | × $537; depends on clients staying for years |

Even the hoped-for case is slightly over the $90 ceiling. Dropping the $15 offer, or lifting the kept rate from 28% to 30%, brings it under. At the published price, the campaign roughly breaks even in a year.

**Do not multiply one month by 12 for this year's budget.** Twelve months at $22 a lead brings about 92 clients and costs about $8,575. Because clients arrive through the year, they average $225 of revenue and $90 of contribution each by December 31: about $20,600 of revenue and $8,250 of contribution. Year one therefore ends about $330 short; the gain comes in year two.

## Sensitivity: the two inputs that matter

Cost per new client, before offers:

| CPL \ lead-to-kept-visit | 15% | 25% | 35% | 45% |
|---|---|---|---|---|
| $12 | $80 | $48 | $34 | $27 |
| $20 | $133 | $80 | $57 | $44 |
| $27 (published all-industry average) | $180 | $108 | $77 | $60 |
| $38 (published Personal Services average) | $253 | $152 | $109 | $84 |
| $51 (published Beauty & Personal Care average) | $340 | $204 | $146 | $113 |

Against a $90 ceiling (or $75 after a $15 offer), the combinations that work are in the top right. At the $27.39 average a groomer needs 30% of leads to become kept visits, or 37% with the $15 offer. At $38.09 it takes 42%, or 51% with the offer. Halving CPL and doubling the booking rate have the same effect; the booking rate is usually cheaper to move.

## By scenario

All hypothetical; details in [examples.md](examples.md).

| Scenario | Monthly spend | New or returned clients | Cost each | Comment |
|---|---|---|---|---|
| Lapsed-list ads | $50 to $100 | 5 to 10 reactivated | $8 to $15 | Tiny audience caps the volume |
| Retargeting | $90 to $150 | 2 to 5 | $30 to $50 | Capped by site traffic |
| Cold, salon | $600 | 4 to 8 | $94 to $151 with offer | Near or over the $90 ceiling; needs fast follow-up |
| Cold, mobile zone | $450 | 4 to 5 in-zone | $90 to $110 | Under the $146 in-zone ceiling |
| Launch, pre-opening | $1,500 | 30 to 80 founding clients | $20 to $50 | Best case; a published franchise case reported about $13 per member ([Digital Resource](https://www.yourdigitalresource.com/case-studies/scenthound-waco), agency-reported) |
| Cold, book already full | any | n/a | n/a | Negative: displaces nothing, costs money |

## Payback timing

At $33.89 of contribution per visit, a $94 client is not paid back on visit one. A client who becomes a regular pays back on the third visit, about 15 weeks at one visit every 7½ weeks. Counting the 45% who do not come back, the group as a whole pays back around the time of the fifth visit, about 30 weeks. Two consequences:

1. Cash goes out four to seven months before it comes back. Do not fund ads from money needed for payroll.
2. A client who never returns is a loss of about $60. Rebooking at checkout is part of the ad campaign ([../retention-loyalty-memberships/rebooking-systems.md](../retention-loyalty-memberships/rebooking-systems.md)).

## What caps the upside

- **Capacity.** One groomer does 5 to 8 dogs a day (assumed). Eight new clients use about 34 slots in their first year (8 × 4.3 visits). A full column at 6 dogs a day, 5 days, 50 weeks is 1,500 grooms, or about 214 regulars at 7 visits a year. Ads only matter until that number is reached.
- **Audience size.** A 5-mile suburban radius may hold 30,000 to 80,000 adults on Meta (assumed; Ads Manager shows the estimate). At $20 a day you reach most of them in a month; beyond roughly $40 to $60 a day frequency climbs and CPL rises (assumed).
- **Dog ownership.** Only a share of households in the radius have a dog that needs professional grooming; the rest of your impressions are waste by design. Market sizing: [../market-research-segmentation/local-market-sizing.md](../market-research-segmentation/local-market-sizing.md).

## Paid social versus the alternatives for the same $600

These options reach some of the same people and fill the same slots, so do not add them together.

| Use of $600 | Likely new or retained clients (all assumed) |
|---|---|
| Cold Meta lead campaign | 4 to 8 |
| Search ads at $31.50 per lead and 50% kept (see [../paid-search/revenue-impact.md](../paid-search/revenue-impact.md)) | 9 to 10 |
| Referral rewards at $30 per referred client ([../referrals-word-of-mouth/referral-incentive-economics.md](../referrals-word-of-mouth/referral-incentive-economics.md)) | Up to 20, if clients actually refer |
| Win-back texts plus $10 offers ([../lapsed-customer-reactivation/win-back-offers.md](../lapsed-customer-reactivation/win-back-offers.md)) | 20+ reactivated, limited by list size |

Paid social is rarely the first-best use of the first $600. Its advantages are that it scales on demand, works before anyone knows you, and can aim at a specific neighborhood or segment.

## How a groomer makes money with this

- Put your own CPL and booking rate into the sensitivity table after two weeks; if you are outside the workable corner, fix follow-up before spending more.
- Spend the first $50 to $150 a month on lapsed and warm audiences; that tier returns the most per dollar.
- Fund cold campaigns only for capacity you have, and stop the month the column fills.
- Plan cash: expect payback on a regular's third visit and protect it by rebooking every ad-sourced client at checkout.
