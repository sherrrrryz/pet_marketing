---
title: AI growth agent for groomers - overview
domain: ai
type: ai-growth-agent-opportunity
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [integrations-and-distribution.md, ../case-studies/_overview.md, ../cost-and-roi/_overview.md, ../build-vs-buy/_overview.md, ../../02-pet-grooming/unit-economics/_overview.md, ../../03-pet-marketing/rebooking-and-retention/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# AI growth agent for groomers: overview

This folder analyses a product opportunity: an agent that sits on top of a groomer's booking software, finds revenue being left on the table, drafts the outreach, and records which bookings it caused. It matters for grooming revenue because the work that fills a book (chasing overdue clients, refilling cancellations, answering new enquiries) happens while the groomer's hands are on a dog.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Verdict

- **Owners:** the underlying habit is worth doing now, by hand or with a cheap assistant. Paying for an agent makes sense mainly with open slots.
- **Builders:** a real but small market (about $58m TAM, $13.5m serviceable, $1.4m recurring revenue obtainable in three years, all estimates built on Census counts) with weak moats. Worth a pilot; not a venture case on grooming alone.

## Files

| File | Content |
|---|---|
| [problem-and-jobs-to-be-done.md](problem-and-jobs-to-be-done.md) | The problem, eight ranked jobs, interview script |
| [market-size-and-segments.md](market-size-and-segments.md) | Published figures, bottom-up estimate, segment priorities |
| [competitive-landscape.md](competitive-landscape.md) | Seven kinds of competitor, capability map, white space |
| [product-concept-and-mvp.md](product-concept-and-mvp.md) | Design, hard rules, attribution, eight-week build |
| [prompts-and-templates.md](prompts-and-templates.md) | Overdue-client prompt, interview kit, pilot offer, agent system prompt, test set |
| [revenue-impact.md](revenue-impact.md) | Monthly value by business type, sensitivity |
| [integrations-and-distribution.md](integrations-and-distribution.md) | Booking-system access, build order, channels |
| [pricing-and-unit-economics.md](pricing-and-unit-economics.md) | Price list, cost to serve, lifetime value |
| [risks-and-moats.md](risks-and-moats.md) | Risk register, defensibility, tripwires |
| [go-to-market.md](go-to-market.md) | Beachhead, phases, channel budget, sales motion |

## Key numbers

| | Salon | Mobile | Home |
|---|---|---|---|
| Proposed price a month | $149 | $99 | $39 |
| Estimated monthly value with open capacity | $650 | $1,277 | $399 |
| Contribution per extra dog | $34 | $109 | $70 |

Monthly value counts each new client's first-year contribution in the month they are won, so it is not monthly cash. The salon range is $233 to $1,069. Salon value from rebooking and cancellations alone is $259, so the salon case depends on answering new enquiries. All effect rates are unsourced estimates; no measured grooming result was found.

## Three highest-payoff actions

1. **Count open slots and overdue clients.** Without open slots, raise prices instead, with 30 to 60 days' notice.
2. **Run the rebooking loop by hand for a month:** export, pick clients past their interval who agreed to marketing texts and have not opted out, take out pets that have died, offer two times, ask "Any change in health, or any bite, since last time?", confirm only after a clear answer, tally bookings.
3. **Before buying or building, confirm the data door:** API, webhooks or export on the shop's actual plan.

## Neighbouring types

- [Case studies](../case-studies/_overview.md): what evidence exists
- [Cost and ROI](../cost-and-roi/_overview.md): measurement method
- [Build vs buy](../build-vs-buy/_overview.md)
- [Rebooking and retention](../../03-pet-marketing/rebooking-and-retention/_overview.md)

## How the agent would work

Each morning it reads appointments, clients and pets, works out who is past a coat-appropriate interval, checks open slots and drafts a message for each candidate. The owner approves from one text. A reply becomes a booking only after a clear no to the health and bite question; a hurt or ill pet gets "go to a vet now" and alerts the owner at once; STOP ends all messages; everything else goes to the owner, and each booking is logged against the message that caused it, with a random holdout to measure the true effect. Voice, payments, ads and bulk messaging are out of scope.

## Where to read, by question

| Question | Start with |
|---|---|
| Is this a real problem? | Jobs to be done; run the interview script with at least 12 owners |
| Is it worth building? | Market size, then unit economics, then risks |
| What gets built first? | MVP and integrations: CSV import, then Square |
| Who buys first? | Go-to-market: mobile owner-operators with open slots |
| Should my shop pay for one? | Revenue impact, using your own numbers |

## What is still unproven

- The rebooking rate of 8 net bookings per 100 texts is a target, not a measurement.
- How many groomers have open slots and uncontacted overdue clients at the same time.
- Whether MoeGo will grant access on usable terms.
- Real support time per shop, the largest cost line in the model.
- How many of the 162,773 solo pet care businesses are groomers. The Census does not say, and the market estimate assumes 29.5%.

## How a groomer makes money with this

1. **This week:** send personal rebooking texts, at most three per open slot, only to clients who agreed to marketing texts and have not opted out (10am-7pm Monday to Saturday, no legal holidays, business name, "Any change in health, or any bite, since last time?" and "Reply STOP to opt out"). Skip pets that have died, and confirm only after the answer. Call the rest with the same question, except anyone who asked you to stop. Three recovered grooms is $102 salon, $327 van, $210 home.
2. **Next:** turn on missed-call text-back so new callers get a reply. It must say "If your pet is hurt or ill, go to a vet now" before the booking link. The booking form must ask about bites, health, age and vaccines, and a person checks the answers before a new pet is confirmed.
3. **Later:** pay for an agent only if it reports named bookings and earns at least three times its fee in contribution.
