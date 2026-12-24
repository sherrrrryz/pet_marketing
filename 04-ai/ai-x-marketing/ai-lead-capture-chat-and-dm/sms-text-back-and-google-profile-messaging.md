---
title: SMS text agents, missed-call text-back and Google Business Profile messaging
domain: ai
type: ai-lead-capture-chat-and-dm
angle: sms-text-back-and-google-profile-messaging
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related:
  - fundamentals.md
  - tools-and-vendors.md
  - conversation-design-and-scripts.md
  - handoff-and-lead-qualification.md
  - ../../ai-x-pet-grooming/ai-receptionist-and-phone/voice-vs-text-back.md
  - ../../no-code-workflows/missed-call-text-back.md
  - ../../risks-and-compliance/tcpa-and-ai-calls-texts.md
  - ../ai-for-local-seo/gbp-optimization-with-ai.md
  - ../../../01-marketing/local-seo-google-business-profile/fundamentals.md
  - ../../../01-marketing/email-sms-marketing/deliverability-and-10dlc.md
  - ../../../01-marketing/email-sms-marketing/list-building-and-consent.md
  - ../../../01-marketing/legal-compliance/tcpa-sms-and-calls.md
  - ../../../01-marketing/booking-funnel/missed-calls-and-speed-to-lead.md
  - ../../../03-pet-marketing/google-business-profile-local-seo/fundamentals.md
  - ../../../05-lead-conversion/general/missed-calls-and-after-hours/missed-call-text-back.md
sourcing: web-researched
last_updated: 2026-12-24
---

# SMS text agents and Google Business Profile messaging

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Why text is the workhorse channel

Texting reaches almost everyone and is read fast. In EZ Texting's 2026 survey of 959 US consumers, 87% said they check a new text within 15 minutes and nearly 70% expect a business to reply within an hour ([EZ Texting 2026 Consumer Texting Behavior Report](https://www.eztexting.com/report/2026-consumer-texting-behavior-report); the publisher sells texting software, so read it as directional). For a groomer, text is also where every other channel ends up: webchat-to-text, missed-call text-back, the text button on a Google profile, and rebooking reminders.

## Three text setups, from simple to full agent

### 1. Missed-call text-back (no AI needed)

When a call to your business number goes unanswered, the caller gets an automatic text within seconds:

```
Hi, this is [SALON]. Sorry we missed you, we're probably mid-groom.
Pet hurt or ill? Call a vet now.
Reply here with your dog's breed and age, any bites or health problems, if vaccines are
current, and what you need. We'll get right back to you.
Or ask for a time: [BOOKING LINK]. We confirm after reading your answers.
(Automated message. Reply STOP to opt out.)
```

The page behind the link should ask new clients about bites, health, age and vaccines, and a named person reads the answers before the visit is confirmed. This alone recovers a share of callers who would otherwise dial the next groomer. The build steps are in [`no-code-workflows/missed-call-text-back`](../../no-code-workflows/missed-call-text-back.md) and the missed-call economics and the voice-versus-text choice are in [`ai-receptionist-and-phone`](../../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md).

### 2. Text-back plus an AI agent

The reply to that text is answered by an AI agent with your fact sheet, exactly like the DM flow. This is the setup most all-in-one platforms sell (GoHighLevel's Conversation AI, Podium's AI Employee, Birdeye's messaging AI). The agent quotes a range, asks new clients about bites, health, age and vaccines, then sends the booking link or books a request that a named person confirms. Anything about a hurt or ill pet gets "call a vet now" and an alert to you.

### 3. Built into your booking software

Some booking tools include their own automated text assistant. Square says its Square Assistant, which is included with Square Appointments, can confirm, cancel or reschedule appointments by text and notifies you when it cannot answer ([Square Appointments pricing](https://squareup.com/us/en/appointments/pricing) and [Square Messages](https://squareup.com/us/en/messages), read via search Dec 2026). That is appointment handling for existing bookings more than new-lead conversion. MoeGo's pricing page lists two-way texting with 200 to 900 SMS per van per month on its mobile plans but did not advertise an AI agent for inbound texts when read on Dec 24, 2026 ([MoeGo pricing](https://www.moego.pet/pricing)); its AI Receptionist is a [waitlist page](https://www.moego.pet/ai-landing) with no price or launch date. Vendor-by-vendor detail: [`grooming-software-ai-features`](../../ai-x-pet-grooming/grooming-software-ai-features/_overview.md).

## Before you text: registration and consent

This section is general information, not legal advice. Texting law is federal (TCPA, enforced by the FCC and through private lawsuits) plus state laws in places such as Florida, Oklahoma, Washington and others; check locally.

**Carrier registration (A2P 10DLC).** US carriers require businesses that text from a standard 10-digit number through software to register a "brand" and a "campaign." Unregistered traffic is filtered or blocked. Your texting platform files it for you. Twilio's published fees for a sole proprietor are about $4 once for the brand, $15 once for campaign vetting and $2 per month per campaign; businesses with an EIN register on the standard tier with a monthly campaign fee Twilio lists at $1.50 to $10 ([Twilio A2P 10DLC](https://www.twilio.com/en-us/phone-numbers/a2p-10dlc)). Platforms repackage these: GoHighLevel lists a $22.50 one-time bundle for sole proprietors ([HighLevel A2P fees](https://help.gohighlevel.com/support/solutions/articles/155000005200-a2p-10dlc-messaging-fees-registration-monthly-and-carr)). Approval takes days to weeks, so start it first.

**Consent, in plain terms.**

- A person who texts you a question has invited a reply about that question. Answering it, including by an AI agent, is the low-risk case.
- Sending marketing texts later (promotions, "we have openings") requires the person's prior express written consent under the TCPA. Get it with its own step: an unticked box or a YES reply to wording that says "marketing texts" and names [SALON]. The everyday line "By texting us you agree to receive appointment and service messages from [SALON]. Msg and data rates may apply. Reply STOP to opt out" covers service messages only, never promotions.
- Honor opt-outs. The FCC revised its consent-revocation rules in a Report and Order adopted September 30, 2026 and published October 26, 2026 ([Federal Register](https://www.federalregister.gov/documents/2026/10/26/2026-21821/enhancing-the-ability-of-consumers-to-control-the-robocalls)); law-firm summaries say the changes took effect November 25, 2026, let senders designate an opt-out method such as standard reply keywords, and keep the rule that an opt-out from marketing applies to all future marketing messages ([Nelson Mullins summary](https://www.nelsonmullins.com/insights/alerts/fcc-download/all/fcc-adopts-overhaul-of-tcpa-consent-revocation-rules-revoke-all-narrowed-exclusive-opt-out-methods-permitted-and-fraud-alert-exemption-expanded)). The practical rule has not changed: when someone says stop in any reasonable way, stop, and make sure your AI agent treats "stop texting me" the same as STOP.
- Quiet hours: an AI agent may reply instantly to an inbound text at any hour, but keep agent-initiated follow-ups to 10 am-7 pm, Monday to Saturday, off legal holidays. Several states set texting hours narrower than the federal 8 am to 9 pm; name your state when you ask your platform's support.

The full treatment is in [`risks-and-compliance/tcpa-and-ai-calls-texts`](../../risks-and-compliance/tcpa-and-ai-calls-texts.md), and the general-marketing versions are [tcpa-sms-and-calls](../../../01-marketing/legal-compliance/tcpa-sms-and-calls.md), [deliverability-and-10dlc](../../../01-marketing/email-sms-marketing/deliverability-and-10dlc.md) and [list-building-and-consent](../../../01-marketing/email-sms-marketing/list-building-and-consent.md).

## Google Business Profile: what actually exists in December 2026

There is a lot of stale advice on this. The verified position:

1. **The old Business Profile chat is gone.** Google ended chat and call history in Business Profiles on July 31, 2024 ([Google Business Profile Help](https://support.google.com/business/answer/14919056?hl=en)). Any guide telling you to "turn on chat in the Google Business Profile app" predates that.
2. **Text and WhatsApp buttons replaced it.** The same help page says that for eligible accounts, customers can contact the business from its profile by text message or WhatsApp. You supply a mobile-capable number or a WhatsApp link; BrightLocal reports the option arrived in early 2025 and only shows to searchers on mobile ([BrightLocal guide](https://www.brightlocal.com/learn/google-business-profile/optimization/messaging/)). Google does not define "eligible," and not every profile has it. If yours does, the number you enter should be the one your text agent answers.
3. **A new AI-powered messaging pilot exists, but probably not for groomers yet.** During 2026 Google began piloting messaging in which a customer taps Message in Search or Maps, the chat opens in their phone's own messaging app over RCS, and a Google AI agent answers routine questions from the profile and website before handing off to the business. Search Engine Roundtable reported on October 29, 2026 that Google was expanding early access at no cost ([Search Engine Roundtable](https://seroundtable.com/google-business-profiles-ai-powered-messaging-42419.html)). A November 23, 2026 walkthrough, citing Google's help page, lists availability as France, Germany, the UK and the US on select carriers, for Restaurant, Beauty Services and Vehicle Services businesses, with a business review that takes up to four business days in the US and requires an EIN, a website or official social profile, and public privacy-policy and terms links ([BizIQ](https://biziq.com/blog/google-business-profile-ai-powered-messaging-how-to-turn-it-on-and-get-ready/)). Pet grooming is not in that list. We could not open Google's own help article directly, so treat category eligibility as reported, not confirmed.

What to do about the pilot now: look for a Messages option with a red dot on your profile when you search your business name while signed in, and check your inbox for a Google invitation. If you get access, note the reported handoff behavior: a chat handed to you during business hours returns to the AI agent if you do not answer within an hour, and the agent answers from your profile fields and website, so wrong hours or old prices on either become wrong answers.

**Until then, the "Google Business messaging substitute" is:** the text button if you have it, a booking link in the profile's appointment URL field, the phone number routed through missed-call text-back, and a website chat agent on the page the profile links to. Profile optimization itself is covered in [`ai-for-local-seo`](../ai-for-local-seo/_overview.md), [local-seo-google-business-profile](../../../01-marketing/local-seo-google-business-profile/fundamentals.md) and the grooming-specific [google-business-profile-local-seo](../../../03-pet-marketing/google-business-profile-local-seo/fundamentals.md).

## Text agent design notes

- **First reply under one minute**, but not instant to the second; a 10 to 20 second delay reads more naturally and lets multi-part texts arrive (unsourced practice note).
- **One question per text.** People answer the last question they read.
- **Short messages.** Under about 300 characters where possible; long texts split and arrive out of order on some phones.
- **Photos.** Ask for a photo of the coat when matting is possible. Check that your platform's number supports MMS and that the photo reaches a human; most AI text agents do not evaluate images reliably for matting.
- **Identify the business in the first text** and disclose the assistant: "This is [SALON]'s AI assistant."
- **Do not let the agent text first** to people who have not contacted you, apart from the missed-call text-back.

Wording and timing are covered in [missed-call text-back](../../../05-lead-conversion/general/missed-calls-and-after-hours/missed-call-text-back.md).

## How a groomer makes money with this

1. Start 10DLC registration this week through whichever texting platform you will use; nothing else works until it clears.
2. Turn on missed-call text-back with the message above. It is the cheapest step with the most direct payoff. The text it sends must say "If your pet is hurt or ill, go to a vet now" before anything else.
3. Open your Google Business Profile and check whether the text or WhatsApp contact option is offered; if so, add your text-agent number. Then check for the AI messaging invitation.
4. Add consent wording wherever you collect a phone number (website form, chat widget, intake form), with a separate unticked box for marketing texts.
5. Connect an AI agent to inbound texts only after your fact sheet passes the test set in [knowledge-base-and-prompts.md](knowledge-base-and-prompts.md).
6. Each week, read every text thread where the customer went silent after a price range. Adjust the wording, not the price, first.
