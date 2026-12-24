---
title: How to Calculate Customer Lifetime Value for a Grooming Business
domain: marketing
type: customer-lifetime-value-unit-economics
angle: clv-calculation
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [fundamentals.md, cohort-analysis.md, worked-models.md, contribution-margin.md, ../retention-loyalty-memberships/churn-diagnosis.md, ../retention-loyalty-memberships/rebooking-systems.md, ../lapsed-customer-reactivation/lapsed-segmentation.md]
sourcing: mixed
last_updated: 2026-12-24
---

# CLV calculation

Three methods, from a 10-minute estimate to one built on your own client history. Use method 1 today, method 2 for decisions, method 3 once you have 12 months of data. All dollar examples are hypothetical (salon model in [worked-models.md](worked-models.md)).

## Inputs you need

| Input | Where to get it | Salon example |
|---|---|---|
| Contribution per visit (m) | [contribution-margin.md](contribution-margin.md) | $33.89 |
| Visits per year for a regular (v) | Booking software: visits ÷ active clients over 12 months, regulars only | 7 |
| Regular rate (p2) | New clients who settle into a cycle ÷ all kept new clients. Count those with 3+ visits, for clients who started 6 to 18 months ago. Quick stand-in: share with 2+ visits, which runs a little high | 55% |
| Annual retention of regulars (r) | Clients with 2+ visits in year 1 who also visited in year 2 | 75% |
| Discount rate (d), optional | Your cost of money; 10% is a reasonable placeholder (unsourced estimate) | 10% |

Define "active" before you measure anything: a common working definition for grooming is a visit within the last 12 weeks, or within twice the client's usual interval (unsourced convention). Whatever you pick, keep it fixed.

## Method 1: quick CLV (one line)

CLV = m × v × expected years

Expected years = 1 ÷ (1 − r).

Salon: $33.89 × 7 × 4 = **$949** for a regular.

Weakness: it describes a client who is already a regular. Applied to every new client it overstates value by 77% in this example.

## Method 2: two-stage CLV (use this for acquisition decisions)

New-client CLV = m + p2 × (regular CLV − m)

Everyone gives you one visit. The share who become regulars give you the rest of a regular's value. Regular CLV already includes the first visit, so take it off once.

Salon: $33.89 + 0.55 × ($949 − $33.89) = **$537**.

> **Corrected December 2026.** Earlier versions showed $603. They used a 60% rate and counted the first visit twice (worth about $19 at 55%).

Spreadsheet (inputs in B20 = m, B9 = v, B10 = p2, B11 = r):

```
Regular CLV:       =B9*B20/(1-B11)
New-client CLV:    =B20+B10*(B9*B20/(1-B11)-B20)
```

### Discounted version

Money received in year 4 is worth less than money today. With discount rate d in B12:

```
Discounted regular CLV:     =B9*B20*(1+B12)/(1+B12-B11)
Discounted new-client CLV:  =B20+B10*(B9*B20*(1+B12)/(1+B12-B11)-B20)
```

Salon: regular $746, new client $425. The method is standard: discount each year's margin and multiply by the chance the client is still there ([Gupta, Lehmann and Stuart, *Valuing Customers*](https://business.columbia.edu/sites/default/files-efs/pubfiles/534/Valuing_Customers--JMR_2003.pdf)). That paper's worked case starts a year from now; this version adds the first year's margin up front. For a small shop the undiscounted figure is fine for comparing options; use the discounted one before borrowing money or buying a van on the strength of it.

### Capped version

If your retention is high, the formula can imply impossible lifetimes. Cap it at a horizon N (say 5 years):

```
Capped regular CLV:  =B9*B20*(1-B11^N)/(1-B11)
```

At r = 75% and N = 5 this gives $724 instead of $949, and $413 for a new client. A cap of 5 to 7 years is prudent because dogs age and households move; average dog life expectancy in a large UK study was 11.2 years, and far shorter for some breeds ([Teng et al., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9050668)), and most dogs are not puppies at their first visit with you.

## Method 3: cohort CLV (historic, no assumptions)

Take everyone whose first visit was in a given month at least 12 months ago. Add up all service revenue from them since, multiply by your contribution margin percentage, divide by the number of clients in the cohort. That is realized 12-month CLV per new client, with no formula. Steps and formulas are in [cohort-analysis.md](cohort-analysis.md).

Use it to check method 2. In the hypothetical salon, method 2 predicts first-year contribution per new client of about $33.89 × (1 + 0.55 × 6) = $146. If your real 12-month cohort figure is $110, one of your inputs is optimistic, usually visits per year.

## What to include and exclude

- **Include** add-ons and retail margin that the client actually buys ([../upsell-cross-sell-average-ticket/add-on-menu-design.md](../upsell-cross-sell-average-ticket/add-on-menu-design.md)). Retail carries a different margin, so add its contribution, not its revenue.
- **Exclude** tips. They belong to the groomer.
- **Include referrals only as a separate line.** If one in five regulars sends you a new client over their lifetime, referral value = 0.2 × new-client CLV, about $107 here. Keep it visible and separate so that the base number stays honest ([../referrals-word-of-mouth/referral-incentive-economics.md](../referrals-word-of-mouth/referral-incentive-economics.md)).
- **Count by household or by pet, but be consistent.** Per household is better for marketing (you acquire households). A two-dog household is roughly a double client for the price of one acquisition.

## Segment CLV: where the insight is

One average hides everything. Split by:

| Split | Why |
|---|---|
| Acquisition source | Referral clients often retain better than coupon clients; proves which channel deserves budget |
| First service | Clients who start with a full groom vs a nail trim |
| Coat type or breed group | Doodles and drop-coats need frequent grooms; short coats come for baths irregularly |
| Groomer (salon) or location (chain) | A groomer with a 75% second-visit rate creates far more value than one at 50% |
| Membership vs non-member | See [../retention-loyalty-memberships/membership-design.md](../retention-loyalty-memberships/membership-design.md) |

Hypothetical split using the salon inputs: a 6-week doodle client at $120 with 8.5 visits a year and 85% retention has a regular CLV of about (120 × 0.399) × 8.5 ÷ 0.15 = $2,713; a short-coat bath client at $50 with 3 visits a year and 60% retention is about (50 × 0.399) × 3 ÷ 0.40 = $150. An 18-fold difference between two "clients". (Check contribution per hour before chasing doodles, though: [contribution-margin.md](contribution-margin.md).)

## Sensitivity: which input matters most

Salon new-client CLV, changing one input at a time:

| Change | New-client CLV | Change vs $537 |
|---|---|---|
| Base | $537 | |
| r 75% → 80% | $668 | +24% |
| p2 55% → 65% | $629 | +17% |
| Visits 7 → 8 per year | $612 | +14% |
| Ticket $85 → $90 (commission also rises) | $572 | +6% |

Low, middle and high cases are in [sensitivity-and-scenarios.md](sensitivity-and-scenarios.md).

## How a groomer makes money with this

- Calculate method 2 today with your best guesses, then replace each guess with a measured number over the next month.
- Split CLV by acquisition source. Move budget from the lowest-CLV source to the highest; a $20 reward to a client who refers a $537 client is cheap, but never give one to a vet, a clinic or its staff ([../referrals-word-of-mouth/referral-program-design.md](../referrals-word-of-mouth/referral-program-design.md)).
- Split by groomer. Pair the groomer with the lowest regular rate with the highest for a week of check-in and check-out shadowing; closing a 10-point gap on 70 new clients a year is worth about $6,400 in lifetime contribution in the example (70 × 0.10 × $915, the value of a regular beyond the first visit).
- Use the CLV of your best segment to decide who your marketing should describe and attract ([../market-research-segmentation/customer-segmentation.md](../market-research-segmentation/customer-segmentation.md)).
