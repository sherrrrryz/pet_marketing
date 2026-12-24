---
title: Website Conversion Metrics and How to Measure Them
domain: marketing
type: website-conversion-optimization
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [benchmarks.md, playbook.md, revenue-impact.md, tools-and-vendors.md, ../marketing-analytics-attribution/ga4-basics.md, ../marketing-analytics-attribution/call-and-booking-attribution.md, ../marketing-analytics-attribution/how-did-you-hear.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../marketing-analytics-attribution/utm-conventions.md, ../experimentation-testing/small-sample-testing.md, ../booking-funnel/funnel-map-and-leak-audit.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Website Conversion Metrics

A groomer needs six numbers, reviewed monthly, read over 90-day windows. General analytics setup lives in [`../marketing-analytics-attribution/`](../marketing-analytics-attribution/_overview.md); this file covers what is specific to judging the website.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The six numbers

| # | Metric | Formula | Where it comes from | Working target |
|---|---|---|---|---|
| 1 | **Website conversion rate** | (online bookings + call taps + text taps + form sends) ÷ users | GA4 key events ÷ users | 4-8% (unsourced working target; see [`benchmarks.md`](benchmarks.md)) |
| 2 | **New-client bookings from the website** | Count of first appointments whose source is the site | Scheduling software + "how did you hear" | Rising or steady at capacity |
| 3 | **Booking start → completion rate** | Completed bookings ÷ booking-widget opens | GA4 events or booking-software report | 50%+ (unsourced estimate) |
| 4 | **Mobile LCP** | Seconds to main content | PageSpeed Insights / Search Console | ≤ 2.5 s ([web.dev](https://web.dev/articles/defining-core-web-vitals-thresholds)) |
| 5 | **Engagement rate on landing pages** | Engaged sessions ÷ sessions, by landing page | GA4 → Engagement → Landing page | Compare pages against each other, not an outside benchmark |
| 6 | **Revenue per 100 visitors** | (New clients from site × average first ticket) ÷ visitors × 100 | Combine 1-2 with your ticket | Your own trend |

Metric 2 is the one that pays you. Metric 1 is the one you can move fastest.

## Setting up the events (one-time, about an hour)

In GA4, mark these as **key events**:

| Event | How to capture | Notes |
|---|---|---|
| `book_click` | Click on any link to your booking page/widget | Use when the scheduler is on another domain and you cannot see inside it |
| `booking_complete` | Thank-you page view, or the scheduler's own GA4 integration | Best signal; ask your booking vendor whether they support GA4 or a confirmation redirect |
| `call_click` | Click on `tel:` links | A tap is not a completed call; see call tracking below |
| `text_click` | Click on `sms:` links | |
| `form_submit` | Contact/request form sent | GA4's enhanced measurement can catch many forms automatically |
| `directions_click` | Click on the maps link | Micro conversion for walk-in services |

Most builders (Wix, Squarespace) have a field for the GA4 measurement ID; link clicks may need Google Tag Manager or the builder's event settings. Step-by-step: [`../marketing-analytics-attribution/tracking-stack-setup.md`](../marketing-analytics-attribution/tracking-stack-setup.md).

**Calls.** A `call_click` over-counts (pocket taps, existing clients) and under-counts (people who dial from memory or from your Google Business Profile). If calls are a major channel or you buy ads, use a call-tracking number on the site and count calls over 60 seconds ([`../marketing-analytics-attribution/call-and-booking-attribution.md`](../marketing-analytics-attribution/call-and-booking-attribution.md)).

**Existing clients inflate everything.** Regulars visiting to rebook count as conversions. Separate them by sending existing clients to a distinct rebook link (different event name), and rely on the scheduling software's new-client count for metric 2.

**Ask every new client** "How did you find us?" at booking or check-in, with "Website / Google search / Google Maps" as separate options ([`../marketing-analytics-attribution/how-did-you-hear.md`](../marketing-analytics-attribution/how-did-you-hear.md)).

## Segments worth checking

- **Device:** mobile vs desktop conversion rate. If mobile is less than half of desktop, the mobile experience is the problem ([`mobile-and-speed.md`](mobile-and-speed.md)).
- **Landing page:** homepage vs service pages vs location pages.
- **Source:** Google organic, Google Business Profile (tag the profile's website link with UTM parameters so it is not lumped into organic — [`../marketing-analytics-attribution/utm-conventions.md`](../marketing-analytics-attribution/utm-conventions.md)), ads, social, direct.
- **Location page** (multi-location): rate per location.

## Qualitative metrics (often more useful at low traffic)

From Microsoft Clarity (free; [FAQ](https://learn.microsoft.com/en-us/clarity/faq)). Read [the privacy risks](../legal-compliance/website-privacy-cookies-and-session-replay.md) first, load it only after consent and keep it off booking and intake forms:

| Signal | What it tells you |
|---|---|
| Scroll depth on homepage | What share of visitors ever see prices, reviews, FAQ. If under half reach your price section, move it up |
| Rage clicks / dead clicks | Things that look tappable but are not (a phone number image, a service card with no link) |
| Quick backs | Pages people leave immediately |
| Recordings of the page before booking | Whether people find and tap the Book button. Do not record the booking form; use booking starts against completions instead |

Also log by hand for a month: the questions callers ask. Each repeated question is missing website content.

## Reading small numbers honestly

With 300-800 visitors a month, a "rise" from 3% to 4% in one month is usually noise; sites with very low traffic see rates swing wildly month to month ([Lilach Bullock](https://www.lilachbullock.com/average-conversion-rate-small-business-websites/)). Rules of thumb (unsourced):

1. Compare **90 days before vs 90 days after** a change, or at minimum 4-6 weeks with 500+ visitors on each side.
2. Change things in batches you can date; keep a change log.
3. Trust big, sustained moves (for example 2% → 4% over three months) and corroborate with the booking software's new-client count.
4. Account for seasonality: compare with the same months last year when you can ([`../seasonal-promotional-calendar/demand-seasonality.md`](../seasonal-promotional-calendar/demand-seasonality.md)).
5. Do not run formal A/B tests below roughly 10,000 visitors a month ([`../experimentation-testing/small-sample-testing.md`](../experimentation-testing/small-sample-testing.md)).

Quick sanity check (hypothetical): at 600 visitors and a true 4% rate, you expect 24 conversions, but months of 17 to 31 are all normal chance variation (roughly ± two standard deviations of a binomial count). A month of 30 does not prove your new headline worked; three months averaging 32 does.

## Monthly scorecard template

| Month | Users | % mobile | Book clicks | Bookings completed | Call taps | Text taps | Forms | **Conv. rate** | New clients (software) | Mobile LCP | Changes made |
|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | |

Add it to your overall dashboard: [`../marketing-analytics-attribution/kpi-dashboard.md`](../marketing-analytics-attribution/kpi-dashboard.md).

## Metrics to ignore

- **Total page views and time on site.** A visitor who books in 40 seconds is a success.
- **Bounce rate in isolation.** Someone who lands, taps Call and leaves "bounced" and became a client.
- **PageSpeed score out of 100.** Use the three Core Web Vitals, not the composite score.
- **Social followers and likes** as evidence the website works.
- **Rank-tracker vanity keywords.** Ranking is a traffic topic ([`../local-seo-google-business-profile/_overview.md`](../local-seo-google-business-profile/_overview.md)).

## Privacy note

Analytics and session-recording tools collect visitor data. Disclose them in your privacy policy, honor opt-out signals where your state requires it, and do not record sensitive form fields (Clarity masks input by default — model knowledge; verify in settings). State rules: [`../legal-compliance/privacy-laws-by-state.md`](../legal-compliance/privacy-laws-by-state.md).

## How a groomer makes money with this

- Set up the five key events this week so every later change can be judged in bookings, not opinions.
- Fill the scorecard on the first of each month (10 minutes). Read it in 90-day blocks.
- Compare mobile and desktop conversion rates; a big gap tells you exactly where the lost bookings are.
- Tie the site to money with metric 6: when it rises, work out what is left after groomer pay and other costs before you pay more for traffic, and stay under your allowable cost per client ([`../customer-lifetime-value-unit-economics/allowable-acquisition-cost.md`](../customer-lifetime-value-unit-economics/allowable-acquisition-cost.md)).
