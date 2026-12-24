---
title: Frameworks and Mental Models for Raising Average Ticket
domain: marketing
type: upsell-cross-sell-average-ticket
angle: frameworks
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: upsell
related: [fundamentals.md, add-on-menu-design.md, point-of-sale-scripts.md, ../consumer-psychology-buyer-behavior/behavioral-biases.md, ../offers-pricing-psychology/anchoring-and-decoys.md, ../copywriting-persuasion/persuasion-principles.md, ../booking-funnel/online-booking-ux.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Frameworks

Six models. Each one answers a different question.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## 1. The revenue-per-minute rule — "Should this be on my menu?"

```
Add-on revenue per minute = price / extra table minutes
Keep it if: revenue per minute >= your table rate per minute
            OR extra minutes = 0
            OR the day has a gap those minutes would fill
```

With a $64/hour table rate ($1.07/minute, hypothetical — see [fundamentals.md](fundamentals.md)):

| Add-on | Price | Extra minutes | $/minute | Verdict |
|---|---|---|---|---|
| Teeth brushing | $10 | 3 | $3.33 | Keep |
| Paw and nose balm | $10 | 2 | $5.00 | Keep |
| Shampoo upgrade (oatmeal, whitening) | $10 | 0 | n/a | Keep: no table time |
| Nail grind | $12 | 5 | $2.40 | Keep |
| De-shed treatment | $20 | 20 | $1.00 | Reprice to $26+ or give to a bather |
| De-matting | $28 ($7 per 5 min) | 20 | $1.40 | A condition fee, not an add-on: [how to set it](../offers-pricing-psychology/matting-difficulty-and-variable-fees.md) |

Prices and times are illustrative (unsourced estimates). Time your own with a stopwatch for a week. Work that a lower-paid bather can do changes the math: use the bather's cost, not the groomer's table rate.

**This is a quick screen on revenue.** It works when add-ons and grooms pay the same commission, but it ignores product cost. Before you set a price, use the contribution version in [add-on-catalog-with-economics.md](add-on-catalog-with-economics.md). It also ignores that slots are lumpy: twenty minutes you do not have can cost a whole groom, not a quarter of one.

## 2. The offer ladder — "When do I ask?"

There are five moments in a visit, and each suits a different offer.

| Moment | Best offer | Why |
|---|---|---|
| **Booking** (online or phone) | Add-on checkboxes, package upgrade | Client is in planning mode; no time pressure; software asks every time |
| **Pre-visit offer text** (2-3 days before) | One add-on, reply-to-add, sent apart from the reminder | Low effort; needs marketing consent, see [`../legal-compliance/tcpa-sms-and-calls.md`](../legal-compliance/tcpa-sms-and-calls.md) |
| **Check-in** | Problem-based recommendation after a 60-second hands-on look | You are pointing at the actual dog |
| **Mid-groom** | Text with photo when you find something (mats, heavy shedding, dry pads) | Evidence-based; needs written approval |
| **Checkout** | Retail, rebooking at the right cycle, next-visit add-on pre-sold | Client is happy with the result |

Shops that ask at only one moment (usually checkout, usually retail) miss most of the ladder.

## 3. Problem-first recommending — "What do I say?"

Structure every recommendation as **Observation, Consequence, Recommendation, Price, Question**:

> "Her pads feel rough and dry [observation]. They'll catch on the carpet [consequence]. I'd add our paw balm today to soften them [recommendation], it's $10 [price]. Want me to do that? [question]"

Keep the consequence to something the owner can see, feel or smell. Cracked, bleeding or sore pads are a vet conversation, not a balm sale ([what you may say](add-on-catalog-with-economics.md#what-you-may-say)).

This is the same logic as the multipoint inspection in auto repair: the shop inspects, documents and shows the customer what it found, and the customer approves work. Auto shops that send the inspection to the customer report materially higher repair orders — one vendor case study across roughly 600,000 invoices found average repair order of $418.74 with no digital inspection versus about $564 when the inspection was sent to the customer ([AutoServe1, 2018](https://autoserve1.com/case-study-215-stores-600000-invoices-25-increase-average-repair-order/); vendor-published, not independent). The grooming equivalent is the check-in assessment and the report card. Scripts in [point-of-sale-scripts.md](point-of-sale-scripts.md).

## 4. Prompted choice beats waiting to be asked — "Does asking even work?"

In a 13-week field experiment in a self-service restaurant, cashiers simply asked customers whether they wanted a specific side. Orange juice went from 20% of breakfasts at baseline to 35-42% during prompt weeks; fruit salad went from 3% to 9%; surveyed customers did not report feeling pressured ([van Kleef et al., 2015, Applied Psychology: Health and Well-Being](https://pubmed.ncbi.nlm.nih.gov/25820268/)). It compared weeks before and after, with no control restaurant, and pancakes only went from 1% to 3%. The reasonable lesson: a specific offer, made every time, can lift uptake of a familiar, cheap item. How much it lifts teeth brushing is unknown until you count. A generic "anything else today?" is not a prompt.

## 5. Choice architecture — "How do I present it?"

- **Few options.** Three to five add-ons per service type; long lists get skipped. Boulevard recommends 3-5 core add-ons for salons ([Boulevard](https://www.joinblvd.com/blog/boosting-revenue-with-add-ons)).
- **Relevant options.** A Lab does not see de-matting; a Poodle does not see de-shed. Most booking tools can restrict add-ons by service.
- **Opt-in, never pre-checked.** The FTC's 2021 negative-option enforcement policy statement says a pre-checked box is not affirmative consent ([FTC](https://www.ftc.gov/system/files/documents/public_statements/1598063/negative_option_policy_statement-10-22-2021-tobureau.pdf)). That statement concerns recurring charges, but the principle is the safe standard for any add-on. See [pre-authorization-and-consent.md](pre-authorization-and-consent.md).
- **Package first, singles second.** Showing the bundle first makes singles look modest and the bundle look like a deal. Anchoring mechanics are in [`../offers-pricing-psychology/anchoring-and-decoys.md`](../offers-pricing-psychology/anchoring-and-decoys.md).

## 6. The trust bank — "How hard can I push?"

Every recommendation the client later agrees was right is a deposit; every one that felt like a money grab is a withdrawal that also costs the next three recommendations. Rules that keep the balance positive:

1. One recommendation per visit, the most important one.
2. Never recommend something the dog does not need.
3. Say "she doesn't need anything extra today" when it is true. It gives the client a reason to believe the next recommendation.
4. Take "no" once, cheerfully, and note it in the file so nobody asks again next visit.

A lifetime client is worth far more than one add-on; the math is in [`../customer-lifetime-value-unit-economics/clv-calculation.md`](../customer-lifetime-value-unit-economics/clv-calculation.md).

## How a groomer makes money with this

- Run every current and planned add-on through the revenue-per-minute table. Cut or reprice anything below your table rate.
- Map your current asks onto the five-moment ladder. Add the one you are missing; for most shops that is booking and check-in.
- Train the Observation-Consequence-Recommendation-Price-Question pattern in a 15-minute huddle; have each groomer say it out loud for three real dogs.
- Make "one honest recommendation per dog, or an explicit 'nothing needed today'" the shop standard and write it into the check-in form.
