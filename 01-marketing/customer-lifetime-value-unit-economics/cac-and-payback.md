---
title: Customer Acquisition Cost and Payback Period
domain: marketing
type: customer-lifetime-value-unit-economics
angle: cac-and-payback
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [allowable-acquisition-cost.md, clv-calculation.md, worked-models.md, ../marketing-analytics-attribution/how-did-you-hear.md, ../marketing-analytics-attribution/call-and-booking-attribution.md, ../paid-search/budget-and-bidding.md, ../paid-search/local-services-ads.md, ../referrals-word-of-mouth/referral-incentive-economics.md, ../marketing-budgeting-planning/roi-and-payback-rules.md, ../offers-pricing-psychology/first-visit-offers.md]
sourcing: mixed
last_updated: 2026-12-24
---

# CAC and payback

## Definition

CAC = total cost of acquiring new clients in a period ÷ number of new clients who completed a first paid visit in that period.

Count a client when the dog has been groomed and paid for, not when a lead calls. Leads that never show are a cost, not a client.

## What goes in the numerator

| Include | Often forgotten |
|---|---|
| Ad spend (Google, Meta, Nextdoor, mail) | Agency or freelancer fees |
| Listing and lead-marketplace fees | First-visit discount given to the new client |
| Print, signage produced for a campaign | Referral reward paid to the referrer |
| Share of website and call-tracking cost | Your own hours on marketing, at your imputed wage |

A $20 new-client discount is acquisition cost just as much as $20 of ad spend. Leaving it out is the most common way CAC gets understated.

## Three versions, three uses

1. **Paid CAC by channel:** one channel's cost ÷ clients from that channel. Use it to decide whether to scale or stop that channel.
2. **Blended CAC:** all marketing cost ÷ all new clients, including free referrals and walk-bys. Use it for the annual budget and to watch overall efficiency.
3. **Marginal CAC:** the cost of the *next* client from a channel. As you raise a Google Ads budget, the extra clicks cost more and convert worse. If raising spend from $500 to $800 a month takes you from 8 to 11 clients, the marginal CAC is $300 ÷ 3 = $100, even though the average is $73 (hypothetical). Decide on marginal, not average.

## Building CAC from funnel numbers

CAC = cost per lead ÷ (lead-to-booked rate × show rate).

Published reference points for cost per lead:

- Google and Microsoft search ads, Animals and Pets category: average cost per lead $31.50, cost per click $4.06, conversion rate 16.22% ([LocaliQ / WordStream, 2026](https://localiq.com/blog/search-advertising-benchmarks/), campaigns run April 2025 to March 2026). The category covers all pet businesses, not grooming alone.
- Google Local Services Ads, mobile pet grooming: $17.12 per lead in one lead vendor's Q1 2026 data ([99 Calls](https://blog.99calls.com/2026/05/07/lsa-cost-per-lead-by-industry-for-service-contractors/)). Google publishes no official figure.

Hypothetical channel table for the salon in [worked-models.md](worked-models.md) (lead-to-first-visit rates and non-search costs are unsourced estimates):

| Channel | Cost per lead | Lead → first visit | Extra cost per client | CAC |
|---|---|---|---|---|
| Google Search ads | $31.50 | 50% | none | $63 |
| Local Services Ads | $17.12 | 50% | none | $34 |
| Referral program | none | n/a | $20 credit to referrer + $10 off for friend | $30 |
| Postcards (5,000 at $0.45, 0.4% respond) | n/a | n/a | $15 first-visit offer | $128 |
| Google Business Profile (organic) | owner time 4 h/month at $30 ÷ 10 clients | | | $12 |

The lead-to-first-visit rate is the lever you control. Answering the phone and replying to web leads fast moves a 50% rate more cheaply than any bid change ([../booking-funnel/missed-calls-and-speed-to-lead.md](../booking-funnel/missed-calls-and-speed-to-lead.md)). At $31.50 a lead, going from 50% to 65% drops CAC from $63 to $48.

## Payback period

Payback is how long until a new client's contribution has repaid the CAC. Two views:

**A retained client.** Visits to pay back = CAC ÷ contribution per visit. Salon: $63 ÷ $33.89 = 1.9, so the second visit.

**A cohort (the honest view).** Not everyone returns, so the returners must also pay for the ones who do not. Per 10 new salon clients at $63 CAC ($630 spent), with 55% becoming regulars:

| Visit | Clients | Contribution | Cumulative |
|---|---|---|---|
| 1 (week 0) | 10 | $339 | $339 |
| 2 (about week 7) | 5.5 | $186 | $525 |
| 3 (about week 15) | 5.5 | $186 | **$712** |

The cohort pays back on the third visit, around week 15.

Spreadsheet (B13 CAC, B21 contribution per visit, B10 regular rate, B9 visits per year):

```
Payback in visits:  =ROUNDUP(1+MAX(0,(B13-B21)/(B10*B21)),0)
Payback in weeks:   =(ROUNDUP(1+MAX(0,(B13-B21)/(B10*B21)),0)-1)*52/B9
```

### What is a good payback?

Software investors use a 12-month guideline, later loosened ([For Entrepreneurs](https://www.forentrepreneurs.com/saas-metrics-2/)). A grooming shop has no outside investors funding the wait, and its clients visit every 4 to 8 weeks, so a tighter standard is reasonable (unsourced rules of thumb):

| Payback | Read |
|---|---|
| First visit | Excellent. Scale until marginal CAC rises or the book fills |
| By the third visit (about 3 to 4 months) | Healthy for a commission salon |
| 4 to 6 months | Acceptable only with a proven second-visit rate and cash in the bank |
| Over 6 months | Stop or fix the channel |

Owner-operators with 85%+ contribution margins nearly always pay back on visit one, before counting their own wage. For them payback is not the test; capacity is.

## First-visit offers and payback

A discount both raises CAC and lowers first-visit contribution, and can attract clients who return less. Worked case in [examples.md](examples.md); offer design in [../offers-pricing-psychology/first-visit-offers.md](../offers-pricing-psychology/first-visit-offers.md).

## Tracking so the number is real

- Ask every new client how they found you and record it in one fixed field ([../marketing-analytics-attribution/how-did-you-hear.md](../marketing-analytics-attribution/how-did-you-hear.md)).
- Use a tracked number or booking link per paid channel ([../marketing-analytics-attribution/call-and-booking-attribution.md](../marketing-analytics-attribution/call-and-booking-attribution.md)).
- Expect 10% to 30% "unknown" (unsourced estimate). Spread unknowns across channels in proportion, or report them as their own row; do not assign them all to the channel you like.

## How a groomer makes money with this

- Build the channel table above with last quarter's real spend and new-client counts. Rank channels by CAC, then by CLV of the clients each brings ([clv-calculation.md](clv-calculation.md)).
- Stop any channel whose cohort payback is beyond six months. Move that money to the channel with the lowest marginal CAC that still has room.
- Before raising a bid or budget, fix lead handling: one missed call at a $31.50 cost per lead is $31.50 thrown away plus a lost client worth hundreds.
- Add the discount and referral reward lines to your CAC from today, so offers are judged on the same basis as ads.
