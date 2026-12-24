---
title: Mobile experience and page speed
domain: lead-conversion
layer: general
type: website-and-landing-page-conversion
angle: mobile-and-speed
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, above-the-fold-and-cta.md, audit-checklist.md, benchmarks.md, ../online-booking-flow/friction-audit.md, ../../../01-marketing/website-conversion-optimization/_overview.md]
builds_on: []
sourcing: mixed
last_updated: 2026-12-24
---

# Mobile experience and page speed

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Why this gets its own file

Most local-service visitors arrive on a phone, often on mobile data, often mid-task. In Unbounce's 2024 dataset 83% of landing-page visits were mobile, yet desktop converted about 8% better overall; in professional services the gap was wider, 11.6% on desktop against 8.3% on mobile ([Unbounce](https://unbounce.com/conversion-benchmark-report/professional-services-conversion-rate/)). That gap is the size of the prize for a page that works properly on a phone.

## The speed evidence, with its limits

| Study | Finding | Limits |
|---|---|---|
| Google, 2016 data ([Google](https://blog.google/products/ads/speed-scorecard-impact-calculator/)) | About 53% of mobile visits are abandoned if a site takes more than 3 seconds to load | Sample of 3,700 mobile sites, March 2016; networks and phones were slower; still the most quoted speed figure |
| Deloitte for Google, "Milliseconds Make Millions" ([web.dev](https://web.dev/case-studies/milliseconds-make-millions)) | A 0.1-second mobile speed improvement raised retail conversions 8.4% and travel conversions 10.1%; on lead-generation sites, progression to the form-submission page rose 21.6% | 37 large US and European brand sites, 30 million sessions, late 2019; commissioned by Google; big brands, not local sites |
| Portent, 2022 ([Portent](https://www.portent.com/blog/analytics/research-site-speed-hurting-everyone.htm)) | On lead-generation sites, pages loading in 1 second converted about 3 times better than pages loading in 5 seconds; goal conversion fell from about 40% at 1 second to 34% at 2 and 29% at 3 | 20 sites (14 B2B lead-gen), about 100 million page views; an agency's client set; "conversion" was each site's own goal |

None of these studied small local service sites. All are correlational to some degree: fast sites tend to belong to careful businesses. What they agree on is the direction and that the first few seconds matter most. A cautious reading: getting a slow page (5 seconds or more) down to about 2 seconds plausibly lifts conversion by a quarter or more; shaving a 2-second page to 1.5 will not show up in a small site's numbers.

## The targets: Core Web Vitals

Google's own thresholds for a "good" page, measured at the 75th percentile of real visits and separately for mobile ([web.dev](https://web.dev/articles/vitals)):

| Metric | What it measures | Good |
|---|---|---|
| Largest Contentful Paint (LCP) | When the main content appears | 2.5 seconds or less |
| Interaction to Next Paint (INP) | How quickly the page responds to a tap | 200 milliseconds or less |
| Cumulative Layout Shift (CLS) | Whether things jump around while loading | 0.1 or less |

For a small site, LCP is the one that usually fails, and layout shift is the one that makes people tap the wrong button.

## How to test (15 minutes, free)

1. **PageSpeed Insights** (pagespeed.web.dev): enter your homepage and your booking page. Read the **mobile** tab. Note LCP, INP, CLS, and the list of "opportunities".
2. **Real phone, mobile data:** turn Wi-Fi off, open the site in a private tab, and count seconds until you can read the headline and tap the main button.
3. **Booking link:** repeat for the booking flow's first screen. A fast homepage that hands off to a slow third-party booking page is still slow.
4. Record the numbers and the date.

## What usually makes a small service site slow

| Cause | How to spot it | Fix |
|---|---|---|
| Huge hero image | LCP element is an image of 1–5 MB | Resize to about 1,200 px wide, compress, use WebP; aim under 200 KB |
| Image carousel or background video | Several large files loaded up front | One static image |
| Photo gallery loading all at once | Long page, dozens of images | Lazy-load images below the fold |
| Instagram, Facebook or review feed embeds | Third-party scripts in the report | Replace with three static reviews and a link |
| Chat widget, pop-up tool, multiple trackers | Many third-party scripts | Remove what you do not use; load chat after a delay |
| Booking widget embedded in the homepage | Heavy script loads for every visitor | Link to the booking page instead of embedding |
| Custom fonts, several weights | Font files in the report | One font family, two weights, or system fonts |
| Cheap or overloaded hosting | Slow "server response time" | Change plan or host; turn on caching/CDN |
| Old theme with page-builder bloat | Large unused CSS and JavaScript | Lighter theme or the builder's performance settings |

On hosted builders (Wix, Squarespace, GoDaddy, the page builder inside a booking product) you control images, embeds, fonts and the number of sections, not the server. Those four are usually enough.

## Mobile usability beyond speed

Speed gets the page on screen; these decide whether a thumb can use it.

- [ ] Text readable without zooming (16 px body text or larger).
- [ ] Buttons at least 44–48 px tall with space between them.
- [ ] No horizontal scrolling.
- [ ] Phone number and address tappable (call, directions).
- [ ] Sticky bottom bar with Call / Text / Book ([above the fold and CTA](above-the-fold-and-cta.md)).
- [ ] No pop-up covering the screen on arrival.
- [ ] Menus open and close reliably; the close "X" is big enough.
- [ ] Forms use the right keyboard and accept autofill ([forms and fields](../online-booking-flow/forms-and-fields.md)).
- [ ] Nothing shifts as the page loads (set image dimensions; reserve space for banners).
- [ ] Price tables do not need sideways scrolling; stack them as cards.
- [ ] Works in the in-app browsers of Instagram and Facebook, where many social clicks open. Test by tapping your own bio link.

## Worked dollar math

Assumptions (unsourced estimate, chosen to sit below the studies above): 700 mobile visitors a month; the homepage takes 6 seconds to show its main content; contacts are 3.0% of visitors. After compressing images, removing a carousel and an Instagram embed, LCP is 2.3 seconds and contacts rise to 3.75% (a 25% relative lift).

- Contacts: 21.0 → 26.25, **+5.25 a month**.
- At 60% booking: +3.15 bookings a month.
- At about $322 of first-year value per booked client ([standard assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md)): **$1,014 a month**. About $236 of that arrives at first visits (3.15 × 88% × $85).

If you run ads, the same speed fix also lowers cost per lead on every paid click, because fewer people you paid for leave before the page appears.

## Priorities

1. Mobile LCP over 4 seconds: fix now, before any other website work.
2. LCP 2.5–4 seconds: fix images and embeds this month.
3. LCP under 2.5 seconds: stop; spend your time on the first screen, prices and response speed instead.

## How a groomer makes money with this

- Run PageSpeed Insights on your homepage and your booking page tonight and write down the mobile LCP.
- Compress and resize the top image; delete carousels, autoplay video and social feed embeds.
- Test your Instagram bio link inside Instagram on mobile data.
- Re-test after every change to the site or the booking software, and each quarter.
