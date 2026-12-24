---
title: Paid Social Metrics and How to Measure
domain: marketing
type: paid-social
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [benchmarks.md, frameworks.md, budget-and-testing.md, scripts-and-templates.md, ../marketing-analytics-attribution/attribution-models-and-limits.md, ../marketing-analytics-attribution/how-did-you-hear.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../customer-lifetime-value-unit-economics/cac-and-payback.md, ../paid-search/conversion-tracking.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Metrics

Two sets of numbers exist: what the ad platform reports and what your booking system shows. Decisions about money use the second set. The platform set is for diagnosis only. Tracking setup itself is in [../marketing-analytics-attribution/tracking-stack-setup.md](../marketing-analytics-attribution/tracking-stack-setup.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The one number

```
Cost per kept first appointment =
  (ad spend + management fee + first-visit offer cost) ÷ new clients from ads who showed up
```

Compare it with allowable acquisition cost ([allowable-acquisition-cost.md](../customer-lifetime-value-unit-economics/allowable-acquisition-cost.md)). Everything below exists to explain why this number is what it is.

## Business metrics (from your lead log and booking software)

| Metric | Formula | Target (unsourced planning figures) |
|---|---|---|
| Lead reply time | Median minutes from lead to first text | Under 5 in open hours |
| Contact rate | Leads who replied ÷ leads | Over 60% |
| Lead-to-booked | Booked ÷ leads | Over 30% |
| Show rate | Showed ÷ booked | Over 85% |
| Lead-to-kept-visit | Showed ÷ leads | 25% to 35% |
| Cost per kept first appointment | Above | Under allowable acquisition cost |
| First-visit ticket | Revenue ÷ ad-sourced first visits | Near shop average |
| Second-visit rate | Ad-sourced clients with a second visit inside 10 weeks ÷ ad-sourced clients | Within 10 points of other new clients |
| 90-day revenue per ad-sourced client | Sum of revenue in first 90 days ÷ clients | Compare with referral clients |

The second-visit rate is the quality check. Discount-led social leads often retain worse than referrals (unsourced; verify in your own cohorts with [../customer-lifetime-value-unit-economics/cohort-analysis.md](../customer-lifetime-value-unit-economics/cohort-analysis.md)). If ad clients return at 35% and referrals at 65%, the allowable cost for ad clients is lower than the shop-wide figure.

## Platform metrics (from Ads Manager)

| Metric | What it tells you | Reference |
|---|---|---|
| Spend | Whether budget is delivering; Meta may spend at least 25% over the daily budget on a given day, and some guides say up to [75%](benchmarks.md) ([Meta developer docs](https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/overview/budgets.md)) | n/a |
| Impressions, reach | Whether the audience is big enough | n/a |
| Frequency | Reach saturation; over 4 in 7 days for cold audiences means fatigue (unsourced) | n/a |
| CPM | Auction price; rises with competition and with poor creative | About $11.60 implied by published traffic averages ([benchmarks.md](benchmarks.md)) |
| Link CTR | Does the creative earn the click. Use link clicks, not "CTR (all)", which counts likes and expands | 1.93% traffic average ([LocaliQ 2026](https://localiq.com/blog/facebook-advertising-benchmarks/)) |
| Video hook rate | 3-second views ÷ impressions | Compare ads against each other |
| CPC (link) | Cost of a visit | $0.51 Animals & Pets traffic (same source) |
| Form open-to-submit rate | Is the form too long | Compare form versions |
| Leads, CPL | Volume and price of raw leads | $27.39 all-industry (same source) |

## Diagnosis table

| Symptom | Likely cause | Look at |
|---|---|---|
| Low impressions | Audience too small, budget too low, ad rejected | Radius, delivery column |
| High CPM, low CTR | Weak creative | [creative.md](creative.md) |
| Good CTR, few leads | Form friction or weak offer | [lead-forms-vs-booking.md](lead-forms-vs-booking.md) |
| Many leads, few bookings | Slow reply, no slots, junk leads | Reply time; add a qualifying question |
| Bookings, poor show rate | No deposit or reminder for new clients | [../booking-funnel/deposits-and-card-on-file.md](../booking-funnel/deposits-and-card-on-file.md) |
| Good first visits, no second | Offer attracts one-timers, or no rebooking ask | [../retention-loyalty-memberships/rebooking-systems.md](../retention-loyalty-memberships/rebooking-systems.md) |

## Attribution: three sources, one judgment

1. **Platform-reported conversions.** Meta credits conversions inside a window after a click or view. In January 2026 Meta removed the 7-day and 28-day view-through windows from its reporting API ([Supermetrics documentation](https://docs.supermetrics.com/docs/facebook-ads-new-historical-limitations-attribution-window-and-metric-removals-january-12-2026.md)), and practitioners report that non-link interactions are now counted separately from clicks ([Jon Loomer, 2026](https://www.jonloomer.com/meta-ads-attribution-2026/)). Year-over-year comparisons across that date are unreliable.
2. **Lead log and UTMs.** Every form lead is known by name. Every website booking from an ad carries a UTM if links are tagged.
3. **"How did you hear about us?"** at intake catches people who saw the ad, then searched your name and booked by phone ([../marketing-analytics-attribution/how-did-you-hear.md](../marketing-analytics-attribution/how-did-you-hear.md)).

Social ads typically get less credit than they deserve in last-click reports, because viewers come back through search, and more than they deserve in platform reports, because view-through credit is generous (general pattern, unsourced). For a small shop a practical test is on/off: run four weeks on, two weeks off, and compare total new clients per week from all sources. Limits of this method: [../experimentation-testing/small-sample-testing.md](../experimentation-testing/small-sample-testing.md).

## Monthly scorecard (fill in)

| | This month | Last month |
|---|---|---|
| Spend (ads + fees + offers) | | |
| Leads | | |
| CPL | | |
| Median reply time | | |
| Kept first appointments | | |
| Cost per kept first appointment | | |
| Allowable acquisition cost | | |
| Second-visit rate of the cohort from two months ago | | |
| Decision: scale / hold / fix / stop | | |

## Review rhythm

- Daily, 2 minutes: leads answered? ads delivering? comments?
- Weekly, 15 minutes: the Monday check in [scripts-and-templates.md](scripts-and-templates.md).
- Monthly, 30 minutes: scorecard and one decision.
- Quarterly: cohort retention of ad-sourced clients versus other sources.

## How a groomer makes money with this

- Add "Meta ad", "Nextdoor ad" and "TikTok ad" as source options on the new-client record today, so cohorts can be pulled later.
- Report cost per kept first appointment monthly, with fees and offers included; a CPL figure alone hides most of the cost.
- Measure reply time for one week. If the median is over 15 minutes, fixing it is worth more than any ad change.
- Each quarter, compare ad-sourced clients' second-visit rate with referrals and adjust your max CPL to match what they are actually worth.
