---
title: Booking flow friction audit
domain: lead-conversion
layer: general
type: online-booking-flow
angle: friction-audit
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, forms-and-fields.md, mistakes.md, ../funnel-leak-diagnosis/mystery-shop-your-own-business.md, ../website-and-landing-page-conversion/audit-checklist.md, ../ab-testing-booking-funnel/what-to-test-first.md]
builds_on: []
sourcing: mixed
last_updated: 2026-12-24
---

# Booking flow friction audit

A 30-minute test you run on your own booking flow, as a stranger, on a phone. It covers the flow from the booking button to the confirmation message. The pages before the button are covered in the [website audit checklist](../website-and-landing-page-conversion/audit-checklist.md); the full mystery shop across phone, text and DM is in [mystery shop your own business](../funnel-leak-diagnosis/mystery-shop-your-own-business.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Set-up (5 minutes)

1. Use a phone, on mobile data, not the salon Wi-Fi. In Zenoti's client data 70% of online bookings came from mobile devices ([Zenoti](https://www.zenoti.com/thecheckin/3-surprising-benefits-of-online-booking-for-salons-and-spas-when-it-039-s-done-right)) and Square reported 80% ([Square](https://squareup.com/us/en/townsquare/how-customers-use-square-appointments)).
2. Open a private browser tab so you are logged out, with no saved details.
3. Use an email address and phone number your system has never seen. You are testing the **new client** path.
4. Start a stopwatch and count every tap and every field.
5. Better: hand the phone to someone who has never booked with you, give them one sentence ("Book a full groom for a medium dog next week") and watch without helping. Write down every pause.

## Record these five measurements

| Measurement | Target | Why |
|---|---|---|
| Time from button to confirmation | Under 2 minutes | Working target (unsourced estimate) |
| Screens | 5 or fewer | One per stage in [fundamentals](fundamentals.md) |
| Fields a new client must fill | 7–8 or fewer | Baymard's ideal checkout has 7–8 form fields; the average US checkout shows about 15 ([Baymard Institute](https://baymard.com/lists/cart-abandonment-rate)) |
| Forced password or account | None | 18% of abandoning shoppers cite forced account creation ([Baymard Institute](https://baymard.com/lists/cart-abandonment-rate)) |
| Next three available slots visible without scrolling the calendar | Yes | Empty first screens look like "fully booked" |

## The checklist (score 1 point per "yes")

**Entry**

- [ ] The booking button is visible on the first screen of the homepage on a phone.
- [ ] It opens the booking flow directly, in the browser, without asking to install an app.
- [ ] It works from your Google Business Profile link and your Instagram bio link (test both).
- [ ] The flow loads in under about 3 seconds on mobile data ([mobile and speed](../website-and-landing-page-conversion/mobile-and-speed.md)).

**Service selection**

- [ ] Ten or fewer services shown to a new client, grouped, with the most common at the top.
- [ ] Each service has a plain name, a price or range, and a duration.
- [ ] A new client can tell which service is theirs without knowing your trade terms.
- [ ] There is a "Not sure? Text us" link on this screen.

**Time selection**

- [ ] The calendar opens on the first date that has availability.
- [ ] Slots in the next 14 days are bookable (or the waitlist option is shown, see [waitlists and full book](../waitlists-and-full-book/waitlist-playbook.md)).
- [ ] Staff choice is optional ("any available" is the default).
- [ ] Time zone and location are unambiguous (matters for multi-location and mobile).

**Details**

- [ ] No password or account is required before the slot is chosen.
- [ ] Required fields are limited to what you need to hold the slot and contact the person, plus one question on bites, health, age and vaccines ([forms and fields](forms-and-fields.md)).
- [ ] Phone fields open the numeric keypad; email fields open the email keyboard; autofill works.
- [ ] Error messages say what is wrong and keep what was typed.
- [ ] Document uploads and long questionnaires are asked after confirmation, not before.

**Commit**

- [ ] Any deposit or card requirement is stated before the last screen, with the amount and the refund rule ([deposits and card on file](deposits-and-card-on-file.md)).
- [ ] The cancellation policy is one or two sentences, not a wall of text.
- [ ] The final button says what happens: "Confirm appointment" or "Send request".
- [ ] A confirmation screen appears with date, time, address and what to bring.
- [ ] A confirmation text or email arrives within one minute.
- [ ] The business gets an alert, and for request flows someone replies within the promised time ([request vs instant booking](request-vs-instant-booking.md)).

**Recovery**

- [ ] If the client quits halfway, and they had already ticked "It's OK to text me about this request", someone follows up. No tick, no text ([follow-up cadences](../follow-up-cadences/cadence-playbook.md)). Zenoti's 2026 benchmark report attributes about $800 per location per month to abandoned-booking recovery ([Zenoti](https://www.zenoti.com/en-uk/thecheckin/salon-medspa-booking-flow-revenue)); that is a vendor figure for its own feature, sample not stated.
- [ ] A client can reschedule from the confirmation message without calling.

### Scoring

| Score (of 25) | Reading |
|---|---|
| 22–25 | The flow is not your leak. Look at traffic or follow-up ([funnel leak diagnosis](../funnel-leak-diagnosis/diagnostic-framework.md)). |
| 16–21 | Fix the misses in order: account wall, field count, deposit surprise, missing confirmation. |
| 15 or less | The flow is costing you bookings every week. Consider a simpler tool or a request form until it is fixed. |

## Reading your funnel report

If your booking software reports step-by-step drop-off, find the screen with the largest drop and match it to the cause:

| Biggest drop at | Usual cause | First fix |
|---|---|---|
| Service screen | Too many or unclear services, no prices | Cut the list, add ranges |
| Time screen | No near availability | Hold new-client slots; add waitlist |
| Details screen | Account wall or long form | Guest booking; move fields post-booking |
| Payment screen | Surprise deposit, card distrust | Disclose earlier; smaller amount; wallet pay |

If the software has no funnel report, count manually for two weeks: booking-page visits (from your website analytics) and confirmed online bookings. With small numbers, use the methods in [small-sample methods](../ab-testing-booking-funnel/small-sample-methods.md) rather than reading too much into one week.

## Worked example

A salon runs the audit and finds: 9 screens, 16 required fields including vet clinic address and vaccine upload, forced account with email verification, and the first available slot 19 days out. Time to book: 6 minutes 40 seconds. Score: 11 of 25.

Changes made in one afternoon: guest booking on; vaccine upload moved to the confirmation text; fields cut to 7; two new-client slots held per week; deposit moved to a clear line on the service screen. New time to book: 1 minute 50 seconds.

Illustrative result (unsourced estimate): 90 starts a month, completion up from 35% to 55% → 31.5 to 49.5 bookings, **+18 a month**; at an $85 first ticket that is **$1,530 a month** in first-visit revenue before any repeat value.

## How a groomer makes money with this

- Book the audit in your diary once a quarter and after every software update; settings drift.
- Fix in this order: anything that blocks booking outright, then the account wall, then field count, then the deposit disclosure, then the confirmation message.
- Change one thing at a time where you can, and log the date, so you can compare completion before and after ([test log template](../ab-testing-booking-funnel/test-log-template.md)).
- Keep the stopwatch number on a sticky note. "A new client can book in under two minutes" is a standard you can hold your software vendor to.
