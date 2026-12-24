---
title: Tools and Vendors for Pricing and Offers
domain: marketing
type: offers-pricing-psychology
angle: tools-and-vendors
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [metrics.md, playbook.md, ../marketing-automation-crm/booking-software-as-crm.md, ../booking-funnel/online-booking-ux.md, ../email-sms-marketing/core-automated-flows.md, ../experimentation-testing/price-testing.md, ../../02-pet-grooming/software-booking-systems/, ../../04-ai/]
sourcing: mixed
last_updated: 2026-12-24
---

# Tools and Vendors for Pricing and Offers

You do not need pricing software. You need your booking/POS system to do eight specific things, plus a spreadsheet. Full software comparison belongs in [`../../02-pet-grooming/software-booking-systems/`](../../02-pet-grooming/software-booking-systems/); this file covers only what matters for pricing and offers.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The eight capabilities to check in your booking system

| # | Capability | Why it matters here |
|---|---|---|
| 1 | Price by size / weight / coat / breed for the same service | "From" pricing and repricing by category |
| 2 | Per-pet price override that persists | Fixing individual under-priced dogs; honoring a grandfathered rate until a set date |
| 3 | Packages / bundles as a single bookable item | Good-better-best tiers |
| 4 | Add-ons selectable in online booking, with running total | Tier upgrades, transparent totals |
| 5 | Discount codes with limits (one per client, expiry, new-client only) and a discount report | Discount policy enforcement and the discount budget |
| 6 | Prepaid packages and memberships with recurring billing | Fenced pricing by commitment |
| 7 | Service-duration tracking (actual start/finish) | Table-hour rate audit |
| 8 | Bulk price update and scheduled price change | Applying an increase on the effective date without hand-editing 400 pets |

If your system lacks 7, use a paper log for two weeks. If it lacks 8, block two hours on the night before the effective date.

## Vendor notes (prices as seen December 2026 — verify before buying)

| Vendor | Published price | Pricing/offer-relevant notes | Source |
|---|---|---|---|
| **MoeGo** | Mobile plans: Basic $49/mo; Growth $99/mo per van; Ultimate $159/mo per van. Salon plans are higher, from $79/mo ([comparison](../marketing-automation-crm/booking-software-as-crm.md)); Enterprise quoted | Membership feature documented as available on the Ultimate plan (was in beta) | [MoeGo pricing](https://www.moego.pet/pricing); [MoeGo membership overview](https://help.moego.pet/en/articles/13526611-membership-overview) |
| **Square Appointments** | Free $0; Plus $49/mo; Premium $149/mo; each per location | General-purpose; strong POS, discounts, gift cards; no pet-size price logic built in | [Square Appointments pricing](https://squareup.com/us/en/appointments/pricing), opened |
| **Gingr** | Plans start around $100/mo on annual billing; no public free plan | Built for daycare/boarding with grooming; packages and memberships | [Gingr pricing](https://www.gingrapp.com/pricing) |
| Others commonly used by groomers | Not priced here | DaySmart Pet, Pawfinity, Groomer.io, 123Pet, PetLinx, Time To Pet (unsourced list from model knowledge) | See `02-pet-grooming/software-booking-systems` |

Card processing fees come on top of all of these and are a variable cost in your margin math.

## Spreadsheet tools to build (30 minutes each)

**1. Table-hour audit.** Columns: date, pet, size/coat category, service tier, price charged, start, finish, minutes, $/hour. Pivot by category. Flag anything 15% below target.

**2. Price increase simulator.**

```
Inputs:  grooms/year, average ticket, per-groom cost other than commission,
         increase %, expected visit loss %
         commission rate (0 if you groom yourself or pay hourly)
Outputs: revenue             = grooms × (1 − loss) × new price
         groomer pay         = revenue × commission rate
         owner contribution  = revenue − groomer pay − remaining grooms × other per-groom cost
         change vs today for each of the three
         break-even loss     = kept / (margin % + kept),
                               where kept = increase % × (1 − commission rate)
```

**3. Tier mix tracker.** Weekly count of Good / Better / Best by groomer and by booking channel (online, phone, walk-in).

**4. Discount ledger.** Export discounts monthly: code, count, dollars, share of revenue.

**5. Offer scorecard.** One row per offer per channel: redemptions, cost, second-visit rate ([first-visit-offers.md](first-visit-offers.md)).

Templates for 2-5 are specified in [metrics.md](metrics.md).

## Menu and print design

- **Canva** (free tier available; unsourced) for a three-column tier menu, counter sign for the price-increase notice, and a guarantee badge.
- Print a small run first. Laminate nothing until the tier mix has been stable for a month.
- Asset production tips: [`../creative-production-photo-video/design-tools-and-templates.md`](../creative-production-photo-video/design-tools-and-templates.md).

## Messaging tools for the announcement

Your booking system's bulk email/SMS is enough for a price-increase notice. Marketing texts need prior consent under the TCPA; a pure service notice to existing clients is treated differently from a promotion, but do not attach an offer to it without checking [`../legal-compliance/tcpa-sms-and-calls.md`](../legal-compliance/tcpa-sms-and-calls.md). Flows: [`../email-sms-marketing/core-automated-flows.md`](../email-sms-marketing/core-automated-flows.md).

## Competitor price research

- Competitors' websites, online booking flows (start a booking to see the price for a given size) and Google Business Profile service lists.
- Groomer Locator's state and city tables, with Thumbtack as the range clients see, ([benchmarks.md](benchmarks.md)).
- A phone mystery shop for shops that do not publish: [`../competitive-analysis/mystery-shopping.md`](../competitive-analysis/mystery-shopping.md).

## AI assistance

A general-purpose AI assistant can draft the increase letter in your voice, rewrite tier descriptions, turn an exported appointment CSV into the table-hour audit, and role-play a client objecting to a price. Prompts and tool choices: [`../../04-ai/`](../../04-ai/). Do not let any tool set prices automatically; "dynamic pricing" that customers cannot predict collides with the fairness findings in [fundamentals.md](fundamentals.md).

## What not to buy

- Dedicated "price optimization" or dynamic-pricing software: built for e-commerce and hotels with thousands of transactions a day.
- Daily-deal marketplace placements as an acquisition channel, unless capped, fenced and measured ([discounting-rules.md](discounting-rules.md)).
- Coupon-distribution mailers that require 40-50% off to participate (unsourced observation of typical co-op mailer terms; check the specific vendor).

## How a groomer makes money with this

- Check your current software against the eight capabilities. The two that pay fastest: actual-duration tracking (finds under-priced dogs) and the discount report (finds leakage).
- Build the increase simulator and run three scenarios before deciding the size of your next increase.
- If you are choosing software now and plan memberships or prepaid packages, confirm recurring billing is in the plan tier you are buying, not the one above it.
