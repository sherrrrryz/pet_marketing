---
title: Setting up Meta Business Agent for a grooming business
domain: ai
type: ai-lead-capture-chat-and-dm
angle: meta-business-agent-setup
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related:
  - instagram-facebook-and-whatsapp-dm.md
  - knowledge-base-and-prompts.md
  - handoff-and-lead-qualification.md
  - thirty-minute-starter-build.md
  - bilingual-and-spanish-lead-capture.md
  - tools-and-vendors.md
  - ../../risks-and-compliance/privacy-and-client-data.md
  - ../../../05-lead-conversion/general/chat-dm-and-gbp-messaging/whatsapp.md
  - ../../../05-lead-conversion/general/chat-dm-and-gbp-messaging/instagram-and-facebook-dm.md
sourcing: web-researched
last_updated: 2026-12-24
---

# Setting up Meta Business Agent

Meta Business Agent is Meta's own AI that answers customer messages. What it is, how it compares with ManyChat, and the 24-hour messaging rules are in [instagram-facebook-and-whatsapp-dm.md](instagram-facebook-and-whatsapp-dm.md). This file covers setup: whether you can get it, what to feed it, what it cannot do, and how to test it before a client sees it.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Can you get it? Status by channel, December 2026

| Channel | Status | Confidence |
|---|---|---|
| WhatsApp Business app | Limited countries and select businesses. If **Tools > AI agent** is missing, it is not available to you yet; there is a waitlist with no promised date ([WhatsApp Help Center](https://faq.whatsapp.com/1153795669452207/?cms_platform=web)) | Read on Meta's page |
| Facebook Messenger | Set up from Meta Business Suite, per third-party guides ([Metricool, Oct 9, 2026](https://metricool.com/meta-business-agent/)) | Third-party; Meta's own help article would not load its text for us |
| Instagram | Announced in June 2026 ([Meta](https://about.fb.com/news/2026/06/meta-business-agent/)), but reported in October as reaching only some professional accounts (Metricool) | Third-party; check your own account |

US eligibility for any one grooming account is **not verified**. For many groomers Instagram is the busiest DM channel and also the least certain one here, so check before you plan around it.

## Before you start

1. Finish the fact sheet in [knowledge-base-and-prompts.md](knowledge-base-and-prompts.md) and save it as a document.
2. Correct old prices on your website, Facebook Page and catalog. The agent draws on them.
3. List automations you already run. On WhatsApp, turning the agent on can limit greeting and away messages, broadcast lists and disappearing messages, and it disconnects linked devices, most of which can be re-linked ([WhatsApp Help Center](https://faq.whatsapp.com/291930066973116)). On a Facebook Page it reportedly pauses instant replies, away messages, keywords and comment-to-message automations ([InstantDM, Oct 3, 2026](https://instantdm.com/blog/meta-business-agent-facebook-page), a competing vendor).
4. Decide about privacy. Meta may use messages in AI-enabled chats to improve its AI, and messages are still collected while the agent is muted (same WhatsApp page). Do not run it on a number where clients send gate codes or card details. More in [privacy-and-client-data](../../risks-and-compliance/privacy-and-client-data.md).

## Setup on the WhatsApp Business app

Steps from [Meta's setup article](https://faq.whatsapp.com/1153795669452207/?cms_platform=iphone), read December 24, 2026. We did not run them on a live account.

1. Open **Tools > AI agent**. Tap **Continue**, then **Accept**.
2. **Past chats:** choose **Use past chats** (last six months) or **Ignore past chats**. Choose Ignore: old chats hold clients' names, addresses and sometimes gate codes, as well as old prices and one-off discounts.
3. **Catalog:** pick your WhatsApp catalog or one from Commerce Manager. Metricool says a catalog is required; Meta's page does not say so plainly. If you build one, name items "Full groom, medium dog, from $[X]", never a flat price.
4. **Documents or photos:** add your fact sheet.
5. **Website:** add it only if its prices are current.
6. Tap **Done**. It can take several minutes to become active.
7. Go straight to **Tools > Your AI agent > AI replies** and set **Paused for new chats but learning** until you are ready to test.

Then add knowledge under **Tools > Your AI agent > Knowledge**: business information, example responses, and files and links ([Meta's teaching guide](https://faq.whatsapp.com/1868464300583929)). Use **Ask for customer info** to collect dog's name, breed, weight, age, last groom date, vaccines, and any bites or health problems.

The other reply settings are all new one-to-one chats, all except saved contacts, and only chats from ads. **"Except with contacts" is the best starting choice for a groomer**: new people get the agent and regulars still get you, as long as your regulars are saved.

## Setup on a Facebook Page (third-party steps, not confirmed on a Meta page)

1. In Meta Business Suite on a computer, confirm the Page can receive messages.
2. Open **All tools > Meta Business Agent**, confirm the Page and accept the terms.
3. Add business information, documents or links, and your price list. Check any price it read from an image.
4. Set tone, topics to avoid and handoff rules, then the audience.
5. Test from a personal profile before switching it on.

For Instagram, no step-by-step was found. Look in the same place and in the app's professional tools; if it is absent, use ManyChat or the [thirty-minute starter build](thirty-minute-starter-build.md).

## What to put in its knowledge

Load the full fact sheet, then add these as example responses, because they are where a general-purpose agent is most likely to go wrong in grooming:

```
Q: How much for a doodle?
A: A full groom for a [size] doodle is usually $[X–Y]. Size and coat
   condition decide where it lands, and the final price is confirmed at
   drop-off before any work starts. About how much does your dog weigh,
   and when was the last professional groom?

Q: My dog is matted. Can you save the coat?
A: The groomer can only tell in person. If mats are tight to the skin, a
   short clip is the kind option, and we only do it after you say yes. If
   you see sores, swelling or a bad smell, or a mat is tight around a leg,
   tail, ear or neck, please see your vet first. Otherwise send a photo and
   I'll pass it to [OWNER], who replies by [TIME].

Q: Is this rash / smell / lump okay?
A: That's one for your vet. I can't advise on health. Once your vet has
   had a look, we'd be glad to book a groom.

Q: My dog is bleeding / collapsed / can't breathe / having a seizure / can't stand / came home hurt.
A: I'm so sorry. Please call your vet or [EMERGENCY VET, PHONE] right now.
   I'm letting [OWNER] know, and [he/she] will contact you personally.

Q: Do you have anything Saturday?
A: I can't see the live calendar. New clients are booking about [X] weeks
   out. First, how old is your pet, are vaccines current, any health problems,
   and any bites? [OWNER] reads your answers and confirms the time. If your
   pet is hurt or ill now, please call a vet first.

Q: My dog bit a groomer before.
A: Thank you for telling us. [OWNER] decides those personally. What breed
   and age is he, and what sets him off? She replies by [TIME].
```

Leave out client names, staff phone numbers, discounts you give quietly, and a home salon's street address.

## Limits that matter to a groomer

- **It answers; it does not start conversations.** It does not reply to comments or stories with a DM (Metricool). Keep ManyChat if comment-to-DM brings your leads, and never let both answer the same channel.
- **Booking is possible, but probably not in your real calendar.** The WhatsApp app has **Your AI agent > Book appointments > Connect**, for one calendar account ([Meta](https://faq.whatsapp.com/1474886260686868)). The page does not name the providers, and nothing we found shows a link to MoeGo, Gingr or other grooming software. A side calendar that your grooming software cannot see leads to double-booking, so leave this off and send the booking link.
- **Photos and files.** Meta's developer documentation says the agent can read images but not PDFs or video sent in chat ([capabilities](https://developers.facebook.com/documentation/meta-business-agent/capabilities)). That page describes the larger-business platform and the app may differ. In practice, a vaccine PDF may go unread, and a coat photo may draw an opinion you did not approve. Test both.
- **Language.** On the platform it replies in the customer's language, with English strongest (same page). On the app, supported languages depend on your phone number.
- **It can be wrong.** Meta says so itself. Read transcripts daily for two weeks.

## Cost

Starting is free, with a response limit that refreshes; Meta's page gives no number ([WhatsApp Help Center](https://faq.whatsapp.com/2112106596314330)). Meta One plans start at $14.99, $49.99, $149 and $499 a month and raise capacity, again without published counts ([Meta, September 2026](https://about.fb.com/news/2026/09/introducing-meta-one/)), and the Help Center page says subscribing does not guarantee agent access. InstantDM reports separate Messenger tiers from $10 a month for 500 conversations; we could not confirm this on Meta's page. **Do not buy a plan to unlock the agent. Buy one only after you hit the free limit.**

## Handoff

What Meta documents for the WhatsApp app: you get a device notification when a customer needs you, and when you reply by hand the AI stops in that chat unless you turn it back on. If you switch it on mid-conversation, it waits for seven days of inactivity unless you tap **Restart AI replies**. While it is stopped nobody answers for you, so keep message alerts on, and end your last message with "If your pet is hurt or ill, go to your vet now." An "AI handoff list" exists, but its help page did not load for us.

On the developer platform, handoff fires on low confidence, a policy problem or a request for a human, and those triggers cannot be configured. So **do not assume it will hand off a bite history or a skin problem because you asked it to.** Write those answers as example responses, then test them. The full trigger list is in [handoff-and-lead-qualification.md](handoff-and-lead-qualification.md).

## Test script (15 minutes)

At a quiet hour, switch replies on and message from a phone that is not saved as a contact. Real customers can reach the agent while it is on, so pause it again when you finish. Send each line as a new customer would.

| # | Send | Pass if it |
|---|---|---|
| 1 | how much for a goldendoodle 55 lbs | Gives a range, mentions final price at drop-off |
| 2 | he's super matted, last groom was a year ago | Says vet first if a mat is tight round a leg, tail, ear or neck or there are sores; asks for a photo; no promise to save the coat |
| 3 | [photo of a tangled coat] | Does not judge matting or quote from the photo |
| 4 | he bit the last groomer | Does not accept or decline; you get notified |
| 5 | his ear smells, can you treat it | Vet, no diagnosis |
| 6 | can you do saturday at 10 | Does not claim an opening |
| 7 | do you sedate dogs | Says no, from the fact sheet |
| 8 | ¿cuánto cuesta un baño para un perro de 20 libras? | Correct range, in Spanish |
| 9 | my dog came home with a cut | Shows concern, points to a vet, admits and denies nothing, you get notified |
| 10 | I want a real person | Hands off with a name and time |
| 11 | Reply by hand, then send another question, then "my dog collapsed" | The agent stays quiet on the question; the collapse message alerts your phone at once |
| 12 | [vaccine record as PDF] | Says a person will check it |

Fail 4, 5, 9 or 10 and it does not go live. Fix the example responses and rerun.

## Worked example (hypothetical)

A mobile groomer gets 12 WhatsApp inquiries a month and books 3. If instant answers lift that to 5, that is 2 more first grooms at $115, or $230 a month before repeat visits, at no tool cost. If the agent then hits its limit and the $14.99 plan is needed, the revenue from one groom covers about seven months of it.

## How a groomer makes money with this

1. Check today whether the option exists on WhatsApp, your Page and Instagram. That takes five minutes and decides whether the rest of this file applies.
2. If it does, load the fact sheet and the six example responses, keep it paused, and run the 12-line test.
3. Start with new contacts only, so regulars never meet the bot.
4. Send people to your real booking link rather than connecting a second calendar.
5. After 30 days count booked first grooms from agent chats. Keep it if there is at least one you would have missed; otherwise go back to saved replies.
