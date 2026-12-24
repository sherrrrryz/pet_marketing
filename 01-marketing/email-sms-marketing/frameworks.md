---
title: Email and SMS Marketing — Frameworks and Mental Models
domain: marketing
type: email-sms-marketing
angle: frameworks
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [fundamentals.md, core-automated-flows.md, segmentation.md, sms-strategy.md, ../customer-lifetime-value-unit-economics/clv-calculation.md, ../retention-loyalty-memberships/churn-diagnosis.md, ../growth-strategy-frameworks/capacity-vs-demand-diagnosis.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Frameworks and Mental Models

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## 1. The lifecycle map: one message job per stage

Every client is in exactly one stage. Each stage has one job and one primary flow.

| Stage | Definition (example thresholds) | Job | Primary message |
|---|---|---|---|
| Lead | Enquired or started booking, no visit | Get first booking | Speed-to-lead reply, abandoned-booking nudge |
| New | 1 completed visit | Get visit 2 | Welcome + second-visit flow |
| Active | 2+ visits, last visit within 1.25x their cycle | Keep the cycle, raise ticket | Rebook prompt, add-on and membership messages |
| At risk | 1.25x-2x cycle since last visit | Recover before they switch | Overdue nudge |
| Lapsed | More than 2x cycle | Win back | See [../lapsed-customer-reactivation/win-back-sequences.md](../lapsed-customer-reactivation/win-back-sequences.md) |
| Advocate | 4+ visits, left a review or referred | Multiply | Referral ask, VIP early access |

Thresholds are starting points (unsourced estimate); calibrate with your own visit data via [segmentation.md](segmentation.md).

## 2. Flows before campaigns

Benchmarks from ecommerce consistently show triggered messages earning far more per send than broadcasts: Klaviyo reports flow revenue per recipient nearly 18x campaigns ([Klaviyo](https://www.klaviyo.com/products/email-marketing/benchmarks)); Omnisend reports $2.87 per automated send versus $0.18 per scheduled campaign ([Omnisend 2026 report](https://www.omnisend.com/resources/reports/2026-ecommerce-marketing-report/)). The reason transfers directly to grooming: a flow reaches a person at the moment the need exists.

Build order:

1. Transactional (confirmation, reminder, pickup).
2. Rebook prompt.
3. New-client welcome / second visit.
4. Review request.
5. Overdue nudge and win-back.
6. Only then: newsletter and promotional campaigns.

## 3. Channel-choice matrix

Ask two questions of any message: *Is it time-sensitive?* and *Does it need explaining?*

| | Needs explaining: no | Needs explaining: yes |
|---|---|---|
| **Time-sensitive: yes** | SMS (opening today, pickup ready, rebook link) | SMS with link to a page, plus email backup (holiday booking deadline) |
| **Time-sensitive: no** | Either; default to email to save SMS budget and goodwill | Email (price change, membership launch, coat-care advice) |

## 4. The frequency budget

Treat each client's attention as a budget you spend.

- **SMS:** 2-4 marketing texts per client per month, transactional texts on top (unsourced estimate). Over-frequency is the usual cause of opt-outs in practice (unsourced estimate), so measure opt-outs per send rather than trusting a rule of thumb.
- **Email:** 1-4 per month.
- **Rule of one:** no client gets more than one marketing message from you on the same day across channels. Flows outrank campaigns: if someone is mid-welcome-flow, suppress the newsletter promo.
- **Watch the meter:** if SMS opt-outs pass 0.5% on a send, review it; if they exceed 1%, or email unsubscribes exceed 0.5%, you overspent (on lists under 200 one person moves the rate, so look at several sends; thresholds are unsourced estimates; see [benchmarks.md](benchmarks.md)).

## 5. Value-to-ask ratio

Count the last five messages a client received. At least three should be useful to them without buying anything (reminder, pet photo, care tip, schedule news). Lists that receive only offers train clients to wait for discounts and to opt out. For discount discipline see [../offers-pricing-psychology/discounting-rules.md](../offers-pricing-psychology/discounting-rules.md).

## 6. Capacity-aware messaging

Before any campaign, classify the next 14 days:

| Calendar state | Message type |
|---|---|
| Under 70% booked | Demand creation: overdue nudges, opening alerts, limited offer on slow days |
| 70-90% | Shaping: push specific open slots, off-peak days |
| Over 90% | Yield: add-ons, pre-booking the next visit, waitlist, membership; no discounts |

Percent thresholds are unsourced estimates. The point is that a text blast is a lever on demand, and demand above capacity is worth nothing.

## 7. RFM for a groomer

Recency, Frequency, Monetary value reduces to three fields you already have:

- **Recency:** days since last completed groom divided by the client's usual interval ("cycle ratio").
- **Frequency:** visits in the last 12 months.
- **Monetary:** average ticket.

Cycle ratio drives timing; frequency and ticket decide how much effort or incentive a client deserves. Full treatment in [segmentation.md](segmentation.md).

## 8. Message anatomy: trigger, one job, one action, exit

Every automated message should be written on one line:

> **When** [trigger] **and** [condition], send [channel] that asks for [one action]; **stop if** [exit].

Example: *When 35 days have passed since the last groom, no future appointment exists and written marketing consent is on file, send an SMS asking the client to tap a booking link; stop if they book or reply.*

If you cannot write the line, the flow is not ready.

## 9. Permission as an asset

List value = contacts x consent coverage x engagement. A 900-contact list with 40% SMS consent has 360 textable clients. Raising consent coverage to 70% adds 270 reachable clients without acquiring anyone. Treat the consent rate at intake as a KPI ([metrics.md](metrics.md)).

## How a groomer makes money with this

- Write the one-line anatomy for each of your current automations; fix any with no exit rule (the classic bug is a rebook text sent to someone who already booked).
- Check the calendar state every Monday and pick the week's message type from the capacity table.
- Audit the last five messages your best client received. If four were offers, replace the next promo with a useful one.
- Compute SMS consent coverage. Each 10 points of coverage on a 600-client list is 60 more people your rebook and openings texts can reach.
