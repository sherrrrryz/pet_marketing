---
title: Call and Booking Attribution
domain: marketing
type: marketing-analytics-attribution
angle: call-and-booking-attribution
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [tracking-stack-setup.md, how-did-you-hear.md, ga4-basics.md, utm-conventions.md, kpi-dashboard.md, ../paid-search/conversion-tracking.md, ../paid-search/local-services-ads.md, ../sales-phone-scripts/call-tracking-and-qa.md, ../booking-funnel/missed-calls-and-speed-to-lead.md, ../local-seo-google-business-profile/citations-and-nap.md, ../direct-mail-offline/offline-tracking.md, ../legal-compliance/tcpa-sms-and-calls.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Call and Booking Attribution

New grooming clients arrive by five routes: phone call, text, online booking, social DM and walk-in. Website analytics sees only part of one of them. This file covers how to tie each route to a source.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Route by route

| Route | Cheapest reliable method | Upgrade |
|---|---|---|
| Phone call | Ask and log on the call | Tracking numbers per channel |
| Text | Ask in the first reply; log | Keyword or separate text number per campaign |
| Online booking | Required source field on intake | GA4 key event with UTMs carried through |
| Social DM | The platform is the last step; still ask first-hear | Tagged booking link sent in the DM |
| Walk-in | Ask at the counter | None needed |

## Calls

### Level 1: Ask and log (free)
Every new-caller call ends with the source question and a row in the lead log. Works at any size; fails only when staff skip it. Scripts: [scripts-and-templates.md](scripts-and-templates.md).

### Level 2: What Google already gives you (free)
- **Google Business Profile** reports "Calls" as taps on the call button ([Google Business Profile Help](https://support.google.com/business/answer/9918094?hl=en)). It misses people who dial by hand and counts taps that never connect, so use it as a trend line. Google removed the profile's call history on July 31, 2024 ([Google](https://support.google.com/business/answer/14919056)), so you can no longer see who called or which calls were missed there. Use your own phone log.
- **Google Ads** can swap in Google forwarding numbers on ads and on your website and count calls longer than a minimum length you set; website call conversions can be tied to an ad click for up to 60 days ([Google Ads Help](https://support.google.com/google-ads/answer/6197479?hl=en)). The swap needs the Google tag and a phone snippet on every page that shows your number ([steps](https://support.google.com/google-ads/answer/6095883?hl=en)). Setup: [paid-search/conversion-tracking.md](../paid-search/conversion-tracking.md).
- **Local Services Ads** log each lead in the LSA inbox; see [local-services-ads.md](../paid-search/local-services-ads.md).

### Level 3: Static tracking numbers (about $3 a number)
A unique phone number per channel that forwards to your main line. Use for anything printed or placed where a link cannot be tagged:

- Postcard or door hanger
- Van wrap (mobile groomers: a wrap-only number shows what the vehicle brings in)
- Yelp or another paid directory profile
- Yard signs, vet-office flyers, event banners

Cost example: CallRail's $50 entry plan includes 5 local numbers and 250 local minutes; extra numbers are $3 each and extra minutes about $0.05 ([CallRail pricing](https://www.callrail.com/pricing)). At an average 3-minute call (unsourced estimate), 250 minutes covers about 80 calls. WhatConverts lists call tracking at $40 a month billed annually, with $30 of monthly usage included ([WhatConverts](https://www.whatconverts.com/pricing/)).

### Level 4: Dynamic number insertion (DNI)
A script on your website shows each visitor a number from a pool based on how they arrived (Google Ads, GBP link, Facebook), so calls from the website inherit the visitor's source. Worth it when the website produces many calls and you run more than one paid channel. Needs enough numbers in the pool for simultaneous visitors; a small site usually manages with 4 to 8 (unsourced estimate).

### Tracking numbers and local SEO
Inconsistent phone numbers across listings can confuse local search data. Common practice (unsourced; verify in [citations-and-nap.md](../local-seo-google-business-profile/citations-and-nap.md)):

- On Google Business Profile, if you use a tracking number, enter it as the primary phone and keep your real number as an additional phone.
- Keep your real number as visible text on your website; let DNI swap it by script.
- Do not scatter different tracking numbers across free directories. Reserve them for paid placements and print.
- Keep any number you have printed for as long as the piece circulates. A van wrap number is a multi-year commitment.

### What to log per call
Date and time, tracking source (if any), new or existing client, asked source, outcome (booked / quote only / voicemail / missed), first appointment date. Tag calls "new lead" or "existing" every day; an untagged call log overstates leads because regulars call the same numbers.

### Recording
Recording helps coaching ([call-tracking-and-qa.md](../sales-phone-scripts/call-tracking-and-qa.md)) but carries legal duties. About a quarter of states, including California, Florida, Illinois and Pennsylvania, require every party's consent. The state list, interstate rule and greeting wording are in [call-recording-consent.md](../sales-phone-scripts/call-recording-consent.md). Practical default in any state: play a "this call is recorded" greeting before the call connects, or leave recording off. Not legal advice.

## Texts and DMs

- First reply to any unknown number: say "If your pet is hurt or unwell, please call your vet now, don't wait for us", answer the question, then ask the source (template in [scripts-and-templates.md](scripts-and-templates.md)).
- Give print campaigns a text keyword ("Text SPA to ...") only if your texting tool supports keywords and your consent flow is compliant ([tcpa-sms-and-calls.md](../legal-compliance/tcpa-sms-and-calls.md)).
- Send a booking link in a DM only if it asks bites, health, age and vaccines before it confirms a time. Use the tagged link for that platform so the booking is credited in analytics.

## Online bookings

Three ways to attach a source to a completed booking, best first:

1. **Required intake field.** "How did you first hear about us?" on the new-client booking form. Stored on the client record forever. Works with any vendor that allows a custom required question.
2. **Analytics carry-through.** Tagged link → your website → booking page → confirmation, with the booking domain included in GA4 cross-domain settings and the confirmation page marked as a key event ([ga4-basics.md](ga4-basics.md)). Gives last-step source without relying on memory. Depends on vendor support ([tracking-stack-setup.md](tracking-stack-setup.md)).
3. **Promo or offer code.** A code unique to one channel ("NEIGHBOR15" on the postcard only). Counts redemptions exactly but undercounts the channel, since many people book without the code, and it costs margin. See [offline-tracking.md](../direct-mail-offline/offline-tracking.md) and [discounting-rules.md](../offers-pricing-psychology/discounting-rules.md).

Use 1 always; add 2 when you run paid traffic to the site.

### Google's own booking button
Google Business Profile counts completed bookings only when a booking provider manages them ([Google Business Profile Help](https://support.google.com/business/answer/9918094?hl=en)). A plain booking link you add yourself is not counted as a booking, so tag it ([utm-conventions.md](utm-conventions.md)). Treat both as last-step "Google Business Profile" and still ask first-hear at check-in.

## Reconciling the routes

Each Monday, compare three counts for last week:

| Count | From |
|---|---|
| New-client leads logged | Lead log |
| Inbound calls from unknown numbers + new online bookings + new texts | Phone system, booking software |
| New client profiles created | Booking software |

If logged leads are far below the raw inbound count, the ask-and-log habit is slipping. If new profiles exceed logged leads, bookings are arriving by a route nobody is logging (often online).

## How a groomer makes money with this

- Put a unique tracking number on the next postcard or the van before spending on it; a number (about $3 extra on a $40 to $50 monthly plan) tells you whether a $400 mailing produced 2 calls or 20.
- Tag every call "new" or "existing" so paid channels are judged on new clients only.
- Make the intake source question required on online booking so every web booking arrives with a source at zero cost.
- Run the Monday reconciliation; the gap between raw inbound calls and logged leads is usually missed calls, which are recoverable revenue.
