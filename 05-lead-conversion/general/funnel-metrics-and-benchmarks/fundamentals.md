---
title: Funnel metrics fundamentals — how to measure a booking funnel
domain: lead-conversion
layer: general
type: funnel-metrics-and-benchmarks
angle: fundamentals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [metric-definitions.md, benchmarks.md, revenue-impact.md, ../lead-tracking-crm-pipeline/pipeline-stages.md, ../funnel-leak-diagnosis/fundamentals.md, ../ab-testing-booking-funnel/small-sample-methods.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Funnel metrics fundamentals

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## The funnel in one picture

```
People who see you (searches, ad impressions, drive-bys)
   |  click / call rate            <- owned by marketing domains
Inquiries (calls, texts, forms, DMs, booking starts)
   |  answer / response rate
Leads reached (two-way contact)
   |  qualification rate
Qualified leads
   |  booking rate
Booked first appointments
   |  show rate
Kept first appointments
   |  rebook rate
Clients (second appointment booked)
```

This domain measures from *inquiry* down. Everything above it (impressions, clicks, ranking) is covered in the marketing domains; see [../../../01-marketing/booking-funnel/_overview.md](../../../01-marketing/booking-funnel/_overview.md).

## Four ideas that make the numbers useful

### 1. Rates multiply

The share of inquiries that become clients is the product of every stage rate. Take a business that reaches 80% of inquiries, finds 85% qualified, books 50%, has 87% arrive and rebooks 60%:

0.80 × 0.85 × 0.50 × 0.87 × 0.60 = **17.7%** of inquiries become clients.

Two consequences. First, a weak stage caps everything: doubling leads is worth exactly as much as doubling the booking rate, but one costs ad money and the other costs training. Second, modest gains at several stages compound. Invoca's home-services report makes the same point with its own data: a five-point lift in each of answer rate, lead rate and conversion rate would yield about 38% more conversions from the same call volume ([Invoca](https://invoca.com/reports/the-invoca-home-services-lead-conversion-benchmarks-report-2026)). Dollar values per stage are in [revenue-impact.md](revenue-impact.md).

### 2. The denominator decides what the number means

"Our booking rate is 80%" means nothing until you know: 80% of what? Of all calls? Of answered calls? Of new-customer calls? Of qualified leads? Published benchmarks differ on exactly this:

- ServiceTitan's 42% is bookings as a share of calls that staff classified as opportunities ([ServiceTitan](https://www.servicetitan.com/blog/data-call-booking-rates)).
- Invoca's 45% is conversions as a share of *answered calls that its software scored as leads* ([Invoca](https://www.invoca.com/blog/lead-conversion-rate-benchmarks)), and only 38–43% of answered calls were leads.
- Liine's 59% is booked appointments as a share of new-patient leads from marketing ([Liine](https://liine.com/healthcare-marketing-benchmark-report)).

Always write the denominator next to the rate. This knowledge graph's standard denominators are fixed in [metric-definitions.md](metric-definitions.md).

### 3. Cohort versus calendar counting

- **Cohort**: follow the leads that arrived in a period and see what became of them. "Of December's 60 leads, 31 booked and 27 showed."
- **Calendar**: count events that happened in a period. "In December we got 60 leads and had 29 first appointments" (some from November's leads).

Use cohort counting for conversion rates, because it compares like with like. Use calendar counting for cash and capacity. Do not divide a calendar numerator by a different period's denominator. Recent cohorts look worse than they are because some appointments have not happened yet; wait until the appointment dates have passed before judging show rate.

### 4. Leading and lagging numbers

| Type | Examples | Use |
|---|---|---|
| **Leading** (you control it today) | Response time, share of inquiries answered, share of calls where a time was offered, follow-ups sent | Daily management |
| **Lagging** (the result) | Booking rate, show rate, rebook rate, cost per kept appointment | Weekly and monthly judgment |

Manage the leading numbers; judge by the lagging ones. A front desk cannot directly "raise booking rate", but it can return every missed call within ten minutes and offer two times on every call. Invoca's data shows how much room there is in a leading behaviour: staff asked for the sale or appointment on only 36% of calls.

## The five numbers that matter most

If you track nothing else:

| # | Metric | Plain meaning | Stage it describes |
|---|---|---|---|
| 1 | Median response time | How long a new inquiry waits for a human reply | Inquiry → reached |
| 2 | Booking rate (qualified) | Of leads you could serve, how many booked | Qualified → booked |
| 3 | Show rate | Of first appointments due, how many arrived | Booked → kept |
| 4 | Rebook rate | Of first visits, how many booked a second | Kept → client |
| 5 | Cost per kept appointment | Marketing spend divided by first visits that arrived | Whole funnel, in dollars |

Formulas are in [metric-definitions.md](metric-definitions.md); the scorecard that holds them is in [scorecard-template.md](scorecard-template.md).

## Reading small samples

A salon with 12 leads a week does not have enough data for a weekly rate to mean much. Example: 12 booked out of 24 qualified leads is 50%, but the range of true rates consistent with that result (a 95% Wilson interval) is roughly **31% to 69%**. Practical rules:

1. **Report counts with rates.** "50% (12 of 24)", never "50%" alone.
2. **Use four-week rolling totals** for decisions; weekly figures only to spot something broken.
3. **Do not compare sources or staff on fewer than about 20–30 leads each** (rule of thumb, unsourced).
4. **Look for size, not decimals.** At this volume you can tell 35% from 65%. You cannot tell 52% from 57%.
5. **Changes need to persist.** One good week is noise; four in a row is probably real.

Methods for testing with small numbers are in [../ab-testing-booking-funnel/small-sample-methods.md](../ab-testing-booking-funnel/small-sample-methods.md).

## How to use benchmarks

Benchmarks are useful for one thing: telling you which of your stages is furthest from normal. They are poor targets.

- Almost all published figures come from software vendors' customer bases. Those customers are larger and better equipped than the average small business, and the vendor has a commercial interest in the numbers.
- Definitions differ (see idea 2).
- Your own trend is the better yardstick. Beat last quarter.

The sourced table, with each figure's definition and limits, is in [benchmarks.md](benchmarks.md).

## Where each number comes from

| Metric | Data source |
|---|---|
| Inquiries, leads, stages, lost reasons | Lead tracker ([../lead-tracking-crm-pipeline/minimum-viable-tracker.md](../lead-tracking-crm-pipeline/minimum-viable-tracker.md)) |
| Missed and answered calls | Phone system or call-tracking report |
| Response time | Tracker timestamps; [../speed-to-lead/measuring-response-time.md](../speed-to-lead/measuring-response-time.md) |
| Appointments, shows, no-shows, rebooks | Booking software |
| Spend by source | Ad platforms, invoices |
| Revenue per visit | Point of sale |

## Worked example (grooming salon, four weeks)

From the tracker: 64 inquiries from non-clients; 4 were spam or vendors (`Not a lead`), leaving 60 leads. 52 were reached in two-way contact. 8 were not a fit. 28 booked. Of the 26 whose appointment date has passed, 23 arrived. 14 of those rebooked. Marketing spend $1,200.

| Metric | Calculation | Result |
|---|---|---|
| Reach rate | 52 ÷ 60 | 87% |
| Qualified leads | 60 − 8 | 52 |
| Booking rate (qualified) | 28 ÷ 52 | 54% (28 of 52) |
| Show rate | 23 ÷ 26 | 88% (23 of 26) |
| Rebook rate | 14 ÷ 23 | 61% (14 of 23) |
| Lead-to-client | 14 ÷ 52 | 27% |
| Cost per lead | $1,200 ÷ 60 | $20.00 |
| Cost per kept appointment | $1,200 ÷ 23 | $52.17 |

Read against [benchmarks.md](benchmarks.md): booking rate is in the ordinary range for service businesses, show rate is slightly low for a salon, and eight leads (13%) were never reached. The unreached eight are the first thing to fix.

## How a groomer makes money with this

- Write the denominator beside every rate you quote, and always give the count.
- Track the five numbers weekly; decide on four-week totals.
- Manage the leading behaviours (reply time, offering a time, following up) daily; judge by the lagging rates monthly.
- Use benchmarks to find your weakest stage, then measure progress against your own last quarter.
- Before buying more leads, multiply your stage rates. If under about 20% of inquiries become clients, the cheaper gain is inside the funnel.
