---
title: Paid Search Frameworks and Mental Models
domain: marketing
type: paid-search
angle: frameworks
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, budget-and-bidding.md, revenue-impact.md, ../customer-lifetime-value-unit-economics/allowable-acquisition-cost.md, ../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md, ../growth-strategy-frameworks/capacity-vs-demand-diagnosis.md, ../booking-funnel/funnel-map-and-leak-audit.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Paid Search Frameworks

Six models that decide most paid search questions for a grooming business. All dollar examples are hypothetical unless a source is linked.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## 1. The intent ladder

Rank every keyword by how close the searcher is to booking, and fund from the top down.

| Rung | Example searches | Fund it? |
|---|---|---|
| 1. Ready now + local | "dog groomer near me", "mobile groomer [city]", "dog groomer open saturday" | First dollars |
| 2. Specific service | "dog nail trim near me", "cat lion cut [city]", "doodle groomer", "deshedding treatment" | Yes, separate ad group per service |
| 3. Your brand | "[your salon name]" | Small budget, only if competitors bid on your name |
| 4. Comparison | "best dog groomer [city]", "petsmart grooming prices" | After rungs 1-2 are saturated |
| 5. Research | "how often should a poodle be groomed", "how much does dog grooming cost" | No. Serve with [content](../content-marketing/), not ads |
| 6. Not a customer | "grooming jobs", "grooming school", "dog clippers" | Block with negatives |

## 2. The capacity gate

A groomer sells hours, not units. Ads are worth buying only when there are unsold hours.

- **Book out under 1 week**: spend at full budget.
- **Book out 1-3 weeks**: spend, but steer toward the service or day you want filled (ad schedule, service ad groups).
- **Book out 3+ weeks**: cut to brand-only or pause; raise prices instead. The other stop signs are in [when-not-to-run-ads.md](when-not-to-run-ads.md).

The cost of an empty slot is the whole contribution of that groom; the cost of a slot filled by an ad is the ad cost. If a groom contributes $34 after commission, payroll tax, supplies and card fee and the ad cost per new client is $63, the first visit loses $29 and the client must return to pay back. See [capacity and utilization economics](../customer-lifetime-value-unit-economics/capacity-and-utilization-economics.md).

## 3. Back-solve the allowable cost per lead

Work backwards from what a client is worth, not forwards from what Google charges.

```
Contribution per visit                         (A)
× visits a new client averages in 6 months     (B = 1 + regular rate × 3)
= allowable cost per new client (CAC)          (C = A × B)
× lead-to-kept-appointment rate                (D)
= allowable cost per lead (CPL)                (E = C × D)
× click-to-lead rate                           (F)
= allowable cost per click (CPC)               (G = E × F)
```

Example salon ([standard assumptions](../customer-lifetime-value-unit-economics/standard-assumptions.md)): A = $33.89, and 55% become regulars, so B = 2.65 and C = $90. D = 50%, so E = $45. F = 12%, so G = $5.40. The published pet-category averages are $31.50 per lead and $4.06 per click ([LocaliQ](https://localiq.com/blog/search-advertising-benchmarks/)), so average performance fits with room to spare. The room goes quickly: if only 35% of leads keep an appointment, a $31.50 lead costs $90 per client, which is the whole allowance. Full method in [allowable acquisition cost](../customer-lifetime-value-unit-economics/allowable-acquisition-cost.md).

## 4. The three leaks

Money leaks at three joints. Diagnose in this order because each is cheaper to fix than the one after.

| Leak | Symptom | Usual cause | Fix lives in |
|---|---|---|---|
| Lead → kept appointment | Leads but no new clients | Missed calls, slow replies, no deposit, no-shows | [booking-funnel](../booking-funnel/missed-calls-and-speed-to-lead.md) |
| Click → lead | Clicks but no leads (CVR under ~8%) | Homepage as landing page, no price, no click-to-call, slow page | [landing-pages.md](landing-pages.md) |
| Impression → right click | High spend on odd searches | Broad match, no negatives, interest-based location targeting | [keywords-and-negatives.md](keywords-and-negatives.md) |

## 5. Control vs automation

Google's products sit on a line from "you choose everything" to "Google chooses everything".

```
Manual Search (exact/phrase) → Search + Smart Bidding → Search + AI Max/broad → Performance Max → pay-per-lead (keywordless)
```

Automation needs two things to work for you rather than for Google: accurate conversion data and enough of it. Google says target-CPA bidding can start with no history but suggests judging it on at least 30 conversions ([Google Ads Help](https://support.google.com/google-ads/answer/6268632?hl=en)). A one-location shop at $600 a month generates roughly 19 leads at the benchmark CPL, which is borderline. Rule: move one step right only when the current step has 30+ real conversions a month and the conversions are bookings or qualified calls, not page views.

Pay-per-lead is the exception. It is fully automated but the price unit is a lead, so the platform carries the click risk.

## 6. Brand vs non-brand

Searches for your salon's name convert at very high rates because those people already chose you; many would have clicked the free listing. Mixing them with non-brand keywords makes the whole account look better than it is. Always separate them into their own campaign and judge the account on non-brand cost per new client. Bid on your own name only when a competitor's ad appears above your organic listing for it. The test for that, and whether to bid on theirs, is in [competitor-and-brand-bidding.md](competitor-and-brand-bidding.md).

## A seventh, for budgeting: 70/20/10

Put about 70% of spend on proven rung-1 and rung-2 keywords, 20% on expansion (new service ad groups, Microsoft, a wider radius), 10% on experiments (a Performance Max test, a new offer). This split is a common practitioner heuristic (unsourced).

## How a groomer makes money with this

- Sort your keyword list by the intent ladder and delete rung 5 and add rung 6 as negative keywords before launch.
- Write your book-out time on a sticky note every Monday and set the week's budget from the capacity gate.
- Compute your allowable CPL with the back-solve. If it is under about $30, fix retention or ticket size before advertising.
- When results disappoint, check the three leaks from the bottom up: bookings first, landing page second, keywords last.
- Report brand and non-brand separately, always.
