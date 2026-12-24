---
title: Tracking Stack Setup at Three Budget Levels
domain: marketing
type: marketing-analytics-attribution
angle: tracking-stack-setup
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [ga4-basics.md, call-and-booking-attribution.md, utm-conventions.md, tools-and-vendors.md, kpi-dashboard.md, ../paid-search/conversion-tracking.md, ../marketing-automation-crm/booking-software-as-crm.md, ../marketing-automation-crm/integrations-and-zapier.md, ../legal-compliance/privacy-laws-by-state.md, ../website-conversion-optimization/website-platforms.md, ../../04-ai/data-and-integrations/]
sourcing: mixed
last_updated: 2026-12-24
---

# Tracking Stack Setup

A "stack" is the set of tools that record where clients come from. For a grooming business it has six layers. Build from the bottom; the bottom layers are free and carry most of the value.

## The six layers

| # | Layer | Job | Default tool | Cost |
|---|---|---|---|---|
| 1 | Client record | Holds the asked source for every new client | Booking software field or a spreadsheet | $0 |
| 2 | Spend log | Dollars per channel per month | Spreadsheet | $0 |
| 3 | Listing and search data | Calls, clicks, direction requests, search terms | Google Business Profile Performance, Google Search Console | $0 |
| 4 | Website analytics | Which tagged links bring visits and bookings | Google Analytics 4 | $0 |
| 5 | Call and booking attribution | Ties calls and completed bookings to a source | Call tracking, booking tool integration | $0 to about $60/month |
| 6 | Ad platform conversions | Feeds bidding in Google, Meta | Platform tags, see [paid-search/conversion-tracking.md](../paid-search/conversion-tracking.md) | $0 |

A seventh item, the dashboard, sits on top and is a spreadsheet for nearly everyone ([kpi-dashboard.md](kpi-dashboard.md)).

## Three stacks

Solo and short of time? Do [one-page-tracking-setup.md](one-page-tracking-setup.md) instead and come back later.

### Starter: $0 a month

For home-based and solo groomers, and any shop with little or no paid advertising.

- Layers 1 to 3 only, plus tagged links on GBP and social bios.
- GA4 is optional if the website is a single page that links out to a booking tool.
- Dashboard: monthly table, filled by hand.

### Standard: $0 to about $60 a month

For a salon or mobile operator spending roughly $300 to $2,000 a month on marketing (unsourced range).

- Everything in Starter.
- GA4 on the website with a booking-completion key event.
- Call tracking on paid channels: either the ad platform's free forwarding numbers or a third-party plan. CallRail's entry plan lists at $50 a month and includes 5 local numbers and 250 local minutes, with extra numbers at $3 each ([CallRail pricing](https://www.callrail.com/pricing)).
- Google Ads and LSA conversion tracking set up per the paid-search file.

### Multi-location: $100+ a month plus setup time

- Everything in Standard, per location: a store code in every UTM, one call-tracking number pool per location, location as a column in the lead log.
- One GA4 property for the brand with location carried in `utm_content` or page path, so locations can be compared in one place.
- A shared dashboard (Google's Data Studio, formerly Looker Studio, is free; Pro lists at $9 per user per project per month, [Google Cloud](https://cloud.google.com/data-studio)).
- Written ownership rules: the company, not a manager or agency, owns every account.

## Install order and checks

| Step | Action | Proof it works |
|---|---|---|
| 1 | Add required source field to new-client record | New profile cannot be saved without it |
| 2 | Start spend log | Last month entered |
| 3 | Claim GBP and Search Console; record baseline month | Screenshot or row of last month's calls, website clicks, directions |
| 4 | Create GA4 property; install tag via site builder integration | Your own visit appears in Realtime |
| 5 | Tag all owned links ([utm-conventions.md](utm-conventions.md)) | Click each; source and campaign show in Realtime |
| 6 | Connect booking tool to GA4 or set thank-you page | Test booking fires the key event |
| 7 | Add call tracking where spend justifies it | Test call logged against the right source |
| 8 | Link GA4 and Google Ads; set platform conversions | Test conversion appears in Ads within a day or two |
| 9 | Build the dashboard | Totals reconcile to booking software |

## The booking-tool problem

Most groomers send clients from their own website to a booking page on the software vendor's domain. That hop breaks website analytics unless the vendor supports it. Three situations:

1. **Vendor supports GA4.** MoeGo, for example, documents an integration: you add `booking.moego.pet` to your GA4 web stream (or create a stream for it), paste the Measurement ID into the online booking settings, and can then follow the flow through to a submitted-appointment page. The same Integration screen takes your own "Thank You" page address if you embed booking on your site. MoeGo warns that tracking may fail when the booking page is embedded in an iframe and that data can take one to two days to appear ([MoeGo Help](https://help.moego.pet/en/articles/11328070-moego-integration-google-analytics)).
2. **Vendor allows a redirect to your own thank-you page.** Mark a visit to that page as the key event. Add the vendor domain to GA4 cross-domain settings so the original source survives the hop ([ga4-basics.md](ga4-basics.md)).
3. **Vendor supports neither.** Square staff wrote in April 2022 that its hosted booking site could not be customized to track conversions, and users were still reporting the gap in June 2026 ([Square developer forum](https://developer.squareup.com/forums/t/how-to-track-conversions-in-ad-platforms-after-an-appointment-is-created-within-the-widget/5749); confirm with Square). In that case count "Book now" clicks on your site as a weaker signal and lean on the asked source and the booking tool's own reports.

Ask any booking vendor three questions before signing: Can I add my GA4 Measurement ID? Can I set a custom confirmation URL? Is there a required referral-source field on new client intake?

## Account ownership and access

- Create every account (GA4, GBP, Search Console, Google Ads, call tracking, domain) under an email the business owns, then grant agencies and staff access as users.
- Keep a one-page "tracking inventory": account, login owner, who has access, what it tracks, monthly cost.
- Remove access the day a staff member or agency leaves.

## Privacy and consent, briefly

- Add analytics and call tracking to your website privacy notice. Which trackers are risky, when a consent banner helps and what the policy must say: [website privacy, cookies and session replay](../legal-compliance/website-privacy-cookies-and-session-replay.md). Several US states have comprehensive privacy laws with size thresholds most single shops will not meet, but rules differ by state and change often; see [privacy-laws-by-state.md](../legal-compliance/privacy-laws-by-state.md) and check your own state.
- Call recording needs disclosure; some states require every party's consent. See [call-and-booking-attribution.md](call-and-booking-attribution.md).
- Never put a client's name, phone, email or pet details in a URL or UTM.
- Not legal advice.

## How a groomer makes money with this

- Start with the free Starter stack this week; it answers "which channels bring new clients" without a subscription.
- Add call tracking only on channels you pay for, so a roughly $50 monthly tool is protecting several hundred dollars of spend.
- Choose or renegotiate booking software with the three vendor questions above; a tool that reports completed bookings by source makes every ad dollar measurable.
- Keep the tracking inventory current so a staff or agency change never costs you your history or your phone numbers.
