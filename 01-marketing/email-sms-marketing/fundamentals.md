---
title: Email and SMS Marketing — Fundamentals
domain: marketing
type: email-sms-marketing
angle: fundamentals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, frameworks.md, list-building-and-consent.md, deliverability-and-10dlc.md, ../legal-compliance/tcpa-sms-and-calls.md, ../legal-compliance/can-spam.md, ../marketing-automation-crm/crm-fundamentals.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Fundamentals

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Owned vs rented vs paid

- **Owned:** your client list (email addresses, mobile numbers, consent records). You decide when to send and pay cents per message.
- **Rented:** social followers and your Google Business Profile audience. The platform decides who sees a post.
- **Paid:** ads. Reach stops when the budget stops.

A groomer's list is small (hundreds to a few thousand contacts) but extremely valuable because every contact is a local pet owner who already paid you.

## Key definitions

| Term | Meaning |
|---|---|
| **Campaign / broadcast** | One message sent to many people at a time you choose (newsletter, holiday booking notice). |
| **Flow / automation** | A message triggered by something a client does or a date (first visit, 6 weeks since last groom, birthday). |
| **Transactional message** | Facilitates a transaction already agreed: confirmation, reminder, "Bella is ready for pickup", receipt. |
| **Marketing message** | Promotes a service, offer or sale: "$10 off teeth brushing this week", "book your holiday groom". |
| **Opt-in / consent** | The client's recorded agreement to receive a type of message. |
| **Opt-out** | Unsubscribe link (email) or replying STOP (SMS). |
| **ESP** | Email service provider (Mailchimp, Klaviyo, Constant Contact, or your booking software's email tool). |
| **A2P 10DLC** | "Application-to-person, 10-digit long code": the US carrier system for registering business texting on normal local numbers. |
| **Segment** | A slice of the list defined by data (e.g., doodle owners, no visit in 10+ weeks). |
| **Deliverability** | Whether a message reaches the inbox / handset rather than spam or a carrier block. |

## Transactional vs marketing: why the line matters

The same client can be fine to text a reminder but not fine to text a promotion.

- **Email (US, CAN-SPAM):** you may email commercial messages without prior opt-in, but every commercial email needs honest headers and subject, a physical postal address, and a working opt-out honored within 10 business days; the opt-out mechanism must work for at least 30 days after sending. Penalties run up to $53,088 per violating email ([FTC compliance guide](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)). A message whose primary purpose is transactional is largely exempt, but the FTC reads that category narrowly, and a mixed message is judged by its subject line and whether the transactional content comes first (same source).
- **SMS (US, TCPA):** marketing texts sent with automated technology require the recipient's prior express **written** consent; informational texts (reminders, pickup notices) need a lower level of consent, generally satisfied when the client gives you the number for that purpose. Damages can reach $500 per text, or $1,500 if willful. Details, state "mini-TCPA" laws and quiet hours: [../legal-compliance/tcpa-sms-and-calls.md](../legal-compliance/tcpa-sms-and-calls.md).
- **Canada (CASL):** email and SMS both need consent (express or a time-limited implied consent from an existing business relationship). See [../legal-compliance/canada-casl.md](../legal-compliance/canada-casl.md).

Practical rule: **a reminder that adds "and get 10% off nail grinding" has become a marketing message.** Keep promotions out of transactional templates unless the recipient has marketing consent.

## What each channel is good at

| | Email | SMS |
|---|---|---|
| Cost per send | Fractions of a cent | Roughly 1-8 cents per segment depending on tool (see [sms-strategy.md](sms-strategy.md)) |
| Length | Long, images, multiple links | 160 characters per segment; one idea, one action |
| Speed of read | Hours to days | Minutes |
| Tolerance for frequency | 2-4 per month is ordinary | 2-4 marketing texts per month is the ceiling for most shops (unsourced estimate) |
| Consent bar (US) | Opt-out model | Written opt-in for marketing |
| Best for | Newsletter, education, price-change notices, membership explanation, photo content | Rebook prompts, last-minute openings, reminders, two-way conversation |
| Weakness | Promotions tab, Apple privacy inflates opens | Intrusive if overused; carrier filtering; per-message cost |

Use both: SMS for time-sensitive, single-action messages; email for anything that needs explaining.

## The consent ladder

1. **No consent:** number or email collected with no disclosure. Only strictly necessary service contact.
2. **Transactional consent:** client gave the number/email for appointment communication. Reminders, confirmations, pickup notices.
3. **Email marketing permission:** client did not object to email (US) or opted in (best practice everywhere, required in Canada).
4. **SMS marketing consent:** client actively agreed, in writing (a checkbox or a texted keyword counts), to recurring marketing texts from you, with the disclosures in [list-building-and-consent.md](list-building-and-consent.md).

Store the rung, the date, the source (intake form, keyword, web form) and the exact wording shown. That record is your defense in a dispute and is also what carriers ask for during 10DLC review.

## Three structural facts about a grooming list

1. **It is a client list, not a prospect list.** Messaging value comes from frequency, retention and ticket, not acquisition.
2. **The purchase cycle is known.** Coat growth sets a 4-8 week rhythm (unsourced estimate), so date-based triggers work unusually well.
3. **Capacity is the constraint.** A promotion that fills slots you would have filled anyway at full price destroys margin. Message to shape demand (off-peak days, cancellations, add-ons), not just to create it. See [../growth-strategy-frameworks/capacity-vs-demand-diagnosis.md](../growth-strategy-frameworks/capacity-vs-demand-diagnosis.md).

## How a groomer makes money with this

- Label every template in your software as transactional or marketing; strip offers out of transactional ones.
- Add two consent fields to the client record today: `email_marketing` and `sms_marketing`, each with a date and source.
- Decide the split once: reminders and pickup notices go by text, and so do rebook prompts for clients with written marketing consent; the monthly update, price notices and membership explanations go by email.
- Before discounting in any message, check next week's calendar. If you are 90%+ booked, send a "book ahead" or add-on message instead of an offer.
