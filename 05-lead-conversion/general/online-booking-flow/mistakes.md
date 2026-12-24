---
title: Online booking flow mistakes
domain: lead-conversion
layer: general
type: online-booking-flow
angle: mistakes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [friction-audit.md, account-creation-and-guest-checkout.md, deposits-and-card-on-file.md, request-vs-instant-booking.md, ../website-and-landing-page-conversion/audit-checklist.md, ../funnel-leak-diagnosis/leak-symptoms-and-fixes.md]
builds_on: []
sourcing: mixed
last_updated: 2026-12-24
---

# Online booking flow mistakes

Twelve errors that show up again and again in small service businesses, each with how to spot it and the fix. Ordered roughly by how many bookings they cost.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## 1. No online path for new clients at all

**Looks like:** "Call to book" only, or online booking restricted to existing clients.
**Cost:** 30–48% of online bookings at appointment businesses are made outside opening hours ([benchmarks](benchmarks.md)); those people have nowhere to go.
**Fix:** At minimum, a request form with an instant auto-reply ([request vs instant booking](request-vs-instant-booking.md)).

## 2. Login wall before the first booking

**Looks like:** "Create an account" or "Download our app" as step one.
**Cost:** Forced account creation is cited by 18% of abandoning online shoppers ([Baymard Institute](https://baymard.com/lists/cart-abandonment-rate)).
**Fix:** Guest booking or phone-code verification ([account creation and guest checkout](account-creation-and-guest-checkout.md)).

## 3. Asking for everything up front

**Looks like:** 15+ required fields, document uploads, a waiver, all before a time can be chosen.
**Fix:** Sort fields into hold-the-slot / qualify / prepare / nice-to-know and move the last two after confirmation. Keep one question on bites, health, age and vaccines before it ([forms and fields](forms-and-fields.md)).

## 4. The calendar opens on nothing

**Looks like:** The first screen shows this week, fully booked, and the customer has to tap forward week by week.
**Cost:** It reads as "they're full" and the visitor leaves.
**Fix:** Open on the first available date; hold a few new-client slots each week; show a waitlist button when nothing is near ([waitlist playbook](../waitlists-and-full-book/waitlist-playbook.md)).

## 5. A service menu written for staff

**Looks like:** 30 line items, internal names, add-ons mixed with base services, no prices or durations.
**Fix:** Show a new client five to ten choices in their words, each with a price range and a time. Put add-ons on a later screen or at check-in ([publish or hide prices](../pricing-disclosure-and-quotes/publish-or-hide-prices.md)).

## 6. Surprise at the last step

**Looks like:** A deposit, a card requirement or a long policy that first appears on the final screen.
**Cost:** Late-revealed costs are the top checkout abandonment reason in retail (40% cite extra costs) ([Baymard Institute](https://baymard.com/lists/cart-abandonment-rate)).
**Fix:** State the deposit and the cancellation rule on the service screen in one line ([deposits and card on file](deposits-and-card-on-file.md)).

## 7. "Book now" that is really "ask us"

**Looks like:** The customer believes they have an appointment; hours later they get "sorry, that time isn't available".
**Fix:** Label requests as requests, promise a reply time, and meet it.

## 8. No confirmation, or a confirmation that looks like spam

**Looks like:** The screen returns to the homepage; the email arrives from "noreply@vendor-name" with the vendor's branding.
**Cost:** Doubt, duplicate bookings, phone calls to check, and no-shows.
**Fix:** A confirmation screen plus an immediate text with business name, day, time, address, and how to change it ([confirmation and reminder sequence](../booked-to-show-conversion/confirmation-and-reminder-sequence.md)).

## 9. Different links, different experiences

**Looks like:** The website button works, but the Google Business Profile "Book" link goes to an old page, the Instagram link goes to an app store, and the Facebook button goes to Messenger.
**Fix:** List every place a booking link lives and test each one on a phone every quarter ([friction audit](friction-audit.md)).

## 10. Nobody watching the requests

**Looks like:** Requests go to an email inbox checked at night; alerts are off.
**Cost:** A request flow with slow replies converts far worse than either a fast one or an instant one ([request vs instant booking](request-vs-instant-booking.md)).
**Fix:** Push alerts to a phone; one named person owns requests each day; instant auto-reply by text that includes "If your pet is hurt or unwell, call your vet now."

## 11. Letting the software's defaults decide

**Looks like:** Slot lengths, buffers, lead times and booking windows left as shipped. New clients can book a long job at 4:45 pm, or cannot book anything less than 7 days out.
**Fix:** Set: minimum notice (for example 12–24 hours), maximum window (for example 8–10 weeks), new-client duration buffer, and which services new clients can self-book. Re-check after each software update.

## 12. Not measuring starts and completions

**Looks like:** The owner knows how many online bookings arrived but not how many people tried.
**Fix:** Track booking-page visits, starts and confirmed bookings monthly ([benchmarks](benchmarks.md), section 5). Without the denominator you cannot tell a traffic problem from a flow problem ([diagnostic framework](../funnel-leak-diagnosis/diagnostic-framework.md)).

## Three opposite mistakes

Not every error is too much friction.

- **Too open.** Instant booking with no qualifying question lets a three-hour job into a one-hour slot. One bad Saturday teaches the owner to turn online booking off altogether. The better answer is one question on the coat, one on bites, health, age and vaccines, and a buffer, not the off switch. For grooming triggers see [grooming intake before quoting](../../pet-industry-specifics/grooming-intake-before-quoting/mistakes.md).
- **No policy shown.** A flow with no cancellation rule invites no-shows and makes a later fee feel like an ambush.
- **Online booking as the only door.** Some customers will not self-serve, and complex cases should not. Keep a visible "text or call us" on every screen. Zenoti's survey found most salon regulars still think calling is the easiest way to change an appointment ([Zenoti](https://www.zenoti.com/thecheckin/salon-spa-booking-communication-trends)).

## Quick triage table

| Symptom | Most likely mistake | Check |
|---|---|---|
| Plenty of site visits, few online bookings | 2, 3, 4 or 9 | Run the stopwatch test |
| Bookings start but stop at the payment screen | 6 | Read your step drop-off report |
| Customers call to ask "did my booking go through?" | 8 | Book a test appointment and watch your phone |
| Requests go quiet after you reply | 10 | Measure request-to-reply time |
| Wrong-length appointments from online bookings | 11, or "too open" | Review last 20 online bookings |
| Owner says "online booking doesn't work for us" | Usually 5, 11 or "too open" | Fix settings before abandoning it |

## Worked cost of leaving three mistakes in place

Assumptions (unsourced estimate): 100 new-client booking starts a month; first ticket $85. A flow with a login wall, a 15-field form and a last-screen deposit completes at 35%. Fixing all three lifts completion to 55%.

- Bookings: 35 → 55, **+20 a month**.
- First-visit revenue: 20 × $85 = **$1,700 a month**, about **$20,400 a year**, before any repeat visits.

## How a groomer makes money with this

- Read the twelve headings and tick the ones that describe your flow. Most owners find three or four.
- Fix numbers 1, 2 and 8 first; they need only settings changes.
- Put a recurring quarterly reminder to re-test every booking link on a phone.
- Before deciding that online booking "doesn't work for grooming", check whether the real problem was one missing qualifying question.
