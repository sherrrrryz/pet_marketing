---
title: "Reprice, move or let go: deciding client by client"
domain: ai
type: ai-profit-from-a-full-book
angle: reprice-move-or-let-go
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [_overview.md, client-mix-scorecard.md, ../ai-dynamic-pricing-and-quoting/price-increase-modeling.md, ../../../02-pet-grooming/customer-service-experience/firing-a-client.md, ../../../03-pet-marketing/price-increases-and-communication/announcement-templates.md, ../../../07-community-insights/difficult-clients-and-firing/when-to-let-a-client-go.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Reprice, move or let go

The [scorecard](client-mix-scorecard.md) tells you who earns little per hour and why. This file turns the reason into an action.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The rule

| Main reason | First action | If it fails |
|---|---|---|
| Old price | Bring to today's menu price, with 30 to 60 days' notice | Phase over two visits |
| Takes longer than booked | Book the true time, price the true time | Offer a shorter style or a closer interval |
| Coat overgrown at each visit | Offer a shorter interval with a standing slot | Price as the longer groom it is |
| Late pickup, no-shows | State the rule, then prepay or a fixed time of day | Release the standing slot |
| Wants only peak times | Offer an off-peak standing slot | Peak price |
| Abuse, or a dog you cannot handle safely | End it the same day, with a referral where one is suitable | |

Work down the table. Letting go is the last resort, because replacing an average client gains you less than you expect.

## The price math

From the [worked home-based book](fundamentals.md#a-worked-book): 250 doodle grooms at $105, 130 minutes each, 94% kept. Raise by $10 to $115 (9.5%).

| Doodle grooms lost | Not refilled | Half the freed hours refilled | All refilled |
|---|---|---|---|
| None | +$2,350 | +$2,350 | +$2,350 |
| 5% (12.5) | +$999 | +$1,664 | +$2,330 |
| 10% (25) | -$352 | +$978 | +$2,309 |
| 20% (50) | -$3,055 | -$393 | +$2,268 |

Refilled hours are valued at the book's average, $49.14. Break-even without refills is a loss of 8.7%.

**Read it this way.** With a real waitlist, the result hardly depends on how many leave. Without one, it depends on almost nothing else. So test the waitlist before the price: offer the next three cancelled slots and see how fast they go.

In a commission salon about half of any increase goes to the groomer. Use the [salon version of the model](../ai-dynamic-pricing-and-quoting/price-increase-modeling.md).

## The hard-client math

Four clients, eight visits a year each, $75, and 120 minutes blocked where 85 were booked. That is 32 visits and 64 hours, leaving $2,256, or $35.25 an hour. The same 64 hours at the book's average would leave $3,145. **Difference: about $890 a year**, if every hour refills.

If a firm pickup rule removes the 35 minutes, those 32 visits take 45.3 hours and earn $49.76 an hour. The rule nearly closes the gap, costs nothing and keeps four clients. Stress is a fair reason to end things sooner. Just do not expect the money to be the reason.

## Prompts

**Turn the list into actions**

```
Here are my lowest 20 clients (client IDs, no names) with reason codes, my
notes and my menu prices by size and coat. Apply this rule table: [paste]. For each, give one action, the new price or rule, and the
date it starts. Never recommend ending service; mark "owner to decide".
Never comment on an animal's health or behaviour beyond quoting my note.
```

**Draft the message**

```
Write a text under 60 words to a grooming client. Facts: from [BUSINESS], pet [name], current
price $[x], new price $[y] from [date], reason: [true reason]. Plain and warm.
No apology, no invented reasons, no discount. Say it applies to visits
on or after that date. End with their next booked date.
```

## Messages to adapt

**Price brought up to date**

> Hi [First], a heads-up before [Pet]'s visit on [date]. From [date], [Pet]'s full groom will be $[y]. It covers the [2 hours] we set aside for [Pet]'s coat. Your [day, time] stays yours. [Your name], [Business]

**True time** (this offers another service, so it is marketing: say it at pickup or by phone, or text it only to clients who agreed to marketing texts and have not opted out, 10am-7pm Monday to Saturday, no legal holidays)

> Hi [First], it's [Your name] at [Business]. [Pet] needs a bit longer than we've been booking, so from [date, 30 to 60 days ahead] I'd like to book a [2-hour] slot at $[y]. If you'd rather keep it shorter, a [shorter style] every [5] weeks would be $[z]. Which suits you? Reply STOP to opt out.

**Late pickup**

> I love having [Pet] here. I do need pickups by [time], as the next dog is waiting. If it runs late again I'll only be able to offer mornings. Would [day] at [time] work? Any change in [Pet]'s health, or any bite, since last time?

The first and third go to people with a booking, about that booking. The second is marketing, as marked ([texting rules](../../risks-and-compliance/tcpa-and-ai-calls-texts.md)).

## Fair and legal

- Use reasons tied to time, coat, service and conduct. Apply them the same way to everyone.
- Never use, or let a model guess, race, religion, disability, national origin or anything similar. ZIP code can stand in for these, so leave it out.
- An assistance dog's handler gets the same prices and rules as anyone else.
- Take the new price from a menu by size, coat and time that applies to everyone, not from one client's history. New York requires a notice when an algorithm sets a price from personal data, and other states are adding limits: check [pricing fairness](../ai-dynamic-pricing-and-quoting/fairness-and-customer-backlash.md).

## How a groomer makes money with this

- Start with old prices. They are the largest group in most long-running books, and the easiest to explain.
- Offer the shorter-interval option at pickup or by phone. Some clients will take it, and well-kept coats go faster.
- Send five messages a day, not 80 at once, so you can answer replies yourself.
- When someone leaves, offer the slot to the waitlist that day at the new price, by text only to those who agreed to texts.
