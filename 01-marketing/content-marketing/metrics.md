---
title: Content Marketing Metrics — What to Measure and What to Ignore
domain: marketing
type: content-marketing
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [revenue-impact.md, benchmarks.md, topic-and-keyword-research.md, ai-search-and-informational-content.md, ../marketing-analytics-attribution/ga4-basics.md, ../marketing-analytics-attribution/how-did-you-hear.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../marketing-analytics-attribution/utm-conventions.md, ../marketing-analytics-attribution/attribution-models-and-limits.md, ../website-conversion-optimization/metrics.md, ../local-seo-google-business-profile/metrics.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Content Marketing Metrics — What to Measure and What to Ignore

At a small shop's traffic levels, most content metrics are noise. A page with 60 visits a month cannot be A/B tested, and a clip's view count says nothing about bookings. This file gives seven numbers worth 20 minutes a month, how to get each for free, and the ones to ignore. Tracking setup itself is in [`../marketing-analytics-attribution/`](../marketing-analytics-attribution/_overview.md).

## The seven numbers

| # | Metric | What it tells you | Where | Frequency |
|---|---|---|---|---|
| 1 | **Booking clicks from sessions that viewed a content page** | Whether content sits on the path to booking | GA4 | Monthly |
| 2 | **Booking-click rate, site-wide** | Whether the library raised conversion | GA4 | Monthly |
| 3 | **Price-question calls and texts in a sample week** | Whether Decide content is doing its job | Tally sheet | One week a month |
| 4 | **New clients who mention content** | Direct attribution, imperfect but real | Intake form / desk | Monthly |
| 5 | **Non-brand local search clicks** | Whether Find content is being discovered | Search Console | Monthly |
| 6 | **Local video views and watch time** | Whether trust assets are being watched by the right people | YouTube Studio | Quarterly |
| 7 | **Hours spent** | The cost side | Your calendar | Monthly |

### 1 and 2. Booking clicks and rate (GA4)

Prerequisite: the click on your booking button, click-to-call and click-to-text are recorded as key events ([`../marketing-analytics-attribution/ga4-basics.md`](../marketing-analytics-attribution/ga4-basics.md)).

- Site-wide rate = booking key events / sessions.
- For content: in an exploration, build a segment of sessions that included a page view of `/prices`, `/first-visit`, `/faq` or a breed page, and compare its key-event rate with all sessions.

Caution: visitors who read the price page were already more interested, so the segment will look better than average regardless. The honest test is the before/after change in the site-wide rate once the asset is linked from the homepage, over at least 8 weeks either side, noting anything else that changed. Limits of this kind of comparison: [`../marketing-analytics-attribution/attribution-models-and-limits.md`](../marketing-analytics-attribution/attribution-models-and-limits.md) and [`../experimentation-testing/small-sample-testing.md`](../experimentation-testing/small-sample-testing.md).

### 3. Price-question tally

Pick the first full week of each month. One tick per inbound question about price, by phone, text or DM. Compare with the baseline week before the price guide went live. A drop of a third or more is a clear signal (unsourced rule of thumb).

### 4. New clients who mention content

Add to the intake form:

> How did you hear about us? (pick all) Google search / Google Maps / AI assistant such as ChatGPT or Google's AI answer / Friend or neighbor / Vet or other business / Instagram or Facebook / YouTube / Drove past / Other
>
> Did anything on our website or videos help you decide? (optional) ____

The second question is the content metric. Design notes: [`../marketing-analytics-attribution/how-did-you-hear.md`](../marketing-analytics-attribution/how-did-you-hear.md).

### 5. Non-brand local search clicks (Search Console)

Performance report, last 28 days versus previous period, with your brand name excluded by regex filter (steps in [topic-and-keyword-research.md](topic-and-keyword-research.md)). Record total clicks and the top five queries. Two cautions from Google's documentation: rare queries are anonymized and vanish from totals when a query filter is applied, so the filtered figure undercounts ([Google Search Central blog](https://developers.google.com/search/blog/2022/10/performance-data-deep-dive)); and history does not go back forever (commonly given as 16 months; the Google pages opened confirm that only for the branded filter), so export a snapshot each quarter. In a small town most of your searches may be hidden: Google leaves out any query not made by more than a few dozen people in two to three months.

Also glance at the generative AI performance report for impressions of your pages inside AI Overviews and AI Mode ([Google Search Central](https://developers.google.com/search/docs/appearance/ai-features)). Expect impressions to grow while clicks stay flat or fall; that is the pattern described in [ai-search-and-informational-content.md](ai-search-and-informational-content.md), not a fault in your content. Judge by metric 4 instead.

### 6. Local video views

In YouTube Studio analytics, look at:

- **Traffic source: External** and **embedded player** views. For a library video these matter most: they are people watching on your own pages.
- **Geography**: the share from your state. Country-level and state-level breakdowns exist; finer local detail is limited (from the author's knowledge, unverified here).
- **Average percentage viewed** for the first-visit video. If most viewers leave in the first 30 seconds, re-cut the opening.

A first-visit video with 40 embedded views a month from people about to book is doing more than a clip with 40,000 views elsewhere.

### 7. Hours

Log shoot, edit, write and review time. Content's cost for an owner-operator is almost entirely hours.

## Two derived numbers (quarterly)

**Content-assisted new clients** = new clients in the quarter who answered yes to the "did anything help you decide" question, or who arrived through a non-brand search to a content page.

**Return per content hour** = (content-assisted new clients x first-12-month contribution x 50% credit) / hours spent.

Hypothetical example: 9 content-assisted new clients in a quarter, of whom about 60% become regulars; first-12-month contribution about $322 each when the owner does the grooming ([model](revenue-impact.md)); 26 hours logged. "Assisted" is not "caused", so give content half the credit: 9 x $322 x 50% / 26 = about **$56 per hour**. That is close to what the same hour earns at the table, roughly $40-$60 (unsourced estimate). With full credit it would look twice as good, which is how content reports mislead.

## Dashboard (one spreadsheet tab)

| Month | Sessions | Booking clicks | Rate | Price calls (sample wk) | New clients | Mentioned content | Non-brand clicks | Hours |
|---|---|---|---|---|---|---|---|---|
| Baseline | | | | | | | | |
| M1 | | | | | | | | |
| M2 | | | | | | | | |
| M3 | | | | | | | | |

Fold the totals into the shop-wide dashboard in [`../marketing-analytics-attribution/kpi-dashboard.md`](../marketing-analytics-attribution/kpi-dashboard.md).

## Metrics to ignore

| Metric | Why |
|---|---|
| Total page views / "traffic" | Mostly non-local on any informational content |
| Clip view counts and followers | Platform reach is not local demand; see [`../organic-social-short-video/`](../organic-social-short-video/_overview.md) for what matters there |
| Keyword rankings for general questions | AI summaries sit above them; clicks are what count |
| Bounce rate and time on page for a price guide | A visitor who finds the price in 20 seconds and books has "bounced" successfully |
| Domain authority and similar vendor scores | Not Google metrics; irrelevant at local scale |
| Number of posts published | Output is not outcome |
| YouTube subscribers (for a library channel) | The audience is your site visitors, not subscribers |

## Decision rules

| Observation after 90 days | Action |
|---|---|
| Site-wide booking rate up, price calls down | Keep; move to maintenance |
| Content pages viewed by under 10% of visitors | Link them from the homepage, menu, Google profile and confirmations; a discovery problem, not a content problem |
| Non-brand impressions up, clicks flat | Likely AI summary absorption; check that your facts are being shown correctly and move on |
| Video views near zero | It is not embedded where decisions happen; fix placement before re-shooting |
| Hours above 10 a month with no change in metrics 1-4 | Cut back to newsletter plus weekly photo pairs and revisit basics |

## How a groomer makes money with this

- Record a baseline for the seven numbers before building anything; without it you cannot tell whether the work paid.
- Add the "did anything help you decide" question to intake this week.
- Review for 20 minutes a month and make one change: improve the page with the most impressions and fewest clicks, or re-place the least-watched video.
- Stop any content activity that shows nothing on metrics 1-4 after two quarters.
