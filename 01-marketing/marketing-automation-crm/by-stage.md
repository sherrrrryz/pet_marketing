---
title: Marketing Automation and CRM — By Stage
domain: marketing
type: marketing-automation-crm
angle: by-stage
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [./automation-map.md, ./playbook.md, ./frameworks.md, ./lead-pipeline.md, ./data-hygiene-and-fields.md, ../email-sms-marketing/by-stage.md, ../booking-funnel/by-stage.md, ../retention-loyalty-memberships/by-stage.md, ../lapsed-customer-reactivation/by-stage.md, ../launch-grand-opening-marketing/pre-launch-checklist.md, ../offers-pricing-psychology/price-increase-playbook.md, ../growth-strategy-frameworks/capacity-vs-demand-diagnosis.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# By Stage

What the database and automation layer should look like at each stage of the business, and which rows of the [automation map](./automation-map.md) to switch on or off. The principle: **automation follows the constraint** (empty slots, then price, then owner time, then consistency across people). Thresholds are unsourced rules of thumb.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Stage 1 — Launch (0 to ~100 clients)

**Constraint:** no clients. **Risk:** building a messaging machine for a list that does not exist, or building nothing and having to clean 300 messy records later.

Do:

- **Get the schema right on day one.** It is free now and expensive later. Client + pet records, the Tier 1 fields, pick lists for source and coat ([data-hygiene-and-fields.md](./data-hygiene-and-fields.md)).
- **Working stops** (STOP replies and the [pet-has-died hard stop](./automation-map.md#hard-stop-when-a-pet-has-died)) before the first marketing text.
- **Consent capture in the intake form** from the first client ([list-building-and-consent](../email-sms-marketing/list-building-and-consent.md)).
- **Lead pipeline from the first inquiry.** At launch every lead matters and you have time to follow up personally ([lead-pipeline.md](./lead-pipeline.md)).
- **Rows on:** B1, B2, B5 (confirmation, intake, reminder), P1 (review request: early reviews are worth the most), L1 (text-back, with "If your pet is hurt or unwell, call a vet now"), V4 (receipt with rebook link).
- **By hand, on purpose:** rebook prompts, second-visit follow-up, thank-yous. With 60 clients a personal text beats a flow and teaches you what the flow should say later.

Skip: paid tiers bought for automation, a separate email platform, Zapier beyond the web form, value tiers.

Software: entry tier. Choose for the exit (export, number ownership) as much as the entrance. Pre-opening list-building belongs to [../launch-grand-opening-marketing/pre-launch-checklist.md](../launch-grand-opening-marketing/pre-launch-checklist.md).

## Stage 2 — Fill the book (~100 clients to ~80% utilization)

**Constraint:** empty slots, uneven weeks. This is where the automation layer earns the most.

Do:

- **R1 rebook prompt** with the future-appointment suppression: the main build of this stage. Use the [settings and tests](./first-five-automations.md).
- **P2, R2, R3**: second-visit flow, overdue sequence A, one-and-done sequence D.
- **Lead follow-up cadence** (+4 hours, day 2, only for people who said OK to it) and the source field on every lead, so you learn which channel to scale.
- **C1 last-minute openings list** from the `flexible_short_notice` field.
- **One-time database reactivation** once data is clean ([campaign](../lapsed-customer-reactivation/database-reactivation-campaign.md)).
- **Upgrade the plan tier** if the payback test passes on what you keep per groom ([booking-software-as-crm.md](./booking-software-as-crm.md)).
- **Start the monthly scorecard** ([metrics.md](./metrics.md)).

Watch: data entry discipline as the first employee joins. Write the entry-rules card now.

## Stage 3 — Raise prices (book consistently 85%+ full, waitlist forming)

**Constraint:** capacity. More leads do not help; better clients, higher ticket and fewer wasted slots do.

Do:

- **Turn acquisition automations down, not off.** Keep L1 and the pipeline, but the auto-reply now says "we're booking about three weeks out; want the waitlist? If your pet is hurt or unwell, call a vet now." The pipeline's "no availability" count is your evidence for the increase.
- **Use the database to plan the increase.** Segment by value tier, tenure and interval; identify under-priced legacy clients; send C4 with 30+ days' notice ([price-increase-playbook](../offers-pricing-psychology/price-increase-playbook.md)).
- **Protect slots:** B4 deposits or card on file for new clients and repeat no-shows; B6 unconfirmed rule enforced.
- **Shift R-rows from "come back" to "commit":** standing appointments, membership offers at checkout, R9-R11 membership housekeeping ([membership-design](../retention-loyalty-memberships/membership-design.md)).
- **Add `value_tier`** and move A-tier clients to call tasks.
- **Frequency flag R12** to spot stretching cycles before they become churn.
- **Track post-increase churn** with a tag on everyone notified, so the next increase is decided on data.

Stop: win-back discounts to low-tier lapsed clients. With a full book, their slot is worth more sold to the waitlist.

## Stage 4 — Scale (more groomers, second van, second location)

**Constraint:** owner time and consistency. The owner no longer sees every record or message.

Do:

- **Roles and permissions.** Export rights to the owner only; named owner of the automation inventory.
- **Standard operating procedure** for data entry and the lead pipeline, trained and audited.
- **Per-groomer and per-location reporting**: rebook rate, review asks sent, lead response time.
- **Integration layer:** web form and lead-ad recipes, opt-out sync, weekly digest ([integrations-and-zapier.md](./integrations-and-zapier.md)).
- **A real email platform** if newsletters and segmented campaigns justify it ([tools](../email-sms-marketing/tools-and-vendors.md)).
- **Centrally owned templates** with location merge fields; local staff cannot edit flows ([by-business-type.md](./by-business-type.md), multi-location).
- **Quarterly automation audit** with the kill rule ([frameworks.md](./frameworks.md), automation debt).
- **New-location data plan:** same schema, same pick lists, one client ID across locations from day one.

Consider: API or enterprise tier only when a specific report or integration cannot be done by export.

## Stage summary

| | Launch | Fill | Raise prices | Scale |
|---|---|---|---|---|
| Main job of the CRM | Capture clean data | Bring every dog back on time | Select and protect | Make it run without the owner |
| Rows live | 6 | 12-15 | 15-20, acquisition throttled | 20+, governed |
| Lead pipeline | Paper / sheet, personal | Sheet with cadence and source | Waitlist-first | Shared tool, response-time targets |
| Spend (unsourced) | $0-$80/mo | $100-$250 | $150-$300 | $300+ per location |
| Key metric | Tier 1 completeness | Due-not-booked count | Waitlist length, no-show rate | Variance between groomers / locations |

## How a groomer makes money with this

- **Launch:** an hour on the schema and consent checkbox saves a week of cleanup and makes every later automation possible.
- **Fill:** R1 plus lead follow-up fills slots without ad spend. Expect a modest gain from each; the [dollar models](./revenue-impact.md) show how much and where it is counted.
- **Raise prices:** the pipeline's "no availability" count and the waitlist are the proof you can raise; the database tells you whom to notify personally.
- **Scale:** the scorecard by groomer and location shows where the same system produces different results, which is a training problem you can fix for free.
