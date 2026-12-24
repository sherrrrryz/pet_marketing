---
title: Marketing Automation and CRM — Metrics
domain: marketing
type: marketing-automation-crm
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [./benchmarks.md, ./data-hygiene-and-fields.md, ./automation-map.md, ./lead-pipeline.md, ./revenue-impact.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../email-sms-marketing/metrics.md, ../booking-funnel/metrics.md, ../retention-loyalty-memberships/metrics.md, ../lapsed-customer-reactivation/metrics.md, ../customer-lifetime-value-unit-economics/cohort-analysis.md, ../experimentation-testing/small-sample-testing.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Metrics

The numbers that tell you whether the **system** is healthy: data, automations, pipeline. Outcome metrics for each message (open rates, rebook rate, no-show rate, reactivation rate) are defined in the sibling metrics files and rolled up in [../marketing-analytics-attribution/kpi-dashboard.md](../marketing-analytics-attribution/kpi-dashboard.md). Targets here are the unsourced working targets from [benchmarks.md](./benchmarks.md).

"Active client" = at least one completed visit in the last 12 months.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## A. Data health (monthly, from the export)

| # | Metric | Formula | Target |
|---|---|---|---|
| A1 | **Reachability** | Active clients with a valid mobile ÷ active clients | 98% |
| A2 | Email coverage | Active clients with email ÷ active clients | 85% |
| A3 | **Marketable share (SMS)** | Active clients with SMS marketing consent and no opt-out ÷ active clients | 75% |
| A4 | **Interval coverage** | Active pets with `target_interval_weeks` ÷ active pets | 95% |
| A5 | Source coverage | Clients added in last 12 months with a pick-list source ÷ clients added | 95% |
| A6 | Duplicate rate | Records sharing a mobile with another record ÷ total records | under 1% |
| A7 | Delivery failure rate | Failed texts ÷ texts sent (and hard bounces ÷ emails sent) | under 1% / 0.5% |

**The composite that matters: automatable share.**

> Automatable share = active pets whose household has a valid mobile **and** SMS marketing consent **and** whose pet record has an interval ÷ active pets

This is the fraction of your book the rebook engine can reach. With A1 = 92%, A3 = 55% and A4 = 62% (roughly independent), it is about 0.92 x 0.55 x 0.62 = 31%. Two-thirds of the dogs are invisible to automation. Raising it is the single best measure of CRM progress.

## B. Automation health (monthly)

| # | Metric | Formula | Target |
|---|---|---|---|
| B1 | Core coverage | Core rows live (B1, B5, R1, V4, P1, L1) ÷ 6 | 6 of 6 |
| B2 | **Rebook prompt coverage** | Pets that became due this month with no future booking **and** received a prompt within 7 days ÷ pets that became due with no future booking | 95% |
| B3 | Review-ask coverage | Review requests sent ÷ completed visits by clients you may ask (not already reviewed, not asked in 6 months, message consent on file, no open injury or complaint; ask those once it is settled) | 90% |
| B4 | Suppression errors | Count of marketing messages sent to someone with a future appointment, an opt-out, a deceased pet, or an open injury, illness or complaint | 0 |
| B4b | Sends outside texting hours | Marketing texts sent before 10am, after 7pm, on a Sunday or on a legal holiday, client's time | 0 |
| B4c | Opt-out speed | Longest time from any request to stop, in any words, to the opt-out being set | Same day |
| B5 | Test freshness | Automations tested in the last 30 days ÷ automations in the inventory | 100% |
| B6 | Reply handling time | Median time to answer a client reply to an automated text, business hours | under 30 min |
| B7 | Opt-out rate per marketing send | Opt-outs ÷ messages delivered | See [email/SMS benchmarks](../email-sms-marketing/benchmarks.md); a jump after a new flow means the flow is wrong |

B4 has no report in any tool; find it by reading replies ("I'm already booked!") and by spot-checking ten sent messages a month against the calendar.

## C. Lead pipeline (weekly count, monthly rates)

| # | Metric | Formula | Target (unsourced) |
|---|---|---|---|
| C1 | Inquiries logged | Rows added | Compare with call log + form count to check completeness |
| C2 | **First-response time** | Median minutes from inquiry to first reply, business hours | under 5 min |
| C3 | Contact rate | Leads reaching Contacted ÷ leads | 95%+ |
| C4 | **Inquiry-to-booked rate** | Booked ÷ leads (excluding spam and not-a-fit) | 50-70%, varies by source |
| C5 | Show rate, new clients | Showed ÷ Booked | 90%+ |
| C6 | Follow-up completion | Quoted leads that received both follow-ups or booked first ÷ quoted leads | 90%+ |
| C7 | Lost-reason mix | Share of lost by reason | Watch "no availability" and "price" |
| C8 | Booked rate by source | C4 split by `source` | Feeds [cac-and-payback](../customer-lifetime-value-unit-economics/cac-and-payback.md) |

## D. Outcome link (quarterly)

To see whether the system is paying, track four outcome numbers defined elsewhere and watch their trend against the build dates in your inventory:

| Outcome | Defined in |
|---|---|
| Rebook rate at checkout and within 14 days of due date | [../retention-loyalty-memberships/metrics.md](../retention-loyalty-memberships/metrics.md) |
| Due-not-booked count (snapshot each Monday) | [../retention-loyalty-memberships/rebooking-systems.md](../retention-loyalty-memberships/rebooking-systems.md) |
| Average actual interval ÷ target interval (cycle ratio) | [../email-sms-marketing/segmentation.md](../email-sms-marketing/segmentation.md) |
| New reviews per month | [../reviews-reputation/metrics.md](../reviews-reputation/metrics.md) |

**Attribution caution.** A booking that follows an automated prompt is not necessarily caused by it; some clients would have booked anyway. With a few hundred clients, the practical test is a before/after comparison on the same weeks of the prior year, or holding back a random 10-20% of the due list for one cycle ([../experimentation-testing/small-sample-testing.md](../experimentation-testing/small-sample-testing.md); holdout method in [../lapsed-customer-reactivation/metrics.md](../lapsed-customer-reactivation/metrics.md)).

## Monthly scorecard (one page)

```
MONTH: ________            Active clients: ____   Active pets: ____

DATA
  A1 Reachability            ____%   (target 98)
  A3 Marketable (SMS)        ____%   (target 75)
  A4 Interval coverage       ____%   (target 95)
  Automatable share          ____%   (A1 x A3 x A4, or counted directly)
  A6 Duplicates              ____%   A7 Failed texts ____%

AUTOMATION
  B1 Core rows live          __ / 6
  B2 Rebook prompt coverage  ____%
  B3 Review-ask coverage     ____%
  B4 Suppression errors      ____    (target 0)
  B4b Texts outside hours    ____    (target 0)
  B4c Slowest opt-out        ____    (target same day)
  B5 Tested in last 30 days  __ / __

PIPELINE
  C1 Inquiries               ____    C2 Median first response ____ min
  C4 Inquiry-to-booked       ____%   C5 Show rate ____%
  Top lost reason            __________

OUTCOMES
  Due-not-booked (Mondays avg) ____   Rebook rate ____%   New reviews ____

ONE THING TO FIX NEXT MONTH: ______________________________
```

## How to get the numbers

- **A-metrics:** the monthly export in a spreadsheet; `COUNTBLANK` and `COUNTIF` on each Tier 1 column. About 15 minutes once the sheet is set up.
- **B-metrics:** the automation inventory, the software's sent-message log, and the self-test.
- **C-metrics:** the lead tracker formulas in [scripts-and-templates.md](./scripts-and-templates.md).
- If the software has a dashboard, use it, but check its definitions; "retention rate" varies by vendor.

## How a groomer makes money with this

- **Compute automatable share once.** It converts "our data is a bit messy" into "69% of our dogs never get a rebook prompt", which is a revenue statement.
- **Watch B2 and the Monday due-not-booked count.** Every dog on that list is about $85 in sales in the example salon, and about $34 kept on commission.
- **Watch C4 by source.** A 15-point gap between sources tells you where to move ad money; a low overall C4 with fast response points to quoting, not marketing.
- **Keep B4 at zero.** Suppression errors cost clients, and you will never see them in a dashboard. The monthly checks are in [first-five-automations.md](./first-five-automations.md).
- **Fix one thing a month.** The last line of the scorecard matters more than the rest.
