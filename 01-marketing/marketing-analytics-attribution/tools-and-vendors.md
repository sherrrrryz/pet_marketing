---
title: Tools and Vendors for Tracking and Attribution
domain: marketing
type: marketing-analytics-attribution
angle: tools-and-vendors
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [tracking-stack-setup.md, ga4-basics.md, call-and-booking-attribution.md, kpi-dashboard.md, benchmarks.md, ../marketing-automation-crm/booking-software-as-crm.md, ../marketing-automation-crm/integrations-and-zapier.md, ../paid-search/tools-and-vendors.md, ../booking-funnel/tools-and-vendors.md, ../marketing-team-outsourcing-agencies/vendor-scorecard.md, ../../04-ai/tools-landscape/]
sourcing: mixed
last_updated: 2026-12-24
---

# Tools and Vendors

Pick the fewest tools that answer "where do new clients come from." Prices are as found in December 2026 and change often; confirm on the vendor's page. Inclusion here is not an endorsement.

## Free core (every business)

| Tool | Job | Notes |
|---|---|---|
| **Your booking / client software** | Holds the asked source on the client record; reports new clients | The most important tool in the stack. Needs a required referral-source or custom field |
| **Google Sheets or Excel** | Lead log, spend log, dashboard | Spec in [kpi-dashboard.md](kpi-dashboard.md) |
| **Google Business Profile → Performance** | Calls (button taps), website clicks, direction requests, search terms | Definitions: [Google Business Profile Help](https://support.google.com/business/answer/9918094?hl=en). Call history was removed in July 2024 ([Google](https://support.google.com/business/answer/14919056)) |
| **Google Search Console** | Search queries and clicks to your site; split brand from category searches | 16 months of history ([Google](https://support.google.com/analytics/answer/13682862?hl=en)); a branded-query filter if your site has enough impressions ([Google](https://support.google.com/webmasters/answer/17011259?hl=en)) |
| **Google Analytics 4** | Visits and bookings by tagged source | Setup: [ga4-basics.md](ga4-basics.md) |
| **Google's Campaign URL Builder** or a sheet formula | Builds tagged links | A formula does the same: `=A2&"?utm_source="&B2&"&utm_medium="&C2&"&utm_campaign="&D2` |
| **Your phone system's call log** | Inbound, missed, duration | Often overlooked; most VoIP apps export it |

## Call tracking (paid, optional)

| Vendor | Entry price | Included | Source |
|---|---|---|---|
| **CallRail** | $50/month listed for Lead Tracking; higher tiers $95, $150, $195 | 5 local numbers, 250 local minutes, 25 texts; extra numbers $3, extra minutes about $0.05; yearly billing saves up to 10%; 14-day trial without a card. The page shows slightly different overage rates in different tables | [CallRail pricing](https://www.callrail.com/pricing) |
| **WhatConverts** | $40/month for call tracking; $60, $100, $160 tiers (annual billing shown) | $30 monthly usage credit; local numbers $2.50 and minutes 4.5 cents after that; 14-day trial | [WhatConverts](https://www.whatconverts.com/pricing/) |
| **Google forwarding numbers** | $0 | Only for Google Ads traffic | [paid-search/conversion-tracking.md](../paid-search/conversion-tracking.md) |
| **Your VoIP provider's extra numbers** | Varies | A second number that forwards to the main line is basic static tracking; check whether your provider reports calls per number | Ask your provider |

Buying checklist for call tracking:

- Month-to-month billing; no annual lock-in for a first trial.
- You own the numbers and can port them out if you leave.
- Local area-code numbers available for your market.
- A "new versus repeat caller" flag and simple tagging.
- Recording can be turned off or preceded by a disclosure message ([call-and-booking-attribution.md](call-and-booking-attribution.md)).
- Integrates with GA4 and Google Ads if you run ads.

## Booking software and analytics support

What matters is whether the tool passes a completed booking back to analytics and whether it stores a source field. For Zapier, API and webhook access by vendor, see [grooming-software-integration-access.md](../../04-ai/no-code-workflows/grooming-software-integration-access.md).

| Vendor | What is documented | Source |
|---|---|---|
| **MoeGo** | Google Analytics integration: add `booking.moego.pet` to a GA4 stream, paste the Measurement ID in online booking settings, optional custom thank-you page; iframe embeds may not track correctly | [MoeGo Help](https://help.moego.pet/en/articles/11328070-moego-integration-google-analytics) |
| **MoeGo: source field** | Create sources under Settings > Customers & Pets > Referral Sources. Add "Referral Source" as an intake-form or online-booking question; the answer saves to the client profile, and the client list filters by it. The article does not say it can be made required or describe a report by source, and the [Client & Pet Summary report](https://help.moego.pet/en/articles/14191867-client-pet-summary-report) does not list source as a grouping | [MoeGo Help](https://help.moego.pet/en/articles/12641809-client-referral-source) |
| **Gingr: source field** | A "How Did You Hear About Us?" field on the owner form, and a Customer Sources report with customers and charges by source | Search summary of [Gingr support](https://support.gingrapp.com/hc/en-us/articles/30029275473933); page blocked |
| **DaySmart Pet: source field** | A Marketing Referral dropdown on the client record. The desktop version reports clients who referred others, with sales totals. No report by marketing source was found | [Quick start](https://help.daysmartpet.com/en/articles/9312213-quick-start-guide-for-daysmart-pet), [desktop referrals](https://desktophelp.daysmartpet.com/en/articles/9302352-client-referrals-overview) |
| **Square Appointments: source field** | Up to 5 custom profile fields in online booking, on Plus, Premium or advanced-bookings accounts. They are **optional for the client and cannot be required**, so ask aloud | [Square Help](https://squareup.com/help/us/en/article/8271-collect-customer-profile-fields-in-online-booking) |
| **Square Appointments: analytics** | Square staff said in April 2022 that the hosted booking site could not be customized to track conversions. A June 2026 post by a competing app's maker says that is still so. Confirm with Square | [Square developer forum](https://developer.squareup.com/forums/t/how-to-track-conversions-in-ad-platforms-after-an-appointment-is-created-within-the-widget/5749) |
| **Other grooming and salon tools** | Varies widely | Ask the three questions in [tracking-stack-setup.md](tracking-stack-setup.md) |

Grooming software comparisons more broadly: [booking-software-as-crm.md](../marketing-automation-crm/booking-software-as-crm.md) and [../../02-pet-grooming/](../../02-pet-grooming/).

## Dashboards and reporting

| Tool | Cost | Use when |
|---|---|---|
| Spreadsheet | $0 | Default; up to a few hundred leads a month |
| **Data Studio** (Google; called Looker Studio until April 2026) | Free; Pro lists at $9 per user per project per month ([Google Cloud](https://cloud.google.com/data-studio)) | Several people need a live view; pulls GA4, Search Console, Google Ads and Sheets natively |
| Agency or third-party reporting tools | Varies | Multi-location; someone else maintains it |
| Booking software built-in reports | Included | New clients, rebook rate, revenue by client; often the best source for the quality-by-source view |

## Connectors and automation

- **Zapier, Make and similar**: copy each new client or booking from your booking tool into the lead log automatically, or send a booking event to GA4. Useful when the vendor has no native analytics support. See [integrations-and-zapier.md](../marketing-automation-crm/integrations-and-zapier.md).
- **Google Tag Manager** (free): needed only for custom click tracking (phone taps, button clicks) or DNI scripts that your site builder cannot install directly. Skip it until then.
- **Offline conversion import** for Google Ads: sends real booked clients back to the ad platform; covered in the paid-search file.

## QR and link tools

Any QR generator works for static codes. For long-lived print (van wraps, signage), use a redirect on your own domain or a dynamic QR service so the destination can change; make sure you can export or keep the short links if you cancel.

## Behavior tools (later, optional)

Session-recording and heatmap tools (Microsoft Clarity is free; model knowledge, verify current terms) show where visitors stall on a booking page. They diagnose conversion problems, not attribution; see [cro-audit-checklist.md](../website-conversion-optimization/cro-audit-checklist.md). They are also among the riskiest website tools for privacy claims. Read [website privacy, cookies and session replay](../legal-compliance/website-privacy-cookies-and-session-replay.md) before installing one, and leave it off unless you will use it monthly.

## AI assistance

Chat assistants can write spreadsheet formulas, summarize a month of lead-log rows, or categorize free-text "Other" answers. Remove client names and phone numbers before pasting data into any external tool. See [../../04-ai/ai-x-marketing/](../../04-ai/ai-x-marketing/) and [../../04-ai/risks-and-compliance/](../../04-ai/risks-and-compliance/).

## What not to buy

- Multi-touch attribution platforms built for e-commerce or B2B. They need volumes a groomer does not have ([attribution-models-and-limits.md](attribution-models-and-limits.md)).
- A paid dashboard before the lead log has 90 days of clean data.
- Call tracking with a 12-month contract before a month-to-month trial.
- Any "proprietary tracking" from an agency where the agency, not you, owns the numbers, the GA4 property or the ad account.

## How a groomer makes money with this

- Run the whole system on free tools until paid ads pass roughly $500 a month (unsourced threshold); the saved $600 or so a year funds a referral reward budget for clients (never for vets or clinic staff).
- When buying or switching booking software, weight "required source field" and "analytics integration" heavily; they determine whether ad spend is measurable for years.
- If you add call tracking, start month-to-month with one number per paid channel and cancel numbers for channels you drop.
- Insist on owning every account and number so an agency change costs you nothing.
