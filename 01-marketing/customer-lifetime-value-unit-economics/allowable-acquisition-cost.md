---
title: Allowable Acquisition Cost — The Most You Should Pay for a New Client
domain: marketing
type: customer-lifetime-value-unit-economics
angle: allowable-acquisition-cost
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [cac-and-payback.md, clv-calculation.md, capacity-and-utilization-economics.md, worked-models.md, ../marketing-budgeting-planning/budget-sizing.md, ../marketing-budgeting-planning/channel-allocation.md, ../paid-search/budget-and-bidding.md, ../referrals-word-of-mouth/referral-incentive-economics.md, ../offers-pricing-psychology/first-visit-offers.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Allowable acquisition cost

Allowable acquisition cost (AAC) is a ceiling you set *before* you spend: the most a new client may cost, across ads, discounts and rewards combined. It turns CLV into a bid limit, a referral reward and a first-visit offer. All figures are hypothetical and come from [worked-models.md](worked-models.md).

## The three limits

Compute all three and use the lowest.

### 1. The value limit

AAC ≤ new-client CLV ÷ target ratio.

The usual target ratio is 3, borrowed from software ([For Entrepreneurs](https://www.forentrepreneurs.com/ltv-cac/)). The reason for a cushion is real in any industry: CLV is a forecast, fixed costs still need covering, and some spend is wasted. Salon: $537 ÷ 3 = **$179**.

### 2. The cash limit

AAC ≤ contribution a new client produces inside your payback window.

With a 6-month window: first-visit contribution + regular rate × contribution × further visits in 6 months. Salon: $33.89 + 0.55 × $33.89 × 3 = **$90**.

```
=B21+B10*B21*ROUNDDOWN(B9/2,0)
```

Pick the window by how much cash you hold. One month of fixed costs in the bank: use 3 months. Three months or more: 6 months is fine (unsourced rule of thumb).

### 3. The capacity limit

A new client is only worth their contribution if there is a slot for them.

- Utilization under about 85%: no adjustment.
- 85% to 95%: you are filling awkward slots. Count only clients who can take off-peak times, or scale AAC down (for example by half).
- Full with a waitlist: AAC for general acquisition is close to **zero**. A new client only helps if they are better than the one they replace (higher contribution per hour, closer on the route, more frequent) or if they let you raise prices.

The 85% and 95% thresholds are working conventions (unsourced), because a schedule is never perfectly fillable; see [capacity-and-utilization-economics.md](capacity-and-utilization-economics.md).

## Results for the four hypothetical models

| | Value limit (CLV ÷ 3) | Cash limit (6 months) | Capacity status | AAC to use |
|---|---|---|---|---|
| Salon, 80% utilized | $179 | $90 | Slack | **$90** |
| Mobile van, after owner wage | $363 | $146 | Full | **$0 general; up to $146 for a client in a target zone** |
| Mobile van with empty weekdays, after owner wage | $363 | $146 | Slack | **$90 for a first test, $146 at most** |
| Home-based, after owner wage | $154 | $59 | Full | **$0 general; up to $59 to replace churn** |
| Chain location, 78% utilized | $130 | $86 | Slack | **$86** |

Owner-operators should use the after-wage figures. Before imputing a wage the mobile model shows $858 and $346, which invites overspending to buy yourself more work at your own expense.

## Turning AAC into operating limits

**A maximum cost per lead.** Max CPL = AAC × lead-to-first-visit rate. Salon: $90 × 50% = $45. The category average for Animals and Pets search ads is $31.50 per lead ([LocaliQ, 2026](https://localiq.com/blog/search-advertising-benchmarks/)), so average performance fits; a campaign running at $60 a lead does not.

**A maximum cost per click.** Max CPC = max CPL × landing-page conversion rate. At a 12% conversion rate, $45 × 0.12 = $5.40.

**A first-visit offer budget.** Offer + media cost must fit inside AAC together. If ads cost $63 per client, the salon has $27 of room, so "$15 off your first groom" fits and "50% off" ($42.50) does not.

**A referral reward.** Referred clients need no ad spend, so nearly the whole AAC is available, but there is no need to spend it all. A $20 credit to the referrer plus $10 off for the friend is $30, about a third of AAC, and referred clients often retain better. Economics in [../referrals-word-of-mouth/referral-incentive-economics.md](../referrals-word-of-mouth/referral-incentive-economics.md).

**A reactivation budget.** A lapsed client who returns is worth roughly a regular's remaining value at a lower retention rate. If a win-back text costs cents and a $10 offer is redeemed by 1 in 10 recipients, the cost per returning client is near $10 to $15. Some would have come back anyway, so the real cost per *extra* client is about $29 with your time included ([model](../lapsed-customer-reactivation/revenue-impact.md)), still far under AAC. This is why reactivation comes before cold acquisition ([../lapsed-customer-reactivation/win-back-offers.md](../lapsed-customer-reactivation/win-back-offers.md)).

## AAC by segment

One ceiling for everyone overpays for weak clients and underpays for strong ones. Using the segment CLVs in [clv-calculation.md](clv-calculation.md):

| Segment | Regular CLV | Sensible AAC |
|---|---|---|
| Doodle or drop-coat on a 6-week cycle | about $2,700 | Up to the cash limit for that segment; worth a dedicated landing page and ad group |
| Short-coat, occasional bath | about $150 | Under $30; take them from organic and referral, do not bid for them |

Practical uses: bid on "doodle grooming near me" style terms separately from generic terms ([../paid-search/keywords-and-negatives.md](../paid-search/keywords-and-negatives.md)); aim mail at neighborhoods that match the high-value segment ([../direct-mail-offline/mailing-lists-and-targeting.md](../direct-mail-offline/mailing-lists-and-targeting.md)).

## When to raise or lower AAC

| Situation | Move |
|---|---|
| Regular rate improves | Raise. Recompute; each 10 points is worth about $92 of CLV in the salon model |
| Just raised prices | Raise slightly; contribution per visit is higher |
| Hired a groomer, new capacity empty | Raise for 90 days; an empty paid chair costs more than an expensive client |
| Book over 90% full | Lower toward zero; shift effort to price and mix |
| Cash tight | Shorten the payback window to 3 months |
| Channel brings one-visit bargain hunters | Lower for that channel only, using its own second-visit rate |

## How a groomer makes money with this

- Compute your three limits and write the lowest on the first line of your marketing plan.
- Convert it to a maximum cost per lead and compare with each channel's actual figure. Cut what is over; raise budget on what is under and still has room.
- Size your first-visit offer and referral reward from AAC instead of copying a competitor's coupon.
- If you are full, set AAC to zero for general ads, keep only the spend that brings your best segment or your tightest route zone, and put the saved budget toward a price increase communication ([../offers-pricing-psychology/price-increase-playbook.md](../offers-pricing-psychology/price-increase-playbook.md)).
