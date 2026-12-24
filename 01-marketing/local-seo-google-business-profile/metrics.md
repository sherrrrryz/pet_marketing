---
title: Local SEO Metrics and How to Measure Them
domain: marketing
type: local-seo-google-business-profile
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [benchmarks.md, revenue-impact.md, playbook.md, tools-and-vendors.md, ../marketing-analytics-attribution/call-and-booking-attribution.md, ../marketing-analytics-attribution/how-did-you-hear.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../marketing-analytics-attribution/ga4-basics.md, ../marketing-analytics-attribution/utm-conventions.md, ../marketing-analytics-attribution/attribution-models-and-limits.md, ../customer-lifetime-value-unit-economics/cac-and-payback.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Local SEO Metrics and How to Measure Them

Measure the chain from visibility to money. The closer a metric sits to a booked appointment, the more it deserves your attention.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The metric ladder

| Level | Metric | Where to get it | Use |
|---|---|---|---|
| 5. Money | Revenue and first-year value from Google-sourced clients | Booking software report by lead source | The verdict |
| 4. Outcome | **New clients from Google per month** | "How did you hear about us?" field + UTM-tagged bookings | The one number to manage |
| 3. Action | Calls, provider bookings, website clicks, messages, direction requests | GBP Performance; UTM tags for a plain booking link | Leading indicator, weekly |
| 2. Persuasion | Rating, review count, reviews this month, days since last review, reply rate | Profile | Explains action rate |
| 1. Visibility | Views, searches, rank (geo-grid), Search Console impressions | GBP Performance, grid tool, Search Console | Diagnostic only |

Do not manage to level 1. Views and impressions can rise while bookings fall.

## GBP Performance: what the numbers mean

Open the profile → Performance. Google's help page describes views, searches and interactions, and notes the data includes activity from both organic results and Google Ads ([Google](https://support.google.com/business/answer/9918094)).

- **Interactions**: the total of calls, website clicks, bookings, direction requests and similar actions; only the types relevant to your profile are shown.
- **Calls**: taps on the call button. It undercounts people who dial the number by hand and does not tell you whether you answered. Pair with your phone log or call tracking ([../marketing-analytics-attribution/call-and-booking-attribution.md](../marketing-analytics-attribution/call-and-booking-attribution.md)).
- **Bookings**: completed bookings through a Reserve with Google provider only. Google says performance data is not available for a booking link you add yourself ([Google](https://support.google.com/business/answer/7475773?hl=en)), so tag that link with UTM.
- **Messages**: shown if you use a chat button. Google's old call history closed in July 2024; use your phone system's log for missed calls.
- **Direction requests**: meaningful for salons; near zero and irrelevant for mobile groomers.
- **Website clicks**: confirm in GA4 using your `utm_campaign=gbp` tag.
- **Views**: unique visitors, counted once a day per device and platform, so one person can count more than once.
- **Searches**: the queries that showed your profile, updated at the start of each month and up to 5 days late. Mine this list for services you should add or build pages for.

Google's page does not say how long history is kept, so **write down or download the numbers monthly** (Business Profile Manager has a download).

## Review metrics

| Metric | Target (interpretation of [BrightLocal 2026](https://www.brightlocal.com/research/local-consumer-review-survey/) consumer thresholds) |
|---|---|
| Rating | 4.6+ (68% of consumers require 4+, 31% require 4.5+) |
| Total reviews | 20 minimum, then keep growing (47% avoid businesses under 20) |
| Days since newest review | under 14 (32% only weigh the last two weeks) |
| New reviews per month | at least 4; more than your top competitor |
| Reply rate / time | 100% within 48 hours (89% expect a reply) |
| Ask-to-review conversion | reviews received ÷ asks made. No reliable grooming benchmark; compare with your own last month |

Process metrics and tooling: [../reviews-reputation/review-request-system.md](../reviews-reputation/review-request-system.md).

## Rank, measured properly

- **Why a single check misleads:** rank changes with the searcher's location; typical reach is about 1-5 miles around the address ([Whitespark](https://whitespark.ca/blog/should-service-area-businesses-show-or-hide-their-address-for-local-seo/)).
- **Geo-grid scan:** a tool checks your position from a grid of points (for example 7 x 7 points over 5 miles) and colors the map. Record: average rank across the grid, and the share of points where you are in the top 3 (tools call this share of local voice or similar). Tools and prices: [tools-and-vendors.md](tools-and-vendors.md).
- **Keywords to track (3-5 is enough):** "dog groomer", "dog grooming near me", "[top specialty] e.g. cat grooming", "mobile dog grooming" (mobile), "[town] dog groomer".
- **Frequency:** baseline, day 90, then quarterly. Weekly rank watching wastes time.
- **Free alternative:** screenshots from three fixed locations on a phone, in a private browser window, same day each month. Crude but consistent.

## Website metrics for local organic

- **Search Console → Performance:** clicks and impressions for queries containing "groom", your town names and your brand; filter by page to see each service and town page.
- **GA4:** sessions and conversions (booking completions, tap-to-call) where source/medium is `google / organic`, separated into `utm_campaign=gbp` (profile) and untagged organic (blue links). Setup: [../marketing-analytics-attribution/ga4-basics.md](../marketing-analytics-attribution/ga4-basics.md).

## Attribution: counting new clients from Google

No tool does this perfectly. Combine two sources and accept approximation ([../marketing-analytics-attribution/attribution-models-and-limits.md](../marketing-analytics-attribution/attribution-models-and-limits.md)):

1. **Ask.** A required "How did you hear about us?" field on the new-client form with options: Google search/Maps, referral from a friend, vet/trainer, Nextdoor/Facebook, drove by/saw the van, other. Front desk asks phone bookers the same question ([../marketing-analytics-attribution/how-did-you-hear.md](../marketing-analytics-attribution/how-did-you-hear.md)).
2. **Tag.** UTM links on the profile so online bookings carry the source.

Known distortions: people say "Google" when a friend referred them and they then searched your name (Google gets too much credit); or say "a friend" after choosing you from the map pack (Google gets too little). To separate discovery from navigation, look at the search terms report: branded searches are people who already knew you.

## Monthly scorecard (copy into a spreadsheet)

| Metric | Baseline | M1 | M2 | M3 | Target |
|---|---|---|---|---|---|
| Calls (GBP) | | | | | |
| Website clicks (GBP) + booking-link visits (UTM) | | | | | |
| Direction requests (salon) | | | | | |
| Total interactions | | | | | above baseline |
| Rating / total reviews | | | | | 4.6+ / 20+ |
| New reviews this month | | | | | 4+ |
| Days since last review (on the 1st) | | | | | under 14 |
| Photos added this month | | | | | 12+ |
| Posts this month | | | | | 4 |
| New clients who said "Google" | | | | | |
| Interaction → new client rate | | | | | above baseline |
| First-visit revenue from Google clients | | | | | |
| Grid: % of points in top 3 (quarterly) | | | | | |
| Top competitor: reviews this month | | | | | below yours |

Multi-location: one row set per location, plus a ranking of locations by reviews per month and interaction-to-client rate. Roll up into the shop-wide dashboard in [../marketing-analytics-attribution/kpi-dashboard.md](../marketing-analytics-attribution/kpi-dashboard.md).

## Reading the scorecard

| Pattern | Likely cause | Action |
|---|---|---|
| Views up, interactions flat | Appearing for irrelevant or far-away searches; weak rating or photos | Improve persuasion: reviews, cover photo, prices |
| Interactions up, new clients flat | Phone unanswered; booking friction; price shock | Fix the path ([../booking-funnel/funnel-map-and-leak-audit.md](../booking-funnel/funnel-map-and-leak-audit.md)) |
| Sudden drop to near zero | Suspension, duplicate, wrong hours, marked closed | Check profile status today ([suspensions-and-spam.md](suspensions-and-spam.md)) |
| Gradual decline over months | Review drought; a competitor out-reviewing you; new competitor nearby | Review velocity; competitor check |
| Calls up, bookings down seasonally | Normal seasonality | Compare year over year ([../seasonal-promotional-calendar/demand-seasonality.md](../seasonal-promotional-calendar/demand-seasonality.md)) |

## Cost per new client

`(owner hours × your hourly value + tool and vendor costs) ÷ new clients from Google`

Hypothetical: 4 hours a month at $40 + $25 tools = $185; 9 new clients → about $21 per new client. Compare with paid channels in [../customer-lifetime-value-unit-economics/cac-and-payback.md](../customer-lifetime-value-unit-economics/cac-and-payback.md).

## How a groomer makes money with this

- Add the "How did you hear about us?" field to your new-client form today. Without it, every decision about marketing spend is a guess.
- Fill in the scorecard on the first of each month (10 minutes). The discipline of looking is what catches a review drought or a broken booking link while it costs days, not months.
- Watch the interaction-to-new-client rate. Improving it from 6% to 12% doubles new clients with no change in rank or traffic.
- Use the search terms list quarterly to find a service people search that you do not feature, and add it as a service and a page.
- Judge any agency or tool by cost per new client from Google, not by rank reports.
