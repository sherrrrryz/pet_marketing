---
title: Direct Mail and Offline Marketing — Metrics and How to Measure
domain: marketing
type: direct-mail-offline
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [offline-tracking.md, benchmarks.md, eddm-and-postcards.md, revenue-impact.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../marketing-analytics-attribution/attribution-models-and-limits.md, ../customer-lifetime-value-unit-economics/cac-and-payback.md, ../customer-lifetime-value-unit-economics/cohort-analysis.md, ../experimentation-testing/small-sample-testing.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Metrics and How to Measure

Collection methods (codes, QR, numbers, match-back) are in [`offline-tracking.md`](offline-tracking.md). This file defines what to compute from them and what the numbers should trigger. Targets are planning conventions built on the hypothetical models in this folder, not industry standards.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The eight numbers per campaign

| # | Metric | Formula | Notes |
|---|---|---|---|
| 1 | **Cost per piece** | Total campaign cost / pieces delivered | Include postage, print, list, design, shipping, distribution |
| 2 | **Response rate** | (Tracked calls + QR bookings + code mentions, de-duplicated) / pieces | A leading indicator only |
| 3 | **Booking rate** | New-client appointments booked / responses | Diagnoses the phone and booking page, not the mail |
| 4 | **Conversion rate** | New paying clients / pieces | The number to compare with break-even |
| 5 | **Cost per new client (offline CAC)** | Total campaign cost / new paying clients | Compare with other channels ([`../customer-lifetime-value-unit-economics/cac-and-payback.md`](../customer-lifetime-value-unit-economics/cac-and-payback.md)) |
| 6 | **First-visit rebook rate** | Campaign clients who booked a second visit / campaign clients | Mail-acquired clients often rebook less than referred ones; measure, do not assume |
| 7 | **12-month contribution per campaign client** | Sum of contribution from those clients over 12 months / number of clients | Replace the model's $130.73 with this once you have it |
| 8 | **Return on campaign** | (Clients x 12-month contribution - cost) / cost | Positive means keep; see decision rules |

## Worked scorecard (hypothetical drop from the model in `eddm-and-postcards.md`)

| Metric | Value | Math |
|---|---|---|
| Pieces | 5,000 | |
| Cost | $1,950 | |
| Cost per piece | $0.39 | 1,950 / 5,000 |
| Responses | 34 | 0.68% |
| Booked | 26 | 76% of responses |
| New paying clients | 24 | 0.48% conversion |
| Cost per new client | $81.25 | 1,950 / 24 |
| Rebooked at first visit | 13 | 54% |
| 12-month contribution (projected) | $3,137 | 24 x $130.73 |
| Return on campaign | +61% | (3,137 - 1,950) / 1,950 |
| Payback | about month 7-8 | $453 from first visits (24 x $18.89), then about $441 per 8-week cycle from 13 regulars (13 x $33.89); cumulative passes $1,950 on the fourth repeat cycle |

## Decision rules

| Result after three drops | Action |
|---|---|
| Cost per new client below 12-month contribution | Repeat on a 6-8 week cycle; extend to adjacent routes |
| Cost per new client 1x-2x contribution | One retest with a changed offer or different routes |
| Above 2x | Stop this piece; keep fixed assets and new-mover mail |
| Response fine, booking rate under 50% | The problem is the phone or booking page ([`../booking-funnel/funnel-map-and-leak-audit.md`](../booking-funnel/funnel-map-and-leak-audit.md)) |
| Conversion fine, rebook rate under 40% | The problem is the first visit or the rebooking ask; mail more only after fixing it |

## Metrics for fixed assets

Signs and vehicles have no "pieces". Use:

| Metric | Formula | Review |
|---|---|---|
| Clients citing the asset per month | Count of "saw the sign" / "saw the van" at intake, plus calls to that asset's number | Monthly |
| Annualized cost | Purchase price / expected years + upkeep | Yearly |
| Cost per new client | Annualized cost / clients citing it per year | Yearly |
| Payback months | Purchase price / (monthly clients x 12-month contribution) | Once |

Hypothetical: a $6,500 wrap at 4 years is $1,625 a year. If 8 clients a year cite the van, cost per client is $203 against $537 of contribution, before owner pay, for a mobile groomer.

Expect under-reporting: people cite "Google" when they saw the van and then searched the name. A rise in searches for your business name on Google Business Profile insights after a wrap or sign goes up is supporting evidence ([`../local-seo-google-business-profile/`](../local-seo-google-business-profile/_overview.md)).

## Program-level view (monthly, one line per piece)

| Piece | Spend | New clients | Cost per client | 12-mo contribution | Verdict |
|---|---|---|---|---|---|
| EDDM (amortized) | | | | | |
| New-mover cards | | | | | |
| Door hangers | | | | | |
| Partner counter cards | | | | | |
| Sign (annualized / 12) | | | | | |
| Vehicle (annualized / 12) | | | | | |
| Tracking tools | | n/a | n/a | n/a | overhead |
| **Total offline** | | | | | |

Feed the totals into the main dashboard ([`../marketing-analytics-attribution/kpi-dashboard.md`](../marketing-analytics-attribution/kpi-dashboard.md)) so offline cost per client sits beside Google and Meta.

## Small-number caution

A 5,000-piece drop yields perhaps 10-30 clients. The difference between 14 and 20 is mostly chance. Practical rules:

- Judge the three-drop total, not single drops.
- Treat results within about 30% of each other as a tie.
- Change one thing at a time between tests (offer **or** routes **or** creative).
- Use comparison routes or a holdout location wherever possible.

More in [`../experimentation-testing/small-sample-testing.md`](../experimentation-testing/small-sample-testing.md).

## Attribution limits to accept

- Codes undercount; "how did you hear" misattributes; match-back overcounts unless you subtract a comparison. Use the de-duplicated best estimate and state it as a range ("16-20 clients").
- Offline and online interact: the card prompts a Google search and the reviews close the sale. Do not try to split credit precisely ([`../marketing-analytics-attribution/attribution-models-and-limits.md`](../marketing-analytics-attribution/attribution-models-and-limits.md)).
- The decision only needs to know whether cost per client is clearly below, near or clearly above contribution.

## How a groomer makes money with this

- Compute cost per new client for every piece and write your 12-month contribution next to it; that single comparison makes nearly every offline decision.
- Split the funnel into response, booking and rebook rates so you fix the right stage instead of blaming the postcard.
- Replace the model's assumed contribution with your measured figure for mail-acquired clients after 12 months.
- Review the program table monthly and move the next month's money to the lowest cost-per-client line that still has room.
