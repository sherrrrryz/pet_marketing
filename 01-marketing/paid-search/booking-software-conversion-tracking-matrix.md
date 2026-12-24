---
title: Booking Software and Google Ads Conversion Tracking Matrix
domain: marketing
type: paid-search
angle: booking-software-conversion-tracking-matrix
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [conversion-tracking.md, tools-and-vendors.md, landing-pages.md, scripts-and-templates.md, ../marketing-analytics-attribution/tracking-stack-setup.md, ../marketing-analytics-attribution/tools-and-vendors.md, ../booking-funnel/reserve-with-google-and-booking-links.md, ../marketing-automation-crm/booking-software-as-crm.md, ../../04-ai/no-code-workflows/grooming-software-integration-access.md, ../../02-pet-grooming/software-booking-systems/vendor-comparison.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Booking Software and Google Ads Conversion Tracking

One question decides how well you can run ads: **when a new client finishes booking, can Google Ads find out?** This file lists what each vendor documents, as checked on December 24, 2026. "Not found" means I found no public page saying so. It does not mean the feature is missing. Ask the vendor.

## Five levels, best to worst

| Level | What happens | What you can do with it |
|---|---|---|
| A. Direct | The software sends finished bookings to Google Ads | Bid on bookings |
| B. Your own tag | You can load Google Tag Manager, or send people to your own thank-you page | Bid on bookings, after some setup |
| C. Analytics only | You paste a Google Analytics (GA4) ID; you then import the booking event | Bid on bookings once the import is made primary |
| D. Report only | The software shows which bookings came from ads but does not say it tells Google | Judge ads, not steer bidding |
| E. Nothing | The booking happens out of sight | Count button clicks as secondary and upload bookings yourself |

## The matrix

| Software | Level | What is documented | On Google's booking partner list? | Source |
|---|---|---|---|---|
| **Fresha** | A | Paste a Google Ads Conversion ID under Add-ons; finished bookings that followed an ad click are sent. One ID per location is possible. You must publish a marketplace profile | No | [Fresha](https://www.fresha.com/help-center/knowledge-base/online-profile/103391-track-google-ads-conversions) |
| **Gingr** | B | Tag Manager in Customer Portal 2.0, with events for a new reservation, a new account and a new lead. Not in the native apps; you need your own developer | No | Search summary of [Gingr](https://support.gingrapp.com/hc/en-us/articles/25846389005325); page blocked |
| **Vagaro** | B | The booking widget can redirect to your own page after a booking. Its website builder takes a GA4 ID, and Tag Manager can be added by hand | **Yes** | Search summaries of [widget](https://support.vagaro.com/hc/en-us/articles/204347860-Add-the-Booking-Widget-to-Your-Site) and [MySite](https://support.vagaro.com/hc/en-us/articles/25992790947227-MySite-Set-Up-Google-Analytics-Ads-for-Your-Page); pages blocked |
| **Acuity** | B | A custom tracking box whose code loads on the confirmation page; GA4 is a separate connection. A forum user reported a Google Ads tag that did not fire | No | Search summary of [Acuity](https://help.acuityscheduling.com/hc/en-us/articles/16676924424589-Using-custom-conversion-tracking-with-Acuity-Scheduling); page blocked |
| **MoeGo** | C and D | GA4 ID plus a thank-you page address. Separately, a beta Google Ads report on the Ultimate plan ties clicks to bookings and revenue | No | [GA4](https://help.moego.pet/en/articles/11328070-google-analytics), [Ads report](https://help.moego.pet/en/articles/12086627-google-advertisement-report-beta) |
| **DaySmart Pet** | C | Google Analytics can be switched on under Business Details in the older online booking setup. The guide for the newer booking site does not mention it | No | [Older](https://help.daysmartpet.com/en/articles/10030148-online-booking-start-guide-cloud), [newer](https://help.daysmartpet.com/en/articles/12553378-daysmart-booking-start-guide-new-cloud) |
| **ProPet** | C | Paste an Analytics code under online booking options. The page does not say whether it takes GA4 | No | [ProPet](https://www.propetware.com/knowledge-base/how-can-i-add-my-google-analytics-code/) |
| **Setmore** | C | Analytics code on the booking page. No event fires if the page is embedded in your site | No | [Setmore](https://support.setmore.com/en/articles/490934-google-analytics) |
| **Square Appointments** | E | A Square forum answer says custom tags are not supported in the booking flow | **Yes** | [Square forum](https://developer.squareup.com/forums/t/how-to-track-google-ads-conversion-on-squre/17795) |
| **Booksy** | E on your page | Booksy says you cannot put your own Google tag on its booking pages. It suggests counting bookings made through Google instead | **Yes** | [Booksy](https://biz.booksy.com/blog/mastering-google-ads-for-booksy-profile-the-local-actions-strategy) |
| **Pawfinity** | Not found | No tracking page found | No | Ask support |

Partner column: [Google Ads booking partners](https://support.google.com/localservices/answer/15400753?hl=en).

## What the partner list changes

If your software is a Google partner, a client can tap "Book" on the ad and the partner reports the finished booking. Google says this "Partner Bookings" action needs no tag ([Google](https://support.google.com/google-ads/answer/17199940?hl=en)). So Square and Booksy can be weak on your own page and still good inside Google's own button.

Three limits:

- Google decides which accounts are eligible. Being on the list does not promise it for a groomer.
- A booking made through Google may skip your deposit or intake questions ([what each vendor's button does](../booking-funnel/reserve-with-google-and-booking-links.md)).
- For pay-per-lead ads, bookings are on by default if your profile has an active booking link-up ([Google](https://support.google.com/google-ads/answer/17325352)). Each valid one is a charged lead.

## Setup by level

**Levels A and B.** Create one conversion called "New booking". Count: **one** per click. Primary. Then book a test visit and watch it arrive. With a thank-you page, make sure people can reach it only by booking.

**Level C.** Mark the booking event as a key event in GA4, link GA4 to Google Ads, and import it. Then change it to **primary**, because imports from Analytics start as secondary and do not steer bidding ([Google](https://support.google.com/google-ads/answer/11461796?hl=en)). Do not also run a separate tag for the same booking, or it counts twice.

**Level D.** Read cost per client from the software's report. For bidding, use tracked calls plus the monthly upload below.

**Level E.** Count "Book now" clicks as secondary, never primary. Track calls. Then upload.

## The monthly upload, for any software

It works with any software that can export clients, but Google also needs a tag that captures the email or phone on your own site form, or the ad click ID ([Google](https://support.google.com/google-ads/answer/15713840?hl=en)). Without either, few clients may match.

Before the first upload, say in your privacy notice that you share contact details with ad platforms, and check your state's rules ([privacy laws](../legal-compliance/privacy-laws-by-state.md)). Leave out anyone who has opted out.

1. Export last month's new clients who **kept** a first visit: email, phone, visit date.
2. In Google Ads, open Data Manager and upload them to a "New client, kept visit" conversion.
3. Check how many matched. Clients who called from a saved number often will not.
4. Delete the export from your downloads folder.

Say in your privacy notice that you share contact details with ad platforms, and check your state's rules first ([privacy laws](../legal-compliance/privacy-laws-by-state.md)).

## The lost-click-ID problem

Google adds a code called a `gclid` to the link when someone clicks your ad. If they land on your website and then tap through to the booking page, that code can be dropped, and the booking looks as if it came from nowhere. MoeGo states plainly that a lead is not tracked if the code is missing from the booking address ([MoeGo](https://help.moego.pet/en/articles/12086627-google-advertisement-report-beta)).

**Two-minute test**

1. Open your landing page with `?gclid=test123` added to the address.
2. Tap Book.
3. Look at the booking page's address. Is `gclid=test123` still there?

If not, ask your web person to pass it along. Avoid booking windows embedded in your page where you can: MoeGo and Setmore both warn that Analytics may miss those.

## Should you switch software for this?

Rarely. A groomer spending $400 a month on ads can manage with tracked calls, a source question and the monthly upload. Tracking is a reason to choose between two products you already like. It does not justify a move by itself ([vendor comparison](../../02-pet-grooming/software-booking-systems/vendor-comparison.md)).

Before you buy, get these answers by email:

```
1. When a new client finishes an online booking, can that be sent to
   Google Ads? By a Conversion ID, Tag Manager, GA4, or not at all?
2. Does it work when booking is embedded in my website?
3. Can you tell new clients from existing ones in that event?
4. Can I set my own confirmation page?
5. Can I export new clients with email, phone and first-visit date?
6. Which plan includes each of these?
```

Question 3 matters most. A regular who clicks an ad to rebook is not a new client, and most setups above do not separate the two.

## How a groomer makes money with this

- Find your row, then run the two-minute test today. A broken hand-off can hide most of your bookings, and you may cancel ads that work or keep ads that don't.
- Hypothetical: $600 in ads brings nine new clients, but five book on a page Google cannot see. The dashboard shows four at $150 each, over a $90 ceiling, and you stop. The real cost was $67.
- Whatever the software does, keep asking "How did you find us?" It is the only record that works on every platform.
- Send the six questions before you sign or renew. The answer stays with you for as long as you use the product.
