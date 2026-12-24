---
title: Offer Testing — Judge on Margin, Not Redemptions
domain: marketing
type: experimentation-testing
angle: offer-testing
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [test-ideas-backlog.md, price-testing.md, small-sample-testing.md, ../offers-pricing-psychology/discounting-rules.md, ../offers-pricing-psychology/first-visit-offers.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Offer Testing

All prices, costs and volumes here are hypothetical. Offer design itself lives in [first-visit offers](../offers-pricing-psychology/first-visit-offers.md) and [discounting rules](../offers-pricing-psychology/discounting-rules.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The rule: compare contribution, not takers

The offer with more redemptions often loses. Score each arm as:

**Contribution = bookings x (price paid - direct cost) - promotion cost**, then add the value of those who return.

Worked example (hypothetical), 4-week arms. Direct costs follow the [standard assumptions](../customer-lifetime-value-unit-economics/standard-assumptions.md): 50% groomer commission, payroll tax, $3 supplies and card fees. A full-price $85 groom leaves $33.89.

| | A: 25% off, commission on the discounted price | A: 25% off, commission on the full $85 | B: free teeth and nail add-on |
|---|---|---|---|
| New clients kept | 24 | 24 | 18 |
| Price paid | $63.75 | $63.75 | $85 |
| Extra cost per visit | $0 | $0 | $6 |
| Contribution per visit | $24.63 | $13.19 | $27.89 |
| First-visit contribution | $591 | $317 | $502 |
| Second visit within 10 weeks, at $33.89 | 9 | 9 | 10 |
| **Contribution over two visits** | **$896** | **$622** | **$841** |

What this shows:

- **Takers mislead.** A has a third more clients, but over two visits it leads by only 7%, or loses, depending on who absorbs the discount. Settle groomer pay on discounted visits before you run the offer.
- **These counts cannot name a winner.** 24 against 18 is a gap of 6. The [two-counts check](fundamentals.md#noise) needs about 13. Nor can 9 of 24 against 10 of 18 returning.
- **So the tie-break decides.** Under rule 2 below, keep B, the arm that does not lower your price.

## Designs by offer type

| Offer | Design | Notes |
|---|---|---|
| First-visit offer on Google, site, signs | A-B-A, 4 to 6 weeks each | Cannot be split by person; return to A to rule out season |
| First-visit offer on postcards | Split the routes or list; a different code per arm | Also hold out some routes to see the no-mail baseline |
| Win-back | Random thirds: nothing, message only, message plus incentive | Shows whether the discount adds anything beyond the reminder |
| Rebooking incentive | Alternating weeks | Count kept appointments, not bookings |
| Add-on bundle | Alternating weeks | Metric is add-on dollars per groom, after product cost |

## Tracking redemption without new software

- One code or line item per arm in the booking or point-of-sale system (`OFFER-A-JAN`).
- Ask every new client "what brought you in?" and record it ([how did you hear](../marketing-analytics-attribution/how-did-you-hear.md)).
- Keep a cohort tab: client, arm, first visit date, second visit date, total spent in 120 days.

## Decision rules to write in advance

1. Adopt the arm with higher contribution per week if it leads by at least 15% **and** the counts pass the two-counts check.
2. Otherwise, keep the arm with the smaller discount.
3. Stop early only on a guardrail: the schedule fills with low-margin bookings that displace full-price regulars, or complaints from existing clients.

## Is it fair to give similar clients different offers?

A random split of a win-back coupon means two similar clients pay different amounts. Keep it honest:

- Test the message or an added extra before you test money off.
- If someone in the no-offer group hears about the offer and asks, give it to them. Note it in the log.
- Never withhold an earned reward, a published offer or a reminder.
- Do not choose who gets the better offer by a guess about income, age, background or neighborhood.
- If software picks the price or offer from client data, read the state rules in [price testing](price-testing.md#the-law-by-place) first.

## Traps

- **Borrowed bookings.** Regulars who would have paid full price redeem the offer. Limit first-visit offers to new pets and check for it in the records.
- **Pull-forward.** A flash deal moves next week's bookings into this week. Measure the 6 weeks, not the promotion day.
- **Full book.** If slots are already full, any discount arm is replacing revenue; test added value or price instead.
- **Deceptive framing.** "Was" prices and "free" claims have legal limits; see [pricing and fee disclosure](../legal-compliance/pricing-and-fee-disclosure.md).

## How a groomer makes money with this

- Before your next promotion, write the two arms, the contribution formula and the 15% rule on a test card.
- Test added service against percent-off once. Put your own groomer pay rule in the table first: in the example, that one line moves the discount's result by $274 (hypothetical).
- Run the three-way win-back split, texting only clients with written consent to marketing texts, with a STOP line. If "message only" does as well as the discount, stop discounting win-backs.
