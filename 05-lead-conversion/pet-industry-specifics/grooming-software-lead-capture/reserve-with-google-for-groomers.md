---
title: Reserve with Google for groomers — which software connects, what it bypasses, and how to set it up
domain: lead-conversion
layer: pet-industry-specifics
type: grooming-software-lead-capture
angle: reserve-with-google-for-groomers
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [online-booking-setup.md, feature-comparison.md, request-to-book-approval-speed.md, gaps-and-workarounds.md, ../grooming-booking-policies-at-first-contact/deposit-for-new-clients.md, ../grooming-funnel-benchmarks/first-visit-show-rate-data.md, ../../../04-ai/ai-x-pet-grooming/ai-booking-and-scheduling/booking-from-google-and-ai-assistants.md, ../../../04-ai/ai-x-pet-grooming/grooming-software-ai-features/api-zapier-and-reserve-with-google-matrix.md]
builds_on: [../../general/website-and-landing-page-conversion/google-business-profile-booking-and-call-buttons.md, ../../general/online-booking-flow/request-vs-instant-booking.md, ../../general/online-booking-flow/deposits-and-card-on-file.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Reserve with Google for groomers

Layer 1 covers the buttons on a Google listing and the choice between a link and in-Google booking ([Google listing buttons](../../general/website-and-landing-page-conversion/google-business-profile-booking-and-call-buttons.md)). This file answers the grooming questions: does your software connect, which of your rules stop applying, and is it worth it when a stranger can book a matted giant breed into an hour slot? Vendor facts were read on 24 December 2026 and change often.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Are groomers eligible?

Google's policy page for its appointments redirect integration lists "Pet Groomer" among supported pet businesses. It also says the address must be where the merchant performs the service, and excludes booth renters ([Google Actions Center](https://developers.google.com/actions-center/verticals/appointments/redirect/policies/platform-policies?hl=en)). The equivalent page for booking completed inside Google did not state whether groomers qualify ([Google](https://developers.google.com/actions-center/verticals/appointments/e2e/policies/platform-policies?hl=en)). So being a groomer does not rule you out, but the software route matters, and Google has the last word on each profile.

## Two kinds of button

| | **Doorway** | **Inside Google** |
|---|---|---|
| What the owner does | Taps Book, lands on your booking page, finishes there | Picks service and time and confirms on Google |
| Your intake, vaccine, card and approval rules | Apply | Mostly bypassed |
| Example | MoeGo | Square Appointments |
| Risk | Longer form, more people give up | Wrong slot length, no card held |

## Which software connects

| Software | Connects? | What the vendor or Google page says |
|---|---|---|
| **MoeGo** | Yes, Growth and Ultimate plans | Doorway. Needs a claimed profile, visible address, matching address and phone, accurate category and a published booking page. Up to 72 hours to appear. Multiple locations supported ([MoeGo](http://help.moego.pet/en/articles/11328064-set-up-reserve-with-google)) |
| **Square Appointments** | Yes, Free, Plus and Premium | Inside Google. Auto-accepted; one service per booking; no prepayment or no-show protection; booth and room renters do not qualify ([Square](https://squareup.com/help/us/en/article/6567-reserve-with-google)) |
| **Booksy** | Yes, though its guide does not mention pet businesses | Name, address and phone must match; auto-confirm must be on; services that require a credit card do not appear ([Booksy](https://biz.booksy.com/blog/reserve-with-google-faq-everything-you-need-to-know-about-bookings-with-google-and-booksy)). US groomers do list on Booksy ([directory](https://booksy.com/en-us/s/pet-grooming)); ask support whether the Google link works for them |
| **Fresha** | Probably not for groomers | Its article limits the button to beauty and wellness businesses; a business typed "Other" gets no button ([Fresha](https://www.fresha.com/help-center/knowledge-base/online-presence/179-get-booked-on-reserve-with-google)) |
| **Setmore, Appointy, MyTime, SimplyBook.me, Yocale, Genbook** | On Google's partner list | Grooming use not verified; ask before buying ([Google partner list](https://www.google.com/maps/reserve/partners)) |
| **Gingr, DaySmart Pet, Pawfinity, Groomer.io, Vagaro** | No documentation found | Not on the partner list as I read it. That does not prove there is no connection; ask |
| **PetDesk** | Yes, but veterinary | Sends clients to the clinic's site ([PetDesk](https://petdesk.com/blog/petdesk-direct-booking-integrates-with-reserve-with-google)) |

A wider table covering APIs and tracking is in the [04 matrix](../../../04-ai/ai-x-pet-grooming/grooming-software-ai-features/api-zapier-and-reserve-with-google-matrix.md).

If your software is not supported, add your normal booking page as a link. Google allows your own link but gives no performance data for it ([Google help](https://support.google.com/business/answer/7475773?hl=en)).

## What an inside-Google booking skips

Why approval and cards matter at all is in Layer 1: [request versus instant booking](../../general/online-booking-flow/request-vs-instant-booking.md) and [deposits and card on file](../../general/online-booking-flow/deposits-and-card-on-file.md).

Using Square's documented limits, check each rule you rely on:

| Your rule | Doorway | Inside Google | Replacement |
|---|---|---|---|
| Approve new clients by hand | Kept | Skipped | Same-hour screening text |
| Card on file, deposit | Kept | Skipped | Ask by text link after booking |
| Bath + nails + teeth in one visit | Kept | One service only | Offer one bundled service |
| Breed, weight, coat, last groom, bites, health | Kept, if your form asks | Not reliably captured | Screening text within the hour |
| Vaccine proof | Kept | Skipped | Request by text before the day |

The customer can also cancel or reschedule from Google without speaking to you.

**Price wording.** Google's redirect policy says the displayed price must be the final price before any tip, and prohibits placeholder prices. A groom priced by coat condition fits that badly. Square accepts "starting at" services from Google. So list "starting at", use your real floor, and never enter a teaser price.

## Setup

**Before connecting (20 minutes)**

- [ ] Profile claimed, primary category "Pet groomer", hours correct
- [ ] Name, address and phone identical in Google and in your software, down to "Ste" or "Suite"
- [ ] Old booking links from this or a previous provider removed. MoeGo warns that an existing link to the same booking site can stop the button from appearing
- [ ] A new-client service created: "New client groom, dogs under 30 lb, starting at $X", with a long duration
- [ ] Giant, doodle, cat and dematting services hidden from strangers

**Connect**

- *MoeGo:* Online Booking > Settings > Overview > Integrations > Reserve with Google > Get Started > Confirm and Enable.
- *Square:* Appointments > Online Booking > Channels > Reserve with Google > Get Started, sign in, confirm the address, request activation.
- *Others:* your Business Profile > Bookings > Get started > choose provider > Done. Google says providers appear within a week.

**Test.** After 72 hours search your business name on a phone that is not signed in as you. Book a fake doodle. Note which questions were asked, then cancel it.

**Screening text for inside-Google bookings**, sent within the hour:

> Hi Dana, it's Clip & Co. Thanks for booking Charlie through Google for Thursday at 9. So I hold enough time, what breed, age and weight is he, and how many weeks since his last groom? Any health problems, has he ever nipped or bitten, and are his vaccines up to date? A side photo helps too. I'll confirm the time once I've read your answers. If Charlie is hurt or unwell, please call your vet now.

A bite that broke skin: refer to a vet clinic that grooms. Hurt, sore or unwell now: send them to a vet and free the slot. Fainting, seizures, heart or breathing trouble: ask for the vet's OK first. When they answer, and the dog is fine to groom and fits the slot:

> Thank you, Charlie fits that slot well. One last step: new clients save a card to hold the time. Nothing is charged today, and cancelling is free up to 48 hours before; after that, or for a missed visit, it's half the price of the groom, unless he's ill: [link]. I'll confirm as soon as that's done.

(Quebec: no fixed fee, so leave the card text out. Elsewhere, a person checks each charge: waive a client's first miss, and never charge more than half the visit price.) If there is no reply by the evening before, call; do not start the groom until those questions are answered. If the answers are clear but the dog does not fit the slot:

> Thanks for the photo, he's lovely. He needs about two hours, and Thursday's slot is one. I can do Friday at 9 or Tuesday at 1. Which works? I'll move it for you. If he's hurt or unwell, please call your vet first.

## Pitfalls

1. **A visible address is required for MoeGo's button, even for mobile groomers.** A home-based or mobile groomer should not publish a home address just to get a button. Use the plain link.
2. **Booth renters are excluded** by both Google's policy page and Square.
3. **Two calendars.** If Google is connected to old software, bookings land in a diary nobody reads. Fresha's guide, for one, says to remove the previous provider first.
4. **Switching off does not cancel.** Existing bookings stay valid when you turn a provider off (Google help, above).
5. **Provider fees.** Google notes that your provider may charge for these bookings. Check first.
6. **Slot collisions.** Offer Google only the hours where a mistake is cheap, such as Tuesday to Thursday mornings.

## Does skipping the card cost more than it gains?

No published grooming data exists. The arithmetic shows what to measure. Assume `(unsourced estimates)` 80% of no-card Google bookings turn up, against 92% with a card on file.

For every 10 people ready to book:

- Inside Google: 10 × 0.80 = **8.0 kept**.
- Doorway, if 95% finish your form: 10 × 0.95 × 0.92 = **8.7 kept**.
- Doorway, if 75% finish: 10 × 0.75 × 0.92 = **6.9 kept**.

Break-even is 0.80 ÷ 0.92 = 87%. If more than 13 in 100 people give up on your booking page, the bypass wins; if fewer, your own page wins. That is an argument for [shortening the page](online-booking-setup.md), not for dropping the card.

Add the cost of a wrong slot: a 2 h 15 min doodle in a 60-minute slot overruns by 75 minutes, about $88 of table time at $70 an hour. One a month cancels the profit on several good bookings.

**Decision rule.** Doorway button: turn it on. Inside-Google button: turn it on if you have open slots and someone who will send the screening text; leave it off if you are full or rely on deposits. Review after 20 bookings, comparing [show rate](../grooming-funnel-benchmarks/first-visit-show-rate-data.md) with other new clients. Twenty is only enough to spot a disaster, such as six no-shows.

## How a groomer makes money with this

1. Look at your own profile on a phone tonight. If there is no Book button or link, add one; the link is free.
2. MoeGo Growth or Ultimate users: enable the integration and delete duplicate links.
3. Square users: turn it on only if you have open slots, do not rely on deposits, and someone will send the screening text within the hour. Publish one long new-client service and hide the rest.
4. Tag every Google booking for 90 days and count kept visits, not bookings. In the [canonical model](../../general/funnel-metrics-and-benchmarks/standard-assumptions.md) a kept new client is worth $365.50 in year one, so two extra a month is $8,772 a year in revenue, if you have the slots.
