---
title: Booking, pre-visit, mid-groom and checkout upsells with AI
domain: ai
type: ai-upsell-and-add-on-recommendations
angle: checkout-and-booking-upsells
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: upsell
related: [_overview.md, recommendation-rules-by-breed-and-coat.md, scripts.md, tools-and-vendors.md, metrics-and-revenue-impact.md, ../../ai-x-pet-grooming/grooming-software-ai-features/_overview.md, ../../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md, ../../ai-x-marketing/ai-lead-capture-chat-and-dm/_overview.md, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../../03-pet-marketing/add-ons-and-upsells/online-booking-upsells.md, ../../../02-pet-grooming/add-ons-upsells/check-in-upsell-scripts.md, ../../../01-marketing/upsell-cross-sell-average-ticket/point-of-sale-scripts.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Booking, pre-visit, mid-groom and checkout upsells with AI

There are six moments in a grooming visit when an add-on can be offered. AI helps at each one in a different way, and at two of them it does very little. This file maps the moments, says what to automate, and gives the dollar math.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The six touchpoints

| # | Moment | Who makes the offer | What AI does | Expected yield |
|---|---|---|---|---|
| 1 | Online booking | Your booking page | Nothing clever in most grooming software: you configure which add-ons show for which service. A model helps you write the menu and descriptions | Low to medium, but zero labor |
| 2 | Phone, chat or DM booking | Human, AI receptionist or chat agent | The agent reads the pet's record and offers one add-on before confirming | Medium |
| 3 | Pre-visit text (24-72 hours before) | Automated text | Picks the offer per pet from your rules and writes the message | Highest per message |
| 4 | Check-in | Groomer or front desk | Prints or displays a one-line "offer card" per appointment so staff do not have to remember | Medium to high; depends on staff |
| 5 | Mid-groom approval text | Groomer, by text with a photo | Drafts the message from a two-word note ("nails long", "ears dirty") | High on needs found on the table |
| 6 | Checkout and post-visit | Front desk, then automated text | Rebooking, plan or package offer, home-care product | Covered in [membership-and-package-design.md](membership-and-package-design.md) and [retail-recommendations.md](retail-recommendations.md) |

## 1. Online booking

What the software does today, from vendor pages (features as of Dec 2026; check your plan):

- **MoeGo:** add-ons are configured in online booking settings and can be tied to specific services so a client only sees add-ons that match the service picked ([MoeGo blog](https://www.moego.pet/blog/upsell-with-add-ons)). Clients can also add services or add-ons to an existing appointment through the booking portal ([MoeGo changelog, July 2025](https://www.moego.pet/changelog/moego-for-boarding-daycare-july-2025)).
- **Square Appointments:** add-ons in the online booking flow shipped in August 2026; they are set up as item modifiers with their own price and duration, optional or required ([Square release notes](https://squareup.com/us/en/release-notes/release-notes-august-13th); [Square help](https://squareup.com/help/us/en/article/8677-set-up-booking-add-ons-for-square-appointments)).
- **Gingr:** pet parents can select add-ons and request extra services in self-service booking ([Gingr](https://www.gingrapp.com/solutions/maximize-revenue)).

I found no grooming platform that documents AI choosing which add-on to show a given pet. The matching is by service, not by breed or history. So do the matching yourself with structure:

- Create service variants by coat ("Bath, double coat" / "Full groom, curly coat") and attach only the relevant add-ons to each. A Husky owner sees de-shed and nail grind; a doodle owner sees conditioning and the maintenance plan.
- Show three add-ons at most. Order them: most-bought first.
- Give each add-on an outcome description of 12 words or fewer. Prompt: "Rewrite these add-on descriptions as one benefit sentence each, max 12 words, no health claims, plain language: ...".
- Set a real duration on each add-on so the calendar blocks the time. A de-shed that adds 20 minutes with no time blocked costs you more than it earns.
- Never pre-select an add-on. The client must tick it. Pre-checked extras produce checkout disputes and are the kind of unchosen add-on charge regulators object to; see [mistakes-and-failure-modes.md](mistakes-and-failure-modes.md).

Outside grooming, one salon-software vendor reports an average of $872 a month per location from online add-ons ([Zenoti](https://www.zenoti.com/thecheckin/salon-upselling-strategies), vendor data, beauty industry). The ceiling is your online booking share: the same vendor's benchmark puts the median salon at 26% of bookings online and the 90th percentile at 61% ([Zenoti](https://www.zenoti.com/thecheckin/salon-medspa-booking-flow-revenue)). If most of your book is standing appointments and phone calls, touchpoint 3 matters more than touchpoint 1.

## 2. Phone, chat and DM booking

If an AI receptionist or chat agent books for you, give it an upsell instruction with limits. Add this to its knowledge base:

```
Before you give any time: if the pet is hurt or ill, say "please call your vet now", give no time and pass the call to a person. If there are mats round a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots, say "please have a vet see this first", give no time and tell [OWNER]. Ask a new client about bites, health, age, vaccines and mats. Ask an existing client "Any change in health, or any bite, since last time?" Any worrying or missing answer goes to a person, with no time.
If all is clear, then after the caller agrees to a date and time, and before you confirm, offer ONE add-on:
- Double-coated breeds (list): de-shed treatment, $__ to $__ by size.
- Curly or doodle coats: conditioning treatment, $__.
- All others: nail grind, $__.
Say it once, in one sentence, with the price. If the caller says no or hesitates, say "No problem" and confirm the booking. Never offer an add-on to a caller who asked about price first and sounded unsure. Never describe an add-on as medically necessary. If the caller mentions a sore, lump, injury or illness, offer nothing, say "please call your vet now" and pass the call to a person at once. Do not confirm the booking.
```

Vendor specifics for phone agents live in [ai-receptionist-and-phone](../../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md); text agents in [ai-lead-capture-chat-and-dm](../../ai-x-marketing/ai-lead-capture-chat-and-dm/_overview.md).

## 3. The pre-visit text (the highest-payoff touchpoint)

Send it about 48 hours before the appointment, as its own text and never inside the reminder: the reminder goes to everyone, the offer only to clients who agreed to marketing texts. Check for opt-outs, deceased pets and open complaints just before each send. Send between 10 am and 7 pm, Monday to Saturday, never on a legal holiday. One pet, one offer, one price, reply Y to add.

> Hi Dana, it's [Business]. Koda is booked Thursday 10am. It's coat-blow season for Huskies. Want us to add the de-shed treatment ($28, about 20 extra minutes)? Reply Y and it's on the ticket. Reply STOP to opt out.

How to build it without special software: once a week, export next week's appointments, run the rules prompt from [recommendation-rules-by-breed-and-coat.md](recommendation-rules-by-breed-and-coat.md), send the offers from your software's marketing or two-way text tool, and add accepted add-ons to the appointment by hand. That is 20 to 30 minutes a week for a 450-appointment salon. An automation version (Zapier or Make reading the export and drafting texts for approval) belongs in [no-code-workflows](../../no-code-workflows/_overview.md).

Consent: a text that offers a paid extra is marketing, not a pure appointment reminder. Send it only to clients with marketing-text consent and include an opt-out. Details: [tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).

## 4. Check-in offer card

Staff forget, or dislike selling. A printed or on-screen daily sheet removes both problems:

| Time | Pet | Offer | Price | Line to say |
|---|---|---|---|---|
| 9:00 | Koda (Husky) | De-shed | $28 | "He's blowing coat. Want the de-shed like last April?" |
| 9:30 | Milo (doodle) | Week-4 bath and tidy | $60 | "He's had mats two visits running. Can I book a bath and tidy at four weeks?" |
| 10:00 | Bella (Shih Tzu) | none | | |

Generate it each morning from the same rules output. The model writes the line; the groomer says it in their own words. If the pre-visit text was already accepted or declined, the card says so, and staff do not ask again.

## 5. Mid-groom approval text

This is the most trusted upsell because it is based on what the groomer found. The groomer types three words; the model (or a saved template) turns it into a clear approval request with a photo.

> Hi Dana, it's Jess at [Business] with Koda. His nails are long enough to click on the floor. I can grind them smooth today for $12, no extra time. OK to add? (Y/N)

Rules: only offer what can be finished inside the booked slot; send by a fixed cutoff (for example 45 minutes before pickup); no reply means no. The text still offers a paid extra, so get agreement first: add a line to your intake form ("You may text me during the visit to approve extra services"), and phone anyone who has not ticked it. Keep the wording factual and never invent urgency.

## Dollar math

Assumptions: 3-groomer salon, about $35,000 a month, about 450 appointments, average ticket about $78. Current attach rate 12% at an average add-on price of $13 = 54 add-ons, $702 a month. 70% of clients have marketing-text consent. All acceptance rates below are unsourced planning estimates.

| Touchpoint | Reach | Acceptance | Extra add-ons a month | At $14 average |
|---|---|---|---|---|
| Online booking add-on step | 90 online bookings | 10% | 9 | $126 |
| Pre-visit text | 315 opted-in appointments, 230 with an offer | 15% | 35 | $490 |
| Check-in card (those not already accepted) | 300 | 8% | 24 | $336 |
| Mid-groom text | 60 needs found | 40% | 24 | $336 |
| **Total new** | | | **92** | **$1,288 a month** |

That moves the attach rate from 12% to about 32% and adds roughly $15,500 a year in sales, about $7,700 kept after commission and product, with about two hours a week of owner or front-desk time. Capacity check: if a third of the 92 add-ons take 15 to 20 minutes (de-shed, conditioning), that is about 9 hours a month of table time. Block it in the calendar or the gain turns into late pickups.

Mobile van (about 130 grooms a month at $110): pre-visit text and mid-groom text only. If attach goes from 10% to 30% at $15, that is 26 extra add-ons and $390 a month in sales, about $350 kept. Offer only add-ons that fit the route: see [by-business-type.md](by-business-type.md).

## What not to automate

- **Matting and de-mat fees.** These are a condition surcharge that needs a conversation, not an upsell.
- **Anything health-adjacent** (skin, ears, lumps). The groomer tells the owner and suggests a vet. See [pet-health-and-skin-detection](../../ai-x-pet-grooming/pet-health-and-skin-detection/_overview.md).
- **The fourth message.** Reminder, offer, mid-groom text and a review request are already four touches around one visit. Do not add a fifth.

## How a groomer makes money with this

- This week: attach add-ons to coat-specific services in your booking page, three per service, each with a price, a duration and a 12-word benefit. Nothing pre-checked.
- Next week: start the 48-hour pre-visit text for opted-in clients, one offer per pet from your rules. Track replies in a simple tally.
- Print the daily offer card. It costs nothing and fixes "we forgot to ask".
- Give every groomer a mid-groom text template and a cutoff time, for clients who agreed at intake to be texted about extras; phone the rest. Pay attention to which groomer sends them; it is usually where the attach-rate gap between staff comes from.
- Re-run the math above with your own counts after four weeks and drop any touchpoint that yields less than its labor.
