---
title: Conversion Tracking That AI Bidding Needs — Calls, Bookings and Offline Import from Grooming Software
domain: ai
type: ai-paid-ads
angle: conversion-tracking-for-ai-bidding
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, reserve-with-google-and-booking-partners.md, fundamentals.md, ai-max-and-search-smart-bidding.md, meta-advantage-plus.md, revenue-impact.md, ../ai-marketing-analytics-and-reporting/, ../ai-website-and-conversion/, ../../data-and-integrations/, ../../ai-x-pet-grooming/grooming-software-ai-features/, ../../risks-and-compliance/, ../../../01-marketing/booking-funnel/fundamentals.md, ../../../01-marketing/paid-search/conversion-tracking.md, ../../../03-pet-marketing/paid-ads-for-groomers/tracking-and-attribution.md, ../../../01-marketing/legal-compliance/privacy-laws-by-state.md, ../../../05-lead-conversion/general/lead-tracking-crm-pipeline/feeding-booking-outcomes-back-to-ad-platforms.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Conversion tracking that AI bidding needs

Smart Bidding and Meta's delivery system learn from conversions. If you track nothing, they optimize for clicks. If you track the wrong thing, they optimize for the wrong thing efficiently. For a groomer there are three signals worth sending, in order of effort:

1. **Calls** that are real enquiries.
2. **Online booking completions.**
3. **Booked or completed appointments from your grooming software**, uploaded back to the ad platform.

## The signal ladder

| Level | Signal | Quality | Effort |
|---|---|---|---|
| 0 | Clicks, page views, "get directions" | Poor. Do not bid on these | None |
| 1 | Click on phone number / click on Book button | Weak | Low |
| 2 | Call from ad lasting 60+ seconds, or AI-qualified call | Good | Low |
| 3 | Booking confirmation page reached | Good | Medium |
| 4 | New client's first appointment booked (imported) | Best | Medium to high |
| 5 | First appointment completed and paid, with value | Best, slowest | High |

Aim for levels 2 and 3 in week one, level 4 within three months if you spend $1,000+ a month.

## 1. Calls

Most grooming enquiries are phone calls, so this matters most.

**Calls from ads (call asset and call-only ads).** Turn on call reporting (Google Ads > Admin > Account settings > Call reporting). Google swaps in a forwarding number and logs each call. A call can count as a conversion in two ways ([Google Ads Help](https://support.google.com/google-ads/answer/6095882)):

- **Call length:** calls longer than a threshold you set. 60 seconds is the usual starting point for grooming (long enough to cover breed, size and a date).
- **AI-qualified call leads:** Google's AI analyzes the call recording and counts only calls that are real leads, filtering robocalls, spam and misdials that would have passed a duration threshold ([Google Ads Help](https://support.google.com/google-ads/answer/16913326)). It needs call recording on; recording is now on by default for eligible accounts, callers hear a short automated notice, and it is available for US and Canadian numbers ([Google Ads Help](https://support.google.com/google-ads/answer/16913427); [Search Engine Journal](https://www.searchenginejournal.com/google-ads-makes-call-recording-default-for-ai-lead-calls/514436/)). If recording is off, measurement falls back to duration.

Call recording has legal consent rules that differ by state (California, Florida and Washington are commonly listed among all-party consent states; model knowledge, unsourced). Google's automated notice addresses the caller side; tell your staff calls are recorded, and check locally. Not legal advice. See [call-recording-consent.md](../../risks-and-compliance/call-recording-consent.md).

**Calls from your website after an ad click.** Add Google's website call conversion (a snippet that swaps the number on your site for visitors from ads), or use a call-tracking service (CallRail and similar) that passes calls into Google Ads and Meta. A dedicated service also lets you track Yelp, Nextdoor and flyers with separate numbers. Call tracking and AI call scoring are covered in [../ai-marketing-analytics-and-reporting/](../ai-marketing-analytics-and-reporting/).

**Local Services Ads / pay-per-lead PMax** track calls and messages themselves; leads appear under Goals > Conversions > Leads after migration ([Google](https://support.google.com/google-ads/answer/17213585)).

## 2. Online booking completions

### The Book Appointment goal (new, documented Nov 2026)

Google Ads now has a Book Appointment conversion goal with three sources ([Google Ads Help](https://support.google.com/google-ads/answer/17199940)):

1. **Partner Bookings**: bookings made through a Reserve with Google booking partner, recorded with no code on your site. The partner confirms the booking before the conversion is sent. Google says no setup or opt-in is needed for accounts connected to a supported partner; if the action is missing, ask the partner to complete Google's Reserve with Google interest form, then contact Google Ads support. Which grooming software qualifies is checked vendor by vendor in [reserve-with-google-and-booking-partners.md](reserve-with-google-and-booking-partners.md).
2. **Book Appointment (website)**: bookings on your own site, tracked with the Google tag on the confirmation page.
3. **Call From Ads**: calls meeting your minimum duration.

The goal is not applied to a campaign automatically unless it is an account-default goal. Add it in the campaign's goal settings. (Healthcare advertisers are excluded; grooming is not healthcare.)

### What your booking software supports

| Software | What is documented | Source |
|---|---|---|
| MoeGo | Google Analytics 4: paste a GA4 Measurement ID into Online Booking settings; tracks from booking submission to the thank-you page. Warns that tracking is unreliable when the booking page is embedded in an iframe | [MoeGo Help](https://help.moego.pet/en/articles/11328070-google-analytics) |
| MoeGo | Google Advertisement Report (beta, Ultimate plan): attributes leads and booked clients using the GCLID in the booking URL; fails if the GCLID is stripped | [MoeGo Help](https://help.moego.pet/en/articles/12086627-moego-integration-google-advertisement-report) |
| MoeGo | Reserve with Google (Growth and Ultimate plans): a booking button on the Business Profile that opens the MoeGo booking page. MoeGo is not named on Google's list of scheduling partners enabled for Google Ads (fetched Dec 24, 2026), so do not assume its bookings arrive as "Partner Bookings" conversions; use the GA4 route below | [MoeGo Help](https://help.moego.pet/en/articles/11328064-set-up-reserve-with-google); [Google partner list](https://support.google.com/localservices/answer/15400753) |
| Square Appointments, Vagaro, Booksy | Named on Google's list of scheduling partners enabled for Google Ads (fetched Dec 24, 2026). The list does not say which business categories each partner covers | [Google partner list](https://support.google.com/localservices/answer/15400753) |
| Fresha | Documents Google Ads conversion tracking for online bookings | [Fresha Help](https://www.fresha.com/help-center/knowledge-base/online-presence/103391-track-google-ads-conversions) |
| Website tag support in Square Appointments, Vagaro, Gingr, DaySmart Pet, Pawfinity and others | Not verified for this file. Ask: "Can I add a Google tag or GA4 ID and a Meta pixel to the booking confirmation step?" | See [../../ai-x-pet-grooming/grooming-software-ai-features/](../../ai-x-pet-grooming/grooming-software-ai-features/) |

### The GA4 route (works with most tools)

1. Create a GA4 property. Add the Measurement ID to your website and to the booking tool.
2. In GA4, find the event that fires on booking completion (often a page view of a "thank you" or "confirmed" URL). Create an event such as `book_appointment` from it and mark it as a key event.
3. Link GA4 to Google Ads (GA4 Admin > Product links). In Google Ads > Goals > Conversions > New conversion action > Import > Google Analytics 4, import the key event. Set category to "Book appointment".
4. Test: open your own landing page address with `?gclid=test123` added to the end (do not click your live ad), book a dummy appointment, and confirm the event appears in GA4 Realtime.

**Common break:** the booking page lives on another domain (for example `booking.moego.pet`) and the click ID is lost on the hop. Link directly from the ad to the booking page where possible, avoid iframes, and confirm the `gclid` is still in the URL after the page loads.

## 3. Offline import: telling Google who actually became a client

Not every booking goes through the web: a caller books by phone, a lead texts. Offline import closes that gap.

- Google's current method is **enhanced conversions for leads**, described as the upgraded form of offline conversion import. It matches on user-provided data (email or phone, hashed) captured on your site, optionally with the GCLID ([Google Ads Help](https://support.google.com/google-ads/answer/15713840)). Google calls classic offline conversion import a legacy feature ([Google Ads Help](https://support.google.com/google-ads/answer/15479486)).
- Since April 2026 enhanced conversions for web and for leads are one combined setting, and API uploads moved to the Data Manager API from June 15, 2026 (same help pages). For a small business the manual route is Google Ads > Tools > Data manager > upload a file, or a connector.
- Google's checklist: create a separate conversion action per stage (for example "Booked first appointment"), source "Import from clicks", and consider keeping it secondary for the first 2 to 3 weeks while you check the numbers ([Google Ads Help](https://support.google.com/google-ads/answer/16782203)).

**Monthly manual routine (about 20 minutes)**

1. First check that your privacy policy says you share contact details with ad platforms; if it does not, fix that before uploading anyone. In Canada, get consent first. Then, in your grooming software, export new clients created in the last 30 days: email, phone, first appointment date, first ticket amount.
2. Keep only those whose source is unknown or ad-related. Do not upload referrals you can identify.
3. Format the columns to Google's template (Email, Phone Number, Conversion Name, Conversion Time, Conversion Value, Conversion Currency).
4. Upload in Data manager. Google hashes and matches against people who clicked your ads.
5. Check the match count. Low matches are normal: many clients never clicked an ad.

Upload within Google's allowed click-to-conversion window (commonly up to 90 days; model knowledge, confirm in the setup screen). Your privacy policy should say you share hashed contact data with advertising partners; several state privacy laws have thresholds most small groomers fall below, but check locally. Canadian shops have no size exemption: read [the Canada file](../../risks-and-compliance/canada.md) before uploading. Not legal advice.

## Meta

- Install the Meta pixel (dataset) on the website and, where the booking tool allows, on the confirmation step; send the `Schedule` or `Lead` event.
- For instant-form campaigns the lead itself is the event. To optimize for quality, send lead outcomes back through the Conversions API for CRM ("Conversion Leads") using Zapier or Make ([Meta developer docs](https://developers.facebook.com/docs/marketing-api/conversions-api/conversion-leads-integration)). Worth it at higher lead volume; see [meta-advantage-plus.md](meta-advantage-plus.md).

## Settings that stop bad data steering the AI

- **Primary vs secondary.** In Google Ads > Goals > Summary, only booked appointments and qualified calls should be primary (used for bidding). Mark phone clicks, direction clicks, page views and "contact" as secondary. Google's lead-gen guidance for Performance Max says the same: use lead-specific goals and set others to observation only ([Google Ads Help](https://support.google.com/google-ads/answer/13775965)).
- **Count: "One"** per click for leads, so a person who calls three times is one conversion.
- **Values.** Assign rough values so the system can tell signals apart: qualified call $40, online booking $80, imported first appointment = actual ticket (unsourced estimates; use your own first-year value from [revenue-impact.md](revenue-impact.md)).
- **Remove duplicates.** If GA4 and a Google tag both record the same booking as primary, every booking counts twice and reported CPA halves falsely.

## A paper backup that always works

Add one required field to intake: "How did you hear about us?" with options Google, Facebook/Instagram, Nextdoor, Yelp, Friend/referral, Drove by, Vet, Other. Review monthly next to platform numbers. When platform-reported conversions and the intake field disagree by more than about 30%, investigate before trusting either.

The routine for sending booked grooms back to the platforms is in [feeding booking outcomes back](../../../05-lead-conversion/general/lead-tracking-crm-pipeline/feeding-booking-outcomes-back-to-ad-platforms.md).

## How a groomer makes money with this

- An afternoon of setup changes what the AI buys. Counting 60-second or AI-qualified calls instead of phone clicks commonly removes a large share of junk "conversions" and redirects spend toward real enquiries.
- With the Book Appointment goal and a Reserve with Google partner, bookings can be counted with no code at all. Check your vendor against [reserve-with-google-and-booking-partners.md](reserve-with-google-and-booking-partners.md), then confirm in your own account that a "Partner Bookings" action exists under Goals > Summary.
- A monthly upload of new clients teaches Google which clicks became paying clients. At $1,000+ a month this is the highest-value 20 minutes in the account.
- Keep the "how did you hear about us" field. It is the only check that is independent of every ad platform's self-reported results.
