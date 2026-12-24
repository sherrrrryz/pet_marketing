---
title: Mobile Usability and Site Speed
domain: marketing
type: website-conversion-optimization
angle: mobile-and-speed
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [benchmarks.md, cro-audit-checklist.md, website-platforms.md, tools-and-vendors.md, accessibility-ada.md, homepage-anatomy.md, ../booking-funnel/online-booking-ux.md, ../local-seo-google-business-profile/local-ranking-factors.md, ../paid-search/landing-pages.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Mobile Usability and Site Speed

Design and test the phone version first. Across the whole US web, phones are about 48% of traffic ([StatCounter, November 2026](https://gs.statcounter.com/platform-market-share/desktop-mobile/united-states-of-america)), but a local service found through maps and "near me" searches typically sees well over half its visits on phones (unsourced estimate; check GA4 → Tech → Overview for your split).

## Why speed is money

- A 2017 Google/SOASTA model put the chance of a bounce 32% higher when load time goes from 1 to 3 seconds ([Google, archived](https://web.archive.org/web/20250101101733/https://www.thinkwithgoogle.com/marketing-strategies/app-and-mobile/page-load-time-statistics/)).
- On 14 business-to-business lead sites, pages loading in 1 second converted about 3 times as well as pages loading in 5 seconds ([Portent, 2022](https://www.portent.com/blog/analytics/research-site-speed-hurting-everyone.htm)).
- Neither study covers local shops or proves cause. Samples, sponsors and limits: [`benchmarks.md`](benchmarks.md).
- Google says its ranking systems use Core Web Vitals, but good scores do not guarantee a top position ([Google](https://developers.google.com/search/docs/appearance/page-experience)).

## The three numbers to hit

Google's Core Web Vitals, judged at the 75th percentile of real visits ([web.dev](https://web.dev/articles/defining-core-web-vitals-thresholds)):

| Metric | Plain meaning | Good | Poor |
|---|---|---|---|
| **LCP** (Largest Contentful Paint) | When the main thing (usually the hero image or headline) appears | ≤ 2.5 s | > 4.0 s |
| **INP** (Interaction to Next Paint) | How fast the page reacts to a tap | ≤ 200 ms | > 500 ms |
| **CLS** (Cumulative Layout Shift) | How much things jump around while loading | ≤ 0.1 | > 0.25 |

Only 48% of mobile sites passed all three in 2025 ([Web Almanac](https://almanac.httparchive.org/en/2025/performance)), so passing puts you ahead of half the web.

**How to test:** PageSpeed Insights, mobile tab. The top box ("Discover what your real users are experiencing") is field data and often says there is not enough data for a small site; then use the lab numbers below it and test on your own phone over cellular.

## Speed fixes in order of payoff (no developer needed)

1. **Hero image.** Usually the LCP element. Resize to about 1,600 px wide maximum, export as WebP or compressed JPEG, target under 200 KB (unsourced rule of thumb). Do not lazy-load the hero.
2. **Remove sliders, background video and animated "reveal" effects.** They delay LCP and hurt INP.
3. **Compress every other image** and let the builder lazy-load them. A before/after gallery of 18 uncompressed phone photos can be 60+ MB.
4. **Audit third-party scripts.** Each chat widget, review widget, Instagram feed, pop-up tool, font kit and tracking pixel adds load. Remove what you do not use; keep GA4 and the booking embed, plus one recording tool only if you use it monthly and have read [the privacy risks](../legal-compliance/website-privacy-cookies-and-session-replay.md).
5. **Fonts.** Two font families, two weights. Use the builder's built-in fonts.
6. **Embed booking smartly.** A heavy embedded scheduler on the homepage slows everything. Prefer a Book button that opens the booking page, or embed only on a dedicated /book page ([`../booking-funnel/online-booking-ux.md`](../booking-funnel/online-booking-ux.md)).
7. **Reserve space** for images, embeds and banners (set dimensions) so content does not jump — that fixes CLS and stops mis-taps.
8. **WordPress only:** quality host, a caching plugin, an image-optimization plugin, and fewer than ~15 active plugins (unsourced rule of thumb). Platform comparison: [`website-platforms.md`](website-platforms.md).

## Mobile usability checklist

**Thumb reach**
- Sticky bottom bar with **Book** and **Call/Text**; the bottom of the screen is where thumbs rest.
- Buttons full-width or at least 44-48 px tall with space between them. WCAG 2.2 sets a floor of 24 × 24 CSS pixels for tap targets at level AA and 44 × 44 at AAA ([W3C](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)); aim for the larger size on anything that makes you money.

**Reading**
- Body text 16 px or larger; line length that does not require zooming; strong contrast (4.5:1 for body text under WCAG AA — see [`accessibility-ada.md`](accessibility-ada.md)).
- Headline fits in two or three lines on a small phone. If your hero headline wraps to six lines, shorten it.
- No horizontal scrolling. Pricing tables become stacked cards ([`service-and-pricing-pages.md`](service-and-pricing-pages.md)).

**Tapping**
- Phone numbers are `tel:` links; text numbers are `sms:` links; the address opens maps.
- The hamburger menu has five or fewer items and "Book Now" is visible without opening it.
- No pop-up on arrival. If you use one (for example a new-client offer), trigger it after scroll or delay, make the close button large, and never cover the booking flow. Google advises small banners in place of full-page pop-ups, which can stop it reading the page ([Google](https://developers.google.com/search/docs/appearance/avoid-intrusive-interstitials)).

**Forms**
- Ask only what you need before the appointment exists: name, phone, pet's name/breed/size/age, preferred day, and three short questions: any bites, any health problems, vaccines up to date? A named person checks the answers before the slot is confirmed. Collect vaccination records and the long intake after booking ([`../booking-funnel/new-client-intake.md`](../booking-funnel/new-client-intake.md)).
- Use the right keyboard per field (phone pad for phone, email keyboard for email), labels above fields, autofill enabled.
- Show a clear confirmation message and send a text/email confirmation.

## The 10-minute phone test

Do this on your own phone, on cellular data, in a parking lot:

1. Search your business name, tap the website link. Count seconds until you can read the headline. (Goal: 3 or fewer.)
2. Without scrolling: can you see what, where, a price hint, and a Book button?
3. Tap Book. Do the bite, health, age and vaccine questions come before any time? Then count the other taps to a selected time. (Goal: 3 — see [`frameworks.md`](frameworks.md).)
4. Go back. Tap the phone number. Does it dial?
5. Scroll to the bottom with one thumb. Did anything jump, overlap, or require pinching?
6. Repeat on someone else's phone (if you use iPhone, borrow an Android, and vice versa).

## When the platform is the problem

If you have removed heavy elements and compressed images and mobile LCP is still above about 4 seconds, the template or host is the constraint. Try a lighter template on the same platform before migrating ([`website-platforms.md`](website-platforms.md)).

## How a groomer makes money with this

- Compress the hero image and remove the slider today; this single change often moves LCP from "poor" to "good" on builder sites (model-knowledge observation).
- Turn on a sticky Book/Call bar and make every phone number tappable.
- Run the 10-minute phone test monthly and after every site edit.
- If you buy ads, fix speed first: you pay for every click, including the ones that bounce before the page appears ([`../paid-search/landing-pages.md`](../paid-search/landing-pages.md)).
