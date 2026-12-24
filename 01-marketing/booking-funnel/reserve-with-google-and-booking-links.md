---
title: Reserve with Google and Booking Links
domain: marketing
type: booking-funnel
angle: reserve-with-google-and-booking-links
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [./online-booking-ux.md, ./deposits-and-card-on-file.md, ./funnel-map-and-leak-audit.md, ./tools-and-vendors.md, ../local-seo-google-business-profile/gbp-setup-checklist.md, ../local-listings-marketplaces-directories/apple-bing-facebook-listings.md, ../marketing-analytics-attribution/utm-conventions.md, ../../05-lead-conversion/pet-industry-specifics/grooming-software-lead-capture/reserve-with-google-for-groomers.md, ../../05-lead-conversion/general/website-and-landing-page-conversion/google-business-profile-booking-and-call-buttons.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Reserve with Google and Booking Links

Every public profile should lead to the same calendar in one tap. This file covers what to put where, whether groomers can use Google's own booking button, and how to tell which link works. Setup steps, vendor by vendor, and the screening text are in [Reserve with Google for groomers](../../05-lead-conversion/pet-industry-specifics/grooming-software-lead-capture/reserve-with-google-for-groomers.md). Pages were read on 2026-12-24 and change often.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Can a groomer use Google's button?

Yes in principle; in practice it depends on your software.

- Google's policy for its appointment **redirect** button names "Pet Groomer" as a supported category. It also requires the address to be where the work is done and rules out booth renters ([Google Actions Center](https://developers.google.com/actions-center/verticals/appointments/redirect/policies/platform-policies?hl=en)). The page's terms carry a 2021 date, so treat it as a guide.
- You cannot apply to Google directly for this button. It comes through a booking provider, may take up to a week to show, and the provider may charge for bookings ([Google help](https://support.google.com/business/answer/7475773)).
- Google decides each profile's eligibility. No page I read promises it to any groomer.

| Your software | What the vendor or Google says | What the client sees |
|---|---|---|
| **MoeGo** Growth or Ultimate | Supported for grooming; the address must be visible on Google, **including for mobile groomers**; up to 72 hours to appear ([MoeGo](http://help.moego.pet/en/articles/11328064-set-up-reserve-with-google)) | A button that opens your own booking page, so your card and intake rules still apply |
| **Square Appointments**, any plan | Supported subject to Google's business-type limits; one service per booking, accepted automatically; booth and room renters excluded ([Square](https://squareup.com/help/us/en/article/6567-reserve-with-google)) | Books inside Google. **No prepayment and no no-show protection** |
| **Booksy** | Auto-confirm must be on; services that need a card to book are left out. Pet businesses are not mentioned ([Booksy](https://biz.booksy.com/blog/reserve-with-google-faq-everything-you-need-to-know-about-bookings-with-google-and-booksy)) | Ask support first |
| **Gingr, DaySmart Pet, Pawfinity, Vagaro** | Not on [Google's partner page](https://www.google.com/maps/reserve/partners) as read; MoeGo is not named there either, although it documents the feature | Use your own link, and ask the vendor |

## Button or plain link?

Any business can add its own booking link. Google allows up to ten per category and lets you mark one as preferred ([Google help](https://support.google.com/business/answer/6218037?hl=en)).

| Your situation | Use |
|---|---|
| You rely on deposits, a card on file or breed-based slot lengths | Your own link, or a button that opens your page |
| Mobile or home-based, address hidden | Your own link. Do not publish a home address to get a button |
| Open slots, simple services, someone to text each new booker within the hour | Still your own link or a button that opens your page. A button that books inside Google skips the bite, health, age and vaccine questions, so do not use it for grooming |
| MoeGo button switched on | Remove the hand-pasted MoeGo link; MoeGo says it can block the button |

Check the Booking section for providers you did not add. Google says partners can place links on a profile automatically, and you can switch them off.

## The link map

Give each place its own tagged version of the same address ([utm-conventions](../marketing-analytics-attribution/utm-conventions.md)).

| Place | What to set | Example tag |
|---|---|---|
| Google profile | Preferred booking link, or provider button | `utm_source=google&utm_medium=organic&utm_campaign=gbp-booking` |
| Instagram | One action button at a time. Square connects as a "Book Now" partner ([Square](https://squareup.com/help/us/en/article/7389-receive-appointment-bookings-through-instagram-and-facebook)); without a partner, put the link in the bio | `utm_source=instagram&utm_medium=social` |
| Facebook Page | "Book now" button through your booking tool, or a link in the Page details | `utm_source=facebook&utm_medium=social` |
| Apple Maps | Booking action in Apple Business ([setup, and the hidden-address problem](../local-listings-marketplaces-directories/apple-bing-facebook-listings.md)) | `utm_source=apple&utm_medium=listing` |
| Yelp and Nextdoor | Booking or website field | `utm_source=yelp&utm_medium=listing` |
| Website | "Book" in the header of every page | none; tags on your own site overwrite the real source |
| Missed-call text, voicemail, van and desk QR codes | A short address that redirects to the booking page | `utm_source=van&utm_medium=qr` |

**Own the address.** Use something like yoursalon.com/book that forwards to the software. If you change software you edit one redirect, and the printed van still works.

**Land on step one.** Not the homepage, and not a marketplace page that also shows competitors.

## Measure it

Google reports performance for provider bookings but **not for custom links** ([Google help](https://support.google.com/business/answer/7475773)), so your tags are the only record. Each month compare, per link: taps, bookings, first visits kept. If many tap and few book, fix the [booking flow](./online-booking-ux.md), not the link.

## Monthly ten-minute check

- [ ] On a phone not signed in as you, search your business name and tap Book.
- [ ] Confirm the first screen asks for the pet and offers a real opening.
- [ ] Repeat from Instagram, Facebook, Apple Maps, Yelp and the QR code.
- [ ] Remove links to old software.
- [ ] Book a fake doodle and note which questions were skipped. Cancel it. If bites, health, age or vaccines were skipped, switch that link off until fixed.

## Worked example (hypothetical)

A salon with open slots adds a tagged Google link. Twelve people a month tap it and five book. Three say they would have phoned anyway, so two bookings are new. Year-one revenue is 2 x $322 = $644 per month's bookers; owner contribution at 42% is about $270 ([standard assumptions](../../05-lead-conversion/general/funnel-metrics-and-benchmarks/standard-assumptions.md)). For a free link and an hour's work that is good. The same two clients are worth little if you have nowhere to put them.

## How a groomer makes money with this

- **Tonight:** open your Google profile on a phone. If there is no way to book, add your own link and mark it preferred.
- **Protect your rules:** do not switch on a button that books inside Google. It skips your safety questions as well as your deposit.
- **Put one address you own on everything printed.** Reprinting a van because you changed software costs far more than a redirect.
- **Tag every link and ask "how did you find us?"** After 90 days, spend time on the two places that bring kept visits.
