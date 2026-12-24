---
title: Fundamentals of AI chat, text and DM agents for groomers
domain: ai
type: ai-lead-capture-chat-and-dm
angle: fundamentals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related:
  - _overview.md
  - conversation-design-and-scripts.md
  - knowledge-base-and-prompts.md
  - handoff-and-lead-qualification.md
  - tools-and-vendors.md
  - ../../foundations/ai-in-plain-english.md
  - ../../foundations/limits-and-hallucination.md
  - ../../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md
  - ../../../01-marketing/booking-funnel/fundamentals.md
sourcing: mixed
last_updated: 2026-12-24
---

# Fundamentals

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The job in one sentence

A messaging agent answers a pet owner's written question within seconds, at any hour, using only facts you approved, and then does one of three things: books the groom, collects the details and hands the conversation to you, or politely says you are not the right fit.

## Three kinds of "bot" you will see sold

| Kind | How it works | Good at | Bad at |
|---|---|---|---|
| **Auto-reply** | One canned message fires when a message arrives ("Thanks, we'll get back to you. If your pet is hurt or unwell, please call your vet now"). Built into Instagram, Facebook, Google Messages, most phone apps. | Acknowledging; setting expectations. | Answering anything. It does not shorten the time to a real answer. |
| **Rule-based flow** | Buttons and keywords lead down a decision tree you draw ("Tap: Prices / Hours / Book"). Classic ManyChat or Chatfuel flow. | Predictable paths, collecting the same five facts every time, comment-to-DM campaigns. | Anything typed in free text that you did not anticipate. |
| **AI agent** | A large language model reads the message, looks up your fact sheet (the "knowledge base"), writes a reply, and can call tools: check the calendar, create a lead, book, tag for a human. | Free-text questions, messy phrasing, Spanish and other languages, multi-question messages. | Facts you did not give it. Left unrestricted, it may guess. |

In practice the best setups are hybrids: a short rule-based opening that collects the essentials, an AI agent for the questions, and hard rules for when to stop and call a human.

## The five building blocks

Every setup, from a $0 Instagram auto-reply to a $600/month platform, is made of the same five parts.

1. **Entry points.** Where the message arrives: website widget, business text number, Instagram DM, Facebook Messenger, WhatsApp, the message or text button on your Google Business Profile, a QR code on the salon door, a "DM us GROOM" line in a Reel.
2. **The brain and its fact sheet.** The model plus the knowledge base it is allowed to answer from. The fact sheet matters more than the brand of the tool. A template is in [knowledge-base-and-prompts.md](knowledge-base-and-prompts.md).
3. **Actions.** What the agent can do besides talk: send your booking link, read real availability from your grooming software, create the appointment, take a deposit, save the lead with the dog's details. Most grooming software does not yet expose live availability to outside chat tools, so for many groomers the realistic action is "send the booking link with the right service preselected" or "collect details and hand off." See [grooming-software-ai-features](../../ai-x-pet-grooming/grooming-software-ai-features/_overview.md).
4. **Handoff.** The rule that says "stop, a person takes this," and the plumbing that makes sure the person actually sees it. Covered in [handoff-and-lead-qualification.md](handoff-and-lead-qualification.md).
5. **The record.** Every conversation and its outcome, so you can count inquiries, bookings and mistakes. Covered in [metrics-and-benchmarks.md](metrics-and-benchmarks.md).

If a vendor demo skips any of the five, ask about it.

## What an AI agent does well for a groomer

- Replies in under a minute at 9:40 pm, on Sunday, and while you are drying a Newfoundland.
- Answers the repetitive two thirds of questions: price ranges, breeds and sizes accepted, vaccine requirements, puppy policy, hours, location or service area, how long a groom takes, cancellation policy.
- Asks the qualifying questions you always forget to ask in a rushed reply: weight, coat type, date of last groom, any matting, behavior with handling.
- Handles several conversations at once, which matters after a Reel goes well or a competitor closes.
- Writes in the customer's language. Useful for Spanish-speaking clients in much of the US.

## What it does badly, and must not do

- **Quote an exact price for a dog it has not seen.** Coat condition changes the price. The agent should give a range and say the final price is confirmed at drop-off. See the quoting scripts in [conversation-design-and-scripts.md](conversation-design-and-scripts.md).
- **Judge matting or temperament from a description.** It can ask for a photo and route to you.
- **Give health advice.** Skin, ears, lumps, limping, sedation: the answer is "that is a question for your vet," and nothing more. If it sounds urgent (bleeding, collapse, a seizure, trouble breathing, cannot stand, a hurt eye), the answer is "call your vet or [EMERGENCY VET, PHONE] now", with an alert to you. See [pet-health-and-skin-detection](../../ai-x-pet-grooming/pet-health-and-skin-detection/_overview.md).
- **Handle complaints or injury reports.** Immediate handoff. If the pet may be hurt or unwell, it says to call a vet now first.
- **Invent policy.** An unrestricted model asked "do you offer anesthesia-free dental cleaning?" may answer yes. The instruction "if the fact sheet does not cover it, say you will check with the groomer" is the single most important line in the setup. Background: [limits-and-hallucination](../../foundations/limits-and-hallucination.md).
- **Negotiate.** Discounts and exceptions belong to the owner.

## Where chat sits in the booking funnel

Inquiry, answer, qualify, offer a time, book, confirm, show up. A messaging agent improves the first four steps. It does nothing for a booking page that is confusing or a calendar with no open slots for six weeks. If you are fully booked with a waitlist, the agent's job changes from "win the client" to "filter for the clients you want and start a waitlist," which is still valuable but is a different setup. The general funnel is described in [booking-funnel fundamentals](../../../01-marketing/booking-funnel/fundamentals.md).

## Chat versus voice

Many pet owners will not call; many others will only call. A text agent does not replace a phone answer. The usual order of adoption for a small shop is: (1) text and DM agent, because it is cheaper and lower risk since the customer can reread and you can audit every word; (2) missed-call text-back that feeds the same text agent; (3) a voice agent if missed calls are still a problem. Voice is covered in [`ai-receptionist-and-phone`](../../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md).

## Disclosure: say it is an assistant

Tell people at the start that they are talking to an automated assistant. Reasons:

- Meta's messaging policy requires automated chats to disclose themselves where the law requires it, at the start of the conversation and when a chat moves from a human to automation, and recommends it everywhere ([Meta Messenger Platform and Instagram Messaging policy](https://developers.facebook.com/documentation/business-messaging/messenger-platform/policy), read Dec 2026).
- A growing number of states have chatbot disclosure laws. Maine's Chatbot Disclosure Act took effect September 24, 2025 and covers businesses that use AI chatbots with consumers where a reasonable person could think they are talking to a human ([Fenwick summary](https://www.fenwick.com/insights/publications/chatbot-compliance-wave-californias-new-law-not-only-one-watch)). Bloomberg Law's tracker counted fifteen states with chatbot laws during 2026, and Washington's takes effect January 1, 2027 ([Bloomberg Law analysis](https://news.bloomberglaw.com/artificial-intelligence/ai-chatbot-laws-are-emerging-as-a-hot-ticket-item-for-states)). California has had a bot-disclosure statute for online sales since 2019 (Business and Professions Code section 17940 and following; stated from general knowledge, check the current text).
- It lowers the temperature when the bot gets something wrong.

This is not legal advice; rules differ by state, so check locally. The state-by-state detail belongs to [risks-and-compliance](../../risks-and-compliance/ai-disclosure-laws-by-state.md). A one-line opener is enough: "Hi, I'm the salon's AI assistant. I can answer questions and help you book. [OWNER NAME] steps in for anything I can't handle."

## Glossary

- **Knowledge base (KB):** the fact sheet the agent may answer from.
- **Containment / resolution rate:** share of conversations finished without a human. A vanity number unless paired with booking rate.
- **Handoff:** transfer of a conversation to a person, with a summary.
- **Messaging window:** on Instagram and Messenger, the period (24 hours for most actions) during which a business may reply after the customer's last message.
- **A2P 10DLC:** carrier registration required to send business texts from a normal 10-digit US number.
- **Speed to lead:** time from inquiry to first useful reply.

## How a groomer makes money with this

- Decide which of the three bot kinds you actually need. If 80% of your DMs are "how much for a [breed]?", a hybrid flow that asks breed, weight and last groom, gives a range, then asks about bites, health, age and vaccines before the booking link, will win more bookings than a canned auto-reply.
- Write down the ten questions you answered most last month. Those ten answers are the first version of your fact sheet.
- Set the rule today, before buying any tool: the bot gives ranges, never final prices; never gives health advice; always offers a human.
- Add the one-line AI disclosure to whatever you deploy.
- If your calendar is full for more than three weeks, configure the agent to qualify and waitlist rather than to "book now," and use the demand as evidence for a price increase (see [`ai-dynamic-pricing-and-quoting`](../../ai-x-pet-grooming/ai-dynamic-pricing-and-quoting/_overview.md)).
