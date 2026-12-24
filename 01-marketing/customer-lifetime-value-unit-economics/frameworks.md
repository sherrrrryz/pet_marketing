---
title: Frameworks and Mental Models for Unit Economics
domain: marketing
type: customer-lifetime-value-unit-economics
angle: frameworks
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [fundamentals.md, capacity-and-utilization-economics.md, clv-calculation.md, ../growth-strategy-frameworks/growth-levers-equation.md, ../growth-strategy-frameworks/theory-of-constraints.md, ../growth-strategy-frameworks/capacity-vs-demand-diagnosis.md, ../retention-loyalty-memberships/churn-diagnosis.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Frameworks and mental models

Dollar figures are hypothetical and come from the models in [worked-models.md](worked-models.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## 1. The two-stage client

A new client passes two gates:

1. **Trial to regular.** Do they come back after the first visit? Probability p2 (the regular rate).
2. **Regular to still-a-regular.** Each year, do they stay? Probability r.

CLV of a new client = first-visit contribution + p2 × (annual contribution of a regular ÷ (1 − r) − first-visit contribution). The last term stops the first visit being counted twice.

Why it matters: stage 1 and stage 2 fail for different reasons and are fixed by different work. Stage 1 fails on first-visit experience, fit and not asking for the rebook. Stage 2 fails on moving house, the dog dying, a price shock, a bad groom, or a groomer leaving. In the hypothetical salon, moving p2 from 55% to 65% lifts new-client CLV from $537 to $629; moving r from 75% to 80% lifts it to $668. Both beat any realistic saving on ad cost.

## 2. The leaky bucket

Your active client list is a bucket. Churn drains it every year; new clients refill it.

New clients needed per year to stand still = active regulars × (1 − r) ÷ p2.

The salon with 514 regulars, 75% retention and a 55% regular rate needs 234 new clients a year, 19 or 20 a month, just to stay the same size. A shop that does not know this number cannot tell whether a month with 15 new clients was good or bad.

## 3. Slot economics

A grooming slot is perishable, like an airline seat. An empty slot at 2 pm Tuesday is gone forever.

- When there is an empty slot, the value of filling it is the full contribution of that visit: $33.89 in the commission salon, about $91 for the owner-operated van (before counting the owner's time).
- When the book is full, a new client displaces someone or waits. Their value falls to the difference between them and whoever they displace.

This single idea decides where to spend: with slack, spend on demand (ads, reactivation, gap-filling). At a full book, spend on price, mix and retention quality. See [capacity-and-utilization-economics.md](capacity-and-utilization-economics.md).

## 4. The constraint test

Ask each quarter: *what stopped me from making more money last month?*

| If the answer is | The constraint is | Unit to optimize |
|---|---|---|
| Empty slots | Demand | Contribution per marketing dollar (LTV:CAC, payback) |
| Full book, waitlist | Groomer time | Contribution per groomer-hour |
| Can't hire or keep groomers | Labor supply | Contribution per groomer and groomer retention |
| Cash ran short while growing | Cash | Payback period |

Only one of these is the binding constraint at a time. Improving a non-constraint does nothing. This is the theory-of-constraints idea applied to a salon; the wider treatment is in [../growth-strategy-frameworks/theory-of-constraints.md](../growth-strategy-frameworks/theory-of-constraints.md).

## 5. The revenue equation, in margin form

Annual contribution = active clients × visits per client per year × contribution per visit.

Each term has its own levers:

- Active clients: acquisition, second-visit rate, retention, reactivation.
- Visits per year: rebooking interval, pre-booking, memberships.
- Contribution per visit: price, add-ons, service mix, pay structure, supplies.

Then subtract fixed costs. Because fixed costs do not move, every extra contribution dollar above break-even is profit. That is why a salon at 80% utilization with a 67% break-even earns all its profit from the last 13 points.

## 6. Ratio and payback together

LTV:CAC answers "is it worth it eventually?" Payback answers "can I afford to wait?" A small business needs both. Skok's software guidelines are LTV above 3 times CAC and CAC recovered in under 12 months ([For Entrepreneurs](https://www.forentrepreneurs.com/ltv-cac/)). A grooming shop usually clears 3:1 easily because repeat rates are high, so the tighter and more useful test is payback: aim to recover CAC within the first 2 to 3 visits (unsourced rule of thumb; see [cac-and-payback.md](cac-and-payback.md)).

## 7. The retention multiplier, with a caution

Bain's Frederick Reichheld reported that a 5-point retention gain produced more than a 25% profit increase in financial services ([Bain, 2003](https://media.bain.com/Images/MM_Loyalty_prescription_cutting_costs.pdf)). The direction holds for grooming because 1 / (1 − r) is steep: 70% retention means 3.3 years, 80% means 5, 90% means 10. The caution: lifetime is capped by reality. A UK study of over 30,000 dogs put average life expectancy at 11.2 years ([Teng et al., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9050668)), and owners move. Do not model a 15-year client.

## 8. Average vs marginal

The average client and the next client are not the same. The next client from a deep-discount coupon behaves worse than your average. The next slot filled at 95% utilization is worth less than the one filled at 70%. Always ask what the *next* dollar buys.

## How a groomer makes money with this

- Run the constraint test today. If you have a waitlist, pause paid acquisition and put the saved money and attention into a price increase ([../offers-pricing-psychology/price-increase-playbook.md](../offers-pricing-psychology/price-increase-playbook.md)).
- Compute your stand-still number (framework 2) and compare it with the new clients you actually got last year. A gap explains a shrinking book better than any feeling about "slow season".
- Pick the weaker of your two gates, p2 or r, and work only on that one for 90 days.
