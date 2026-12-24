---
title: Conversion Tracking for Grooming Paid Search
domain: marketing
type: paid-search
angle: conversion-tracking
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [metrics.md, budget-and-bidding.md, landing-pages.md, ../marketing-analytics-attribution/tracking-stack-setup.md, ../marketing-analytics-attribution/call-and-booking-attribution.md, ../marketing-analytics-attribution/ga4-basics.md, ../marketing-analytics-attribution/how-did-you-hear.md, ../marketing-analytics-attribution/utm-conventions.md, ../legal-compliance/tcpa-sms-and-calls.md, ../legal-compliance/privacy-laws-by-state.md, ../booking-funnel/online-booking-ux.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Conversion Tracking

Conversion tracking tells the ad platform which clicks became customers. Without it you cannot judge the account, and automated bidding has nothing to aim at. This file covers the ad-platform side only. The wider stack (GA4, UTMs, dashboards, attribution models) is in [marketing-analytics-attribution](../marketing-analytics-attribution/tracking-stack-setup.md).

## What to count

Count actions that mean a real prospect raised a hand. Everything else is noise that teaches the bidding system the wrong lesson.

| Action | Count as | Why |
|---|---|---|
| Online booking completed | **Primary** | The sale |
| Phone call from an ad, qualified | **Primary** | Most grooming leads are calls (unsourced) |
| Phone call from the website after an ad click, qualified | **Primary** | Same |
| Booking-request form or text submitted | **Primary** | A lead |
| Click on "Book now" button | Secondary | Intent, not a booking |
| Click on phone number (no call length) | Secondary | Many are accidental |
| Get-directions click | Secondary | Often existing clients |
| Page view, time on site, scroll | Do not create | Not a lead |

"Primary" conversions feed bidding and the Conversions column; "secondary" ones are for observation ([Google](https://support.google.com/google-ads/answer/11461796?hl=en)). Two traps from the same page: actions put in a **custom goal** are used for bidding even if marked secondary, and conversions imported from Google Analytics **start as secondary**, so an imported booking event does nothing for bidding until you change it. Give each primary action a value: for example a booking at your first-visit contribution and a qualified call at that figure times your call-to-booking rate. Example: booking $34, call $17 at a 50% booking rate.

## The four pieces to install

### 1. Google tag on the website
One tag, placed on every page (directly, through your site builder's Google integration, or Google Tag Manager). Turn on auto-tagging in Google Ads so each click carries a click ID.

### 2. Booking conversions
The hard part for groomers, because the booking usually completes on a third-party scheduling domain.

| Your situation | Method |
|---|---|
| Booking software has a native Google Ads / GA4 / Tag Manager integration | Use it; fire the conversion on the confirmation step |
| Booking widget embedded in your own page with a confirmation redirect URL | Fire the conversion on your thank-you page |
| Booking happens on the vendor's domain with no tag support | Track "Book now" clicks as secondary, and import actual bookings offline (piece 4) |

Ask your vendor, in writing: "Can I fire a Google Ads conversion or GA4 event when a new client completes a booking?" What each vendor documents today is in the [booking software matrix](booking-software-conversion-tracking-matrix.md).

### 3. Phone calls
Three sources, set up separately:

- **Calls from ads** (call and location assets). Requires call reporting on and a verified number. Google can judge calls two ways: its AI evaluates the recording for lead quality, or the call must exceed a minimum length you set, used when recording is off or unavailable ([Google Ads Help](https://support.google.com/google-ads/answer/6095882?hl=en)). Call recording is on by default for most accounts and needs both numbers in the US or Canada ([Google](https://support.google.com/google-ads/answer/16913326)).
- **Calls from website visits.** Google swaps your site's number for a forwarding number for ad visitors ([same source](https://support.google.com/google-ads/answer/6095882?hl=en)).
- **Third-party call tracking** (CallRail, WhatConverts and similar; see [tools-and-vendors.md](tools-and-vendors.md)) when you want recordings, call scoring and one view across Google, Microsoft and other channels.

Minimum call length: the default is 60 seconds, and Google suggests lowering it if your normal calls are shorter ([Google](https://support.google.com/google-ads/answer/16619278?hl=en)). For a grooming shop 45-60 seconds separates a real inquiry from a wrong number (unsourced estimate).

**Recording law.** Google plays a recorded notice on Local Services calls ([Google](https://support.google.com/google-ads/answer/17325352)). If you record through a third-party tool, some states (California and Florida among them) require all parties' consent; play a notice. State rules vary; see [TCPA, SMS and calls](../legal-compliance/tcpa-sms-and-calls.md). Not legal advice.

### 4. Enhanced conversions and offline import
- **Enhanced conversions** sends a hashed email or phone captured on your form so Google can match conversions it would otherwise miss. Since April 2026 the web and leads versions are a single setting ([Google Ads Help](https://support.google.com/google-ads/answer/15713840?hl=en)).
- **Offline import** closes the loop: upload which leads became paying clients. Google is moving these uploads to its Data Manager and said older API upload routes would be blocked from June 15, 2026 ([Google](https://support.google.com/google-ads/answer/15479486?hl=en-GB)), so use Data Manager or a connector, not an old script.
- **Simple version for a small shop:** once a month, export new clients with email and phone from the booking system and upload them through Data Manager as "New client – kept first appointment". This teaches bidding what a real client looks like. Disclose this use of customer data in your privacy policy; several states regulate it ([privacy laws by state](../legal-compliance/privacy-laws-by-state.md)).

For pay-per-lead campaigns the equivalent is marking each lead Booked or Completed on the Leads page ([Google](https://support.google.com/google-ads/answer/17325352)).

### Settings to check on each conversion action

| Setting | Google's default | Set it to |
|---|---|---|
| Count | Website actions and imports: every. Calls: one ([Google](https://support.google.com/google-ads/answer/3438531?hl=en)) | **One** for bookings, forms and calls. A second booking on the same click is not a second new client |
| Click-through window | 30 days ([Google](https://support.google.com/google-ads/answer/3123169?hl=en)) | Leave it |
| Primary or secondary | Analytics imports are secondary | Primary for the real leads in the table above |
| Call length | 60 seconds; only a fallback when recording is on and AI judges the call | 45-60 seconds |

## Microsoft Advertising

Microsoft has its own tag (UET). Install it alongside the Google tag and recreate the same conversion goals; imported campaigns do not bring working tracking with them (model knowledge).

## Test before spending

1. Click your own ad preview link or use Tag Assistant; complete a test booking. Confirm the conversion appears within a day.
2. Call the number shown in the ad from a mobile phone and stay on past the threshold. Confirm it records.
3. Submit the contact form. Confirm it records once, not twice.
4. Check Goals → Summary: only the four primary actions are primary.
5. After the first week, compare platform conversions with the booking system's new-client count for the same days. Within about 20% is workable (unsourced tolerance); a gap of 2x means double counting or missing calls.

## Common tracking faults

| Symptom | Likely cause |
|---|---|
| Conversion rate above 30% | Counting page views, button clicks or directions as primary |
| Zero conversions with visible bookings | Booking completes on vendor domain; tag not firing |
| Each booking counted twice | Thank-you page reloads; set count to "One" per click |
| Calls recorded but all 5-10 seconds | No call-length threshold |
| Conversions fine, new clients flat | Existing clients clicking ads to find the phone number; separate brand, upload client list |

## Cross-check with a human question

Platform data misses people who see an ad and call later from a saved number. Add "How did you hear about us?" to intake with "Google ad" and "Google search/maps" as separate options ([how did you hear](../marketing-analytics-attribution/how-did-you-hear.md)).

## How a groomer makes money with this

- Do the five-step test before the first paid click. A week of untracked spend at $20 a day is $140 with nothing learned.
- Make bookings and qualified calls the only primary conversions. Demoting button clicks often doubles the reported cost per lead overnight and shows the true number you have been paying.
- Set a 45-60 second call threshold or turn on AI call qualification so wrong numbers do not train the bidding.
- Mark leads booked in the Leads page, or upload new-client lists monthly once your privacy policy says so, you have checked state law and you have removed anyone who opted out, so automated bidding chases clients, not clickers.
- Reconcile platform conversions with booking-system new clients once a month and record both in the report template in [scripts-and-templates.md](scripts-and-templates.md).
