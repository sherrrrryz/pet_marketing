---
title: Lead source and intent benchmarks — sourced numbers and how to build your own
domain: lead-conversion
layer: general
type: lead-sources-and-intent
angle: benchmarks
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [source-by-source-conversion.md, ../funnel-metrics-and-benchmarks/benchmarks.md, ../missed-calls-and-after-hours/missed-call-data.md, ../speed-to-lead/response-time-data.md, ../../pet-industry-specifics/grooming-funnel-benchmarks/benchmark-table.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Lead source and intent benchmarks

Public numbers on *where local leads come from* and *how they behave* are thin, and most come from companies that sell call tracking, phone systems or lead software. This file lists the ones that could be traced to a named dataset in December 2026, says what each can and cannot support, and then shows how to produce your own benchmarks, which are worth more than any of these. Funnel-wide benchmarks (show rate, cost per booking) are in [funnel metrics: benchmarks](../funnel-metrics-and-benchmarks/benchmarks.md); grooming-specific ones in the Layer 2 [benchmark table](../../pet-industry-specifics/grooming-funnel-benchmarks/benchmark-table.md).

## Where local searches start

| Figure | Source and method | Read it as |
|---|---|---|
| 52% start a local-business search on Google Search; 9% on Google Maps; 9% on social media | [BrightLocal, Sept 2026](https://www.brightlocal.com/research/consumer-search-behavior-channels/), survey of 1,227 US consumers who searched for a local business in the prior 3 months | Google is still the main front door |
| 75% use more than one channel in a search | same | The source a lead names is often not the only one |
| 30% use social media, 23% use an AI tool, 19% use a review site at some point | same | Secondary channels verify the choice |
| 73% start on a mobile phone | same | Tap-to-call and tap-to-text are the default next actions |
| Only 18% of people who use AI for local search felt ready to contact a business the AI recommended | same | AI recommendations are checked elsewhere before contact |

Limits: self-reported survey, all local business types, not a measure of what people did.

## Where owners say leads come from (a neighboring trade)

Jobber's survey of 1,050 US home-service business owners (fielded December 2025) reports the lead sources owners named: referrals and repeat customers 59%, Facebook 32%, local networking 25%, Google Search 20%, Local Services Ads 19%, lead-generation sites 16% ([Jobber Home Service Trends Report](https://www.getjobber.com/home-service-trends-report)). It is owner recall, multi-select, and home services rather than appointment salons; useful mostly as a reminder that word of mouth is the largest source for small local service firms.

## How calls behave

| Figure | Source and method | Read it as |
|---|---|---|
| 56% of calls to businesses are answered by a person (60% in "consumer services", 54% healthcare, 52% home services) | [Invoca 2026 benchmarks](https://www.invoca.com/blog/fix-your-call-answer-rate), 70M+ calls on Invoca's platform | Even well-resourced businesses miss a large share |
| 53% of calls to small businesses answered live, 47% not | [Quo, Dec 2026](https://www.quo.com/blog/business-call-answer-rate/), 38.9M inbound calls on Quo, Aug–Oct 2026, AI-handled calls excluded | The closest thing to a current small-business rate; platform sample |
| 38% of answered calls become qualified leads; 42% of those convert on the call | Invoca, same | Roughly 16% of answered calls convert on the call across all industries and call types; an appointment business should beat this on new-client calls |

More on unanswered calls, voicemail and call-backs: [missed-call data](../missed-calls-and-after-hours/missed-call-data.md).

## How paid local leads are counted and priced

- A Local Services Ads lead is charged when you answer or return the call and speak with the customer, when a text or email arrives, or (since October 1, 2026) when a business-hours call goes unanswered and the caller stays on more than 20 seconds; later contacts from the same person within 15 days are not charged again ([Google](https://support.google.com/localservices/answer/7195435?hl=en)). "Cost per lead" in LSA reports therefore includes some leads you never spoke to.
- Google does not publish lead prices. A small vendor dataset from 99 Calls (3,367 LSA leads, $176,892 spend, US contractors, Q1 2026) shows mobile pet grooming at $17.12 per lead in its lowest-cost band ([99 Calls](https://99calls.com/blog/lsa-cost-per-lead-by-industry-for-service-contractors)). The page does not say how many grooming leads sit behind that number, so treat it as indicative only.

## What customers say they expect

Covered in [response-time data](../speed-to-lead/response-time-data.md): in short, a majority of surveyed service customers expect a reply the same day and a large minority within the hour.

## Numbers that could not be found

- Booking rate by lead source for small appointment businesses (salons, groomers, clinics). No public dataset located. The bands in [source-by-source conversion](source-by-source-conversion.md) are estimates.
- Share of Google Business Profile interactions that are calls vs website clicks vs bookings, from Google itself. Third-party summaries exist but were not verified here, and Google removed call history from profiles in July 2024 ([Google](https://support.google.com/business/answer/14919056?hl=en)).
- Conversion of social DMs to bookings for local services. Vendor claims only.

## Build your own benchmarks in 60 days

Your own numbers beat every figure above, and they take a tally sheet.

**1. Tally.** For each new lead: date, source, channel, intent rung, booked (Y/N), showed (Y/N). Fields are defined in [fundamentals](fundamentals.md).

**2. Compute four numbers per source.**

| Metric | Formula |
|---|---|
| Lead share | leads from source ÷ all leads |
| Booking rate | first appointments booked ÷ leads from source |
| Show rate | first appointments kept ÷ booked |
| Cost per kept first appointment | money spent on the source ÷ kept first appointments |

**3. Respect small numbers.** With 15 leads from a source, one booking moves the rate by almost 7 points. Do not rank sources until each has about 30 leads, or pool several months. Methods for small samples: [small-sample methods](../ab-testing-booking-funnel/small-sample-methods.md).

**4. Example sheet** (illustrative figures, not data):

| Source | Leads | Booked | Booking rate | Kept | Spend | Cost per kept appt |
|---|---|---|---|---|---|---|
| Referral | 22 | 16 | 73% | 15 | $0 | $0 |
| Google profile calls | 48 | 27 | 56% | 24 | $0 | $0 |
| Local Services Ads | 31 | 14 | 45% | 12 | $560 | $47 |
| Instagram DM | 26 | 7 | 27% | 6 | $0 | $0 |
| Marketplace quotes | 18 | 3 | 17% | 2 | $270 | $135 |

Reading it: Google calls and referrals carry the business; Instagram has volume but leaks (handling problem); the marketplace costs $135 per kept appointment, more than the first visit earns, and is only defensible if those clients come back.

**5. Re-run every quarter** and compare against your own previous quarter, not against vendor reports.

## How a groomer makes money with this

- Quote sourced numbers carefully to yourself: they say Google and referrals matter and that roughly half of small-business calls go unanswered. They do not say what your booking rate should be.
- Start the 60-day tally now; it is the only way to learn which source deserves more money.
- Use cost per *kept first appointment* as the decision number for any paid source. Rule of thumb (unsourced): a paid source is healthy when that cost is under one first-visit ticket and at least half of those clients rebook.
- If Local Services Ads are running, download the lead list monthly, mark which leads you actually spoke to, and compute booking rate on *those*; a low rate on leads you never reached is a response problem, not an ad problem.
