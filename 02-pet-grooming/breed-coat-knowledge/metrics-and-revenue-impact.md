---
title: Coat Knowledge Metrics and Revenue Impact Estimate
domain: pet-grooming
type: breed-coat-knowledge
angle: metrics-and-revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [by-business-type-and-mistakes.md, coat-type-system.md, doodles-and-poodle-mixes.md, matting-science-and-dematting-policy.md, popular-breeds-us-canada-and-revenue-mix.md, ../pricing/metrics-and-revenue-impact.md, ../pricing/breed-size-coat-price-matrix.md, ../pricing/price-increase-playbook.md, ../capacity-scheduling/metrics.md, ../unit-economics/, ../insurance-liability/claims-scenarios.md, ../retail-and-product-sales/]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Metrics and revenue impact

What to measure once coat type is on the pet record, and what the practices in this folder could be worth to a model shop. The figures are worked examples using prices from the sibling price matrix; client counts, take rates and targets are illustrative assumptions (unsourced) and are marked. No new web source is cited in this file.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Metrics

Track monthly. All need only a coat-type field, a condition score and timestamps.

| Metric | How to compute | Healthy sign (unsourced targets; set your own baseline first) |
|---|---|---|
| Revenue per hands-on hour by coat type | Ticket revenue / hands-on hours, per coat type | Within 10% of each other. A coat type more than 15% below the shop rate is underpriced |
| Share of visits with condition score 2+ | Visits scored 2 to 4 / all coated-breed visits | Falling quarter on quarter; under 10% for clients on standing appointments |
| Dematting capture rate | Dematting fees billed / score 2 visits that were brushed out (leave out dogs clipped instead) | Over 80%. Never a staff target or bonus: it would reward long, painful brushing |
| Average interval by coat type | Mean days between visits, per coat type | Curly and drop at or under 42 days |
| Overrun rate by breed | Visits finishing more than 15 minutes late / visits, per breed | Under 10%; breeds above that need another unit |
| Shave-request conversion | Double-coat shave requests converted to de-shed / all such requests | Over half |
| Release compliance | Score 3 to 4 visits with signed release and photos / all score 3 to 4 visits | 100% |
| Risk-flag coverage | Pets with a flag set / pets whose breed is in the risk table | 100% |
| Coat-linked retail attach | Visits with comb, brush, spray or wipes sold / visits | Rising; see [`../retail-and-product-sales/`](../retail-and-product-sales/) |

Wider KPI definitions: [`../capacity-scheduling/metrics.md`](../capacity-scheduling/metrics.md) and [`../pricing/metrics-and-revenue-impact.md`](../pricing/metrics-and-revenue-impact.md).

## Revenue impact estimate

A model salon: 400 active dogs, 2,400 visits a year, $75 an hour shop rate, groomers on 50% commission. Prices are from the [price matrix](../pricing/breed-size-coat-price-matrix.md). Client counts and take rates are illustrative assumptions (unsourced); replace them with your book.

**Group A: charge properly for work you already do (no extra hours)**

| Lever | Assumption | Revenue a year |
|---|---|---|
| Reprice large curly coats to the grid | 40 dogs, $40 under grid, 6 visits | 40 x 6 x $40 = $9,600 |
| Reprice large double-coat baths | 50 dogs, $25 under grid, 4 visits | 50 x 4 x $25 = $5,000 |
| Bill dematting and overdue coats | 12% of 2,400 visits, $25 average | 288 x $25 = $7,200 |
| Express premium for flat-faced dogs | 40 dogs, 5 visits, $25 | 40 x 5 x $25 = $5,000 |
| **Total if nobody declines or leaves** | | **$26,800** |

**Group B: sell more grooming (needs open hours)**

| Lever | Assumption | Revenue a year | Hours |
|---|---|---|---|
| Curly and drop coats from 8 to 6 weeks | 60 clients, 6.5 to 8.7 visits, $110 | 60 x 2.2 x $110 = $14,520 | 165 |
| Bath-only doubles to a de-shed program | 25 clients add 3 visits at $100 | 25 x 3 x $100 = $7,500 | 100 |
| Carding add-on | 30 clients, 6 visits, $25 | 30 x 6 x $25 = $4,500 | 45 |

**What the owner keeps**

- **Group A:** about 43.5% of a price rise after commission, payroll tax and card fees. At half of the full amount ($13,400), that is about **$5,800 a year**.
- **Group B:** about 37% of an added groom, because supplies are used too ([salon model at 50% commission](../unit-economics/break-even-and-contribution-margin.md)). The interval line at full success keeps about $5,400.
- **Owner-operators** with no staff keep most of either, but Group B is paid for with their own hours.

**Do not add the two groups together.** Dogs that come at 6 weeks stop paying overdue fees, so the interval line shrinks the dematting line. The three Group B lines also compete for the same open slots. If your book is full, Group B is worth only the difference over the visit it replaces.

The same practices should reduce heat, matting and regrowth incidents. That is not priced here because no data supports a figure; see [`../insurance-liability/claims-scenarios.md`](../insurance-liability/claims-scenarios.md).

## How a groomer makes money with this

1. Start with the two levers that need no new clients and no new hours: reprice the coat types below your hourly rate, and bill for overdue and matted coats (Group A). Give 30 to 60 days' notice, and get a written yes to any new kind of fee.
2. Pick four metrics from the table (revenue per hour by coat, score 2+ share, average interval, release compliance) and review them on the first Monday of each month.
3. Before pushing shorter intervals, check open capacity; if the book is full, raise prices on the lowest revenue-per-hour coat type instead.
4. Put your own numbers into the revenue table and rank the levers by dollars per hour of effort. Do the top two this quarter.
5. Revisit in six months and replace every assumption with a measured figure.
