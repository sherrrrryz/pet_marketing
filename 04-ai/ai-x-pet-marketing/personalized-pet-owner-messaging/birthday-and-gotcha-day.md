---
title: Birthday and gotcha-day messages for grooming clients
domain: ai
type: personalized-pet-owner-messaging
angle: birthday-and-gotcha-day
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, pet-profile-data-model.md, tone-for-pet-parents.md, prompts-and-templates.md, revenue-impact.md, ../ai-loyalty-referral-and-community/_overview.md, ../ai-pet-photo-and-video-content/_overview.md, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../../01-marketing/email-sms-marketing/core-automated-flows.md, ../../../03-pet-marketing/grooming-offers/, ../../../02-pet-grooming/add-ons-upsells/add-on-catalog-with-margins.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Birthday and gotcha-day messages

A birthday message is the easiest personalized trigger to run: one date field, one template, sent forever. It is also the one most often done badly (a generic "Happy birthday! 10% off" with an expiry in three days). This file covers what to send, when, with which offer, and what it is worth.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Is there real demand?

- About half of US pet owners buy their pet a birthday gift: 50% in a Circana survey from October 2023 ([Circana](https://www.circana.com/post/tis-the-season-for-pet-gifts)).
- YouGov found nearly half of dog owners have celebrated a dog's birthday or adoption day, with far fewer cat owners doing so, and only about 10% of dog owners throwing a party ([YouGov](https://yougov.com/en-us/articles/51499-most-dog-and-cat-owners-say-their-pets-know-them-well)).
- A UK Moonpig survey put the share celebrating birthdays or gotcha days at 64% ([PetsRadar](https://www.petsradar.com/owners-corner/uk-pet-parents-spend-billions-pet-birthdays-each-year)). UK only, and from a card retailer.

So plan for roughly half your dog clients caring a lot and the rest being mildly pleased. Cat clients respond less.

On the marketing side, the best-known data is old. A 2010 Experian CheetahMail study found birthday emails opened at 56.2% against 16.8% for bulk mailings to the same people, and earned $0.51 per email against $0.20 ([MarketingProfs](https://www.marketingprofs.com/charts/2010/3751/birthday-anniversary-emails-generate-more-revenue)). A widely repeated later claim that birthday emails get 481% higher transaction rates is also attributed to Experian, but only secondary accounts turned up in research ([Remarkety](https://www.remarkety.com/blog/happy-birthday-coupons-guide-for-ecommerce-2020/)), so treat it as unverified. Both are retail e-commerce, not services. The direction is reliable; the size is not.

## Birthday versus gotcha day

| Situation | Send | Wording |
|---|---|---|
| Exact birthday known | Birthday | "Happy 4th birthday, Luna!" |
| Month known, day not | Birthday month | "It's Luna's birthday month" |
| Rescue, birth date a guess | Gotcha day | "Three years ago this week Luna came home" |
| Both known | Pick one, by default the gotcha day for rescues | Never send both with offers |
| Neither known | First-groom anniversary | "One year since Luna's first spa day with us" |
| Senior pet (see age rule in the data model) | Birthday, softer | No "getting old" jokes, no age if 13+ |
| Pet status deceased | Nothing, ever | Suppressed at the list level |

The first-groom anniversary is the fallback that makes the program reach 100% of active pets, since the visit date is always on file.

## The sequence

Two touches in any month, because the household cap is two marketing messages a month: if you plan to send the follow-up, skip the day-of greeting. Before every touch, check opt-out and deceased flags again; a STOP ends all the later ones. The day-of greeting carries no offer and reads as a courtesy, but it still requires marketing opt-in if sent by text because the sequence as a whole promotes a service.

| When | Channel | Content | Offer |
|---|---|---|---|
| 14 days before | Email, or text if that is the only channel | "Luna's birthday is coming. Want her looking her best for it?" plus an offer to send open times with her usual groomer | The gift (below), valid 30 days either side |
| Day of | Text | Greeting, a photo from her last groom if photo consent is on file | None |
| 10 days after, only if not booked, not already on the calendar, and no day-of greeting was sent | Text or email | "Luna's birthday treat is still waiting" | Same gift, final reminder |

Skip the first and third touch if the pet already has an appointment within the window. Tell the owner about the gift at check-in instead. Keep the appointment reminder free of offers: adding one turns it into a marketing text.

## Choosing the gift

Secondary summaries of Experian's birthday-email research report two findings worth borrowing: offers with a minimum spend performed worse than offers without one, and dollars-off beat percent-off on revenue per email (the original report was not located; unverified). For a groomer, a free low-cost add-on beats both, because it costs a few dollars, feels like a present, and introduces a paid add-on.

| Gift | Your cost (unsourced estimates) | Menu value | Notes |
|---|---|---|---|
| Blueberry facial or similar | $1 to $2 product, 3 minutes | $10 to $15 | Best default. Many dogs then keep it as a paid add-on |
| Birthday bandana + photo | $1 to $3 | $8 | Produces a shareable photo; ask to tag the shop |
| Teeth brushing or paw balm | $1, 3 minutes | $10 to $12 | Good for seniors |
| $10 off a full groom | $10 | $10 | Simple, but it is a discount, not a gift |
| "Birthday package" upsell (facial + bandana + treat + photo) at $20 | $5 | $20 | Offer as the paid upgrade alongside one free item |
| Free nail trim walk-in | $0 product, 10 minutes | $15 to $20 | Fills slow weekday gaps; mobile groomers should skip it |

Add-on costs and margins: [add-on-catalog-with-margins.md](../../../02-pet-grooming/add-ons-upsells/add-on-catalog-with-margins.md).

Rules: no minimum spend, a 60-day window centred on the date, one gift per pet per year, redeemable only with a groom (except the nail walk-in). Check the pet's allergy and skin notes, and ask the owner, before any treat or new product.

## Scripts

Merge fields are in double braces. Each text stays under 300 characters. Put your business name and "Reply STOP to opt out" in every marketing text, and send 10 am to 7 pm, Monday to Saturday: a Sunday or holiday birthday gets its text the day before or after. Marketing emails need your postal address and an unsubscribe link ([email rules](../../risks-and-compliance/email-rules-can-spam.md)).

**14 days before (text):**
> Hi {{owner_first}}, it's {{groomer}} at Wag & Co. {{pet_name}} turns {{age}} on {{birthday_short}}! The birthday treat is a blueberry facial on us with the next groom. Reply YES, and any health change or bite since last time, and I'll send open times. Reply STOP to opt out.

**Day of (text, no offer):**
> Happy birthday, {{pet_name}}! Here's to another year of zoomies. Everyone at Wag & Co sends ear scratches. Reply STOP to opt out.

**Gotcha day (text):**
> {{years_home}} years ago this week {{pet_name}} picked you. Happy gotcha day from all of us at Wag & Co! There's a free paw-balm treatment waiting at the next groom. Reply STOP to opt out.

**Senior (email body):**
> Wag & Co here. {{pet_name}} is {{age}} this month, and still a favorite on {{groomer}}'s table. For the birthday groom we'll add a warm paw soak and take things at {{pet_name}}'s pace, on us. Morning slots are quietest; reply with any health change or bite since last time, and I'll send you two. Wag & Co | [POSTAL ADDRESS] | [UNSUBSCRIBE LINK]

**First-groom anniversary (text):**
> Wag & Co here. One year ago {{pet_name}} came in for a first groom with {{groomer}}. {{visits_12mo}} spa days later, we're glad you're both part of the family. A little thank-you is on the house at the next visit. Reply STOP to opt out.

**Follow-up, not booked (text):**
> Wag & Co here. {{pet_name}}'s birthday facial is still on us through {{expiry_short}}. {{groomer}} has openings next week if you'd like one. Reply STOP to opt out.

## Using AI well here

- **Variants, not one-offs.** Ask the model for eight versions of each script by coat group and life stage, approve them once, and rotate. Prompt in [prompts-and-templates.md](prompts-and-templates.md).
- **Age wording.** Have the automation compute age and pick the template: under 1 ("first birthday!"), 1 to 7, senior. Do not let the model do date arithmetic; LLMs get it wrong often enough to embarrass you.
- **Photo.** A real photo from the last groom beats any AI-generated birthday image. If you add AI art (party hat, confetti), say it is a bit of fun. See [ai-pet-photo-and-video-content](../ai-pet-photo-and-video-content/_overview.md).
- **Multi-pet households.** Mention the sibling: "Tell Max his turn is in August."

## Setup

1. Check whether your grooming software has a pet-birthday automation. MoeGo includes a pet birthday auto-message on Ultimate, its top plan ([MoeGo deep dive](../../ai-x-pet-grooming/grooming-software-ai-features/moego-deep-dive.md)); Gingr lists pet birthday tracking ([Capterra](https://www.capterra.com/p/136469/Gingr/), site refused our check). Whether a given plan can send 14 days ahead or attach an offer needs checking with the vendor.
2. If it only sends on the day, use it for the day-of greeting and run the 14-day-before message from a monthly list: on the 15th, or the next allowed day, list pets with birthdays next month. Before every send, remove deceased and inactive pets, anyone without marketing opt-in, and every number that has opted out.
3. If there is no automation, the monthly batch from a spreadsheet takes 15 minutes. Workflow patterns: [no-code-workflows](../../no-code-workflows/setup-and-tools.md).
4. Track redemptions with one add-on code ("BDAY") at checkout.

## Worked math

Assumptions are unsourced estimates. Change them to your own numbers.

**3-groomer salon, 900 active pets, $78 average ticket.** Birthday or anniversary date for all 900 after fallback, 85% with marketing consent: 765 pets a year, about 64 sequences a month. About one in four uses the free gift (16 a month).

| Outcome | Rate | Per month | Value each | Monthly |
|---|---|---|---|---|
| Adds a visit over the year (a visit only moved earlier does not count) | 5% | 3.2 | $78 | $250 |
| Already coming, buys the $20 birthday package | 8% | 5.1 | $20 | $102 |
| Gift recipients who keep the facial as a paid add-on ($12, 6 visits a year, counted over 12 months) | 15% of about 16 gifts a month | 2.4 new buyers | $72 a year | $173 |
| Gift cost | 16 gifts | | -$2 | -$32 |
| **Net sales** | | | | **about $490 a month, $5,900 a year** |

After groomer pay, supplies (including about $5 a package) and card fees a commission salon keeps about $190 a month, or $2,300 a year. If half the added visits were only moved earlier, sales drop by about $1,500 a year. Added visits need open slots.

**Mobile van, 220 active pets, $110 a groom.** 16 sequences a month, same rates: about 0.8 extra grooms ($88), 1.3 packages ($26), add-on carry-over ($45), less gifts: roughly $150 a month in sales, about $130 kept. A mobile groomer with a full book should drop the "extra visit" goal and use the birthday touch purely for retention and the package upsell.

## How a groomer makes money with this

- If your software plan includes a day-of birthday message, turn it on after checking that it skips deceased pets, clients without marketing consent and anyone who opted out. If it does not, use the monthly list; do not upgrade a plan for this alone.
- Add the first-groom anniversary as the fallback so every active pet gets one celebration a year.
- Make the gift a low-cost add-on you want the client to keep buying, with no minimum spend.
- Offer a $20 birthday package at check-in during the birthday month; the front desk says "It's Luna's birthday month. Want the birthday package today?"
- Ask for the tagged photo. A birthday bandana picture is free local reach.
- Send marketing texts only to clients with written opt-in on file: [tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).
