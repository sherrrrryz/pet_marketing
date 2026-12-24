---
title: Lapsed Customer Reactivation — Overview
domain: marketing
type: lapsed-customer-reactivation
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [../retention-loyalty-memberships/rebooking-systems.md, ../retention-loyalty-memberships/churn-diagnosis.md, ../email-sms-marketing/core-automated-flows.md, ../legal-compliance/tcpa-sms-and-calls.md, ../customer-lifetime-value-unit-economics/clv-calculation.md, ../../03-pet-marketing/, ../../04-ai/]
sourcing: mixed
last_updated: 2026-12-24
---

# Lapsed Customer Reactivation — Overview

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What this type is

Lapsed customer reactivation (win-back) is the set of systems that bring back clients who **used to come and have stopped**: the dog that was on a 6-week cycle and has not been seen in 4 months, the first-timer who never came back, the family that drifted to a competitor after a price increase. It covers four things:

1. **Segmenting** the lapsed part of the database by how late each client is relative to their own expected rebooking interval (overdue vs at-risk vs lost).
2. **Always-on win-back sequences** that fire automatically as a client crosses each threshold (SMS, email, phone, mail).
3. **A one-time database reactivation campaign** that works through the whole backlog of old clients in 2-4 weeks.
4. **Win-back offers** — when to use none, when to add value, when to discount.

It does **not** cover keeping active clients on schedule (checkout rebooking, memberships, loyalty: see [`../retention-loyalty-memberships/`](../retention-loyalty-memberships/_overview.md)), the mechanics of sending texts and emails (see [`../email-sms-marketing/`](../email-sms-marketing/_overview.md)), or consent law (see [`../legal-compliance/tcpa-sms-and-calls.md`](../legal-compliance/tcpa-sms-and-calls.md)). Reactivation starts where the rebooking reminder ends.

## Why it matters for grooming revenue

- **The list may be bigger than you think.** A salon-software vendor says a "no visit in 90 days" filter typically surfaces 20-40% of client records, but shows no data ([Zenoti](https://www.zenoti.com/thecheckin/how-to-win-back-salon-clients)). No reliable retention rate is published for grooming, so count your own: any shop a few years old is likely to have a long list of lapsed dogs (unsourced estimate).
- **It is cheap to try.** These people already know where you are, what you charge and how their dog looks afterward. A text costs about a cent or two; a postcard under a dollar (see [`benchmarks.md`](benchmarks.md)).
- **The dog still needs grooming.** Unlike a lapsed gym member, a Doodle's coat keeps growing. The question is only whether the owner is going to you, a competitor, or doing a bad job at home.
- **It pays modestly, if you count honestly.** In the hypothetical 800-client salon in [`revenue-impact.md`](revenue-impact.md), 28 clients return but 12 would have come anyway. The 16 extra clients bring about $1,550 of contribution over 12 months for $466 of cost, time included. In the low case the campaign loses money.

## Map of this folder

| File | What it gives you |
|---|---|
| [`fundamentals.md`](fundamentals.md) | Definitions (lapsed, churned, reactivated), why clients lapse, where reactivation sits between retention and acquisition |
| [`frameworks.md`](frameworks.md) | Mental models: the interval clock, reason-for-leaving matrix, escalation ladder, break-even offer math, the stop rule |
| [`lapsed-segmentation.md`](lapsed-segmentation.md) | Exact rules to split a database into due / overdue / at-risk / lost, with a spreadsheet method |
| [`lapsed-list-spreadsheet-method.md`](lapsed-list-spreadsheet-method.md) | Formulas that find late clients, hold back sensitive records, pick a channel and measure who returns anyway |
| [`win-back-sequences.md`](win-back-sequences.md) | The always-on sequences per segment: timing, channel, exit conditions |
| [`database-reactivation-campaign.md`](database-reactivation-campaign.md) | The one-time 21-day campaign to work the whole backlog, paced to capacity |
| [`win-back-offers.md`](win-back-offers.md) | Offer ladder, what research says about offer type, margin math, guardrails |
| [`playbook.md`](playbook.md) | Seven-day setup plan and the weekly 20-minute routine |
| [`scripts-and-templates.md`](scripts-and-templates.md) | Word-for-word SMS, email, postcard, phone and reply-handling scripts |
| [`phone-win-back-call-guide.md`](phone-win-back-call-guide.md) | Who you may call, the call word for word, what to do when a pet has died, call math |
| [`why-they-left-survey.md`](why-they-left-survey.md) | Three questions for former regulars and how to act on the answers |
| [`benchmarks.md`](benchmarks.md) | Reactivation rates, channel response and cost figures, with source quality noted |
| [`metrics.md`](metrics.md) | What to measure, formulas, a one-tab tracker, holdout testing |
| [`revenue-impact.md`](revenue-impact.md) | Dollar model for a one-time campaign and the monthly trickle; sensitivity table |
| [`tools-and-vendors.md`](tools-and-vendors.md) | What grooming software, SMS, email and mail tools do for win-back and what they cost |
| [`by-business-type.md`](by-business-type.md) | Salon vs mobile vs home-based vs multi-location differences |
| [`by-stage.md`](by-stage.md) | Launch, fill the book, raise prices, scale |
| [`mistakes.md`](mistakes.md) | Fourteen failure modes and the fix for each |
| [`examples.md`](examples.md) | Published win-back results (salon industry, academic) and hypothetical grooming walk-throughs |

No standard angle was skipped.

## The 3-5 highest-leverage actions

1. **Run the one-time database reactivation campaign once** ([`database-reactivation-campaign.md`](database-reactivation-campaign.md)). It needs only an export, permission to contact people, and open slots.
2. **Segment by each dog's own interval, not a flat 90 days** ([`lapsed-segmentation.md`](lapsed-segmentation.md)). A 4-week Shih Tzu is in trouble at 8 weeks; a 12-week Lab is not.
3. **Turn on a three-touch overdue sequence with no discount** ([`win-back-sequences.md`](win-back-sequences.md)). Text only clients with written marketing consent, with a STOP line, 10am-7pm Monday to Saturday, and hold back dogs 12 or older or ill. A message with two specific openings, plus "Any change in health, or any bite, since last time?", keeps the visit at full price.
4. **Ask "what happened?" before you offer anything to at-risk and lost clients** and tag the reason ([`frameworks.md`](frameworks.md)). The reason decides the offer and tells you what to fix.
5. **Track extra clients and second visits monthly** ([`metrics.md`](metrics.md)) so the system survives beyond the first burst of enthusiasm.

## How a groomer makes money with this

- This week: export clients with last-visit date, tag each as overdue / at-risk / lost using [`lapsed-segmentation.md`](lapsed-segmentation.md), and count them. Then work out how many late clients [return on their own](lapsed-list-spreadsheet-method.md), so you know what a campaign has to beat.
- Next two to three weeks: check consent and take out opt-outs, pets that have died, and old or ill dogs. Then run the reactivation campaign, capped at the number of open slots you actually have.
- After that: leave the automated overdue sequence on, review the at-risk list for 20 minutes every Monday, and report reactivated clients and second-visit rate each month.
- Use what lapsed clients tell you (price, a bad haircut, a groomer who left, no weekend slots) to fix the leak upstream in [`../retention-loyalty-memberships/churn-diagnosis.md`](../retention-loyalty-memberships/churn-diagnosis.md).
