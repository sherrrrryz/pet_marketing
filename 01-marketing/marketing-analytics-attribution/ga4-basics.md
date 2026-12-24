---
title: GA4 Basics — The Minimum a Grooming Business Needs
domain: marketing
type: marketing-analytics-attribution
angle: ga4-basics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [tracking-stack-setup.md, utm-conventions.md, call-and-booking-attribution.md, attribution-models-and-limits.md, kpi-dashboard.md, ../paid-search/conversion-tracking.md, ../website-conversion-optimization/cro-audit-checklist.md, ../local-seo-google-business-profile/local-landing-pages.md]
sourcing: mixed
last_updated: 2026-12-24
---

# GA4 Basics

Google Analytics 4 (GA4) is Google's free website analytics product. For a groomer it has one job: show which tagged links and channels send visitors who go on to book. Everything else in the interface can be ignored.

Interface labels change; if a menu name below has moved, search the setting name in GA4's Admin search box.

## Set up once: five settings

### 1. One property, one web data stream
Create the property under a business-owned Google account. Install the tag through your website builder's built-in Google Analytics field (Wix, Squarespace, WordPress plugins and most others have one) by pasting the Measurement ID (starts with `G-`). Check Realtime to see your own visit.

### 2. Data retention: make sure it says 14 months
Standard GA4 properties can keep user- and event-level data for 2 or 14 months. The setting affects only Explorations and funnel reports, not the standard reports, and raising it applies to data not yet deleted ([Google Analytics Help](https://support.google.com/analytics/answer/7667196?hl=en)). Set it to 14 months on day one so a year-over-year look at seasonal months is possible. The change takes effect after 24 hours. Path: Admin → Data retention (Google's help page lists it under Data Settings; if the group name differs, use the Admin search box).

### 3. Cross-domain: add your booking domain
If the "Book now" button sends clients to another domain, go to Admin → Data collection and modification → Data streams → Web → your stream → Configure tag settings → Configure your domains, and add it. Google requires the same tag ID on both domains; without this setup GA4 creates new cookies on the second domain and counts one person as two users and two sessions ([Google Analytics Help](https://support.google.com/analytics/answer/10071811?hl=en)). Verify by clicking through and looking for `_gl=` in the booking page URL. This only works if the booking vendor lets you place your tag there ([tracking-stack-setup.md](tracking-stack-setup.md)).

### 4. Key events: mark what counts
A key event is GA4's term for a conversion. Standard properties allow up to 30 ([Google Analytics Help](https://support.google.com/analytics/answer/12229528?hl=en)); you need two to four:

| Key event | Fires when | How to create |
|---|---|---|
| `booking_complete` | Confirmation or thank-you page loads | Admin → Data display → Events → Create event. Name it, turn on **Mark as key event**, choose **Create without code**, pick `page_view`, and enter the confirmation page URL ([Google](https://support.google.com/analytics/answer/12844695?hl=en)) |
| `booking_start` | "Book now" button clicked | If the booking tool is on another domain, GA4's automatic outbound `click` event records it, **unless** you added that domain in step 3: cross-domain links do not fire it ([Google](https://support.google.com/analytics/answer/9216061?hl=en)). In that case count views of the first booking page instead |
| `phone_click` | A `tel:` link is tapped | Often needs your site builder's click tracking or Google Tag Manager; test in Realtime, since Google describes automatic click tracking only for links to other websites and does not mention phone links |
| `form_submit` (optional) | Contact or request form sent | Enhanced measurement can capture form interactions; confirm it fires once per real submission |

Only `booking_complete` is a real conversion. Treat the others as intent signals.

### 5. Link Google products
Link Google Ads (if used) and Search Console under Admin → Product links. The Search Console reports stay hidden until you publish that collection under Reports → Library ([Google](https://support.google.com/analytics/answer/13682862?hl=en)). Keep Google Ads auto-tagging on; do not hand-tag Google Ads links with conflicting UTMs.

Optional sixth: filter your own visits (Admin → Data streams → Configure tag settings → Define internal traffic) if staff use the site daily to open the booking page.

## The four reports worth opening

| Report | Where | Question it answers |
|---|---|---|
| **Traffic acquisition** | Reports → Acquisition | Which source / medium / campaign brought sessions and key events this month? Change the primary dimension to "Session source / medium" or "Session campaign" |
| **Landing page** | Reports → Engagement | Which page do people arrive on, and which pages lead to bookings? |
| **Realtime** | Reports → Realtime | Is my tag, link or key event working right now? |
| **Tech → Device** | Reports → User / Tech | What share is mobile? If most visits are on phones (typical for local services; unsourced), test the booking flow on a phone |

Add the Search Console "Queries" report once linked: it shows the searches that produce clicks. Search Console itself now has a Branded / Non-branded query filter, though Google does not offer it to sites with few impressions ([Google](https://support.google.com/webmasters/answer/17011259?hl=en)). If you do not see it, filter queries by your business name.

## How GA4 sorts your links into channels

GA4 assigns each visit to a default channel using the `utm_medium` and source. The rules that matter ([Google Analytics Help](https://support.google.com/analytics/answer/9756891?hl=en)):

| Channel | Rule (simplified) |
|---|---|
| Organic Search | Source is a known search engine, or medium is `organic` |
| Paid Search | Source is a search engine and medium matches `cpc`, `ppc`, `retargeting`, contains `cp`, or starts with `paid` |
| Organic Social | Source is a known social site, or medium is `social`, `social-media` and similar |
| Paid Social | Source is a social site and medium matches the paid pattern |
| Email | Source or medium is `email` |
| SMS | Source or medium is `sms` |
| Referral | Medium is `referral`, `app` or `link` |
| AI Assistant | The visit came from an assistant GA4 recognizes, or medium is `ai-assistant` |
| Direct | Source is `(direct)` and medium is `(none)` or `(not set)` |
| Unassigned | Nothing matched, typically an invented medium such as `flyer` |

This is why [utm-conventions.md](utm-conventions.md) restricts `utm_medium` to a short list.

## Reading the numbers without fooling yourself

- **"Direct" is a mixed bucket.** It includes typed addresses, bookmarks, and clicks from apps and text messages that pass no referrer. In SparkToro's 2026 test of untagged links, GA4 reported about one in five sessions as direct or unknown ([Search Engine Journal](https://searchenginejournal.com/dark-traffic-test-ga4-claude-slack-vimeo/601568)). Tagging your own links shrinks it.
- **Sessions are not people and not leads.** Judge sources by key events.
- **Small counts wobble.** Six bookings from Instagram one month and two the next is noise. Use a three-month range.
- **GA4 will not see calls from your GBP listing**, walk-ins or word of mouth. It covers the website slice of the picture only.
- **Returning clients inflate everything.** Regulars use the site to rebook. GA4 cannot tell them from new clients; your client record can.
- **Attribution model.** GA4's attribution reports offer data-driven, paid-and-organic last click and Google-paid-channels last click; first click, linear, time decay and position-based were removed in November 2023 ([Google Analytics Help](https://support.google.com/analytics/answer/10596866?hl=en)). At a groomer's volume, read last click and keep the limits in [attribution-models-and-limits.md](attribution-models-and-limits.md) in mind.

## Monthly five-minute GA4 routine

1. Traffic acquisition, last full month, dimension "Session source / medium", sorted by `booking_complete`.
2. Copy sessions and bookings for each tagged source into the dashboard.
3. Glance at Direct share; a sudden jump means a tagged link was replaced with an untagged one.
4. Landing page report: any top page with many visits and no bookings is a fix candidate for [website-conversion-optimization](../website-conversion-optimization/cro-audit-checklist.md).

## How a groomer makes money with this

- Set retention to 14 months and add the booking domain today; both are free and cannot be fixed backward for data already lost.
- Mark a completed booking as the key event so sources are ranked by bookings, not visits; cut effort on sources that send traffic and no bookings.
- Use Realtime after every website or link change to confirm tracking still works, avoiding weeks of blind spend.
- Use the landing page report to find the one high-traffic page with no booking button and fix it.
