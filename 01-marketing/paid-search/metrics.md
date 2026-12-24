---
title: Paid Search Metrics and How to Measure Them
domain: marketing
type: paid-search
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [conversion-tracking.md, benchmarks.md, revenue-impact.md, scripts-and-templates.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../marketing-analytics-attribution/attribution-models-and-limits.md, ../marketing-analytics-attribution/how-did-you-hear.md, ../customer-lifetime-value-unit-economics/cac-and-payback.md, ../customer-lifetime-value-unit-economics/cohort-analysis.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Paid Search Metrics

Ad platforms report dozens of numbers. A grooming owner needs ten, arranged as a chain from money spent to clients kept. The first half comes from the ad platform; the second half must come from your booking system, because the platform cannot see who showed up.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The chain

```
Spend → Impressions → Clicks → Leads → Kept first appointments → Regulars
        (imp. share)   (CTR,    (CVR,    (lead-to-appt rate,      (rebooking rate,
                        CPC)     CPL)     CAC)                     payback)
```

## The ten metrics

| # | Metric | Formula | Where to read it | Reference point |
|---|---|---|---|---|
| 1 | Spend | | Platform | Your plan |
| 2 | Cost per click (CPC) | Spend ÷ clicks | Platform | $4.06 pet-category average ([LocaliQ](https://localiq.com/blog/search-advertising-benchmarks/)) |
| 3 | Click-through rate (CTR) | Clicks ÷ impressions | Platform | 7.49% pet-category average ([LocaliQ](https://localiq.com/blog/search-advertising-benchmarks/)) |
| 4 | Search impression share | Impressions ÷ eligible impressions | Platform (add column) | See below |
| 5 | Click-to-lead rate (CVR) | Leads ÷ clicks | Platform, with clean conversions | 16.22% pet-category average; 8.18% all industries ([LocaliQ](https://localiq.com/blog/search-advertising-benchmarks/)) |
| 6 | Cost per lead (CPL) | Spend ÷ leads | Platform | $31.50 pet-category average ([LocaliQ](https://localiq.com/blog/search-advertising-benchmarks/)) |
| 7 | Lead-to-appointment rate | Kept first appointments ÷ leads | Booking system + call log | 50% used in this folder's models (unsourced assumption) |
| 8 | **Cost per new client (CAC)** | Spend ÷ kept first appointments from ads | Booking system | Your allowable figure ([frameworks.md](frameworks.md)) |
| 9 | Ad-client rebooking rate | Ad-acquired clients with a second visit within 10 weeks ÷ ad-acquired clients | Booking system | Compare with your non-ad clients |
| 10 | Payback period | Weeks until cumulative contribution from the cohort exceeds its ad cost | Spreadsheet | Six months or less, the window behind the $90 ceiling ([frameworks.md](frameworks.md)) |

Metric 8 is the one to manage by. Metrics 2-6 explain why it moved. Metrics 9-10 say whether it was worth it.

## Reading the diagnostic metrics

**CPC high (well above about $6)**
- Competitors bidding hard, a large metro, or poor ad relevance. Check the Auction insights report to see who else is bidding. Tighten to exact match and improve headline match.

**CTR low (under about 4% on non-brand search)**
- Ad does not match the search, or you are showing for irrelevant terms. Check search terms and pin a matching headline. A very low CTR with huge impressions means Display or partners are on.

**CTR high, CVR low**
- The ad promises something the page does not deliver, or the page is slow or has no clear action ([landing-pages.md](landing-pages.md)).

**CVR suspiciously high (above about 25-30%)**
- Soft conversions counted as primary, or brand traffic mixed in ([mistakes.md](mistakes.md)).

**Impression share**
- *Lost to budget* high: you are running out of money during the day. If CAC is good and slots are open, raise budget.
- *Lost to rank* high: bids or quality too low. Improve ad and page before raising bids.
- Above about 70-80% on your core exact keywords means you have most of the available searches; more budget will not help (unsourced threshold).

**Lead-to-appointment rate low (under about 40%)**
- Missed calls, slow replies, quoting without booking, no near-term availability, or out-of-area leads. Split the rate by lead type:

| Lead type | Leads | Booked | Rate |
|---|---|---|---|
| Online booking | | | should be near 100% minus no-shows |
| Answered call | | | |
| Missed call, called back | | | |
| Form / text | | | |

The weakest row shows where to work ([missed calls and speed to lead](../booking-funnel/missed-calls-and-speed-to-lead.md), [sales phone scripts](../sales-phone-scripts/inbound-call-framework.md)).

## Pay-per-lead metrics

For Local Services / pay-per-lead campaigns the chain starts at the lead.

| Metric | Formula | Note |
|---|---|---|
| Charged leads | | From the Leads page charge status ([Google](https://support.google.com/google-ads/answer/17325352)) |
| Cost per charged lead | Spend ÷ charged leads | Varies by location, job type and lead type ([Google](https://support.google.com/localservices/answer/7195435?hl=en)) |
| Credited leads % | Credited ÷ all leads | Automatic only; no disputes |
| Answer rate | Answered calls ÷ call leads | Responsiveness is one of three ranking inputs ([Google](https://support.google.com/google-ads/answer/17326561?hl=en)) |
| Booked % | Leads marked booked ÷ charged leads | Mark every lead |
| Cost per new client | Spend ÷ kept first appointments | Compare with Search |

## Attribution traps

- **Brand clicks.** Existing clients clicking your ad to find your number look like conversions. Report brand separately.
- **Saved-number callers.** Someone clicks an ad, saves your number, calls next week from their contacts. The platform records nothing. This is why "how did you hear about us?" matters ([how did you hear](../marketing-analytics-attribution/how-did-you-hear.md)).
- **Two platforms, one client.** Google and Microsoft may each claim the same booking. Booking-system counts settle it.
- **View-through and modeled conversions** from Performance Max inflate totals; judge those campaigns on incremental new clients ([performance-max-and-smart-campaigns.md](performance-max-and-smart-campaigns.md)).
- **Hidden search terms.** Part of spend cannot be audited by query; one analysis found about 40% of search-term data hidden on average ([Search Engine Land](https://searchengineland.com/google-hiding-search-data-advertisers-profiting-446372)).

The deeper treatment is in [attribution models and limits](../marketing-analytics-attribution/attribution-models-and-limits.md).

## Getting the booking-side numbers

1. **Tag the source at intake.** A required "How did you hear about us?" field with "Google ad" as its own option. Train staff to ask on the phone.
2. **Monthly export.** New clients, source, first-visit date, first-visit revenue, date of second visit if any.
3. **Cohort tab.** One row per month of acquisition: clients acquired from ads, ad spend, number rebooked by week 10, revenue to date. Method in [cohort analysis](../customer-lifetime-value-unit-economics/cohort-analysis.md).

## Cadence

| When | Look at | Time |
|---|---|---|
| Weekly | Spend vs. plan, search terms, leads marked booked, book-out time | 30 min |
| Monthly | All ten metrics in the report template ([scripts-and-templates.md](scripts-and-templates.md)); reconcile platform leads with booking-system new clients | 60 min |
| Quarterly | Cohort rebooking and payback; ad vs. non-ad client quality; budget split across products | 60 min |

Avoid daily checking. With five clicks a day, daily numbers are noise.

## Sample size caution

At 150 clicks and 19 leads a month, one extra lead moves CPL by 5%. Do not react to week-to-week changes. Compare four-week blocks, and treat any difference under about 25% as possibly chance (unsourced rule of thumb; see [small-sample testing](../experimentation-testing/small-sample-testing.md)).

## Metrics to ignore

Impressions, average position, optimization score, ad strength, "interactions", "engagements", view-through conversions, and any report from a vendor that stops at clicks.

## How a groomer makes money with this

- Add the "Google ad" option to your intake form today. Without it, metrics 7-10 cannot be measured and you are managing on half the chain.
- Track cost per new client monthly against your allowable figure; raise budget when it is under and slots are open, fix leaks when it is over.
- Split lead-to-appointment rate by lead type to find whether missed calls or slow replies are costing you bookings.
- Compare the rebooking rate of ad clients with everyone else. If ad clients rebook far less, change the keywords and drop the discount, not the channel.
- Review four-week blocks, never single days, and keep a one-page monthly record so your own history becomes the benchmark.
