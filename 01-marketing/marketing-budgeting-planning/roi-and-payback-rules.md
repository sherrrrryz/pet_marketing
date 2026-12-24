---
title: ROI and Payback Rules — When to Start, Scale, Hold or Stop Spending
domain: marketing
type: marketing-budgeting-planning
angle: roi-and-payback-rules
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [paying-for-growth-cash-flow.md, budget-sizing.md, channel-allocation.md, metrics.md, mistakes.md, ../customer-lifetime-value-unit-economics/cac-and-payback.md, ../customer-lifetime-value-unit-economics/allowable-acquisition-cost.md, ../customer-lifetime-value-unit-economics/contribution-margin.md, ../marketing-analytics-attribution/attribution-models-and-limits.md, ../marketing-analytics-attribution/call-and-booking-attribution.md, ../experimentation-testing/small-sample-testing.md, ../paid-search/budget-and-bidding.md, ../../04-ai/cost-and-roi/roi-formulas.md]
sourcing: mixed
last_updated: 2026-12-24
---

# ROI and payback rules

The definitions and derivations of CAC, payback and allowable acquisition cost (AAC) live in [../customer-lifetime-value-unit-economics/cac-and-payback.md](../customer-lifetime-value-unit-economics/cac-and-payback.md) and [allowable-acquisition-cost.md](../customer-lifetime-value-unit-economics/allowable-acquisition-cost.md). This page turns them into decision rules for a monthly budget review. The thresholds are working conventions (unsourced) unless a source is given; tighten or loosen them to your cash position.

## Three formulas, one worked example

```
CAC            = channel spend (media + offers + its share of fees) / new clients from the channel
ROI (window)   = (contribution from those clients inside the window − spend) / spend
Payback visits = 1 + (CAC − first-visit contribution) / (regular rate × contribution per visit), rounded up
```

Hypothetical salon from [worked-models.md](../customer-lifetime-value-unit-economics/worked-models.md): $85 ticket, $33.89 contribution per visit, 55% regular rate, 7 visits a year, new-client CLV $537, AAC $90.

One month of search ads: $400 spend, 13 leads, 6 new clients. CAC = $67.

| Window | Contribution from 6 clients | ROI | What it tells you |
|---|---|---|---|
| First visit only | 6 × $33.89 = $203 | −49% | Looks like a loss. This is the view that makes owners cancel good channels |
| 6 months | 6 × $90 = $540 | +35% | Cash is back with a margin |
| Lifetime | 6 × $537 = $3,222 | +706% | The real size of the prize, but a forecast |

Payback: 1 + ($67 − $33.89) ÷ (0.55 × $33.89) = 2.8, so the third visit, about 15 weeks at 7 visits a year.

ROAS on the same month: 6 × $85 = $510 revenue ÷ $400 = 1.3. The number is useless because half the ticket goes to the groomer.

## The rules

**Rule 1. Judge on contribution, never revenue.** Any report from a platform or agency that shows revenue or "conversion value" must be multiplied by your contribution margin (39.9% in the example) before you compare it with spend.

**Rule 2. One ceiling: CAC at or under AAC.** Compare each channel's CAC, including the offers redeemed through it, with AAC. This single test replaces most ROI debates.

**Rule 3. Payback inside the window your cash allows.** Default: within 6 months and no more than 3 visits. With less than one month of fixed costs in the bank, use 3 months.

**Rule 4. Minimum evidence before judging.** Do not start, stop or scale on fewer than about 10 new clients or 30 leads from a channel, or before 60 days, whichever comes later. Small numbers swing wildly; see [../experimentation-testing/small-sample-testing.md](../experimentation-testing/small-sample-testing.md).

**Rule 5. The stop-loss.** Before the evidence threshold is reached, stop early only if a channel has spent 3 × AAC with zero new clients (in the example, $270), or another 3 × AAC for each client it has brought ($540 with one client, $810 with two). Count agency fees and discounts in the spend. That is enough to say something is broken: tracking, targeting or the landing page. Fix and relaunch, or drop it.

**Rule 6. Scale in steps.** When CAC is at or under 70% of AAC for two consecutive months and there are open slots, raise that channel's budget by 20% to 25% and wait a month. Large jumps reset ad-platform learning and hide where returns start to fall.

**Rule 7. Watch the marginal client, not the average.** The first $400 of search may buy clients at $67; the next $400 buys the less likely searchers and may cost $110. Compute the CAC of the added spend alone: (new spend − old spend) ÷ (new clients − old clients). Stop scaling when marginal CAC crosses AAC, even if the average still looks fine.

**Rule 8. Discount for clients you would have got anyway.** People who search your business name, existing clients who click an ad, and referred clients who also saw a postcard would mostly have come regardless. Exclude brand-name search conversions and existing clients from a channel's client count. Limits of attribution are covered in [../marketing-analytics-attribution/attribution-models-and-limits.md](../marketing-analytics-attribution/attribution-models-and-limits.md).

**Rule 9. Adjust for quality by channel.** A channel whose clients come back at 35% is not equal to one at 70%. Recompute AAC per channel using its own return rate after 90 days. Treat that as a first look: some second visits never become a routine.

**Rule 10. The capacity override.** When the book is over about 95% full, acquisition ROI is zero by definition no matter what the dashboard says, unless the new client replaces a less valuable one. Cut to brand terms and referral.

**Rule 11. Retention and reactivation spend come first.** A win-back offer that costs $10 to $15 per returning client beats any cold channel ([../lapsed-customer-reactivation/win-back-offers.md](../lapsed-customer-reactivation/win-back-offers.md)). (That is the cost of the offer. Counting your time, and leaving out clients who would have returned anyway, it is about $29 per extra client. The groom itself still carries its normal costs.) Fund it fully before applying rules 2 to 7 to acquisition.

## The monthly decision table

| CAC vs AAC | Sample met? | Slots open? | Decision |
|---|---|---|---|
| Under 70% | Yes | Yes | Scale 20% to 25% |
| 70% to 100% | Yes | Yes | Hold; improve conversion (offer, landing page, phone handling) |
| Over 100% for 60 days | Yes | Any | Cut by half or stop; write down why |
| Any | No | Yes | Keep running unless the stop-loss is hit |
| Any | Any | No | Pause acquisition; keep retention and referral |

## Flat costs and one-off items

Not everything has a clean CAC.

- **Software and tools.** Judge by the cheapest measurable effect. A $55 call-tracking line pays for itself if it lets you cut one $100 mistake a month. An email tool at $13 to $50 pays if it reactivates one lapsed regular a quarter.
- **Vehicle wraps, signage, a website rebuild.** Treat as capital: divide the cost by the months it will last and ask whether the monthly figure would pass rule 2 on the clients you can attribute through "how did you hear".
- **Sponsorships and goodwill.** Cap as a fixed share (for example 3% to 5% of the budget) and do not pretend to measure them.
- **Agency fees.** Add the fee to the channel's spend before computing CAC. A $500 fee on $1,000 of media turns a $63 CAC into $94.

## A caution on stopping everything

Long-run studies of packaged-goods brands that stopped advertising found sales fell on average 16% after one year and 25% after two, with small brands falling fastest ([Ehrenberg-Bass Institute](https://marketingscience.info/news-and-insights/what-happens-when-brands-stop-advertising), 57 cases in one Australian product category). That is mass-market consumer goods, not a local service with a repeat client base, so the numbers do not transfer. The direction matters for one case: a full salon that drops all visibility, including reviews, referral prompts and its Google profile, will feel it a year later when normal churn is not replaced. Pause paid acquisition; never pause the free and retention layers. If you must cut for lack of cash, follow the order in [when cash is tight](../../03-pet-marketing/marketing-budget-and-channel-mix/when-cash-is-tight.md).

## How a groomer makes money with this

- Write AAC, the payback window and the stop-loss amount at the top of your budget sheet. Three numbers.
- At each monthly review, put every channel through the decision table. Record the decision and the reason in one line ([scripts-and-templates.md](scripts-and-templates.md)).
- Recompute the example above with your own ticket and commission. If your first-visit ROI is negative but 6-month ROI is positive, you have the normal healthy pattern; do not cancel.
- Ask any agency to report cost per new client, not clicks or ROAS, and add their fee before comparing with AAC.
