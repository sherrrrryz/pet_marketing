---
title: Online Booking UX
domain: marketing
type: booking-funnel
angle: online-booking-ux
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [./funnel-map-and-leak-audit.md, ./new-client-intake.md, ./deposits-and-card-on-file.md, ./tools-and-vendors.md, ../website-conversion-optimization/mobile-and-speed.md, ../website-conversion-optimization/service-and-pricing-pages.md, ../website-conversion-optimization/accessibility-ada.md, ../local-seo-google-business-profile/gbp-setup-checklist.md, ../offers-pricing-psychology/price-presentation.md, ../marketing-automation-crm/booking-software-as-crm.md, ../copywriting-persuasion/calls-to-action.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Online Booking UX

Scope: the self-service booking flow itself. Where the button sits on the site and how the surrounding page persuades is in [website-conversion-optimization](../website-conversion-optimization/homepage-anatomy.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Why offer it at all

- **After-hours demand.** 46% of salon appointments were booked when the salon was closed, in 2019 data from 5,000+ salons ([Salon Today](https://www.salontoday.com/603348/data-confirms-demand-for-online-booking)); medical booking platforms report 42-48% ([Zocdoc](https://thescript.zocdoc.com/why-not-offering-after-hours-booking-is-driving-away-patients/)). Vendor data, but consistent across sectors.
- **It answers the phone for you.** Every self-booked appointment is a call that did not interrupt a groom.
- **It can take a card.** An online flow can require one every time; a rushed phone booking often does not. The claim that online bookers no-show half as often rests on one vendor figure that can no longer be checked ([benchmarks.md](./benchmarks.md)).

## The core design decision: instant, request, or hybrid

| Mode | How it works | Pros | Cons | Use when |
|---|---|---|---|---|
| **Instant book** | Client picks a slot; it is confirmed | Highest conversion; works at 10 pm | Wrong service/time picked; unknown dogs on your table | Existing clients; simple services (bath, nails); small breeds |
| **Request to book** | Client asks; you approve | Full control over time estimates | Every hour of delay loses people; kills the after-hours benefit | Only if you approve within 1 business hour |
| **Hybrid (recommended)** | Existing clients and simple services book instantly; any dog with a bite, a health problem or missing vaccines, and new clients with large, doodle-type, senior or matted dogs, submit a request or book a short "new client" slot | Control where the time risk is | Needs rules set up in software | Most shops |

If you use request mode, state the response time on the form ("We confirm within 1 hour during business hours") and meet it.

## Anatomy of a good flow

Target: finished in under two minutes on a phone, one thumb (unsourced working target).

1. **Entry**: "Book now" from Google, Instagram bio, site header. No login wall. "New client" and "Returning client" as two clear buttons.
2. **Pet**: name, breed (searchable list), weight band, age band, coat condition (three pictures: maintained / some tangles / matted). Then three yes/no taps: ever bitten anyone or another animal? Any health problem? Vaccines up to date? Returning clients get one question: any change in health, or any bite, since last time? A worrying answer turns the booking into a request, and a named person calls before the slot is confirmed. On a yes to a health problem, show: "If your pet is unwell now, please see your vet before booking." Show no times after that. "Matted" also asks: any mat round a leg, tail, ear or neck, or any sore, swelling, bad smell or maggots? On a yes, show "Please see your vet first" and no times.
3. **Service**: 4-7 choices, each with a plain-language description, a price or "from" price, and a duration. Add-ons on the next screen as checkboxes ([add-on-menu-design](../upsell-cross-sell-average-ticket/add-on-menu-design.md)).
4. **Time**: show the next 5-7 available slots first, calendar second. Do not show a wall of greyed-out days.
5. **Owner**: name, mobile, email. Three fields.
6. **Commitment**: policy in two sentences, card on file or deposit, a required checkbox ([deposits-and-card-on-file.md](./deposits-and-card-on-file.md)).
7. **Confirmation screen + text**: date, time, address/parking or van arrival window, what to bring, add-to-calendar link, and the intake form link ([new-client-intake.md](./new-client-intake.md)).

Everything else — vet details, vaccination upload, fuller behaviour notes, photo release — goes in the intake form *after* the slot is secured.

## Field discipline

E-commerce research is the best public evidence on form length: the average checkout shows about 11 form fields, and 17% of US shoppers report abandoning an order because the checkout was too long or complicated ([Baymard Institute](https://baymard.com/blog/checkout-flow-average-form-fields)). Booking a groom is not buying shoes, but the mechanism is the same.

| Ask at booking | Ask after booking (intake) | Never ask online |
|---|---|---|
| Pet name, breed, weight band, age band, coat condition; bites, health, vaccines (yes/no) | Vet clinic, vaccination proof, fuller medical and behaviour notes | Anything you will not use |
| Service, date/time | Emergency contact, photo consent | Date of birth of owner |
| Owner name, mobile, email | How did you hear about us (or one tap at booking) | Full address for a salon visit |
| Card / deposit, policy checkbox | | |

Mobile groomers do need the service address at booking, to check the service area before accepting.

## Pricing in the flow

Hidden prices push people back to the phone. Options, from most to least transparent:

- **Price by breed/size table** driven by the breed field: best experience.
- **"From $X" with a one-line reason**: "Final price confirmed at check-in based on coat condition." Works for most shops.
- **No price**: expect abandonment and price calls.

State what changes the price (matting, behaviour, size beyond band) before the client commits; it is both good UX and a fee-disclosure matter ([pricing-and-fee-disclosure](../legal-compliance/pricing-and-fee-disclosure.md), [price-presentation](../offers-pricing-psychology/price-presentation.md)).

## Slot rules that protect the calendar

- **Buffers and lead time**: no same-day online bookings after a cutoff; minimum 12-24 hours' notice for new clients.
- **Service-duration by size**: a large double-coated dog should not be bookable into a 60-minute slot.
- **Daily caps** on big dogs or de-shed services per groomer.
- **New-client slots**: reserve specific times (for example first slot of the day) so first visits do not run a full day late.
- **Booking window**: open 8-12 weeks ahead so regulars can pre-book a full cycle.
- **Mobile**: restrict zones by weekday to cut drive time ([by-business-type.md](./by-business-type.md)).

## Where the link lives

- **Google Business Profile**: connect a booking provider or add your own booking link; provider links appear within about a week and may carry provider fees ([Google help](https://support.google.com/business/answer/7475773)). Performance data is available for provider bookings but not for custom links, so tag custom links with UTMs ([utm-conventions](../marketing-analytics-attribution/utm-conventions.md)). Which button or link to use, and where: [reserve-with-google-and-booking-links.md](./reserve-with-google-and-booking-links.md).
- Website header (every page), Instagram/Facebook/TikTok bio, Yelp and Nextdoor profiles, email signature, voicemail greeting, missed-call text, QR code at the desk and on the van.
- One canonical URL. Old links to a retired system are a common silent leak.

## Micro-copy that lifts completion

- Button: "Book a groom" beats "Submit".
- Under the card field: "You won't be charged today. We only charge the card for no-shows or cancellations with less than 24 hours' notice, and never if your pet is ill."
- Empty state: "Nothing this week — join the waitlist and we'll text you first" ([waitlist-and-gap-filling.md](./waitlist-and-gap-filling.md)).
- Error states in plain words; never lose entered data on error.

## People who start and do not finish

Fix the step where most people leave before you chase them. Then, if your software keeps a list of unfinished bookings, send one helpful text. MoeGo keeps such a list for 30 days on its Growth plan and above, and records the step where each person stopped ([MoeGo](https://help.moego.pet/en/articles/13764433-online-booking-abandoned-booking)).

- **Consent.** This person is not yet a client, and MoeGo classes the message as marketing. Put a consent line beside the phone field, and send only 10am to 7pm, Monday to Saturday, no legal holidays ([rules](../legal-compliance/tcpa-sms-and-calls.md)).
- **Wording.** "Hi Dana, Jess at Bark Avenue. You started booking Milo. Want me to finish it for you? If so, tell me his age, any bites or health problems, and if his vaccines are current, and I'll send times. If he's hurt or unwell, please call your vet now. Reply STOP to opt out."
- **Value.** Count only new clients who booked after your text. Many of the rest would have come back anyway.

Timing, templates for each step and the math are in [abandoned booking recovery](../../05-lead-conversion/general/online-booking-flow/abandoned-booking-recovery.md).

## Accessibility

A booking widget that cannot be used with a keyboard or screen reader excludes customers and creates ADA exposure in the US; see [accessibility-ada](../website-conversion-optimization/accessibility-ada.md). Always keep a phone/text alternative visible.

## How a groomer makes money with this

- Book an appointment at your own shop on your phone as a stranger and count fields and minutes; delete every field not in the "ask at booking" column.
- Switch simple services and all existing clients to instant book; keep request mode for dogs whose time you truly cannot estimate and for any dog with a bite, a health problem or missing vaccines.
- Add "from" prices to every service.
- Put the booking link on Google Business Profile and test it monthly.
- Add the waitlist option to the "no availability" screen so a full calendar still captures the lead.
- Hypothetical: 60 booking-page starts a month at 40% completion = 24 bookings; raising completion to 55% = 33; nine extra bookings at $85 is $765 a month in first-visit revenue. The owner keeps about $320 of it with commission groomers, and some of the nine would have phoned instead.
