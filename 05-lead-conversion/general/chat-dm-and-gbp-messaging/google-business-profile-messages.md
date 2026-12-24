---
title: Google Business Profile Messaging — What Was Removed, What Exists Now, How to Set It Up
domain: lead-conversion
layer: general
type: chat-dm-and-gbp-messaging
angle: google-business-profile-messages
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [./fundamentals.md, ./templates.md, ../text-and-sms-conversion/two-way-text-playbook.md, ../text-and-sms-conversion/tools-and-vendors.md, ../missed-calls-and-after-hours/missed-call-text-back.md, ../lead-tracking-crm-pipeline/lead-source-attribution.md, ../../../01-marketing/local-seo-google-business-profile/_overview.md, ../../../01-marketing/local-seo-google-business-profile/gbp-setup-checklist.md]
builds_on: []
sourcing: web-researched
last_updated: 2026-12-24
---

# Google Business Profile Messaging — What Was Removed, What Exists Now, How to Set It Up

Advice about "turning on Google messaging" written before mid-2024 is obsolete. This file states the situation as of December 2026, with dates, so it can be re-checked.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Timeline

| Date | What happened | Source |
|---|---|---|
| Before July 2024 | Business Profiles had a built-in chat: customers messaged from Search or Maps and the business replied inside Google's own app or dashboard. Profiles also showed a call history | — |
| July 15, 2024 | Customers could no longer start new chats; people with existing chats were notified | [Google Business Profile Help](https://support.google.com/business/answer/14919056?hl=en) |
| July 31, 2024 | Chat and call history removed from Business Profiles entirely. Also ended: quote requests through chat, the chat FAQ feature, the Business Messages API that third-party inboxes used, and the conversations metric in the performance API. The call button reverted to the business's own number instead of a Google forwarding number. Old history was downloadable through Google Takeout until August 30, 2024 | [Google Business Profile Help](https://support.google.com/business/answer/14919056?hl=en) |
| January 22 – February 4, 2025 | A replacement reached US profiles: a Chat option that links out to text message or WhatsApp. Spotted by users on January 22; confirmed by Google on February 4, with a list of excluded countries (Philippines, Vietnam, Thailand, Taiwan, Japan, South Korea, China). It had been tested outside the US from mid-2024 | [Search Engine Roundtable](https://seroundtable.com/google-business-profiles-chat-whatsapp-us-38784.html) |
| November 2026 | Google said it had expanded messaging in Google Maps so customers on both Android and iOS see a Message button beside the Call button on a business listing | [Search Engine Roundtable, Nov 6, 2026](https://seroundtable.com/google-maps-messaging-android-ios-42472.html) |

## What exists now

Google does **not** host the conversation any more. The current feature is a button that hands the customer to a channel you already run:

- **Text message** — opens the customer's own texting app addressed to the number you enter.
- **WhatsApp** — opens a WhatsApp chat using a click-to-chat link.
- **Facebook Messenger** — opens Messenger using your `m.me` link.

Google's help page lists all three options, requires a claimed and verified profile, and warns that chat options are available in select regions and may not appear on every profile. If you add more than one, you can mark a primary; otherwise Google gives priority to text message ([Google: Chat with customers from your Business Profile](https://support.google.com/business/answer/15013580)).

Consequences:

| Old Google chat (to July 2024) | Current Chat option |
|---|---|
| Messages arrived in the Google Business app | Messages arrive in your SMS inbox, WhatsApp or Messenger |
| Google showed a response-time note on the profile and could switch chat off for slow responders (from the author's recollection; unsourced) | No Google-side response tracking; speed is entirely on you |
| Customer did not need to reveal a phone number | With text, the customer's mobile number comes with the first message |
| Third-party inboxes plugged in through Google's API | That API is gone; a tool "integrates" only by being the SMS number or WhatsApp account the button points to |
| Welcome message and FAQs configured in Google | Auto-replies configured in your SMS, WhatsApp or Messenger tool |

The new arrangement has one advantage for a small shop: a Google lead lands as a text from a real mobile number, in the inbox you already watch.

Where it shows: BrightLocal's February 2025 guide reported the option appearing on mobile search results only, above the hours and phone number ([BrightLocal](https://www.brightlocal.com/learn/google-business-profile/optimization/google-business-profile-messaging/)); the November 2026 change added a Message button in the Maps apps. Placement keeps changing, so look at your own listing on a phone.

## Setup (10 minutes)

Steps as given on Google's help page ([Google](https://support.google.com/business/answer/15013580)):

1. Search for your business on Google while signed in to the account that manages the profile, and open the profile editor.
2. **Edit profile → Contact.**
3. Next to **Chat**, choose Edit.
4. Open the Chat dropdown and pick **Text message**, **WhatsApp**, or **Facebook Messenger**.
5. Enter the text-capable phone number, the WhatsApp URL, or the `m.me` URL.
6. Save. Edits may take time to go live after Google reviews them.

If there is no Chat field under Contact, the feature is not enabled for your profile or region. Check again in a few weeks; there is no application process described.

### Which option to choose

| Option | Choose when | Watch out |
|---|---|---|
| Text message | Almost always, for a US or Canadian local business | The number must really receive texts. A plain landline will swallow them silently ([text-and-sms-conversion/mistakes](../text-and-sms-conversion/mistakes.md)) |
| WhatsApp | Your customers already use WhatsApp heavily | Use the WhatsApp Business app on a number someone monitors |
| Messenger | You already run Messenger well and have no text-capable number | Keeps the lead inside Meta's 24-hour window ([instagram-and-facebook-dm](./instagram-and-facebook-dm.md)) |

Recommended for most: **Text message, using the same number as your main business line**, so calls and texts from Google share one thread history.

### WhatsApp link format

WhatsApp's own instructions: `https://wa.me/<number>` with the full international number and no plus sign, zeros, brackets or dashes, for example `https://wa.me/15550100123`. A prefilled message can be added as `?text=` followed by URL-encoded text ([WhatsApp Help Center](https://faq.whatsapp.com/5913398998672934)):

```
https://wa.me/15550100123?text=Hi%2C%20I%20found%20you%20on%20Google%20and%20would%20like%20to%20book.
```

A prefilled line such as "I found you on Google" doubles as lead-source tracking.

## After setup: make the button convert

1. **Test it.** On a phone that is not signed in as the owner, find your listing in Search and in the Maps app, tap Message/Chat, send a text. Confirm it arrives and note how long until someone notices.
2. **Auto-reply.** Google no longer sends a welcome message. Set an instant auto-reply in your texting tool for new numbers, including "If your pet is hurt or unwell, call your vet or [emergency clinic] now." ([templates](./templates.md)).
3. **Answer like any text lead.** Five-minute target with a front desk, 2 hours if you groom alone; three questions, then bites, health, age and vaccines, then price with two times ([two-way-text-playbook](../text-and-sms-conversion/two-way-text-playbook.md)).
4. **Ask the source.** A text from the Google button looks like any other text. Ask "how did you find us?" in the thread, or use a tracked number where your phone provider supports it ([lead-source-attribution](../lead-tracking-crm-pipeline/lead-source-attribution.md)). Google's help page says chat performance appears in the profile's performance reports ([Google](https://support.google.com/business/answer/15013580)); treat that as a count of taps, not of conversations.
5. **Re-check quarterly.** Google has removed, renamed or relocated messaging features repeatedly. Put a calendar reminder to look at the Chat field and tap your own button every three months.

## The other Google Business Profile actions that convert

The Chat button is one of several. In order of typical value for an appointment business (ordering is an unsourced estimate):

- **Call button.** Still the main action. In Invoca's 2026 call data, 43% of answered calls from Google Business Profiles were leads and 42% of those leads converted on the call ([Invoca](https://www.invoca.com/blog/lead-conversion-rate-benchmarks); vendor data). Since July 31, 2024 the button dials your real number and Google keeps no call history ([Google](https://support.google.com/business/answer/14919056?hl=en)), so missed-call tracking has to come from your phone system ([missed-call-text-back](../missed-calls-and-after-hours/missed-call-text-back.md)).
- **Booking link / "Book online" button.** Points to your scheduling page or a supported booking partner. Have the page ask about bites, health, age and vaccines, and send any worrying answer to a person. For leads ready to self-serve this beats any chat ([online-booking-flow](../online-booking-flow/_overview.md)).
- **Website link.** Send it to a page with a visible booking button and "call or text" number ([above-the-fold-and-cta](../website-and-landing-page-conversion/above-the-fold-and-cta.md)).
- **Chat / Message.** For people who will not call and are not ready to self-book.

Profile completeness, categories, photos, reviews and ranking are covered in [01-marketing local-seo-google-business-profile](../../../01-marketing/local-seo-google-business-profile/_overview.md) and its [setup checklist](../../../01-marketing/local-seo-google-business-profile/gbp-setup-checklist.md).

## Common wrong beliefs

| Belief | Reality (December 2026) |
|---|---|
| "We have Google chat turned on." | If it was turned on before July 2024 and nothing was done since, it is gone. Check the Chat field |
| "Messages from Google show up in the Google Maps app for business." | No. They go to the SMS number, WhatsApp or Messenger you set |
| "Our inbox tool integrates with Google messages." | The Business Messages API was shut down. The tool only receives Google leads if its number is the one in the Chat field |
| "Google shows how fast we reply." | Not for the current link-out chat. Facebook does ([instagram-and-facebook-dm](./instagram-and-facebook-dm.md)) |
| "Google records our calls from the profile." | Call history was removed with chat |

## Checklist

- [ ] Profile claimed and verified
- [ ] Chat field set to a text-capable number (or WhatsApp / Messenger)
- [ ] Button tested from a non-owner phone, in Search and in Maps
- [ ] Auto-reply set in the receiving tool, with the vet line for a hurt or unwell pet
- [ ] Phone number on the profile is the same one that receives the texts
- [ ] Booking link added
- [ ] Quarterly re-check on the calendar
- [ ] "How did you find us?" asked and logged

## How a groomer makes money with this

- Spend ten minutes today setting the Chat field to your text-enabled business number. It is free and puts a Message button on the listing most of your new clients see first.
- Test the button monthly. A broken or mis-pointed button loses leads invisibly.
- Treat every Google text as a hot lead: the person was just looking at local groomers and may be messaging more than one.
- Worked example (unsourced estimates): if the button brings 8 texts a month and 4 book, at $322 of first-year revenue per booked client ([standard assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md)) those 4 are worth about $1,288 of sales over their first year, or about $540 after direct costs. Count only people who would not have called anyway.
