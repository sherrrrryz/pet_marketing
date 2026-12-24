---
title: Metrics for the Measurement System Itself
domain: marketing
type: marketing-analytics-attribution
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [kpi-dashboard.md, how-did-you-hear.md, call-and-booking-attribution.md, attribution-models-and-limits.md, mistakes.md, ../booking-funnel/metrics.md, ../customer-lifetime-value-unit-economics/metrics.md, ../marketing-automation-crm/data-hygiene-and-fields.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Metrics: Is Your Tracking Trustworthy?

The business KPIs (leads, new clients, cost per new client) are specified in [kpi-dashboard.md](kpi-dashboard.md), and funnel-step metrics in [booking-funnel/metrics.md](../booking-funnel/metrics.md). This file covers a different layer: numbers that tell you whether the data behind those KPIs can be trusted. Check them before any budget decision.

All targets below are unsourced working targets; set your own after two or three months of data.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The eight data-quality metrics

| # | Metric | Formula | Target | If off target |
|---|---|---|---|---|
| 1 | **Source capture rate** | New clients with a source filled / all new clients | 90%+ | Make the field required; retrain the ask |
| 2 | **Unknown + Other share** | New clients coded Unknown or Other / all new clients | Under 10% to 15% | Read "Other" text, add options, add the Google follow-up |
| 3 | **Reconciliation gap** | (New client profiles in booking software − new clients in lead log) / new client profiles | Within ±5% | Find the route nobody logs (usually online booking or walk-ins) |
| 4 | **Call classification rate** | Inbound tracked calls tagged new/existing / all inbound tracked calls | 90%+ | Tag daily, not monthly |
| 5 | **Tagged-link coverage** | Owned links carrying correct UTMs / all owned links on the Links tab | 100% | Quarterly link audit |
| 6 | **Direct share of website bookings** | `booking_complete` events with source Direct / all `booking_complete` events | Stable; investigate jumps of 10+ points | Look for an untagged link, a stripping redirect, or a broken cross-domain setup |
| 7 | **Asked-versus-tracked agreement** | New clients where asked source and tracked last-step point to the same channel / new clients having both | Watch the trend; there is no "right" level | Large disagreement on one channel is a finding, see below |
| 8 | **Platform inflation ratio** | Conversions claimed by an ad platform / new clients you can match to it (asked or tracked) | Know it per platform; often well above 1 | Use it to discount platform reports |

## Spreadsheet formulas

Using the `Leads` tab layout from the dashboard spec, with the month start in `$B$1`:

- Capture rate:
  `=1-COUNTIFS(Leads!$A:$A,">="&$B$1,Leads!$A:$A,"<"&EDATE($B$1,1),Leads!$H:$H,"Y",Leads!$D:$D,"")/COUNTIFS(Leads!$A:$A,">="&$B$1,Leads!$A:$A,"<"&EDATE($B$1,1),Leads!$H:$H,"Y")`
- Unknown + Other share:
  `=(COUNTIFS(Leads!$D:$D,"Unknown",Leads!$A:$A,">="&$B$1,Leads!$A:$A,"<"&EDATE($B$1,1),Leads!$H:$H,"Y")+COUNTIFS(Leads!$D:$D,"Other",Leads!$A:$A,">="&$B$1,Leads!$A:$A,"<"&EDATE($B$1,1),Leads!$H:$H,"Y"))/COUNTIFS(Leads!$A:$A,">="&$B$1,Leads!$A:$A,"<"&EDATE($B$1,1),Leads!$H:$H,"Y")`
- Source mix by staff member (add a "Taken by" column): a pivot table of Source by Taken by. One person recording 80% "Google" when the shop average is 35% is a shortcut, not a market signal.

## Reading asked-versus-tracked disagreement

| Pattern | Likely meaning | Action |
|---|---|---|
| Tracked = Google Ads, asked = "friend" | Ad caught someone already referred, probably a brand search | Check brand-campaign spend; consider a pause test |
| Tracked = GBP call, asked = "drove by" | The listing is the phone book for walk-by traffic | Credit signage; keep the listing accurate |
| Tracked = blank, asked = "postcard" | No number or QR on the piece, or they typed the URL | Add a tracking number next time |
| Tracked = Facebook, asked = "Google" | Client answered with the best-known name | Reword the question; add options |
| Many asked = "Other: my vet" | Missing option | Add Partner to the list |

## Operational metrics

| Metric | Definition | Target |
|---|---|---|
| **Time to detect a break** | Days between a tracking or channel failure and someone noticing | Under 7 days (the Monday pulse) |
| **Review held on schedule** | Monthly reviews held / 12 | 11 or 12 a year |
| **Decisions logged** | Budget or channel decisions written down per quarter | At least 3 |
| **Decision follow-through** | Decisions acted on within 14 days / decisions logged | 100% |
| **Cost of measurement** | Tool fees + owner time valued at your hourly rate, as a share of marketing spend | Roughly 5% to 10% |
| **Account ownership** | Tracking accounts owned by a business email / all tracking accounts | 100% |

"Decisions logged" is the metric that matters most. A perfect dashboard that changes nothing has a negative return.

## Sample-size awareness

Add one helper column to the monthly table: **"Enough data?"** = `=IF(D4>=10,"yes","wait")` where D is new clients for the channel over the period viewed. Ten is an arbitrary floor (unsourced); the point is to force a pause before acting on 2 versus 4. A better test, with a formula for unequal budgets, is in [monthly-marketing-review-template.md](monthly-marketing-review-template.md). Full method: [small-sample-testing](../experimentation-testing/small-sample-testing.md).

## Quarterly tracking audit (20 minutes)

1. Click every link on the Links tab; confirm each lands and shows in GA4 Realtime with the right source.
2. Call every tracking number; confirm it rings and logs.
3. Make a test booking; confirm `booking_complete` fires.
4. Check the eight metrics above for the quarter.
5. Confirm account ownership and remove stale users.
6. Record pass or fail for each step in the decision log.

## How a groomer makes money with this

- Check capture rate and Unknown share before each monthly review; if they fail, fix collection first so you do not move budget on bad data.
- Use the reconciliation gap to find new clients arriving by an unlogged route, which is often your online booking working better than you thought.
- Calculate the platform inflation ratio once per platform and apply it mentally to every ad report; it prevents overspending on channels that grade themselves.
- Track "decisions logged" each quarter; if it is zero, cut measurement effort back to the free basics and spend the time on the phones.
