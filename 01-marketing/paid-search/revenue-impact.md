---
title: Paid Search Revenue Impact Model
domain: marketing
type: paid-search
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [frameworks.md, benchmarks.md, metrics.md, budget-and-bidding.md, examples.md, ../customer-lifetime-value-unit-economics/clv-calculation.md, ../customer-lifetime-value-unit-economics/cac-and-payback.md, ../customer-lifetime-value-unit-economics/contribution-margin.md, ../customer-lifetime-value-unit-economics/worked-models.md, ../retention-loyalty-memberships/rebooking-systems.md, ../marketing-budgeting-planning/roi-and-payback-rules.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Paid Search Revenue Impact

What a dollar of paid search returns to a grooming business, which inputs move the answer most, and when the answer is negative. The model is hypothetical; only the click and lead costs are sourced. Replace every assumption with your own numbers.

## The model shop

These are the shared [standard assumptions](../customer-lifetime-value-unit-economics/standard-assumptions.md). They are assumptions, not industry data.

| Input | Value | Basis |
|---|---|---|
| Cost per click | $4.06 | Animals & Pets average, [LocaliQ](https://localiq.com/blog/search-advertising-benchmarks/) |
| Cost per lead | $31.50 | Same source |
| Lead → kept first appointment | 50% | Unsourced assumption |
| Average ticket | $85 | Assumption |
| New clients who become regulars | 55% | Assumption |
| Visits in first 12 months, regulars | 7, first visit included | Assumption (about every 7½ weeks) |
| Contribution per groom | $33.89 (39.9%) | After 50% commission, payroll tax, supplies and card fee; [how it is built](../customer-lifetime-value-unit-economics/contribution-margin.md) |

## Per-client math

```
Cost per new client           = $31.50 ÷ 50%              = $63
Visits per new client, year 1 = 1 + 55% × 6               = 4.3
First-year revenue            = $85 × 4.3                 = $365.50
First-year contribution       = $33.89 × 4.3              = $146
Left after ads                = $146 − $63                = $83
Return on ad spend (revenue)       = $365.50 ÷ $63        = 5.8x
Return on ad spend (contribution)  = $146 ÷ $63           = 2.3x
```

"Left after ads" is contribution, not profit. Rent and other fixed costs still come out of it.

**Payback.** The first visit contributes $33.89 against a $63 cost, so a one-visit client loses $29. A regular covers the cost on the second visit ($67.78, about week 7 or 8) and contributes $237 over the year. The whole return comes from the clients who come back.

## Monthly budget view

| Monthly spend | Leads | New clients | Regulars gained | First-year revenue from that month's cohort | First-year contribution | Left after ads |
|---|---|---|---|---|---|---|
| $300 | 9.5 | 4.8 | 2.6 | $1,740 | $694 | $394 |
| $600 | 19 | 9.5 | 5.2 | $3,481 | $1,388 | $788 |
| $1,200 | 38 | 19 | 10.5 | $6,962 | $2,776 | $1,576 |

**The first calendar year looks smaller.** Run $600 a month from January and you gain about 114 new clients for $7,200. Clients who arrive in October cannot fit seven visits before December, so the average is $90 of contribution inside the year ([why](../customer-lifetime-value-unit-economics/standard-assumptions.md)): about $10,300, or $3,100 after ads. The rest arrives the next year.

**Slots needed.** Those 114 clients take about 490 grooms over their own first 12 months, eight or nine a week on average. If those slots do not exist, the model does not apply ([when not to run ads](when-not-to-run-ads.md)).

Returns flatten as spend rises: the best searches in a small radius are finite, so the second $600 usually buys fewer clients than the first (unsourced generalization).

## Sensitivity: what moves the answer

First-year contribution left after ads per $600 of spend, changing one input at a time:

| Change | Cost per new client | Left after ads | vs. base |
|---|---|---|---|
| Base case | $63 | $788 | |
| Lead-to-appointment 35% (missed calls) | $90 | $372 | −53% |
| Lead-to-appointment 65% (fast answer, online booking) | $48 | $1,204 | +53% |
| Regular rate 30% instead of 55% | $63 | $304 | −61% |
| Regular rate 70% | $63 | $1,078 | +37% |
| CPL $45 (weak page, broad keywords) | $90 | $372 | −53% |
| CPL $22 (tight keywords, strong page) | $44 | $1,387 | +76% |
| Ticket $100, groomer still on 50% | $63 | $1,056 | +34% |
| Commission 60% instead of 50% | $63 | $413 | −48% |

Do not add rows together. They act on the same clients.

Reading the table:

1. **Rebooking moves the result as much as anything in the ad account**, and it is not an advertising setting. See [rebooking systems](../retention-loyalty-memberships/rebooking-systems.md).
2. **Answering the phone** matters as much: going from 35% to 65% of leads booked more than triples what is left. See [missed calls and speed to lead](../booking-funnel/missed-calls-and-speed-to-lead.md).
3. **Cost per lead** is where keywords, negatives and the landing page pay off.
4. **Cost per click** on its own matters least. Do not chase cheap clicks.

## Break-even lines

Paid search loses money in year one when first-year contribution per client is below cost per new client.

```
Break-even regular rate = (CAC ÷ contribution per visit − 1) ÷ (visits − 1)
                        = ($63 ÷ $33.89 − 1) ÷ 6 = 14.3%
```

That looks forgiving, but cash comes back slowly:

| Payback window | Follow-up visits a regular fits in | Regular rate needed at $63 | At $90 |
|---|---|---|---|
| 90 days | 1 | 86% | Not possible (over 100%) |
| 6 months | 3 | 29% | 55% |
| 12 months | 6 | 14% | 28% |

This is why many shops feel that ads "don't work" in the first quarter even when the year comes out ahead. It is also where the $90 ceiling comes from: at 55% regulars, $90 is exactly what comes back within six months.

Break-even cost per new client at different regular rates:

| Regular rate | Break even within 6 months | Break even within 12 months |
|---|---|---|
| 20% | $54 | $75 |
| 35% | $69 | $105 |
| 55% | $90 | $146 |
| 65% | $100 | $166 |

Use the six-month column as your spending limit and treat the 12-month one as the point where the channel is losing money ([allowable acquisition cost](../customer-lifetime-value-unit-economics/allowable-acquisition-cost.md)).

## Pay-per-lead comparison

At $21.72 a lead, the average one vendor reports for five mobile grooming accounts ([benchmarks.md](benchmarks.md)), and the same 50% booking rate, cost per new client is $43 and $600 of spend leaves about $1,410. The lead price in your own account decides this.

## By business type

| Type | What changes | Effect |
|---|---|---|
| Salon | Base case | First-year contribution $146 a client |
| Mobile | $107 ticket, 70% regulars, 8 visits; $38.45 a groom after paying the owner a wage | First-year contribution $227 a client; capacity fills fast, so campaigns run in bursts |
| Home-based | $70 ticket, 65% regulars; $65.03 a groom in cash, $20.03 after a wage | First-year contribution $98 after the owner's wage, so $63 a client leaves only $35; keep budgets small |
| Multi-location | Volume supports automated bidding; management fees enter the cost | Model per location; include fees in CAC |

## What the model leaves out

- **Referrals and reviews from acquired clients** add value not counted here ([referrals](../referrals-word-of-mouth/_overview.md)).
- **Add-ons and retail** raise ticket ([upsell](../upsell-cross-sell-average-ticket/_overview.md)).
- **No-shows**: the 50% is leads to *kept* appointments, so do not take no-shows off again.
- **Attribution leakage**: some ad-driven clients call from a saved number and are never tagged.
- **Cannibalization**: some ad clickers, especially on brand terms, would have come anyway. If a fifth would have, the real cost is $79 a client, not $63 ([how to test it](competitor-and-brand-bidding.md)).
- **Owner time**: about 2 hours a month.
- **Years two and beyond**: regulars who stay extend the return; see [CLV calculation](../customer-lifetime-value-unit-economics/clv-calculation.md).

## How a groomer makes money with this

- Put your own five numbers into the per-client math: cost per lead, lead-to-appointment rate, ticket, regular rate, contribution per groom. It takes ten minutes and tells you your maximum cost per new client.
- If your regular rate is under about 30%, average ads do not pay back in six months. Fix rebooking first; each point of rebooking raises the return on every future ad dollar.
- Fix phone answering before optimizing ads; a move from 35% to 65% lead-to-appointment more than triples what is left after ads.
- Judge the channel on 12-month cohort contribution, but plan cash for a payback of up to six months.
- Stop adding budget when new slots run out or cost per new client passes your six-month figure ($90 in the example).
