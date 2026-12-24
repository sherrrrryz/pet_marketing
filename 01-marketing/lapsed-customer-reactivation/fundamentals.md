---
title: Lapsed Customer Reactivation — Fundamentals and Definitions
domain: marketing
type: lapsed-customer-reactivation
angle: fundamentals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [lapsed-segmentation.md, frameworks.md, ../retention-loyalty-memberships/rebooking-systems.md, ../retention-loyalty-memberships/churn-diagnosis.md, ../customer-lifetime-value-unit-economics/clv-calculation.md, ../consumer-psychology-buyer-behavior/habit-and-switching-costs.md, ../marketing-automation-crm/data-hygiene-and-fields.md, ../../02-pet-grooming/]
sourcing: mixed
last_updated: 2026-12-24
---

# Fundamentals and Definitions

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The core idea

A grooming client does not cancel. There is no contract to end, so nobody tells you they have left. They simply do not book the next appointment. Marketers call this a **non-contractual** relationship: churn is silent and has to be *inferred* from the gap since the last visit. Reactivation is the discipline of (1) noticing the gap early, (2) deciding how worried to be, and (3) making a low-cost, well-timed attempt to restart the habit.

## Vocabulary

| Term | Meaning in a grooming shop |
|---|---|
| **Expected rebooking interval** | The number of weeks this dog normally goes between grooms (its own history), or a default for its coat type if there is no history |
| **Due** | The interval has arrived and no appointment is on the books. Handled by rebooking reminders — see [`../retention-loyalty-memberships/rebooking-systems.md`](../retention-loyalty-memberships/rebooking-systems.md) |
| **Overdue** | Meaningfully past the interval; probably forgot or is busy |
| **At-risk** | Has skipped at least one full cycle; the habit is breaking and a competitor may have had a visit |
| **Lost** | Has skipped several cycles; assume they go elsewhere until proven otherwise |
| **Dormant / archive** | So old (roughly 24+ months) that the contact data and consent are stale; one polite attempt at most |
| **Reactivation (win-back)** | A lapsed client completes a paid visit |
| **Extra (incremental) client** | One who came back *because* you made contact. Total returns minus those who would have come anyway ([how to measure](lapsed-list-spreadsheet-method.md)) |
| **Recovered client** | A reactivated client who then comes back a *second* time; only this counts as a restored relationship |
| **Suppression list** | People you must never message again: opt-outs, deceased pets, fired clients, moved away |

Exact thresholds are in [`lapsed-segmentation.md`](lapsed-segmentation.md).

## Why "by interval" beats "by days"

Grooming frequency varies widely. A consumer guide written with groomers lists silky drop-coated breeds (Shih Tzu, Yorkie) at roughly every 4-8 weeks for professional grooming, with other coat types on longer cycles ([Rover](https://www.rover.com/blog/how-often-should-i-groom-my-dog)); the AKC says frequency depends on breed, coat and lifestyle rather than one number ([AKC](https://www.akc.org/expert-advice/grooming/how-to-groom-a-dog/)). A flat "90 days since last visit" rule is therefore wrong in both directions: it flags the quarterly bath-and-nails Lab who is perfectly on schedule, and it misses the 4-week Poodle who has already skipped two appointments. A salon-industry guide makes the same point for hair services and suggests contacting people at about 80% of their usual interval ([Zenoti](https://www.zenoti.com/thecheckin/how-to-win-back-salon-clients)).

## Why clients lapse

In rough order of frequency for a local service business (unsourced estimate; measure your own with the reason codes in [`metrics.md`](metrics.md)):

1. **Drift.** No appointment was booked at checkout, life got busy, the dog "still looks fine." Not a decision — an absence of one.
2. **Access.** Could not get a slot they wanted, phone not answered, hours do not fit, a move across town.
3. **Money.** A price increase, a matting surcharge that surprised them, household budget pressure, switching to DIY baths.
4. **Service.** A haircut they disliked, a nick or irritation, a stressed dog, a curt handoff — usually never mentioned to you.
5. **Person.** Their groomer left and they followed, or they did not click with the replacement.
6. **Life events.** The dog died, was rehomed, the family moved, a new baby, illness.
7. **A competitor's offer.** A new shop, a mobile van on their street, a membership at a chain.

Reasons 1 and 2 are cheap to reverse with a reminder and a convenient slot. Reasons 3-5 need a conversation and sometimes an offer. Reason 6 needs a kind note and permanent suppression, never a discount.

## Where reactivation sits

| Activity | Target | Typical cost per booked visit | Owned by |
|---|---|---|---|
| Retention | Active clients, before they lapse | Lowest | [`../retention-loyalty-memberships/`](../retention-loyalty-memberships/_overview.md) |
| **Reactivation** | Former clients | Low | This type |
| Acquisition | Strangers | Highest | Paid search, local SEO, referrals, etc. |

The often-repeated figures — a 60-70% chance of selling to an existing customer against 5-20% for a new prospect, and acquisition costing 5-25 times more than retention — circulate through secondary sources attributed to *Marketing Metrics* and Harvard Business Review respectively ([CustomerThink](https://customerthink.com/the-marketers-dilemma-acquisition-vs-retention/), [Process Street](https://www.process.st/customer-acquisition-vs-retention/)). Treat them as directional, not as planning constants. The safer claim: a lapsed client costs a text message to contact and already trusts you enough to have handed over their dog once.

## Three properties that make grooming win-back unusually good

- **The need lasts as long as the dog does.** Hair grows, nails grow. A lapsed client with a dog at home is buying grooming *somewhere* or the dog is overdue. Your message is relevant on the day it arrives.
- **Overdue dogs are worth more on the return visit.** A dog three months late often needs de-matting, de-shedding or a shave-down, which is a legitimately higher ticket — and a harder groom. Price it properly rather than discounting it (see [`win-back-offers.md`](win-back-offers.md)).
- **Capacity is the limit, not demand.** A groomer does a fixed number of dogs a day. Reactivation is most valuable when the book has holes and should be throttled, or aimed only at high-value clients, when the book is full (see [`../growth-strategy-frameworks/capacity-vs-demand-diagnosis.md`](../growth-strategy-frameworks/capacity-vs-demand-diagnosis.md)).

## What reactivation needs from the rest of the business

- **Data:** last-visit date, visit history, a working mobile number, pet name, and marketing consent status. See [`../marketing-automation-crm/data-hygiene-and-fields.md`](../marketing-automation-crm/data-hygiene-and-fields.md).
- **Consent:** promotional texts and sales calls have federal and state rules; reminder consent is not automatically marketing consent. See [`../legal-compliance/tcpa-sms-and-calls.md`](../legal-compliance/tcpa-sms-and-calls.md). Not legal advice.
- **An easy way to say yes:** a booking link or a reply that a human answers quickly. See [`../booking-funnel/online-booking-ux.md`](../booking-funnel/online-booking-ux.md).

## How a groomer makes money with this

- Stop thinking of old clients as gone. Until they tell you otherwise, they already know you, and most still have a dog that needs a haircut. Some have lost the dog, so check before you write.
- Add one field to every pet record this week: **expected interval in weeks**. Fill it from history where you can and from coat type where you cannot. Everything else in this folder runs on that field.
- Add a second field: **lapse reason**. Every time a returning or departing client tells you why, record it. In three months you will know which of the seven causes is costing you the most and can fix it at the source.
- When the book has open slots next week, contact overdue clients before you spend a dollar on ads.
