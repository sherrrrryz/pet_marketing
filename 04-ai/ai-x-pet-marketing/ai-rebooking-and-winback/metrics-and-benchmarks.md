---
title: Rebooking and win-back metrics and benchmarks
domain: ai
type: ai-rebooking-and-winback
angle: metrics-and-benchmarks
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [fundamentals.md, revenue-model.md, playbook.md, mistakes-and-failure-modes.md, ../../ai-x-marketing/ai-marketing-analytics-and-reporting/kpi-prompts.md, ../../ai-x-marketing/predictive-analytics-and-churn/when-data-is-too-small.md, ../../cost-and-roi/measurement-plan.md, ../../case-studies/vendor-claimed-results-and-how-to-read-them.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Metrics and benchmarks

## The honest state of the data

As of Dec 2026 I found **no independent, published benchmark for rebooking or retention rates in pet grooming**. What exists is (a) vendor marketing from grooming software companies with no stated method, (b) platform data from human hair salons and spas, and (c) e-commerce messaging benchmarks. All three are useful for orientation and none is a target. Your own numbers, tracked monthly, are the benchmark that matters.

## Metrics to track

| Metric | Formula | Where the data comes from | Review |
|---|---|---|---|
| **Prebook rate** | Visits that ended with a future appointment on the books / total completed visits | Tally at checkout, or appointment export: does each pet have a later appointment created on or within 1 day of the visit date | Weekly, per groomer |
| **Prebook kept rate** | Prebooked appointments completed / prebooked appointments made | Appointment statuses | Monthly |
| **Average actual interval** | Mean days between consecutive completed visits, by coat group | Appointment export ([ai-timed-triggers.md](ai-timed-triggers.md)) | Monthly |
| **Interval gap** | Actual interval / recommended interval. 1.0 is on cycle | Same | Monthly |
| **On-cycle share** | Active pets with overdue ratio at or under 1.2 / active pets | Stage column | Weekly |
| **Reminder conversion** | Clients who book within 7 days of a due reminder / reminders sent | Send log + bookings | Monthly |
| **Reactivation rate** | Lapsed clients who complete a visit within 30 days of a win-back message / clients messaged, by step | Send log + visits | Per campaign |
| **Incremental reactivation** | Reactivation rate of messaged group minus that of holdout group | Holdout | Per campaign |
| **Second-visit rate** | Reactivated clients who complete a second visit within 1.5x their interval / reactivated clients | Visits | Quarterly |
| **12-month retention** | Clients active a year ago who had a visit in the last 6 months / clients active a year ago | Client list | Quarterly |
| **Opt-out rate** | Opt-outs / messages delivered, per template | SMS and email tool | Every send |
| **Recovered revenue** | Sum of tickets from visits attributed to reminders and win-back, less offer cost | Bookings log | Monthly |

**Attribution rule (pick one and keep it):** a booking counts for a message if it is made within 7 days of that message and the client had no future appointment when it was sent. For win-back, count the visit if completed within 30 days.

**Minimum viable dashboard:** prebook rate, average actual interval for hair-coat dogs, number of pets in each stage, reactivation rate, opt-out rate. Five numbers on one page.

## Published reference points

**Rebooking at checkout (human hair salons, vendor platform data):**

- Top-earning hair salons rebook about 30% of clients within 24 hours of the visit; the salon average is about 10%. Medspas: top earners near 70%, average 40% ([Zenoti, Beauty & Wellness Industry Statistics 2025](https://www.zenoti.com/thecheckin/beauty-wellness-industry-statistics-2025)). Grooming, with a shorter and more necessary cycle, should run well above the hair-salon figures (unsourced estimate); many groomers aim for a majority of visits prebooked.
- Among salon guests rebooked for the first time, 72% of those appointments were later cancelled; for guests rebooked two or more times the figure was 4%, and guests not rebooked at all cancelled 18% ([Zenoti salon revenue guide](https://www.zenoti.com/en-uk/thecheckin/salon-revenue-management-guide), calendar 2025 platform data; Zenoti's pages describe the conditioning for the 72% slightly differently). The implication: a prebook rate without a kept rate can mislead, and the habit forms at the second prebook.

**Grooming vendor claims (no method published; treat as marketing):**

- "Up to 30-50% of new clients don't return after their first visit," and pets "should" return 5-6 times a year ([MoeGo CRM page](https://www.moego.pet/crm-roi)).
- MoeGo's headline claim of a 30% rebooking boost from its CRM tools (same page).
- A vendor's estimate, with no data shown: grooming no-show rates of 5-15%, with under 5% described as a sign of strong rebooking systems ([MoeGo blog, May 2026](https://www.moego.pet/blog/does-rebooking-reduce-no-shows-pet-grooming)). No source is cited in the post.

**Win-back (e-commerce, not local services):**

- A win-back message flow converts roughly 2-5% of lapsed recipients, 5-10% for top-quartile programs; program-level reactivation through any channel runs 12-20% ([eightx](https://eightx.co/blog/average-win-back-reactivation-rate-benchmarks)). The two figures measure different things and are often confused.
- Combining SMS with email in one workflow is reported to outperform email alone ([Shopify](https://shopify.com/enterprise/running-winback-campaigns)).

**SMS engagement (vendor platform data, e-commerce-heavy):**

- Click rates: Klaviyo reports about 5.6% for campaigns and 9.65% for automated flows as "good" ([Klaviyo SMS benchmarks](https://www.klaviyo.com/products/sms-marketing/benchmarks)); Omnisend and Dotdigital publish higher figures using different definitions. Compare only within one source.
- Opt-outs: aim under 0.3% per send, and treat above 0.5% as a relevance or frequency problem ([Omnisend](https://www.omnisend.com/blog/sms-marketing-benchmarks/)); Dotdigital describes 0.2-0.5% as common for well-targeted sends ([Dotdigital](https://dotdigital.com/blog/sms-marketing-statistics-and-benchmarks/)).
- For a groomer, replies matter more than clicks. Track "replied or booked".

**Retention economics:**

- The widely repeated claim that a 5% retention gain raises profit 25-95% traces to Bain & Company work by Fred Reichheld; a Bain brief states that in financial services a 5% retention gain produces more than a 25% profit gain ([Bain](https://media.bain.com/Images/MM_Loyalty_prescription_cutting_costs.pdf)). It is not grooming data. Use the arithmetic in [revenue-model.md](revenue-model.md) instead of quoting it.

## Working targets for a grooming business

These are starting targets to revise against your own history, not industry facts (unsourced estimate throughout).

| Metric | Needs work | Reasonable | Strong |
|---|---|---|---|
| Prebook rate | under 40% | 40-65% | 65%+ |
| Prebook kept rate | under 75% | 75-90% | 90%+ |
| Interval gap, hair-coat dogs | over 1.5 | 1.2-1.5 | under 1.2 |
| On-cycle share of active pets | under 50% | 50-70% | 70%+ |
| Due reminder conversion (7 days) | under 15% | 15-30% | 30%+ |
| Reactivation, 8-week step | under 10% | 10-25% | 25%+ |
| Reactivation, 12-week step | under 5% | 5-12% | 12%+ |
| Reactivation, 26-week step | under 2% | 2-5% | 5%+ |
| SMS opt-out per send | over 1% | 0.3-1% | under 0.3% |

## Measuring whether the messages caused the bookings

Some lapsed clients return on their own. To see what your messages added:

1. Before a win-back send, take only clients who agreed to marketing texts and have not opted out, and randomly set aside 10-15% of them as a holdout. Random means random: sort by the last digit of the phone number, not by who you like.
2. Do not message the holdout for 30 days.
3. Compare the share who booked in each group. If 14% of the messaged group and 5% of the holdout booked, the campaign's incremental effect is 9 points.
4. Then message the holdout, after checking opt-outs, deceased pets and new bookings again.

**Small-list warning.** With 40 clients in a holdout, one or two bookings swing the result by several points. Below about 200 lapsed clients, treat a single holdout as a rough indication and add results across several months before drawing conclusions. See [../../ai-x-marketing/predictive-analytics-and-churn/when-data-is-too-small.md](../../ai-x-marketing/predictive-analytics-and-churn/when-data-is-too-small.md).

## Monthly review prompt

```
Here are this month's and last month's numbers for my grooming
business: [PASTE: prebook rate, prebook kept rate, average actual
interval by coat group, pets per stage (booked / pre-due / due /
overdue / lapsed / lost), messages sent per template, bookings per
template, opt-outs per template, recovered revenue, offer cost].

1. Show what changed and by how much.
2. Tell me which single stage or template deserves attention and
   why, using only these numbers.
3. Point out any number that looks like a data error.
4. Do not compare with industry benchmarks; compare me with last
   month.
```

## How to read vendor numbers

Ask three questions of any "increase rebooking by X%" claim: X% of what (rate or count), compared with what (before/after or a control), and measured on whom (all customers or selected case studies). Claims that cannot answer these are advertising. More in [../../case-studies/vendor-claimed-results-and-how-to-read-them.md](../../case-studies/vendor-claimed-results-and-how-to-read-them.md).

## How a groomer makes money with this

1. Start the prebook tally today, per groomer. The act of counting usually raises the rate.
2. Calculate the interval gap for hair-coat dogs once. Each 0.1 you close on a 6-week recommendation is about 4 days, worth roughly $45-$65 a year per dog in sales at $80, or about $19-$28 kept in a commission salon.
3. Track opt-outs per template and retire any that run over 1%. Each lost text subscriber is a client you can no longer remind.
4. Run a holdout on your first big win-back send to opted-in clients so you know what the campaign earned before you repeat it or add an offer.
5. Judge the system at 90 days on recovered revenue minus offer cost, not on messages sent.
