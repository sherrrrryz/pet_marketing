---
title: Online Booking Flow for Groomers
domain: pet-marketing
type: website-and-online-booking-conversion
angle: online-booking-flow
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [_overview.md, pricing-display.md, tools-and-builders.md, analytics.md, mistakes.md, ../add-ons-and-upsells/online-booking-upsells.md, ../inquiry-and-phone-conversion/_overview.md, ../google-business-profile-local-seo/gbp-setup-checklist.md, ../policies-and-client-communication/_overview.md, ../../01-marketing/booking-funnel/online-booking-ux.md, ../../01-marketing/booking-funnel/new-client-intake.md, ../../02-pet-grooming/no-shows-deposits/deposits-and-card-on-file.md, ../../02-pet-grooming/capacity-scheduling/time-standards-by-breed.md, ../../04-ai/ai-x-pet-grooming/ai-booking-and-scheduling/smart-online-booking.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Online Booking Flow for Groomers

The general anatomy of a self-service booking flow (instant vs request vs hybrid, field discipline, confirmation screens) is in [01-marketing/booking-funnel/online-booking-ux.md](../../01-marketing/booking-funnel/online-booking-ux.md). This file is the grooming-specific build: the rules, settings and wording that let owners book themselves without wrecking your day.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The grooming problem: time depends on the dog

A hair salon can sell a 45-minute slot to anyone. A groomer cannot. The flow has to learn enough about the dog to assign the right duration and price before it offers a time. Three ways to do it, from weakest to strongest:

1. **Fixed slots with size-named services.** "Full groom, small dog (2 hrs)", "Full groom, large dog (3.5 hrs)". Works in generic schedulers such as Acuity or Square. The owner picks the size.
2. **Breed and weight rules.** Grooming software sets duration and price from the pet's breed and weight and can hide services that do not fit that pet. MoeGo documents this, along with limits on how many pets of a given type, breed or weight you accept ([MoeGo, 2023](https://www.moego.pet/blog/moego-online-booking-tips)).
3. **Rules plus approval for risky cases.** Instant booking for known pets, and for simple services once the safety check is clear; request and approve for new large, curly-coated, senior or matted dogs.

Time standards per breed are in [02-pet-grooming/capacity-scheduling/time-standards-by-breed.md](../../02-pet-grooming/capacity-scheduling/time-standards-by-breed.md).

## Recommended rule set

| Client and pet | Booking mode | Payment rule |
|---|---|---|
| Existing client, same service as last time | Instant, with a "book again" shortcut | Card on file |
| Existing client, new service or new pet | Instant if under your size limit; else request | Card on file |
| New client, small or medium, short or smooth coat | Instant into a "new client" service with +15 to 30 minutes, if the safety check on screen 2 is clear | Deposit |
| New client, doodle/poodle mix, double coat, over [X] lb | Request with photo upload; reply within 1 business hour | Deposit on approval |
| New client, cat (if you take cats) | Request | Deposit |
| Bath, nails, express services | Instant if the safety check on screen 2 is clear | Pay in full or card on file |
| Self-declared matted, aggressive or senior with health issues | Request; call first | Deposit after call |

Zenoti's salon data shows why the "book again" shortcut matters: 66% of online-booked visits repeat the client's previous visit exactly ([Zenoti](https://www.zenoti.com/thecheckin/3-surprising-benefits-of-online-booking-for-salons-and-spas-when-it-039-s-done-right); salons, not groomers). Grooming is even more repetitive.

If you run request mode for everything, you give up most of the after-hours benefit. Use it only where the time risk is real, and print your reply time on the form.

## The flow, screen by screen

Target: a new client finishes on a phone in under two minutes (unsourced working target).

**Screen 1: New or returning.** Two buttons. Returning clients log in by phone number and code, not a password.

**Screen 2: Your pet.** Six inputs.

- Pet name
- Dog or cat (hide if you do not take cats)
- Breed (searchable list, "mixed" allowed)
- Weight band (under 20 / 20-45 / 45-75 / over 75 lb)
- Coat condition, as three pictures: "brushed regularly" / "some tangles" / "matted or not groomed in 3+ months"
- Safety check: "Ever bitten or snapped? Any illness, injury or sore skin? Very young or elderly? Rabies vaccine out of date?" Any yes, or "matted", switches to a request, and a named person calls before offering a time. For illness or injury the screen also says "If your pet is hurt or unwell today, please call your vet or an emergency vet now; do not wait for our call"

**Screen 3: Service.** Three to six options filtered by the answers above, each with included items, duration and price or range ([pricing-display.md](pricing-display.md)).

**Screen 4: Add-ons.** Checkboxes with prices: teeth brushing, de-shed, nail grind, paw balm. This is where online booking can raise the ticket. Gingr, a pet-care software vendor, claims self-service booking adds $15 to $25 per reservation in add-ons for its customers ([Gingr](https://www.gingrapp.com/blog/why-pet-parents-expect-self-service-booking)); it is a vendor claim with no method shown. Design details are in [online-booking-upsells.md](../add-ons-and-upsells/online-booking-upsells.md).

**Screen 5: Time.** Next available slots first, then a calendar. For salons, sell drop-off windows ("Drop off 8:00-8:30, ready about 11:30"). For mobile, sell arrival windows ("Tuesday 10 am-12 pm").

**Screen 6: You.** Name, mobile, email. For mobile groomers, service address comes first, on screen 1, as a ZIP check.

**Screen 7: Policy and payment.** Two-sentence policy, a required checkbox, deposit or card on file.

**Screen 8: Confirmation.** Date, time, address and parking or arrival window, what to bring (rabies certificate), an add-to-calendar link, and the link to the full pet profile.

Everything else goes in the intake form after the slot is held: vet, vaccination upload, medical and behavior history, photo consent, emergency contact. See [new-client-intake.md](../../01-marketing/booking-funnel/new-client-intake.md) and [inquiry-and-phone-conversion](../inquiry-and-phone-conversion/_overview.md).

Checkout research supports the short form: the average e-commerce checkout has 11.3 fields, about 8 is enough for most flows, and roughly 17% of US shoppers have abandoned an order because checkout was too long or complicated ([Baymard Institute](https://baymard.com/blog/checkout-flow-average-form-fields)). The eight screens above ask for about 12 inputs, most of them taps.

## Deposits without killing conversion

Policy design and the legal limits on deposits are in [02-pet-grooming/no-shows-deposits](../../02-pet-grooming/no-shows-deposits/deposits-and-card-on-file.md). For the flow itself:

- New clients: a fixed deposit that is credited to the groom. One storefront groomer reports no-shows falling to "little to no" after adding a $30 deposit at online booking ([Groomer.io case study, 2024](https://get.groomer.io/blog/saving-hours-boosting-business-groomer-impact)); single business, vendor-published.
- Existing clients with a clean record: card on file, no deposit.
- Wording on the payment screen:

> Your $[25] deposit holds [Pet Name]'s spot and comes off the price of the groom. Move or cancel at least [24] hours before and it moves with you or is refunded. Inside [24] hours or no-show, it moves to your next visit the first time and is kept after that. If [Pet Name] is ill or hurt, call your vet first; you never lose it. [ ] I agree.

A person checks each case before keeping a deposit: was the pet ill, was the slot refilled? Do not use the kept-deposit line in Quebec.

Use the same amount and window as your [written policy](../policies-and-client-communication/policy-templates.md).

- A deposit will lose some bookers. It mostly loses the ones who would not have shown up (unsourced judgment). Watch the completion rate before and after you add it ([analytics.md](analytics.md)).

## Mobile groomers: the ZIP gate

- First screen: "Enter your ZIP to see availability." Out-of-area visitors get a waitlist form, not a dead end, so you can see demand by ZIP.
- Show only the days you are in that zone ("We are in Frisco on Tuesdays and Fridays"). This is how the booking flow builds route density; see [mobile-route-density-marketing](../mobile-route-density-marketing/_overview.md).
- Ask two logistics questions at booking: parking (driveway or street) and whether a second pet at the same address wants a slot.
- MoeGo and similar tools let you draw a service area for online booking ([MoeGo](https://www.moego.pet/blog/moego-online-booking-tips)).

## Home-based groomers

- Do not publish your street address in the flow. Give it in the confirmation message.
- Limit online booking to existing clients if the book is full, and send new visitors to a waitlist form. MoeGo documents an existing-clients-only setting ([MoeGo](https://www.moego.pet/blog/moego-online-booking-tips)); most grooming platforms have something similar (unsourced).

## Multi-location

- Location first (auto-detect, then let them change), then pet, then service.
- Show the next available slot at nearby locations when the chosen one is full.
- Keep one login across locations so the pet profile follows the client.

## Book from Google

The Book button on your Google Business Profile is a second front door to the same flow.

- Google lets you connect a booking provider through Reserve with Google or add your own booking link. Provider buttons come with performance tracking; custom links do not ([Google Business Profile Help](https://support.google.com/business/answer/7475773?hl=en)).
- MoeGo offers the Reserve with Google connection on its Growth and Ultimate plans. The profile must show a business address (this applies to mobile groomers too), the address and phone must match in both systems, the button can take up to 72 hours to appear, and you should not also paste the same booking link into the profile by hand, because a link on the same domain can stop the button from showing ([MoeGo Help Center](http://help.moego.pet/en/articles/11328064-set-up-reserve-with-google)).
- I could not confirm from public pages which other grooming platforms are Reserve with Google partners. Ask your vendor.
- If your address is hidden (many service-area and home-based profiles), add the booking link as a custom appointment link instead. See [gbp-setup-checklist.md](../google-business-profile-local-seo/gbp-setup-checklist.md) and [service-area-businesses.md](../google-business-profile-local-seo/service-area-businesses.md).

Also put the booking link in your Instagram and Facebook bio, in reminder texts only as the "change this appointment" link, and on a QR code at the door. The groomer in the Groomer.io case study used a "scan to book" code on the storefront window.

## Messages around the flow

**Request received (auto-reply, text)**

> Thanks! We have your request for [Pet Name] on [date]. [Groomer Name] will confirm by [time] today. If you have a recent photo of [Pet Name]'s coat, reply with it and we can give you a closer estimate. If your pet is hurt or unwell, please call your vet or an emergency vet now.

**Booking confirmed (text)**

> [Pet Name] is booked at [Business] for [day, date, time]. Please finish the 2-minute pet profile and upload the rabies certificate here: [link]. Tell us before the visit about any illness, injury or bite. Need to change it? [reschedule link]

**Abandoned request follow-up (next business morning, only if they gave a number and consent)**

> Hi [Owner Name], it's [Groomer Name] at [Business]. I saw you started booking for [Pet Name]. How old is [he/she], and any bites, health problems or missed vaccines? If all is clear, I have [day] at [time] or [day] at [time]. Want me to hold one? Reply STOP to opt out.

Recovery timing and more scripts are in [abandoned-booking-recovery.md](../../05-lead-conversion/general/online-booking-flow/abandoned-booking-recovery.md), and the general case for instant versus request in [request-vs-instant-booking.md](../../05-lead-conversion/general/online-booking-flow/request-vs-instant-booking.md). Text consent rules are in [reminders-email-sms-winback/compliance-pointer.md](../reminders-email-sms-winback/compliance-pointer.md).

## How a groomer makes money with this

- Add the safety check, then turn on instant booking for existing clients and for baths and nails. These carry almost no time risk and remove the most phone calls.
- Add the three-picture coat question. It is the cheapest way to stop under-booked doodle slots.
- Create a "New client first groom" service with extra time and a deposit, so new clients whose safety check is clear can book at 10 pm without a call.
- Add three priced add-ons to the flow and track the attach rate monthly.
- Connect the Google booking button or add the booking link to your profile, then check after 72 hours that it appears.
- Mobile: gate by ZIP and show zone days. Every booking then lands on a day you are already nearby.
