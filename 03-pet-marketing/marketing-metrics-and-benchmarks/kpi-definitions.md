---
title: KPI Definitions for Grooming Marketing
domain: pet-marketing
type: marketing-metrics-and-benchmarks
angle: kpi-definitions
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [_overview.md, fundamentals.md, benchmarks.md, ltv-and-cac-worked-examples.md, tracking-sources.md, monthly-scorecard.md, ../rebooking-and-retention/metrics.md, ../google-business-profile-local-seo/metrics.md, ../reviews-and-reputation/benchmarks.md, ../paid-ads-for-groomers/tracking-and-attribution.md, ../referral-programs/tracking-and-tools.md, ../../01-marketing/customer-lifetime-value-unit-economics/metrics.md]
sourcing: mixed
last_updated: 2026-12-24
---

# KPI Definitions for Grooming Marketing

One definition per metric, used across this domain. Each row gives the formula, the period to measure over, and the most common way it goes wrong. Targets are in [benchmarks.md](benchmarks.md); where each number comes from is in [tracking-sources.md](tracking-sources.md).

## Ground rules

- **Unit:** pets for retention and frequency; households for acquisition (a new household with two dogs is one new client and one CAC).
- **Active:** a completed visit in the last 12 months or a future appointment on the books.
- **New client:** a household with no completed visit before the period.
- **Grooming visit:** a completed, paid appointment. Nail-only walk-ins are counted separately so they do not drag down average ticket.
- **Period:** monthly for counts; rolling three months for rates built on fewer than about 30 events.

## 1. Acquisition

| Metric | Formula | Watch out for |
|---|---|---|
| Leads (inquiries) | Calls, texts, DMs, web forms and online booking requests from non-clients | Missed calls are leads. Count them, or the booking rate looks better than it is |
| Lead response time | Median minutes from inquiry to first human or automated reply, during open hours | Averages hide the two-day outliers; use median and "share answered within 1 hour" |
| Booking rate | New clients who completed a first visit ÷ leads | Platforms report leads, not clients. Google's Local Services report computes a booking rate only from leads you mark as booked ([Google](https://support.google.com/localservices/answer/6226265?hl=en)) |
| First-visit show rate | Completed first visits ÷ first visits booked | New clients no-show more than regulars; track them separately |
| New clients | Count of new households with a completed first visit | Do not count a second pet from an existing household |
| Source mix | New clients by source ÷ all new clients | "Google" is not a source. Separate Maps or profile, ads, and website (see [tracking-sources.md](tracking-sources.md)) |
| Cost per lead (CPL) | Channel spend ÷ leads from that channel | Include management fees and the cost of the offer |
| Customer acquisition cost (CAC), by channel | Channel spend, including fees and first-visit discounts ÷ new clients from that channel | The most common error is dividing by leads or by bookings that never showed |
| Blended CAC | All marketing spend ÷ all new clients | Flatters paid channels because free referrals are in the denominator; use it for budgeting only |

## 2. Retention and frequency

Full treatment, including spreadsheet formulas, is in [../rebooking-and-retention/metrics.md](../rebooking-and-retention/metrics.md). The definitions used everywhere:

| Metric | Formula | Watch out for |
|---|---|---|
| Checkout rebook rate | Visits that left with a next appointment ÷ completed visits | Count standing appointments as rebooked |
| Second-visit rate | New pets from 12 to 24 weeks ago with a second completed visit ÷ new pets in that window | Measuring too early; a client on an 8-week cycle cannot have returned in 4 weeks |
| Annual retention | Pets active 12 months ago that are still active ÷ pets active 12 months ago | Not the same as rebook rate. Exclude pets that died or moved only if you record the reason consistently |
| Visits per active pet | Completed visits in the last 12 months ÷ active pets | Report haircut dogs and bath dogs separately |
| Average interval | Mean weeks between consecutive visits per pet | One-time clients have no interval; do not treat them as zero |
| Lapsed count | Pets past 1.5 × their own interval with nothing booked | Using one fixed cutoff, such as 90 days, for every coat type |
| Standing share | Appointments in the next 8 weeks that belong to a recurring series ÷ all appointments in that window | |

## 3. Revenue per visit and capacity

| Metric | Formula | Watch out for |
|---|---|---|
| Average ticket | Grooming revenue before tax and tip ÷ completed grooming visits | Mixing in retail or nail-only visits |
| Add-on attach rate | Visits with at least one paid add-on ÷ completed visits | Free add-ons given as perks should not count |
| Add-on revenue per visit | Add-on revenue ÷ completed visits | A better number than attach rate when add-on prices vary widely |
| No-show and late-cancel rate | No-shows plus cancellations inside your policy window ÷ booked appointments | Rescheduled-in-advance is not a no-show |
| Utilization | Booked groom slots ÷ available groom slots | Define available slots from real staffing, not from opening hours |
| Weeks booked out | Weeks until the first day with at least two open full-groom slots (unsourced working definition) | A long wait can mean demand or a bad schedule; read it with utilization |
| Revenue per groomer-day (or per station, per van-day) | Grooming revenue ÷ groomer-days worked | The capacity yardstick; see [../../02-pet-grooming/unit-economics/revenue-per-groomer-per-day.md](../../02-pet-grooming/unit-economics/revenue-per-groomer-per-day.md) |

## 4. Reputation and local visibility

| Metric | Formula | Watch out for |
|---|---|---|
| Review count and rating | From your Google, Yelp, Nextdoor and Facebook listings | Record on the same day each month |
| Review velocity | New Google reviews in the last 30 days | Recency matters to readers: 74% of consumers only consider reviews from the last three months ([BrightLocal, 2026](https://www.brightlocal.com/research/local-consumer-review-survey/)) |
| Review request conversion | New reviews ÷ review requests sent | Needs a count of requests; most review tools give it |
| Review response rate | Reviews with an owner reply ÷ reviews received, last 90 days | |
| Profile interactions | Calls, website clicks, direction requests and messages from your Google Business Profile | Google's "calls" figure counts taps on the call button only ([Google](https://support.google.com/business/answer/9918094?hl=en)); a tap is not a conversation. Details in [../google-business-profile-local-seo/metrics.md](../google-business-profile-local-seo/metrics.md) |
| Profile-to-lead rate | Profile interactions ÷ profile views | Views are unique visitors per day, not impressions, per the same Google help page |

## 5. Referral

| Metric | Formula | Watch out for |
|---|---|---|
| Referral share | New clients naming a person as their source ÷ new clients | Record the referrer's name; "a friend" cannot be thanked |
| Tracked referrals per 100 active clients per year | Referred new clients × 100 ÷ active clients | Benchmarks and incrementality in [../referral-programs/benchmarks.md](../referral-programs/benchmarks.md) |

## 6. Economics

| Metric | Formula | Watch out for |
|---|---|---|
| Contribution per visit | Ticket − (commission and payroll burden, supplies, card fee, fuel, royalty) | Leaving out payroll burden; treating rent as variable |
| Contribution margin | Contribution per visit ÷ ticket | |
| First-year contribution per new client | (1 + second-visit rate × (visits per year − 1)) × contribution per visit | |
| Lifetime value (LTV), 5-year contribution | See [ltv-and-cac-worked-examples.md](ltv-and-cac-worked-examples.md) | Quoting revenue LTV against CAC; dividing by churn with no first-visit cliff |
| LTV:CAC | 5-year contribution LTV ÷ CAC | Meaningless when the book is full |
| CAC payback | Visits (and weeks) until cumulative expected contribution ≥ CAC | Ignoring the share of clients who never return |
| Return on ad spend (ROAS) | Revenue attributed to ads ÷ ad spend | A revenue ratio. A commissioned salon needs first-year ROAS above about 2.2 just to cover the ad (1 ÷ 45% margin) |
| Contribution ROI | (Contribution from the channel's new clients − channel spend) ÷ channel spend | The number to rank channels by |
| Marketing as a share of revenue | All marketing spend ÷ revenue | Include software fees for marketing features, printing, gifts, referral credits and discounts given |

## Worked mini-example

A salon spends $600 on search ads in a month and logs 19 leads. Eleven complete a first visit.

- CPL = $600 ÷ 19 = $31.58
- Booking rate = 11 ÷ 19 = 58%
- CAC = $600 ÷ 11 = $54.55
- First-year contribution per client at the base inputs = 3.75 visits × $38.25 = $143.44
- Contribution ROI, 12-month = (11 × $143.44 − $600) ÷ $600 = 163%
- ROAS, 12-month = 11 × 3.75 × $85 ÷ $600 = 5.8

The same campaign judged on first visits alone: 11 × $38.25 = $421 of contribution against $600 of spend, a loss. Which answer is right depends on the second-visit rate, which is why that metric sits in every tier of the scorecard.

## Metrics deliberately left out

Followers, likes, impressions, reach, website sessions, email open rate. They are diagnostic inputs for a channel specialist, not business KPIs. Track them inside the channel (for example [../social-media-content/_overview.md](../social-media-content/_overview.md)), not on the owner's scorecard.

## How a groomer makes money with this

- Copy the ground rules and the tier-1 and tier-2 formulas onto your scorecard so every month is computed the same way.
- Recompute last quarter's ad results as CAC and contribution ROI. Cancel or fix anything with a negative 12-month contribution ROI and a second-visit rate you cannot improve.
- Add a "source" and "referred by" field to intake so source mix and referral share exist at all.
- Split no-show and second-visit rates into new versus existing clients; the gap tells you whether deposits for first visits are worth it ([../../02-pet-grooming/no-shows-deposits/_overview.md](../../02-pet-grooming/no-shows-deposits/_overview.md)).
- Share only three or four definitions with staff: rebooked, add-on attached, review requested, source recorded.
