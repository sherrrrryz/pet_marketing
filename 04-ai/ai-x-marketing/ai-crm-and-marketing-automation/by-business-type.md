---
title: AI CRM and automation by business type — home-based, mobile, salon, multi-location
domain: ai
type: ai-crm-and-marketing-automation
angle: by-business-type
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, fundamentals.md, all-in-one-smb-crms.md, playbook.md, metrics-and-revenue-impact.md, ../../ai-x-pet-grooming/grooming-software-ai-features/selection-guide-by-business-type.md, ../../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/_overview.md, ../../ai-x-pet-grooming/mobile-route-optimization/_overview.md, ../../cost-and-roi/_overview.md, ../../../01-marketing/email-sms-marketing/by-business-type.md, ../../../05-lead-conversion/pet-industry-specifics/solo-groomer-hands-busy-problem/, ../../../05-lead-conversion/pet-industry-specifics/mobile-groomer-lead-conversion/, ../../../05-lead-conversion/pet-industry-specifics/multi-location-grooming-lead-handling/]
sourcing: mixed
last_updated: 2026-12-24
---

# By business type

The right stack depends on two things: whether you have open capacity, and who answers messages. Prices are as of Dec 2026 from the sources cited in [all-in-one-smb-crms.md](all-in-one-smb-crms.md), [email-ai-features.md](email-ai-features.md) and [sms-ai-features.md](sms-ai-features.md). Revenue figures are unsourced estimates with assumptions stated.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Summary

| | Home-based solo | Mobile (1 van) | Independent salon (3 groomers) | Multi-location (4+) |
|---|---|---|---|---|
| Typical revenue | about $7,500 a month (5 dogs a day, $70) | about $14,300 a month (6 a day, $110) | about $35,000 a month | $120,000+ a month |
| Active clients | 120-160 | 160-200 | 600-700 | 2,500+ |
| Main constraint | Owner's hands and hours | Drive time and route density | Front-desk attention | Consistency across sites |
| CRM | Grooming software | Grooming software | Grooming software, maybe a lead inbox | Grooming software plus a suite |
| Flows to run | 3 | 4 | 6 | 8, standardized |
| AI that pays | Drafting; reply suggestions | Drafting; missed-call text-back; zone-based campaigns | Drafting; AI inbox agent after hours | Agents, reporting, templates with local variables |
| Extra monthly budget | $0-$20 | $0-$60 | $20-$250 | $300-$450 per location or a negotiated group rate |
| Skip | Suites, lead scoring, STO | Suites unless adding vans | Predictive add-ons | Per-location custom flows |

## Home-based solo

**Reality.** About 108 grooms a month, often with a waitlist. The owner is groomer, receptionist and marketer. Any message that produces a phone call during a groom is a cost.

**Stack.**

- Grooming software with reminders and two-way texting. MoeGo mobile Basic is $49 a month with 200 SMS per van; salon Basic is $79 with 300 ([MoeGo pricing](https://www.moego.pet/pricing); [pricing file](../../ai-x-pet-grooming/grooming-software-ai-features/pricing-and-ai-add-on-costs.md)).
- A chat assistant, free or about $20 a month.
- Email from a free tier, or from Square if you already pay for Plus, which includes email sends ([Square](https://squareup.com/us/en/marketing), read Dec 2026). Only if you want a newsletter.

**Flows:** first-visit follow-up, rebook nudge, a quarterly email. For every business type here, texts that invite a booking go only to clients who agreed to marketing texts and have not opted out, 10am-7pm Monday to Saturday, no legal holidays; email the rest. Add win-back only when slots open up.

**What AI is for:** rewriting messages so they sound like you, cleaning the list, answering "how do I set up this DNS record", and suggested replies you tap between dogs.

**Dollar math.** If nudges and checkout rebooking fill two otherwise-empty slots a week: 2 x $70 x 4.3 = about $600 a month of revenue, about $560 after supplies and card fee, for $0-$20. If the book is full, the gain is zero and the right lever is price: $5 more on 108 grooms is $540 a month with no software.

**Do not buy:** anything with a contract. A sole-proprietor texting registration is about $20 once and $2 a month ([Telnyx](https://telnyx.com/pricing/ten-dlc)) and is usually handled inside the grooming app.

Home address note: marketing emails need a postal address in the footer. Use a PO box or mail-receiving address, not your home ([deliverability-and-consent.md](deliverability-and-consent.md)).

## Mobile (one van, growing to two)

**Reality.** About 130 grooms a month at $110. Phone unanswerable while grooming and driving. Revenue per day depends on how tightly stops cluster.

**Stack.**

- Mobile-capable grooming software with zones or routing ([mobile-route-optimization](../../ai-x-pet-grooming/mobile-route-optimization/_overview.md)).
- Missed-call text-back, either built in or via a [no-code recipe](../../no-code-workflows/missed-call-text-back.md).
- Chat assistant for drafting.
- Optional at two vans: GoHighLevel at $97 plus AI at $50-$97 ([GoHighLevel pricing](https://www.gohighlevel.com/pricing?tab=suite)) for lead capture, if inquiries exceed what one person can answer at night.

**Flows:** the solo three plus new-lead nurture, because a mobile lead who waits four hours books someone else.

**The mobile-specific play: zone campaigns.** Tag every client with a zone (zip or neighbourhood) and a usual day. Text only opted-in clients in that zone who are within two weeks of due, and check opt-outs again just before sending:

```
Hi {first}, Maya's Mobile Grooming. I'm in Westgate this Thursday with one
opening at 1pm. Want it for {pet}? Reply with any change in health, or any bite, since last time. First reply that's clear to book gets it. If unwell, call your vet instead. Reply STOP to opt out
```

Before you confirm the YES, ask "any change in health, or any bite, since last time?"

One filled gap between existing stops is $110 with near-zero drive time. Two a week is about $950 a month of bookings; if half are visits that would have come later anyway, about $475 is new, or $400 after fuel and supplies. AI's role: drafting, and turning your export into zone lists (prompt 5 in [prompts-and-templates.md](prompts-and-templates.md)).

**Lead-agent math** is worked in [sms-ai-features.md](sms-ai-features.md): about 5 extra first grooms a month for $160-$210, worth it only with open route capacity.

**Do not buy:** a quote-only inbox suite for one van.

## Independent salon (3 groomers, about $35,000 a month)

**Reality.** About 450 grooms a month, 650 active clients, 40 new clients a month, a front desk that is busy at drop-off and pickup and misses calls. This is where automation has the most to recover.

**Stack.**

| Layer | Choice | Monthly |
|---|---|---|
| Grooming software | Whatever you run; turn on every relevant flow, booking texts to opted-in clients only | existing |
| Email | Built-in or Square / Mailchimp tier for about 800 contacts | $0-$40 |
| Drafting | Chat assistant, team plan if staff use it | $20-$60 |
| Lead inbox (optional) | GoHighLevel direct about $225 all-in, or Podium by quote ([no published price](https://www.podium.com/pricing)) | $0, $225 or the quote |

**Flows:** all of 2-6 in [lifecycle-flows.md](lifecycle-flows.md), plus lead nurture if you add an inbox.

**Who owns it.** Name one person (owner or lead receptionist) with 45 minutes a month on the calendar. Flows without an owner rot.

**Dollar math.** From [metrics-and-revenue-impact.md](metrics-and-revenue-impact.md): about $1,100-$1,500 of extra revenue a month in months 2-3 from three flows ($470-$640 kept), building to $2,900-$3,600 by month 12 ($1,250-$1,550 kept), against $20-$100 of software. Adding a lead inbox at $225 needs 7 extra grooms a month to break even at 43% margin; at 60 leads a month that is a 12-point lift in booking rate, plausible if after-hours leads currently wait until morning.

**Staff angle.** If groomers are on commission, more rebooked clients raises their pay too. Share the rebook-rate number weekly; see [staffing-compensation](../../../02-pet-grooming/staffing-compensation/).

## Multi-location and franchise

**Reality.** The problem shifts from "do we follow up" to "does every location follow up the same way, and can head office see it".

**Stack.**

- One grooming platform across locations with roll-up reporting ([ai-multi-location-and-franchise-ops](../../ai-x-pet-grooming/ai-multi-location-and-franchise-ops/_overview.md)).
- A suite for reviews, listings and messaging. Birdeye sells per location by quote and publishes no price ([Birdeye](https://birdeye.com/pricing/)); GoHighLevel's $297 plan allows unlimited sub-accounts with AI at $50-$97 per sub-account ([GHL AI pricing](https://help.gohighlevel.com/support/solutions/articles/155000006652-ai-product-pricing)).
- HubSpot for head-office pipelines (franchise sales, partnerships), from $20 a seat list price, with new-customer offers of $7-$10 ([HubSpot Starter](https://www.hubspot.com/products/crm/starter)).

**Cost comparison for 6 locations (as of Dec 2026, list or estimated prices):**

| Option | Monthly |
|---|---|
| GoHighLevel $297 + 6 x $97 AI + usage about $40 each | about $1,120 |
| Birdeye or Podium, no published price | your written quote per location x 6 |

At 6 locations and $78 a groom with 43% margin, $1,120 needs about 34 extra grooms a month across the group, about 6 per location.

**Operating rules.**

- One master set of flows with local merge fields (location name, address, manager name, booking link). Locations may not edit copy; they may request changes.
- One consent database. A STOP at one location stops marketing from all of them.
- Sending-domain authentication done once at head office.
- Location scorecard monthly: rebook rate, first-to-second visit rate, lead response time, opt-out rate.
- Franchisees: check the franchise agreement on who owns client data and who may contact clients.

**Where predictive AI starts to work.** With 2,500+ clients and tens of thousands of visits, churn scoring and send-time optimization have enough data to mean something. Still test against a simple due-date rule before trusting it.

## Stage matters more than type

| Stage | Priority |
|---|---|
| Launch, empty book | Lead nurture and review asks (same link to every client); every inquiry answered in minutes |
| Filling the book | First-visit follow-up and rebook nudges |
| Full book | Suppress promotions; use automation for prebooking, deposits, waitlist and last-minute fills only |
| Adding staff or a location | Win-back pass timed to the new capacity |

## How a groomer makes money with this

- **Home-based:** spend $0. Turn on three flows, texting opted-in clients only. If full, raise prices before automating anything.
- **Mobile:** tag zones this week and text each open slot to the opted-in clients in that zone. Target two fills a week: about $950 a month booked, about $400 of it new money after costs.
- **Salon:** assign an owner, run the [playbook](playbook.md), then decide on a lead inbox from measured missed-lead counts, not a demo.
- **Multi-location:** standardize flows and consent first, negotiate per-location pricing in writing second, pilot at two sites third.
- **All:** match outreach to capacity. Automation that fills an empty Tuesday is profit; automation that generates demand for a full Saturday costs goodwill.
