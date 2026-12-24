---
title: Core Automated Flows
domain: marketing
type: email-sms-marketing
angle: core-automated-flows
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [frameworks.md, scripts-and-templates.md, segmentation.md, ../booking-funnel/reminders-and-confirmations.md, ../retention-loyalty-memberships/rebooking-systems.md, ../lapsed-customer-reactivation/win-back-sequences.md, ../reviews-reputation/review-request-system.md, ../referrals-word-of-mouth/asking-for-referrals.md, ../marketing-automation-crm/automation-map.md, ../upsell-cross-sell-average-ticket/frequency-upsell.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Core Automated Flows

Flows are messages triggered by a date or an action. They do the heavy lifting: in Klaviyo's data, email flows click at 5.58% versus 1.69% for campaigns, and SMS flows at 9.65% versus 5.6% ([email](https://www.klaviyo.com/products/email-marketing/benchmarks), [SMS](https://www.klaviyo.com/products/sms-marketing/benchmarks) benchmarks). Those are ecommerce figures; the grooming equivalent of "abandoned cart" is "due for a groom and not booked".

Word-for-word copy for every flow is in [scripts-and-templates.md](scripts-and-templates.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The eight flows, in build order

| # | Flow | Trigger | Channel | Consent needed | Owner file for depth |
|---|---|---|---|---|---|
| 1 | Confirmation, reminder, ready-for-pickup | Booking created; T-48h / T-24h; groom complete | SMS + email | Transactional | [../booking-funnel/reminders-and-confirmations.md](../booking-funnel/reminders-and-confirmations.md) |
| 2 | Rebook prompt | Cycle date reached, no future appointment | SMS, email backup | Marketing (treat as marketing to be safe) | [../retention-loyalty-memberships/rebooking-systems.md](../retention-loyalty-memberships/rebooking-systems.md) |
| 3 | New-client welcome / second visit | First completed visit | Email + SMS | Marketing | this file |
| 4 | Review request | Visit completed and paid: **every client, never filtered by satisfaction**. If something went wrong, resolve it first, then ask | SMS | Marketing | [../reviews-reputation/review-request-system.md](../reviews-reputation/review-request-system.md) |
| 5 | Overdue nudge | 1.25x-1.5x cycle, no booking | SMS + email | Marketing | this file |
| 6 | Win-back | 2x cycle or 90+ days | Email + SMS | Marketing | [../lapsed-customer-reactivation/win-back-sequences.md](../lapsed-customer-reactivation/win-back-sequences.md) |
| 7 | Abandoned booking / unanswered enquiry | Started booking or enquired, no appointment in 2h-24h | SMS or email | Depends on what they agreed to | [../booking-funnel/missed-calls-and-speed-to-lead.md](../booking-funnel/missed-calls-and-speed-to-lead.md) |
| 8 | Milestones | Pet birthday, 1-year anniversary, 5th visit | Email (SMS optional) | Marketing | this file |

## Flow 2: Rebook prompt (the money flow)

**Logic:** each client has a target interval (default 6 weeks; set per pet). The cleanest result is rebooking at checkout; this flow catches everyone who left without a next appointment.

| Step | Timing | Channel | Content |
|---|---|---|---|
| 2a | 10 days before cycle date | SMS | "Bella is due around [date]. Any change in health, or any bite, since last time? Tell us first, then pick a time" + link; STOP line |
| 2b | 3 days later, if no booking | Email | Same ask, shows 2-3 open slots and asks about any change in health, or any bite, before we confirm; photo from last groom if available |
| 2c | On cycle date, if no booking | SMS | Short, specific: two named slots with the usual groomer, plus "Any change in health, or any bite, since last time? We'll confirm once you reply" |

**Exit:** any future appointment booked; reply received (route to a human); opt-out.
**Suppress:** members with standing appointments; clients with a note "books by phone only".
**No discount.** This flow sells convenience and coat health, not price.

Why 10 days before: popular groomers are booked 1-3 weeks out (unsourced estimate), so a prompt on the due date produces an appointment two weeks late. Set lead time equal to your typical booking lead time.

## Flow 3: New-client welcome / second visit

The second visit is where a customer becomes a client.

| Step | Timing | Channel | Content |
|---|---|---|---|
| 3a | Same day, just before 3c | SMS | Thank-you, photo if taken, "reply with any questions about the cut. If [Pet] seems hurt or unwell, call your vet first, then us" |
| 3b | Day 1 | Email | Who we are, what your groomer noted, coat-care tip for the breed, how to rebook, policies in brief |
| 3c | 30-120 minutes after pickup; one reminder at day 3 | SMS, reminder by email | Review request to every client (Flow 4), in the same thread as 3a |
| 3d | Day 14 | Email | Recommended schedule for this coat; explain how 6 weeks helps avoid matting fees; invite to pre-book |
| 3e | Cycle date minus 10 days | — | Hand off to Flow 2 |

**Optional incentive:** a second-visit bounce-back (e.g., free nail grind or $10 add-on credit if rebooked within 8 weeks) rather than a discount on the base groom. Economics in [../offers-pricing-psychology/first-visit-offers.md](../offers-pricing-psychology/first-visit-offers.md).

## Flow 5: Overdue nudge

| Step | Timing | Channel | Content |
|---|---|---|---|
| 5a | 1.25x cycle (about day 52 on a 6-week cycle) | SMS | Friendly check-in that asks about any change in health, or any bite; booking link |
| 5b | 1.5x cycle (about day 63) | Email | Coat-health angle: mats form, longer grooms cost more; a mat round a leg, tail, ear or neck, or sore skin, means vet first. Show openings and ask about any change in health, or any bite |
| 5c | 2x cycle | — | Move to win-back (Flow 6), where offers are considered |

Keep it guilt-free. Ask a question ("Any change in health, or any bite, since last time? If not, want me to look for a spot?") because replies are easy and convert through conversation.

## Flow 8: Milestones

- **Pet birthday / gotcha day:** email with a small gift tied to a visit (free bandana, blueberry facial) valid 30 days. Leave out any pet that has died, is ill or has an open complaint. Cheap, on-brand, drives a booking.
- **Fifth visit or one year:** thank-you plus referral ask ([../referrals-word-of-mouth/asking-for-referrals.md](../referrals-word-of-mouth/asking-for-referrals.md)) and membership invitation ([../retention-loyalty-memberships/membership-design.md](../retention-loyalty-memberships/membership-design.md)).

## Rules that apply to every flow

**Consent first.** Send the texts in Flows 2 to 8, review requests included, only to clients with prior express written consent on file: a box they ticked themselves, or a keyword they texted. Being a client is not consent. Put "Reply STOP to opt out" in each one. Everyone else gets email; in Canada email needs consent too ([US](../legal-compliance/tcpa-sms-and-calls.md), [Canada](../legal-compliance/canada-casl.md)).

1. **One exit per goal.** Booked means the flow stops immediately. So does a pet that is ill, was hurt or has died: stop every flow for that pet the same hour.
2. **Quiet hours.** Send automated marketing texts 10am-7pm local time, Monday-Saturday; never on legal holidays. This one rule fits inside every federal and state window checked in [../legal-compliance/tcpa-sms-and-calls.md](../legal-compliance/tcpa-sms-and-calls.md).
3. **Priority order when flows collide:** transactional > rebook > welcome > overdue > review > milestone > campaigns.
4. **Replies go to a person** within business hours, who asks about any change in health, or any bite, before confirming a slot. A booking link must ask the same. An unanswered reply to an automated text is a lost booking. Set an instant answer that says "If your pet is hurt or unwell, call a vet now", and phone that client first.
5. **Per-pet, not per-owner, timing**, but one message per owner: "Bella and Max are due".
6. **Test with your own number** every quarter; booking-software updates silently break triggers.

## What "good" looks like

| Flow | Starter target | Basis |
|---|---|---|
| Rebook prompt: booked within 7 days of first message | 25-40% of recipients | unsourced estimate; vendor Franpos cites 20-35% booking within three days of a post-pickup nudge ([Franpos](https://franpos.com/pet-grooming-marketing-campaigns)), unverified methodology |
| New clients returning for visit 2 within 10 weeks | 50-65% | unsourced estimate; EZ Texting claims drip sequences lift rebooking from 30-40% to 50-65% ([EZ Texting](https://www.eztexting.com/use-cases/hospitality/pet-services)), vendor figure from its own platform data |
| Overdue nudge: booked within 14 days | 10-20% | unsourced estimate |
| Birthday email: redemption | 5-15% | unsourced estimate |

Measure your own numbers; see [metrics.md](metrics.md).

## How a groomer makes money with this

- Turn on Flow 2 today, by text for clients with written marketing consent and by email for the rest, with a 10-day lead and an exit on booking. On a hypothetical 600-client list where 40% leave without rebooking, about 240 clients enter the flow each cycle; if 30% book, that is 72 bookings, but most of those clients would have come anyway, only later. The realistic gain in [revenue-impact.md](revenue-impact.md) is about 86 extra visits a **year**.
- Add Flow 3 and measure first-to-second-visit conversion monthly; each 10-point lift on 20 new clients a month is 2 extra retained clients a month, each worth about $510 more revenue, or $203 of contribution, in the first year.
- Write per-pet intervals into the client record at checkout ("4 weeks", "6 weeks", "8 weeks") so triggers fire on the right date.
- Assign one person to answer replies to automated texts by end of day, and to phone anyone with a hurt or unwell pet first.
