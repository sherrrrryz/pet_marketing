---
title: The Review Request System
domain: marketing
type: reviews-reputation
angle: review-request-system
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [scripts-and-templates.md, review-platform-policies.md, tools-and-vendors.md, metrics.md, ../email-sms-marketing/core-automated-flows.md, ../email-sms-marketing/list-building-and-consent.md, ../legal-compliance/tcpa-sms-and-calls.md, ../marketing-automation-crm/automation-map.md, ../booking-funnel/new-client-intake.md]
sourcing: mixed
last_updated: 2026-12-24
---

# The Review Request System

A review request system is a routine that makes one honest ask of every client, at the right moment, through the easiest channel, with one reminder, and then stops. It has six parts.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## 1. Who gets asked: everyone, once

- **Every client**, not just the happy-looking ones. Google prohibits selectively soliciting positive reviews and prohibits discouraging negative ones ([Google](https://support.google.com/contributionpolicy/answer/7400114)).
- **Once per client per platform.** A person can hold only one Google review per business (they can edit it), so a regular who has already reviewed should be excluded from future asks. A regular who ignored the first ask can be asked once more at a visit six or more months later. Keep a "reviewed: yes / date" field in the client record ([`../marketing-automation-crm/data-hygiene-and-fields.md`](../marketing-automation-crm/data-hygiene-and-fields.md)).
- **Not staff, family, friends, vendors or the owner's second account.** Conflict-of-interest reviews are barred by Google and insider reviews need disclosure under the FTC rule ([FTC Q&A](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers)).

Consequence: after the backlog of existing clients is worked through, your review pace is capped by new-client flow plus regulars who had not yet reviewed. A shop adding 15 new clients a month, asking 90% and converting 15%, earns about 2 new reviews a month from new clients (15 × 0.9 × 0.15; hypothetical). Twelve-month targets built on this limit: [`review-velocity-plan.md`](review-velocity-plan.md).

## 2. Trigger: the completed, paid appointment

Tie the ask to checkout, not to a calendar blast. The trigger is "appointment marked complete and paid". Exceptions to build in:

- **Hold the ask** if the visit had an incident (nick, a dog that could not be finished, a pricing dispute). Hold means you resolve it first and then ask — not that the client is removed from the list. Asking in the middle of an unresolved complaint is tone-deaf; dropping unhappy clients permanently is gating.
- **First visit** is the highest-value ask: the client's memory of choosing you from reviews is fresh.

## 3. Timing: within about two hours of pickup

The emotional peak is pickup: clean dog, wagging, photos being taken. A text arriving while the client is still admiring the haircut gets acted on; one arriving three days later gets ignored (unsourced judgment; BrightLocal likewise advises asking when a transaction is completed rather than in bulk — [guidelines](https://www.brightlocal.com/learn/review-platform-guidelines/)). Grooming software such as MoeGo lets you schedule the message immediately, 30 minutes, 1 hour or 2 hours after checkout ([MoeGo help](https://help.moego.pet/en/articles/11369533-moego-marketing-review-booster)).

Sequence:

1. **At pickup (in person, 10 seconds):** the verbal ask. It means the text that follows is expected.
2. **+30 to 120 minutes:** text with the direct review link. If you send a groomed-dog photo, send it in the same thread first.
3. **+3 days:** one reminder to non-responders, by the other channel if you have it (email if the first was SMS).
4. **Stop.** Two touches total.

## 4. Channel: text first, email second, QR at the counter

- **Text** gets the best response (vendor data: 38% response vs 27% for email — [Birdeye](https://birdeye.com/blog/review-request-trends-2025)). Review-request texts are still business texts: you need the consent your state and the TCPA require, and an opt-out. See [`../legal-compliance/tcpa-sms-and-calls.md`](../legal-compliance/tcpa-sms-and-calls.md) and collect consent at intake ([`../email-sms-marketing/list-building-and-consent.md`](../email-sms-marketing/list-building-and-consent.md)).
- **Email** for clients without SMS consent and for the reminder.
- **QR code** on a counter sign, the checkout tablet, the report card and — for mobile groomers — a card left with the dog. Google generates the link and QR from the Business Profile on a computer: Read reviews → Get more reviews ([Google](https://support.google.com/business/answer/16816815)).

Always link straight to the Google review form, never to your homepage or a "choose a site" page with ten logos.

## 5. The message

Rules that keep it both effective and compliant:

- Short, personal, uses the pet's name, signed by a person.
- Asks for an **honest** review; never says "5-star".
- No reward of any kind. Google bars discounts, free services or goods in exchange for a review ([Google](https://support.google.com/business/answer/3474122)).
- Does not suggest what to write: no topics, breeds, services, neighborhoods or groomer names. Google says merchants should not request that specific content be included ([Google](https://support.google.com/contributionpolicy/answer/7400114)). An open line such as "in your own words" is fine; the table of allowed and disallowed asks is in [`review-platform-policies.md`](review-platform-policies.md).
- Offers a private channel in the same message for anything that was not right — to everyone.

Word-for-word versions: [`scripts-and-templates.md`](scripts-and-templates.md).

## 6. People and accountability

- **Owner of the routine:** one named person (front desk lead or the solo groomer).
- **Daily:** verify asks went out for every completed appointment; log incidents put on hold.
- **Weekly:** count asks, new reviews, and replies outstanding ([`metrics.md`](metrics.md)).
- **Staff motivation:** celebrate reviews in the team chat and tie recognition to the *ask rate* (did every client get asked) rather than to the number of reviews or to being named in them. Google's policy names both asking staff for a certain number of reviews and asking staff to solicit reviews that identify them as things merchants may not do ([Google](https://support.google.com/contributionpolicy/answer/7400114)).

## Working through the backlog safely

A shop with 300 active clients and 12 reviews is tempted to text everyone on Saturday. Don't: Google treats unusual volumes or patterns of reviews as a manipulation signal ([Google](https://support.google.com/contributionpolicy/answer/7400114)), and reviews caught by its automated filters are not restored ([Google](https://support.google.com/business/answer/10313341)). Instead:

- Ask each existing client **at their next visit** using the normal sequence. With a 4-8 week cycle (unsourced estimate) the whole base is covered in two months, at a natural pace.
- Do not set up a tablet or shop Wi-Fi station for reviews. Many reviews from one device or network look like fraud (unsourced, widely reported by local SEO practitioners), and Google bars requiring or pressuring customers to review while on the premises. A QR code they can scan or ignore is fine; Google suggests displaying one ([Google](https://support.google.com/business/answer/16816815)).

## A warning about "rating first" automations

Several tools, including grooming software, ask the client for a 1-5 rating by text and send the public review link only above a threshold you choose ([MoeGo help](https://help.moego.pet/en/articles/11369533-moego-marketing-review-booster) describes thresholds of 5, 4+ or 3+). MoeGo does not call this gating; we do, because clients below the threshold get a different message. It conflicts with Google's policy and Yelp's, and the FTC says asking only customers you expect to be positive could violate the FTC Act. Even the lowest threshold still filters. Either put the same public link in the low-rating message, or leave the feature off and send an ordinary post-visit text with the link to everyone. What the vendor documents: [`tools-and-vendors.md`](tools-and-vendors.md). Never include a Yelp link in any request (Yelp prohibits asking — see [`review-platform-policies.md`](review-platform-policies.md)).

## What about Facebook, Nextdoor and others?

Run Google as the default until you pass 50 reviews. Then rotate: clients who already reviewed on Google can be asked, once, for a Facebook recommendation or a Nextdoor recommendation if they mention using those. Do not ask anyone to paste the same text on several sites in one message; it reads as a chore.

## Expected yield (hypothetical example)

Solo groomer, 6 dogs a day, 5 days a week = 30 appointments a week, about 110 distinct clients in the first 5 weeks. Ask rate 95%, conversion 20% (unsourced planning rate from [`benchmarks.md`](benchmarks.md)) → about 21 reviews in 5 weeks, clearing the 20-review threshold. After that, 8 new clients a month × 20% ≈ 1-2 new reviews a month plus late responders.

## How a groomer makes money with this

- Build the two-touch sequence in whatever you already use (booking software automation, or a saved text on the phone). Before you switch it on: text only clients with [written consent to marketing texts](../legal-compliance/tcpa-sms-and-calls.md), add a STOP line, send 10am-7pm Monday to Saturday (not legal holidays), pause it after an injury or dispute, and leave out clients who have already reviewed. Email or give a QR card to everyone else (in Canada, email needs consent too).
- Add the 10-second verbal ask to the pickup routine for every groomer and front-desk person.
- Add "reviewed on Google (date)" to client records so regulars are not asked twice.
- Review the log each Friday; if the ask rate is under 90%, the leak is the routine, not the clients.
