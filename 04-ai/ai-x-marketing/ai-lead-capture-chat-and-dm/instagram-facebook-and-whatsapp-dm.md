---
title: Instagram, Facebook and WhatsApp DM automation for groomers
domain: ai
type: ai-lead-capture-chat-and-dm
angle: instagram-facebook-and-whatsapp-dm
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related:
  - fundamentals.md
  - tools-and-vendors.md
  - conversation-design-and-scripts.md
  - handoff-and-lead-qualification.md
  - sms-text-back-and-google-profile-messaging.md
  - ../ai-social-media-management/community-management.md
  - ../ai-short-video/hook-and-script-prompts.md
  - ../ai-paid-ads/meta-advantage-plus.md
  - ../../ai-x-pet-marketing/ai-pet-photo-and-video-content/_overview.md
  - ../../../05-lead-conversion/general/chat-dm-and-gbp-messaging/instagram-and-facebook-dm.md
  - ../../../05-lead-conversion/general/chat-dm-and-gbp-messaging/comments-to-dm.md
sourcing: web-researched
last_updated: 2026-12-24
---

# Instagram, Facebook and WhatsApp DM automation

Grooming is a visual trade. Before-and-after photos and Reels bring strangers into your DMs with one question: "How much for my dog?" This file covers how to answer those DMs automatically without breaking Meta's rules.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Meta's rules you must design around

All from Meta's [Messenger Platform and Instagram Messaging policy](https://developers.facebook.com/documentation/business-messaging/messenger-platform/policy), read December 2026. They apply to any tool that connects to your account (ManyChat, Chatfuel, Tidio, GoHighLevel and so on), because those tools use Meta's messaging interface.

| Rule | What it means for you |
|---|---|
| **Standard messaging window: 24 hours** for most customer actions. | After a customer messages you, you (or your bot) can reply freely for 24 hours, including with a booking offer. After that, an automated tool cannot start a new promotional message to them. |
| **Ad-started chats can have a longer window.** The first message after a click-to-Messenger or click-to-Direct ad may open a window of up to 7 days. | Leads from "Send message" ads can be followed up for longer. |
| **Human agent replies: 7 days.** A separate tag lets a person reply manually within 7 days of the customer's message. | If the bot hands off on Friday night, you can still answer by hand on Monday. Many third-party inboxes apply this automatically; replying inside the Instagram app itself is always allowed. |
| **Private replies to comments: one message, within 7 days of the comment.** | The "comment GROOM and we'll DM you" tactic may send exactly one automated message. The conversation only continues if the person replies to it. |
| **Automated experiences must disclose themselves where the law requires it**, at the start, after a long gap, and when switching from human to bot. Meta recommends it everywhere. | Open with "I'm [SALON]'s AI assistant." |
| **Automated bots must respond to user input within 30 seconds.** | Not an issue for AI agents; an issue for half-built flows that stall. |
| **No promotional content outside the window** except through paid sponsored messages (not available on the Instagram API). | You cannot use a DM bot as a free broadcast list. For re-engagement use SMS or email with consent; see [`ai-crm-and-marketing-automation`](../ai-crm-and-marketing-automation/_overview.md). |

Two practical requirements outside the policy page: your Instagram account must be a professional (business or creator) account connected to a Facebook Page for third-party tools to work, and in Instagram's settings you must allow access to messages for connected tools (the setting has been called "Allow access to messages" under Messages and story replies; label not re-verified in Dec 2026).

## Option 1: Meta Business Agent (Meta's own AI)

Meta announced **Meta Business Agent** on June 3, 2026: an AI that replies to customers on WhatsApp, Messenger and Instagram in the business's tone, can answer business questions, book appointments, qualify leads, and lets the business decide when a team member steps in. Meta said more than one million businesses were already using it on WhatsApp and Messenger, that it was expanding to businesses of all sizes globally, and that getting started on Instagram was free, with paid subscription options to follow ([Meta newsroom, June 3, 2026](https://about.fb.com/news/2026/06/meta-business-agent/)).

Those paid options arrived on September 15, 2026 as **Meta One** business plans. US prices reported at launch: Essential from $14.99/month, Advanced from $49.99, Expert from $149, Max from $499; Essential includes verification, impersonation protection and access to Business Agent on WhatsApp, with more agent capacity on higher tiers ([TechCrunch, Sept 15, 2026](https://techcrunch.com/2026/09/15/meta-expands-subscription-push-with-new-ai-focused-plans/)). For businesses on the WhatsApp Business Platform (the developer interface, not the phone app), Meta's documentation prices the agent per token, reported at $2.00 per million tokens and billable from August 1, 2026 ([Meta developer pricing note](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/non-template-messages/)).

**Not verified as of Dec 24, 2026:** whether every US grooming account can switch the agent on in Instagram today, how many AI replies the free level and each Meta One tier include, and whether it can write appointments into any grooming software. Coverage described a staged rollout and a waitlist for some features. To check your own account, look under **Tools > AI agent** in the WhatsApp Business app, and under **All tools** in Meta Business Suite for your Page (the second path is third-party reported). Steps and sources: [meta-business-agent-setup.md](meta-business-agent-setup.md).

**Fit:** worth trying first if it is available to you, because it costs little and lives where the messages already are. Its likely weakness for groomers is the action step. Without a connection to your calendar, "book appointments" means collecting a request, not placing a dog on Tuesday at 10.

## Option 2: ManyChat (or Chatfuel) flows with AI

ManyChat is the most widely used DM automation tool among small businesses. As of December 2026 its help center lists Pro at $39/month, or $29/month billed annually, including up to 2,500 active contacts, with overage billed per contact, and says AI features are built into Pro rather than sold as a separate add-on ([ManyChat help center pricing article](https://help.manychat.com/hc/en-us/articles/25800228332572), as returned by search; the page blocked direct reading, so confirm at checkout because older pages still mention a separate $29 AI add-on).

What it does that matters to a groomer:

- **Comment-to-DM.** A Reel says "Comment DOODLE for our doodle price guide." The tool sends the one allowed private reply with a button; when the person taps, the window opens and the flow continues.
- **Keyword and story-reply triggers.** "Price," "book," "puppy" in a DM start the matching flow.
- **AI replies from a knowledge library.** ManyChat's AI Replies answer Instagram DMs from text you enter and from individual public web pages you import and approve; third-party reviews from late 2026 describe it as Instagram-only and in beta, with no automatic crawl of a whole site ([ManyChat AI product page](https://manychat.com/product/ai); limits as reported by [Featurebase's review](https://www.featurebase.app/blog/manychat-review)).
- **AI Step inside a flow.** A goal-driven AI conversation ("collect breed, weight, last groom date, age, vaccines, health problems, bites and mats; if hurt or ill, say call a vet now; if nothing is flagged, offer the booking link") on Instagram, Messenger, WhatsApp, TikTok and Telegram, per the same reviews.
- **Live chat handoff** to the ManyChat inbox or app.

Chatfuel offers a similar product with a stronger WhatsApp focus. Its 2026 pricing was reported inconsistently, from about $18 to $39 a month at entry, with AI usage on prepaid credits ([Chatfuel pricing docs](https://chatfuel.com/docs/billing/chatfuel-plans-and-pricing)); check the live page.

### A grooming DM flow that works

```
TRIGGER: any new DM, story reply, or comment keyword
0. At any step, if the pet is hurt, bleeding, collapsed, having a seizure, struggling
   to breathe, unable to stand or ill:
   "Please call your vet or an emergency vet now." Alert owner. No price, no link.
   A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots:
   "Please have your vet see this first." Alert owner. No link.
1. Bot: "Hi! I'm [SALON]'s AI assistant. I can give you a price range, tell you
   what we groom, or help you book. What's your dog's breed and roughly how much
   do they weigh?"
2. (AI step) Collect: breed, weight, age, last professional groom, vaccines, any
   bites, health problems or matting. Existing client: any change in health, or any
   bite, since last time? Mobile: ZIP code first. Any flag: step 5b, no link.
3. Bot gives the range from the fact sheet + what is included + how the final
   price is set.
4. Bot: "Want me to send the link to book [DOG]'s first visit, or would you
   like [OWNER] to message you with times?"
5a. Link path: send booking link. Tag contact "link sent."
5b. Human path: tag "needs owner," notify owner, tell customer when to expect
    a reply.
6. If no tap or reply within 20 hours: one follow-up inside the 24-hour window
   (never to anyone who said no or stop, who was handed to a person, or who has not
   answered step 2; ask them step 2 again instead):
   "Still happy to help with [DOG]'s groom. Here's the booking link again: [LINK]"
7. Handoff triggers at any step: see handoff-and-lead-qualification.md
```

Step 6 is where most DM leads are lost or saved: it must fire before the 24-hour window closes.

Full conversation wording is in [conversation-design-and-scripts.md](conversation-design-and-scripts.md).

## Content hooks that start the conversation

- "Comment PRICE and I'll DM you our price guide by size."
- Story sticker: "DM us your dog's breed for a quote."
- Before/after Reel caption: "Doodle parents: DM 'DOODLE' for what a full groom includes and how often to book."
- Link in bio pointing to `ig.me/m/[yourhandle]`, which opens a DM directly.
- Click-to-message ads to people within your service radius; see [`ai-paid-ads`](../ai-paid-ads/_overview.md).

Scripts and Reel ideas belong to [`ai-short-video`](../ai-short-video/_overview.md) and [`ai-pet-photo-and-video-content`](../../ai-x-pet-marketing/ai-pet-photo-and-video-content/_overview.md).

## Facebook Messenger

Same tools, same rules. Messenger matters most for groomers whose clients skew older, in small towns, and where local Facebook groups drive referrals. One specific habit: when someone recommends you in a community group, the prospect often messages your Page directly. An agent on Messenger catches those at night.

## WhatsApp

In the US, WhatsApp is a minor channel for grooming inquiries overall but a primary one in many Spanish-speaking, Brazilian, South Asian and other immigrant communities (unsourced, based on general usage patterns). If your clients use it:

- The free **WhatsApp Business app** gives you a business profile, quick replies, away messages and a catalog. Meta Business Agent is offered on it, subject to the rollout and plan notes above.
- Google Business Profile lets eligible profiles show a WhatsApp button ([Google help](https://support.google.com/business/answer/14919056?hl=en)); see [sms-text-back-and-google-profile-messaging.md](sms-text-back-and-google-profile-messaging.md).
- The WhatsApp Business Platform (API) is what third-party tools use. Meta moved it to per-message pricing on July 1, 2025, and replies to customer-started chats inside the service window have been free since November 1, 2024, with further pricing changes scheduled for August 1 and October 1, 2026 ([Meta pricing documentation](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing)). Third-party summaries of the October 2026 change conflict; read Meta's page or ask your tool vendor before assuming service replies remain free.

For the replies a person should send, see [Instagram and Facebook DM](../../../05-lead-conversion/general/chat-dm-and-gbp-messaging/instagram-and-facebook-dm.md), and for turning post comments into conversations, [comments to DM](../../../05-lead-conversion/general/chat-dm-and-gbp-messaging/comments-to-dm.md).

## How a groomer makes money with this

1. Switch Instagram to a professional account, link it to your Facebook Page, and check Meta Business Suite for the Business Agent option. If it is there, load your fact sheet and test it for a week.
2. If it is not there, or it cannot do comment-to-DM, use ManyChat Pro (about $29 to $39/month as of Dec 2026) with the flow above.
3. Add one DM call to action to every before/after post for a month and count DMs started, quotes given, and first grooms booked.
4. Build the 20-hour follow-up message. It is one extra message and recovers leads that would otherwise expire at the 24-hour mark.
5. Turn on phone notifications for handoffs and reply by hand to anything tagged "needs owner" the same day.
6. Do not broadcast promotions by DM. Move booked clients to text or email, with consent, for rebooking reminders: [`ai-rebooking-and-winback`](../../ai-x-pet-marketing/ai-rebooking-and-winback/_overview.md).
