---
title: Click-to-call and contact options
domain: lead-conversion
layer: general
type: website-and-landing-page-conversion
angle: click-to-call-and-contact-options
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [above-the-fold-and-cta.md, ../missed-calls-and-after-hours/missed-call-text-back.md, ../text-and-sms-conversion/two-way-text-playbook.md, ../chat-dm-and-gbp-messaging/web-chat.md, ../online-booking-flow/forms-and-fields.md, ../lead-tracking-crm-pipeline/lead-source-attribution.md, ../calling-texting-compliance/tcpa-and-consent.md]
builds_on: []
sourcing: mixed
last_updated: 2026-12-24
---

# Click-to-call and contact options

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## The principle

Different visitors want to make contact in different ways, and the way they choose says how ready they are. Offer the three or four routes you can actually answer, make each one tap, and never offer a route nobody watches.

## What the evidence says

- **Calls are high-intent.** Invoca's 2026 benchmark, built from more than 70 million calls, reports that 42% of phone leads convert on the call across industries, with home services and healthcare at 45% ([Invoca](https://www.invoca.com/blog/lead-conversion-rate-benchmarks)). Invoca sells call-tracking software and its customers are larger businesses, but the direction is consistent with every other source: a caller is close to buying.
- **Mobile searchers expect to be able to call.** Google's 2013 research with Ipsos headlined that 70% of mobile searchers call a business directly from search results ([Google Ads blog](https://adwords.googleblog.com/2013/09/new-research-shows-that-70-of-mobile.html)). The figure is more than a decade old and predates widespread messaging and online booking; use it as evidence that calling is a normal next step, not as a current share.
- **A missing phone number repels people.** It was the top reason for not using a local business in BrightLocal's 2014 survey ([BrightLocal](https://www.brightlocal.com/research/what-local-consumers-want-most-from-local-business-websites/)).
- **But the phone has to be answered.** In Zenoti's 2024 survey, 52% of spa customers said they would abandon a call after three minutes on hold, and in its 2025 survey 69% of salon and spa customers had skipped booking because it was too hard to reach someone or book online ([Zenoti](https://www.zenoti.com/thecheckin/salon-spa-booking-communication-trends)).

So: show the phone number, and build a second and third route for everyone you cannot answer.

## The routes compared

| Route | Visitor intent | Response the visitor expects | Good when | Risk |
|---|---|---|---|---|
| Call | Highest | Immediate | Someone answers most calls | Missed calls ([missed-call data](../missed-calls-and-after-hours/missed-call-data.md)) |
| Text | High | Minutes | Hands are busy; solo operators | Must be monitored; consent rules for follow-ups |
| Online booking | High | Instant | Services are standard | Wrong-slot bookings without a qualifying question |
| Web chat | Medium–high | Seconds | A person or a good bot is really there | Dead chat is worse than none ([web chat](../chat-dm-and-gbp-messaging/web-chat.md)) |
| Form | Medium | Hours | Complex cases, after hours | Slow replies kill it ([speed to lead](../speed-to-lead/fundamentals.md)) |
| Email link | Low | A day | Suppliers, not customers | Looks like a dead end to customers |

## Which to lead with, by business type

| Business | Lead with | Then | Why |
|---|---|---|---|
| Salon with a front desk | Call + Book | Text | Someone can pick up |
| Solo home-based or one-chair salon | Text + Book | Call (with missed-call text-back) | Hands are on a dog; see [solo groomer hands-busy problem](../../pet-industry-specifics/solo-groomer-hands-busy-problem/fundamentals.md) |
| Mobile | Text + "Check my area" form | Call | Service-area check comes first |
| Multi-location | Book + location picker | Call routed to the right location | See [multi-location lead handling](../../pet-industry-specifics/multi-location-grooming-lead-handling/routing-and-overflow.md) |

## Wiring checklist

**Phone**

- [ ] Number is text, not an image, and wrapped in a `tel:` link so it dials on tap: `<a href="tel:+15550100100">(555) 010-0100</a>`.
- [ ] In the header on every page and in the sticky mobile bar.
- [ ] Same number as on the Google Business Profile, unless you use call tracking deliberately (keep the main number as the profile's primary where your tracking tool advises it).
- [ ] Hours shown next to it: "Phones answered 8–5 Mon–Sat".
- [ ] Missed calls trigger an automatic text within a minute, which includes "If your pet is hurt or unwell, call your vet now" ([missed-call text-back](../missed-calls-and-after-hours/missed-call-text-back.md)).

**Text**

- [ ] `sms:` link that opens the phone's message app with the number filled in: `<a href="sms:+15550100100">Text us</a>`.
- [ ] The number can actually receive texts (many landlines cannot unless text-enabled through a provider).
- [ ] An instant auto-reply sets expectations, asks one question and carries the same vet line ([templates](../text-and-sms-conversion/templates.md)).
- [ ] On desktop, a "Text us" button opens a small form that sends to the same inbox, since `sms:` links do nothing useful on most desktops.
- [ ] Any automated or marketing follow-up texts have proper consent ([TCPA and consent](../calling-texting-compliance/tcpa-and-consent.md)); a reply to a customer's own inbound text is a different case from a campaign. This is not legal advice.

**Booking**

- [ ] The button opens the flow in the browser, in one tap, with no app install, and asks new clients about bites, health, age and vaccines before a time is confirmed ([online booking flow](../online-booking-flow/friction-audit.md)).

**Form** (as the fallback, not the main route)

- [ ] Three to five fields: name, mobile, what you need, preferred contact method. Field rules in [forms and fields](../online-booking-flow/forms-and-fields.md).
- [ ] An unticked box asks permission to follow up: "It's OK to text me about this request." Save the yes and its date with the lead ([state laws](../calling-texting-compliance/state-laws.md)).
- [ ] The thank-you screen says when and how you will reply, and repeats the phone number.
- [ ] Submissions alert a phone, not just an inbox.

**Chat** (only if staffed or automated well)

- [ ] States who is answering (and says so if it is automated) and how fast.
- [ ] Sends a hurt or unwell pet to a vet now, and alerts you at once.
- [ ] Captures a mobile number early so the conversation can continue by text.

## Wording next to the buttons

Tell people what will happen, in one line:

- Under Call: "If we miss you, we text you right back."
- Under Text: "Send your dog's breed and a photo for a price."
- Under Book: "Pick a time in 2 minutes. No account needed."
- On the form thank-you: "Got it. We reply by text within 1 working hour. Need us sooner? Call (555) 010-0100. If your pet is hurt or unwell, call your vet now." This public promise is looser than your own target of 15 minutes with a front desk; if you groom alone, promise 2 hours.

Only promise times you meet. Measure them first ([measuring response time](../speed-to-lead/measuring-response-time.md)).

## Tracking each route

You cannot improve what you do not count:

| Route | Simple way to count |
|---|---|
| Taps on call | Analytics event on the `tel:` link |
| Calls connected and missed | Phone system or call-tracking number |
| Texts | Count new conversations in the text inbox |
| Booking starts and completions | Booking software report |
| Forms | Form tool count |

Tag each new lead with its route and source in your tracker ([lead source attribution](../lead-tracking-crm-pipeline/lead-source-attribution.md)).

## Worked dollar math

Assumptions (unsourced estimate): a solo groomer's site gets 500 visitors a month. With a phone number only, 15 visitors call; she answers 6 and books 5; the 9 missed calls produce 2 more bookings after callbacks. Total 7.

She adds a "Text us" button with an auto-reply, a missed-call text-back, and an online request form.

| Route | Contacts | Booked |
|---|---|---|
| Calls answered | 5 | 4 |
| Missed calls rescued by text-back (8 missed) | 8 | 4 |
| Direct texts | 9 | 6 |
| Online requests | 6 | 4 |
| **Total** | **28** | **18** |

- Bookings: 7 → 18, **+11 a month**.
- A booked client of a home-based groomer is worth about $309 in the first year: $343 per kept client at a $70 ticket, times a 90% show rate ([standard assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md)). 11 × $309 = **$3,399 of first-year revenue a month** (about $1,430 of margin at 42%), if you have open slots.
- About $693 of that arrives at first visits (11 × 90% × $70).

Total contacts rose because people who would not call, or who called and got voicemail, now had another way in.

## How a groomer makes money with this

- Tap your own phone number on your own site on your own phone. If it does not dial, fix that first.
- Add a "Text us" link and an auto-reply; it is the cheapest new lead route there is.
- Remove any contact route you do not check at least twice a day.
- Put the expected reply time next to each button, and then beat it.
