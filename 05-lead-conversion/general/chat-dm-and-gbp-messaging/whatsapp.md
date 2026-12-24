---
title: WhatsApp Business for local appointment businesses
domain: lead-conversion
layer: general
type: chat-dm-and-gbp-messaging
angle: whatsapp
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [./google-business-profile-messages.md, ./fundamentals.md, ./templates.md, ./unified-inbox-tools.md, ../text-and-sms-conversion/two-way-text-playbook.md, ../calling-texting-compliance/canada-casl.md, ../calling-texting-compliance/tcpa-and-consent.md, ../speed-to-lead/by-channel-targets.md]
builds_on: []
sourcing: mixed
last_updated: 2026-12-24
---

# WhatsApp Business for local appointment businesses

WhatsApp is one of the three destinations Google now allows behind the Chat button on a Business Profile, alongside text message and Facebook Messenger ([Google](https://support.google.com/business/answer/15013580)). This file covers whether a one-location business in the US or Canada should run WhatsApp at all, and how to set it up in an hour.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Who should bother

About a third of US adults (32%) say they use WhatsApp, up from 23% in 2021, in Pew Research Center's survey of 5,022 adults fielded February–June 2025; Pew notes White adults are less likely to use it than Black and Hispanic adults ([Pew](https://www.pewresearch.org/internet/2025/11/20/americans-social-media-use-2025/)). No comparable Canadian figure was retrieved for this file, so treat Canadian usage as unverified and check your own clients.

A third of adults using an app is not the same as a third wanting to book a haircut or a groom through it. In most US suburbs plain SMS reaches everyone and needs no app. WhatsApp earns its place when one of these is true:

| Signal | Why it matters |
|---|---|
| Clients already send you WhatsApp messages on a personal number | The demand exists; you are just handling it badly |
| Your neighborhood has many households from Latin America, South Asia, West Africa, Brazil, Europe or the Middle East | WhatsApp is the default messenger in those regions (general knowledge, unsourced) |
| Many clients carry non-US numbers (students, expats, snowbirds, border towns) | SMS to and from foreign numbers is unreliable and costs them money |
| You serve clients in Spanish or another language | People tend to message in their first language on the app their family uses |
| Clients send a lot of photos and video | WhatsApp carries media more reliably than SMS/MMS between iPhone and Android (unsourced estimate) |

If none apply, skip it: point the Google Chat button at your text number and put the effort into [SMS](../text-and-sms-conversion/two-way-text-playbook.md). Do not open an inbox you will not watch ([mistakes](./mistakes.md)).

A quick test costs nothing: for two weeks ask every new client "Do you prefer text or WhatsApp?" and tally. If under one in ten says WhatsApp (unsourced rule of thumb), do not add the channel.

## Two products with the same name

| | WhatsApp Business app | WhatsApp Business Platform (API) |
|---|---|---|
| What it is | A phone app, separate from personal WhatsApp | A programming interface used through a software vendor (CRM, inbox tool, booking system) |
| Cost | No price is listed on WhatsApp's features page; the app itself is free to download (general knowledge) | Meta charges per delivered template message, by category and by the recipient's country code, since July 1, 2025 ([Meta](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing.md)); the vendor adds its own fee |
| Right for | One location, one to a few people answering | Chains, or shops that want WhatsApp inside a shared inbox with automation |

A single salon needs the app. The Platform only matters if your booking or inbox software offers WhatsApp as a channel, in which case the vendor handles it.

## What the app gives you

From WhatsApp's own feature list ([WhatsApp Business](https://www.whatsappbusiness.com/products/business-app-features/)):

- **Business profile**: logo, description, hours, website.
- **Greeting message**: sent automatically to someone who starts a conversation.
- **Away message**: automatic reply outside business hours.
- **Quick replies**: saved answers you insert with a shortcut.
- **Labels**: tags for sorting chats (for example New lead, Quoted, Booked).
- **Catalog**: a list of services with prices and photos, shareable as a link.
- **Short link and QR code**: free entry points customers tap or scan to open a chat with you.
- **Linked devices**: up to 10 devices and agents on one account, listed as part of the paid Meta Verified subscription; the page gives no price.

## Setup in one hour

1. **Pick the number.** Use the business number, never a personal one. A number can be registered on only one WhatsApp account at a time, and landlines can usually be verified by a voice call instead of a text (general knowledge; confirm in the app).
2. **Install WhatsApp Business** on the phone or tablet that lives at the front desk.
3. **Fill in the profile**: name exactly as on Google, hours, address or service area (home-based: area only), website, booking link.
4. **Set hours and turn on the away message** (wording below).
5. **Turn on the greeting message.**
6. **Create five quick replies** (below).
7. **Create labels**: New lead, Waiting on client, Quoted, Booked, Not a fit.
8. **Build the link.** WhatsApp's format is `https://wa.me/` plus the full international number with no plus sign, zeros, brackets or dashes, for example `https://wa.me/15550100123`; add `?text=` and a URL-encoded sentence to prefill the customer's first message ([WhatsApp](https://faq.whatsapp.com/5913398998672934)). A prefilled line such as "Hi, I'd like to book an appointment" tells you the source and gets the customer past the blank box.
9. **Add it to Google** in the profile's Chat field; steps and limits are in [google-business-profile-messages](./google-business-profile-messages.md).
10. **Put the same link** in the Instagram bio, website contact page and a QR code at the desk.
11. **Assign an owner and sweep times**, the same ones used for every other inbox ([unified-inbox-tools](./unified-inbox-tools.md)).

## Copy-paste wording

**Greeting**

> Hi, thanks for messaging [Business]! Tell us your name, what you'd like booked, and a day that suits you, and a person will reply shortly. We answer messages [8am–6pm Mon–Sat]. If your pet is hurt or unwell, call your vet or [emergency clinic] now.

**Away**

> Thanks for your message. We're closed right now and back at [8am tomorrow]. Leave your name and what you need and we'll reply first thing. To ask for a visit, tell us your pet's age, vaccines, any health problems and any bites. If your pet is hurt or unwell, call your vet or [emergency clinic] now.

**Quick replies** (the shortcut is what you type after `/`). For a new pet, ask about bites, health, age and vaccines before you send `/times` or `/full`.

| Shortcut | Text |
|---|---|
| `/new` | Welcome! To give you an accurate price I need three things: [1], [2], [3]. A photo helps too. If your pet is hurt or unwell, please call your vet now. |
| `/times` | I have [day time] or [day time]. Which works better? Any change in health, or any bite, since we last spoke? We'll confirm once you reply. |
| `/price` | For [service] it's usually [$X–$Y] depending on [factor]. I can confirm exactly when I know [detail]. If your pet is hurt or unwell, please call your vet now. |
| `/confirm` | You're booked: [service], [day] at [time], [address]. Any health change or bite since we last spoke? If not, reply C to confirm. We'll send a reminder the day before. |
| `/full` | We're booked until [date]. I can offer [first opening], or message you when something sooner opens if you reply YES. Which do you prefer? Any change in health, or any bite, since we last spoke? If your pet is unwell, please call your vet instead. We'll confirm once you reply. |

The conversation itself follows the same method as SMS: fast first reply, three questions, a price with two times, written confirmation ([two-way-text-playbook](../text-and-sms-conversion/two-way-text-playbook.md)). Channel-neutral first replies are in [templates](./templates.md).

## "Templates" on the Platform, and why US marketing blasts do not work

On the API side a "template" is a pre-approved message a business may send outside the customer-service window. Meta's rules as published ([Meta](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing.md)):

- A customer's message opens a 24-hour window in which you may reply freely; each new message from them resets it.
- Outside the window only approved templates can be sent, each charged by category (marketing, utility, authentication).
- Customers must have opted in.
- The US and Canada share one "North America" rate region. Rates are in Meta's rate card, not on the page; third-party rate quotes conflicted, so none is given here.

One US-specific limit: Meta stopped delivering **marketing** templates to US (+1) numbers on April 1, 2025, and gave no date for resuming, according to Twilio's notice to its customers ([Twilio](https://twilio.com/en-us/changelog/whatsapp-marketing-messages-to-u-s--numbers-no-longer-supported)). Meta's documentation still says marketing templates are not delivered to US numbers ([Meta](https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/marketing-templates/per-user-limits/)), so do not plan any WhatsApp promotion to US clients.

For a local shop the practical reading: use WhatsApp to **answer** people who message you and to send confirmations and reminders inside an open conversation. Do promotions and reactivation by SMS or email, with proper consent ([tcpa-and-consent](../calling-texting-compliance/tcpa-and-consent.md); Canada: [canada-casl](../calling-texting-compliance/canada-casl.md)). This is not legal advice.

## Mistakes specific to WhatsApp

- **Running it on the owner's personal phone.** Leads arrive between family chats and vanish on days off.
- **Listing it everywhere, checking it weekly.** WhatsApp shows senders when a message was delivered and read; a read message with no reply is worse than no channel.
- **Leaving the greeting as the only reply.** An automatic greeting is an acknowledgment, not a response ([speed-to-lead fundamentals](../speed-to-lead/fundamentals.md)).
- **Not logging the lead.** A WhatsApp chat is not a client record. Copy name, number and source into the tracker ([minimum-viable-tracker](../lead-tracking-crm-pipeline/minimum-viable-tracker.md)).

## Worked math

A salon in a neighborhood where a quarter of new inquiries prefer WhatsApp (assumption). 40 new leads a month, so 10 would rather use WhatsApp. Without the channel, assume 4 of those 10 text or call anyway and 6 go to a competitor who answers on WhatsApp (unsourced estimate). With the channel, at a 50% booking rate on message leads (unsourced estimate), 6 recovered conversations give 3 extra first appointments a month. At $322 of first-year revenue per booked new client ([standard assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md)), that is about $966 a month in sales (about $405 after direct costs), of which about $224 is first visits after no-shows. Cost: one hour of setup and one more inbox in the sweep. If the tally shows one WhatsApp lead a month, the same hour is better spent elsewhere.

## How a groomer makes money with this

1. Ask "text or WhatsApp?" on every new-client call for two weeks. Add the channel only if roughly one in ten or more say WhatsApp, or clients already message your personal account.
2. Install WhatsApp Business on the shop phone, set the greeting, away message and the five quick replies above.
3. Paste a `wa.me` link with a prefilled "I'd like to book a groom" message into the Google Business Profile Chat field, the Instagram bio and a desk QR code.
4. Ask for a photo of the dog in the first reply; WhatsApp is the easiest channel for that. Ask about bites, health, age and vaccines before you send `/times`. Grooming specifics: [photo-based-quoting](../../pet-industry-specifics/photo-based-quoting/_overview.md).
5. Keep promotions on SMS and email, to people who agreed to them. Use WhatsApp to answer, quote, book and confirm.
