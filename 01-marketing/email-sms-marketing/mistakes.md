---
title: Email and SMS Mistakes and Failure Modes
domain: marketing
type: email-sms-marketing
angle: mistakes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [list-building-and-consent.md, deliverability-and-10dlc.md, core-automated-flows.md, segmentation.md, sms-strategy.md, ../legal-compliance/tcpa-sms-and-calls.md, ../legal-compliance/can-spam.md, ../offers-pricing-psychology/discounting-rules.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Mistakes and Failure Modes

Grouped by what they cost: legal exposure, blocked messages, lost revenue, lost goodwill. Each has a fix you can apply this week.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Legal and consent

**1. Texting promotions to everyone with a phone number on file.**
A number given for appointment reminders is not marketing consent. US marketing texts need prior express written consent; exposure is per message. Fix: separate consent flag, send marketing only to flagged clients, backfill consent at the desk ([list-building-and-consent.md](list-building-and-consent.md)).

**2. Putting an offer inside a reminder.**
"Reminder: Bella at 10am tomorrow. Add a blueberry facial for $10!" turns a transactional text into marketing. Fix: keep templates pure, or send the upsell only to marketing-consented clients as a separate message.

**3. Pre-ticked or bundled consent.**
A checkbox ticked by default, or "by booking you agree to marketing texts", is weak consent and a common 10DLC rejection reason. Fix: unticked, separate, optional.

**4. Ignoring informal opt-outs.**
"Please stop" or "take me off" must be honored like STOP, and a STOP to a marketing text ends all marketing texts and calls, not just that list. The FCC's revocation rules, revised effective November 25, 2026, still center on honoring reasonable opt-out requests promptly ([Brownstein summary](https://www.bhfs.com/insight/new-tcpa-revocation-of-consent-rules-take-effect-on-november-25/)). Fix: daily inbox check, manual suppression, and a staff rule that any stop request is actioned the same day.

**5. No address or unsubscribe link in marketing email.**
CAN-SPAM requires both; opt-outs must be honored within 10 business days, with penalties up to $53,088 per email ([FTC](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)). Typical cause: sending "newsletters" by BCC from a personal mailbox. Fix: use an ESP.

**6. Texting at the wrong hour or to another state's rules.**
Scheduling a 7am blast, or forgetting that Texas-type laws set narrower windows ([Kelley Drye](https://www.kelleydrye.com/viewpoints/blogs/ad-law-access/texas-mini-tcpa-law-faqs-for-marketing-texts.md)). Fix: 10am-7pm Monday-Saturday, no legal holidays, as a hard default ([why](../legal-compliance/tcpa-sms-and-calls.md)).

**7. Buying or borrowing a list.**
Includes "the list from the shop I used to work at" and partner lists. Illegal for SMS marketing, ruinous for email reputation, and a breach of trust. Fix: none; do not do it.

**8. Canadian clients treated under US rules.** See [../legal-compliance/canada-casl.md](../legal-compliance/canada-casl.md).

## Technical and deliverability

**9. Sending from @gmail.com through an email tool.**
Fails authentication; lands in spam or bounces. Fix: own domain, SPF, DKIM, DMARC ([deliverability-and-10dlc.md](deliverability-and-10dlc.md)).

**10. Unregistered texting number.**
Unregistered 10DLC traffic is surcharged at $0.010 to $0.012 per message and often blocked ([Bandwidth](https://www.bandwidth.com/support/en/articles/12823178)). The shop usually finds out when clients say "I never got the reminder". Fix: ask the vendor for registration status and delivery rate.

**11. Sloppy 10DLC submission.**
Legal name not matching the EIN, no privacy policy, no visible opt-in: rejection, a week or more lost, and with some vendors another $15 ([fees](deliverability-and-10dlc.md)). Fix: checklist first.

**12. Two systems, unsynced opt-outs.**
Client replies STOP to the SMS tool; the booking software keeps texting. Fix: one system of record for consent, or a daily sync.

**13. Never cleaning the list.**
Dead addresses and disengaged contacts drag down reputation; with small lists one spam complaint exceeds Google's 0.1% guidance ([Google](https://support.google.com/a/answer/81126)). Fix: sunset rule at 12 months.

**14. Public link shorteners and image-only emails.** Both trigger filtering (unsourced estimate). Fix: own-domain links; real text.

## Revenue mistakes

**15. Campaigns before flows.**
Owners write a newsletter while no rebook prompt exists. Every dataset shows automated messages out-earning broadcasts per send by an order of magnitude ([Klaviyo](https://www.klaviyo.com/products/email-marketing/benchmarks), [Omnisend](https://www.omnisend.com/resources/reports/2026-ecommerce-marketing-report/)). Fix: build order in [core-automated-flows.md](core-automated-flows.md).

**16. Flows with no exit.**
A rebook text to a client who booked yesterday; an overdue nudge to a member with a standing appointment. Fix: "no future appointment" condition on every booking-seeking flow.

**17. Discounting to the whole list.**
Most redeemers would have come anyway, so the discount is pure margin loss, and clients learn to wait. Worked example in [segmentation.md](segmentation.md). Fix: target at-risk and lapsed only; prefer add-on value over percent-off ([../offers-pricing-psychology/discounting-rules.md](../offers-pricing-psychology/discounting-rules.md)).

**18. Promoting when full.**
Texting an offer during a week that is 95% booked creates disappointed callers. Fix: capacity check before each send ([frameworks.md](frameworks.md)).

**19. Rebook prompt sent on the due date.**
If you are booked two weeks out, the appointment lands two weeks late and the annual visit count falls. Fix: lead time equals booking lead time.

**20. One interval for every dog.**
A default 6-week trigger for an 8-week lab is nagging, and for a 4-week poodle is late. Fix: per-pet interval set by the groomer.

**21. No link, or a link to the homepage.**
Every extra tap loses bookings. Fix: deep link to the booking page, pre-selecting groomer and service where the software allows.

**22. Nobody answers replies.**
Automated texts invite replies; an unanswered "can you do Friday?" is a lost groom. Fix: named owner, 15-minute target in hours, hurt or unwell pets first, and an auto-reply after hours that says to call a vet now if a pet is hurt or unwell.

**23. Measuring opens.**
Opens are inflated by Apple Mail privacy features ([Litmus](https://www.litmus.com/blog/trends-in-email-marketing)). Fix: bookings and clicks ([metrics.md](metrics.md)).

**23a. Adding up every report.** The booking tool, the email tool and the texting tool each claim the same visit. Fix: count a visit once, and judge the total by visits per client ([metrics.md](metrics.md)).

## Goodwill mistakes

**24. Messaging about a pet that has died.**
Fix: a deceased flag that suppresses all pet-named automation, set the moment staff learn of it.

**25. Too many texts.**
Weekly blasts push opt-outs, and an SMS opt-out lasts until the client chooses to rejoin. Fix: cap at 2-4 marketing texts a month and review opt-outs per send.

**26. Wrong name, wrong pet, raw merge tags.**
"Hi {first_name}" or calling Bella "Max". Fix: fallback values, and a test send to yourself.

**27. Guilt-tripping overdue clients.**
"Your dog is suffering" copy damages the relationship. Fix: helpful, specific, no blame.

**28. Sending from "noreply".**
Tells clients you do not want to hear from them and forfeits replies. Fix: a monitored address and number.

**29. Staff texting clients from personal phones.**
No records, no opt-out handling, and the relationship walks out with the employee. Fix: business number only; written policy.

**30. Sharing a client's pet photo publicly from a text thread without permission.** See [../creative-production-photo-video/photo-release-and-consent.md](../creative-production-photo-video/photo-release-and-consent.md).

## Ten-minute self-audit

1. Is marketing consent stored separately with a date?
2. Do any transactional templates contain offers?
3. Does the From address use your own domain, passing SPF/DKIM/DMARC?
4. Is the texting number registered? What is the delivery rate?
5. Does every booking-seeking flow exit on "future appointment exists"?
6. Is there a deceased-pet flag?
7. How many marketing texts did your top client get last month?
8. Who answered the last five text replies, and how fast?
9. When was the last full-list discount, and what share of redeemers were already due?
10. When was the list last cleaned?

## How a groomer makes money with this

- Run the ten-minute audit today; items 3-5 are the usual hidden revenue leaks (silent reminder failures and mistimed rebook prompts).
- Replace the next whole-list discount with a targeted no-discount nudge and compare bookings and margin.
- Give one named person the text inbox; an unanswered "can you do Friday?" is a groom lost.
- Fix consent before scaling volume: the downside of one complaint dwarfs a year of SMS profit.
