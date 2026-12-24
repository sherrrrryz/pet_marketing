---
title: Offline Tracking — QR Codes, Unique Phone Numbers, Promo Codes and Match-Back
domain: marketing
type: direct-mail-offline
angle: offline-tracking
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [metrics.md, eddm-and-postcards.md, ../marketing-analytics-attribution/how-did-you-hear.md, ../marketing-analytics-attribution/call-and-booking-attribution.md, ../marketing-analytics-attribution/utm-conventions.md, ../marketing-analytics-attribution/attribution-models-and-limits.md, ../sales-phone-scripts/call-tracking-and-qa.md, ../booking-funnel/new-client-intake.md, ../legal-compliance/tcpa-sms-and-calls.md, ../../03-pet-marketing/paid-ads-for-groomers/tracking-and-attribution.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Offline Tracking

Offline media has no pixel. You build attribution by hand with five tools, and because each one misses some responders you use at least two per piece. General attribution theory is in [`../marketing-analytics-attribution/`](../marketing-analytics-attribution/_overview.md); this file is the offline-specific how-to.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The five tools

| Tool | Catches | Misses | Cost |
|---|---|---|---|
| **Promo code** printed on the piece | Anyone who claims the offer | People who book without mentioning it; codes shared online | Free |
| **QR code to a tracked URL** | Phone scanners who book online | Callers, walk-ins, people who Google your name instead | Free to low |
| **Unique phone number** (call tracking) | Callers | Online bookers, walk-ins | About $3 per extra number per month on a plan from $50 a month |
| **"How did you hear about us?"** at intake | Everyone who answers | Faulty memory; staff who skip the question | Free |
| **Match-back** of new-client addresses to mailed routes or lists | Responders who used none of the above | Needs clean addresses; shows correlation, not proof | Your time |

## 1. Promo codes

- One code per piece **and per drop**: `MAPLE1`, `MAPLE2`, `MAPLE3` for three EDDM drops; `VAN` for the vehicle; `HANG` for door hangers; `VETSMITH` for a partner counter.
- Short, sayable, no look-alike characters (no O/0, I/1).
- Create each code as a real discount or tag in your booking or POS software so redemption is recorded without relying on memory ([`../marketing-automation-crm/booking-software-as-crm.md`](../marketing-automation-crm/booking-software-as-crm.md)).
- The offer must be worth mentioning. "Mention this card" with no benefit is not tracked by anyone.
- Print an expiry date. It prompts action and stops codes resurfacing a year later.

## 2. QR codes

Scanning is mainstream: eMarketer expects 102.6 million Americans to scan a QR code in 2026, as cited by QR vendor [Uniqode](https://www.uniqode.com/blog/qr-code-statistics).

- Point the QR at a **dedicated booking page or a booking URL with UTM tags**, never the homepage. Example: `yoursite.com/welcome?utm_source=eddm&utm_medium=postcard&utm_campaign=maple-2027-03-drop1`. Naming rules in [`../marketing-analytics-attribution/utm-conventions.md`](../marketing-analytics-attribution/utm-conventions.md).
- Use a **dynamic** QR (one that redirects through a link you control) so a typo or a changed booking link does not waste a print run. If you use a static QR, test the exact printed proof with two different phones.
- Print it at least about 0.8-1 inch square on a postcard and far larger on a window or van (unsourced rule of thumb). Leave a white margin around it.
- Put a call to action next to it: "Scan to see open appointments". Always print a short typed URL and the phone number as well.
- Pre-apply the offer on the landing page so the scanner does not need to remember the code.
- No QR codes aimed at moving traffic.

## 3. Unique phone numbers

Phone still matters for grooming: new clients have questions about breed, matting and price ([`../sales-phone-scripts/inbound-call-framework.md`](../sales-phone-scripts/inbound-call-framework.md)).

- A call-tracking service gives you local numbers that forward to your main line and log every call by source. CallRail's cheapest plan, Lead Tracking, is $50 a month including 5 local numbers and 250 local minutes; extra numbers are $3 each and extra local minutes about $0.05 ([CallRail pricing](https://www.callrail.com/pricing)).
- Five numbers is enough: mail, van, storefront sign, door hangers, website/GBP.
- **Do not put a tracking number on your Google Business Profile as the only number or scatter different numbers across online directories** without understanding the citation impact; see [`../local-seo-google-business-profile/citations-and-nap.md`](../local-seo-google-business-profile/citations-and-nap.md). Print-only numbers avoid that problem.
- **Keep any number that is painted on a van or sign for the life of that asset.** Cancelling it strands the asset.
- **Call recording** is governed by state law; some states require all parties' consent. Play a disclosure or turn recording off. See [`../legal-compliance/tcpa-sms-and-calls.md`](../legal-compliance/tcpa-sms-and-calls.md) and check your state.
- Missed calls from a mail drop are paid-for leads. Set missed-call text-back that says "If your pet is hurt or unwell, call a vet now" before the drop ([`../booking-funnel/missed-calls-and-speed-to-lead.md`](../booking-funnel/missed-calls-and-speed-to-lead.md)).

## 4. "How did you hear about us?"

Make it a required dropdown on the new-client form and a scripted question on the phone. Offline options to include: `Postcard in mail`, `Door hanger`, `Saw the van`, `Saw the storefront/sign`, `Flyer at [partner]`, `Neighbor/friend`. Full design in [`../marketing-analytics-attribution/how-did-you-hear.md`](../marketing-analytics-attribution/how-did-you-hear.md). Front-desk wording is in [`scripts-and-templates.md`](scripts-and-templates.md).

## 5. Match-back

For EDDM:

1. Before the drop, record the carrier routes mailed and the in-home date window.
2. Pick 1-2 similar routes you did **not** mail as a comparison.
3. For the 8 weeks before and the 8 weeks after, count new clients whose address falls on mailed routes and on comparison routes.
4. Lift = (after - before on mailed routes) minus (after - before on comparison routes).

Hypothetical: mailed routes go from 3 to 14 new clients; comparison routes go from 2 to 4. Mail-attributed lift is (14 - 3) - (4 - 2) = 9 clients, even if only 5 used the code.

For addressed mail, match new-client names and addresses directly against the mailed list.

Small numbers are noisy; read results as ranges and repeat before concluding ([`../experimentation-testing/small-sample-testing.md`](../experimentation-testing/small-sample-testing.md)).

## USPS Informed Delivery (free extra touch)

Households enrolled in USPS Informed Delivery get a daily email preview of incoming mail. Mailers can attach a clickable colour image and link to their piece; a USPS FAQ describes these campaigns as offered at no additional cost ([USPS Informed Delivery FAQ](https://www.usps.com/business/pdf/informed-delivery-faqs.pdf), an older document; confirm terms). USPS reports that 64.2% of the daily notifications are opened ([USPS](https://usps.com/business/informed-delivery.htm)). Images are captured only for **letter-size** pieces run through automation, and flats have limited visibility, so this suits letter-size new-mover cards sent through a mail service, not EDDM, whose pieces must be flats.

## The tracking sheet

One row per piece or drop:

| Field | Example |
|---|---|
| Campaign / drop | Maple routes, drop 2 |
| In-home dates | Mar 9-13, 2027 |
| Pieces | 5,000 |
| Total cost | $1,805 |
| Code / URL / number | MAPLE2 / /welcome?utm...drop2 / (555) 010-0142 |
| Calls | 19 |
| QR visits / online bookings | 41 / 9 |
| Code redemptions | 12 |
| "How did you hear" mentions | 15 |
| Match-back lift | 9 |
| **New clients (de-duplicated best estimate)** | **16** |
| Cost per new client | $113 |
| Rebooked at first visit | 9 |

Formulas and targets are in [`metrics.md`](metrics.md).

## How a groomer makes money with this

- Before ordering any print, fill in the code, URL and phone number columns of the sheet. No code, no print.
- Set up five tracked numbers and missed-call text-back that says "If your pet is hurt or unwell, call a vet now" before the first drop lands.
- Make "How did you hear about us?" a required field today; it costs nothing and covers signs and the van, which codes cannot.
- Eight weeks after every campaign, run match-back and write down cost per new client next to your break-even.
- Cut any piece that has had three fair tries and still costs more per client than your 12-month contribution.
