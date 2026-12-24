---
title: API, Zapier, Make, MCP, Reserve with Google, ad tracking and export — connection matrix by vendor (Dec 2026)
domain: ai
type: grooming-software-ai-features
angle: api-zapier-and-reserve-with-google-matrix
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, vendor-by-vendor-feature-matrix.md, switching-and-data-export.md, third-party-ai-agents-and-integrations.md, quarterly-reverification-checklist.md, ../ai-booking-and-scheduling/booking-from-google-and-ai-assistants.md, ../../no-code-workflows/grooming-software-integration-access.md, ../../no-code-workflows/setup-and-tools.md, ../../data-and-integrations/, ../../tools-landscape/automation-platforms.md, ../../../01-marketing/marketing-analytics-attribution/ga4-basics.md, ../../../01-marketing/marketing-analytics-attribution/call-and-booking-attribution.md, ../../../03-pet-marketing/website-and-online-booking-conversion/analytics.md, ../../../03-pet-marketing/google-business-profile-local-seo/gbp-setup-checklist.md, ../../../06-skills/pet-specific/moego--open-api-and-ai.md, ../../../06-skills/pet-specific/gingr--partner-api.md, ../../../06-skills/pet-specific/vagaro--api-and-vera.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Connection matrix: what each platform lets you plug in

The AI feature matrix says what a vendor has built. This one says what you can connect yourself: an automation tool, an AI assistant, Google's Book button, ad tracking, and your own copy of the data. For a small shop these five connections decide whether outside AI can work with your booking system at all.

**How to read the cells.** "Verified" means read on the vendor's own page, the connector's own directory, or Google's own list on 24 Dec 2026. "Search summary" means the vendor article exists but I read it through a search result, not the page. "Not found" means nothing on the pages checked; it is not proof of absence. How to build with each connection is in [grooming-software-integration-access](../../no-code-workflows/grooming-software-integration-access.md); this file does not repeat those steps.

## Table 1 — automation and AI connections

| Vendor | Public API (and plan) | Zapier app | Make app | Webhooks | MCP server |
|---|---|---|---|---|---|
| **MoeGo** | Verified: REST API; key issued through your Customer Success Manager ([docs](https://moegolibrary.github.io/moegoapis)); pricing page lists API under Enterprise | Not found | Not found (no app page) | Verified: appointment-created, appointment-updated and order-updated events named in the API docs | Not found |
| **Gingr** | Search summary: API with a per-user key, described by Gingr as read-only ([overview](https://support.gingrapp.com/hc/en-us/articles/27482358729101), [functions](https://support.gingrapp.com/hc/en-us/articles/25722122517517)); plan not stated | Not found (app page returns 404) | Not checked | Search summary: outbound webhooks set under Admin > Custom Configurations ([support](https://support.gingrapp.com/hc/en-us/articles/25660732990477)) | Not found |
| **DaySmart Pet** | Not found | Not found | Not found for Pet | Not found | Not found |
| **Pawfinity** | Not found | Not found | Not checked | Not found | Not found |
| **Groomer.io** | Not found | Not found | Not checked | Not found | Not found |
| **Time To Pet** | Not found | Verified: five client and staff triggers, no appointment triggers ([Zapier](https://zapier.com/apps/time-to-pet/integrations)) | Not checked | Through Zapier only | Not found |
| **Groomify** | Verified: "API access" included on Ultimate ($127 per van), on request on Enterprise ([pricing](https://www.groomify.ai/pricing)) | Not found (404) | Not checked | Not found | Not found |
| **Teddy** | Not mentioned on the pricing, features or changelog pages | Not mentioned on vendor pages; Zapier directory not checked | Not checked | Not found | Not found |
| **Talopet** | Not mentioned on vendor pages | Not mentioned on vendor pages; Zapier directory not checked | Not checked | Not found | Not found |
| **Square Appointments** | Verified: Bookings API on Square's developer platform ([docs](https://developer.squareup.com/docs/bookings-api/use-webhooks)). Make's listing notes that cancelling a booking through the API needs Appointments Plus or Premium | Verified: New Appointment, New Customer, New Payment triggers; Create Appointment action ([Zapier](https://zapier.com/apps/square/integrations)) | Verified: listed as a verified app ([Make](https://www.make.com/en/integrations/square)) | Verified: booking-created events | Verified: official, in beta; remote server at mcp.squareup.com with Square sign-in; names ChatGPT, Claude and others as clients ([Square docs](https://developer.squareup.com/docs/mcp)) |
| **Vagaro** | Verified: APIs exist, enabled by contacting the Enterprise Sales team; no price shown ([Vagaro](https://www.vagaro.com/pro/updates/webhooks)) | Not found (404) | Not found (no app page) | Verified: same page, same gate; released 23 Sep 2024 | Not found |
| **Fresha** | Not found | Not found (404) | Not checked | Not found | Not found |
| **Acuity** | Verified: "Custom API & CSS" on Premium ($69 a month, $55 billed annually) ([pricing](https://acuityscheduling.com/pricing)) | Verified: New Appointment, Appointment Start, Canceled, Rescheduled ([Zapier](https://zapier.com/apps/acuity-scheduling/integrations)) | Verified: watch appointments, create appointment, check available times ([Make](https://www.make.com/en/integrations/acuity-scheduling)) | Reported by third parties; plan not on the pricing page | Not found |
| **Booksy** | Not found | Not found (404) | Not checked | Not found | Not found |
| **GlossGenius** | Not found | Not found (404) | Not checked | Not found | Not found |

**What an MCP server is, in one sentence:** it lets an AI assistant such as ChatGPT or Claude read and act on your account directly, after you sign in and approve it, without a Zap in between. Square is the only platform here with an official one. Square's own documentation warns that the hosted server works on live data and that you should review any change the assistant proposes before confirming it.

## Table 2 — Google's Book button, ad tracking and export

| Vendor | Reserve with Google: vendor documents it | On Google's partner list | GA4 and ad conversion tracking | Self-serve export format |
|---|---|---|---|---|
| **MoeGo** | Verified: Growth and Ultimate ([help](http://help.moego.pet/en/articles/11328064-set-up-reserve-with-google)) | Not on the list as read | Verified: paste a GA4 Measurement ID at Online Booking > Integration > Edit Google Analytics; embedded (iframe) booking may not track correctly ([help](http://help.moego.pet/en/articles/11328070-moego-integration-google-analytics)). Meta Pixel: by custom JavaScript on the booking landing page, Ultimate (search summary). Google Ads: a beta Google Advertisement Report on Ultimate attributes bookings by click ID ([help](https://help.moego.pet/en/articles/12086627-moego-integration-google-advertisement-report)) | Verified: CSV of the client database with pet information ([MoeGo help](https://help.moego.pet/en/articles/13171141-client-pet-list-overview)) |
| **Gingr** | Not found | No | UTM campaign attribution ([updates page](https://www.gingrapp.com/gingr-software-updates-faq)); GA4 not found | Excel, report by report (search summary); CSV and PDF from [Business Analytics](https://www.gingrapp.com/business-analytics) |
| **DaySmart Pet** | Not found | No | Not found | Verified: full backup as one XML file |
| **Pawfinity** | Not found | No | Not found | Verified: CSV via Account > Manage Account > Data Export ([policy](https://www.pawfinity.com/privacy-policy/)); whether it covers clients and pets is not stated |
| **Groomer.io** | Not found | No | Not found | Verified in [terms](https://get.groomer.io/terms): Excel or CSV of "commonly requested" subscriber data |
| **Time To Pet** | Not found | No | Not found | Verified: CSV for clients and pets |
| **Groomify** | Verified: Growth and up | No | Not found | Verified in terms: CSV and JSON from account settings |
| **Teddy** | Not found | No | Not found | Payroll to PDF or Excel (changelog) and seven business reports; client export not found |
| **Talopet** | Not found | No | Not found | Verified: ZIP of JSON files |
| **Square Appointments** | Verified: Free, Plus and Premium; bookings auto-accepted, no prepayment or multi-service ([help](https://squareup.com/help/us/en/article/6567-reserve-with-google)) | Yes ("Square Appointments") | Not available on the Square-hosted booking site, per a Square staff reply on its developer forum dated 22 Apr 2022; no later staff update on that thread ([forum](https://developer.squareup.com/forums/t/how-to-track-conversions-in-ad-platforms-after-an-appointment-is-created-within-the-widget/5749)). Current status not verified | CSV (customers) |
| **Vagaro** | Search listing only: a "[Booking Via Google](https://support.vagaro.com/hc/en-us/articles/10600106236443-Booking-Via-Google)" support article exists; it refused to open | Not on the list as read | Search listing only: an article on [Google Analytics and Ads for the MySite website add-on](https://support.vagaro.com/hc/en-us/articles/25992790947227-MySite-Set-Up-Google-Analytics-Ads-for-Your-Page) | Customer list to PDF or Excel, owner only (search summary of [Vagaro support](https://support.vagaro.com/hc/en-us/articles/360006371094-Export-Your-Customer-List)); a Data Lake add-on is listed at $40 a month |
| **Fresha** | Not checked on Fresha's site | Yes | Verified articles exist for all three: GA4 Measurement ID add-on, Meta Pixel ID, and a Google Ads conversion guide; bookings made in Fresha's own marketplace apps are not tracked; two Fresha articles disagree on cross-domain tracking (search summaries of [GA](https://www.fresha.com/help-center/knowledge-base/online-presence/101352-manage-google-analytics-tracking), [Meta](https://www.fresha.com/help-center/knowledge-base/online-presence/101351-track-meta-pixel-ads), [Google Ads](https://www.fresha.com/help-center/knowledge-base/online-profile/103391-track-google-ads-conversions)) | Verified: Excel or CSV |
| **Acuity** | Not found | Not on the list as read | Built-in Google Analytics and Meta Pixel connections plus a custom conversion code field (search summary of Acuity help); independent tracking consultants report these are unreliable for ad platforms | Not checked |
| **Booksy** | Verified: needs matching name, address and phone, and auto-confirmation on ([Booksy](https://biz.booksy.com/blog/reserve-with-google-faq-everything-you-need-to-know-about-bookings-with-google-and-booksy)) | Yes | Not found | Reported through support only |
| **GlossGenius** | Verified: listed on Gold and above ([pricing](https://glossgenius.com/pricing)) | Not on the list as read | Not found | Not found |

Google's partner list is at [google.com/maps/reserve/partners](https://www.google.com/maps/reserve/partners). It held roughly 450 names when read and is dominated by restaurant and salon systems. I read it through an automated page summary, twice, so a missed name is possible; open the page and search it yourself for your vendor. No pet-specific platform appeared on it.

## What the matrix means in practice

**1. MoeGo, Groomify and GlossGenius document a Google Book button without appearing on Google's list.** That is not necessarily a contradiction: MoeGo's help article says the button sends the customer to your MoeGo booking page to finish, and a vendor can in principle connect through another listed partner (not confirmed for any of them). The test is simple and takes 72 hours: enable it, then look at your own Business Profile for the button. If it never appears, add your booking page as a plain booking link, which works for any software ([setup steps](../ai-booking-and-scheduling/booking-from-google-and-ai-assistants.md)).

**2. Only two platforms let a non-developer build real-time automations: Square and Acuity.** Both have appointment triggers in Zapier and Make. Gingr is the partial exception among pet-specific platforms: it documents outbound webhooks that can feed Zapier and a read-only API, but expect to need a developer, since its support team does not help build them. The rest either gate the API behind a sales conversation (MoeGo; Vagaro does the same among the general platforms) or publish nothing. On those, the weekly export is your integration.

**3. Ad tracking is the weakest column.** Only MoeGo and Fresha publish first-party instructions for sending booking events to GA4, and only Fresha publishes one for Google Ads conversions. Without it, Google Ads cannot learn which clicks become bookings, and you are left counting by hand. If you spend more than a few hundred dollars a month on ads, this cell matters more than any AI feature; background in [GA4 basics](../../../01-marketing/marketing-analytics-attribution/ga4-basics.md) and [call and booking attribution](../../../01-marketing/marketing-analytics-attribution/call-and-booking-attribution.md).

**4. Export is better documented than it first looks.** DaySmart Pet (XML backup), MoeGo (client CSV), Groomify (CSV and JSON), Talopet (ZIP of JSON) and Groomer.io (Excel or CSV) all describe a self-serve export; Groomify and Groomer.io put it in their terms, both with a 30-day window after you leave. XML and JSON are not spreadsheet files, but a general AI assistant converts them in minutes (turn training off first, and remove phones, emails, addresses and gate codes the job does not need); the prompt is in [switching-and-data-export.md](switching-and-data-export.md).

## A 15-minute check of your own account

1. **Export.** Find the export button and download clients and appointments today. Note the menu path and format.
2. **Google.** Open your Business Profile, choose Booking, and see whether your software is offered under the featured book button. If not, paste your booking link. Do either only once the form asks about bites, health, age and vaccines.
3. **GA4.** If your software has a Measurement ID field, paste yours and make one test booking; check Realtime in GA4 for the booking pages. If it has no field and your booking page lives on the vendor's domain, track clicks on your own website's "Book now" button instead, and count bookings from the software's report.
4. **Automation.** Search zapier.com/apps for your software's name. If there is an app, read its trigger list; "new appointment" and "appointment completed" are the two that matter.
5. **Write down the four answers** in the log at the bottom of [quarterly-reverification-checklist.md](quarterly-reverification-checklist.md).

### Worked example: what the tracking cell is worth

A salon spends $600 a month on Google Ads and gets 300 clicks ($2 a click). The software reports 24 online bookings that month, but with no conversion tracking the owner cannot tell which of three campaigns produced them, so the budget stays split evenly. With tracking, suppose the split turns out to be 15, 7 and 2 bookings. Moving the weakest campaign's $200 into the strongest, at the strongest's rate of 15 bookings per $200, would add at most about 13 bookings for the same spend (15 instead of 2); expect fewer, because extra budget rarely performs as well as the first. At a $78 first ticket the ceiling is roughly $1,000 a month of revenue (about $430 kept in a commission salon) before repeat visits. The figures are illustrative (unsourced); the point is that the reallocation is impossible without the data, and whether you can get the data is decided by this table.

Connector detail by vendor: [MoeGo](../../../06-skills/pet-specific/moego--open-api-and-ai.md), [Gingr](../../../06-skills/pet-specific/gingr--partner-api.md) and [Vagaro](../../../06-skills/pet-specific/vagaro--api-and-vera.md).

## How a groomer makes money with this

1. **Turn on the Book button or booking link today.** It is free on every plan that supports it and puts booking where owners already search. Do this only once the booking form asks about bites, health, age and vaccines (regulars: any change in health, or any bite, since last time) and a person confirms worrying answers.
2. **If you buy ads, get booking events into GA4 or stop guessing.** MoeGo and Fresha users: paste the Measurement ID this week. Everyone else: track the website button click and reconcile monthly.
3. **Export monthly.** It is the one connection every platform has in some form, and it feeds every analysis prompt in this graph.
4. **Choosing software? Add three lines to your scorecard:** export format, appointment-completed trigger for automations, and GA4 field. A platform that fails all three keeps you dependent on its own roadmap for every AI feature you will ever want.
5. **Square users:** try the official AI connection with a read-only question first ("list customers with no booking in 90 days") before allowing any changes. The assistant sees your client records, so turn model training off first.
