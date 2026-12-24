---
title: Metric definitions — formulas for every booking-funnel number
domain: lead-conversion
layer: general
type: funnel-metrics-and-benchmarks
angle: metric-definitions
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, benchmarks.md, cost-per-booked-appointment.md, show-rate.md, scorecard-template.md, ../lead-tracking-crm-pipeline/pipeline-stages.md, ../lead-tracking-crm-pipeline/minimum-viable-tracker.md, ../speed-to-lead/measuring-response-time.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Metric definitions

This file is the reference for every formula used in this domain. The definitions are this knowledge graph's standard (model knowledge, aligned with common call-analytics and CRM usage). Stage names are those in [../lead-tracking-crm-pipeline/pipeline-stages.md](../lead-tracking-crm-pipeline/pipeline-stages.md). All rates are cohort-based unless stated: they follow the leads that arrived in the period.

Examples use one four-week cohort from a salon: 64 inquiries, 4 not leads, 60 leads, 52 reached, 8 not a fit, 28 booked, 26 appointments now past, 23 kept, 2 no-shows, 1 late cancel, 14 rebooked, $1,200 marketing spend.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Counts

| Term | Definition |
|---|---|
| **Inquiry** | Any inbound contact or booking start from a non-client |
| **Lead** | An inquiry from a real person about a service you sell. Leads = inquiries − `Not a lead` |
| **Reached lead** | A lead with at least one two-way exchange (stage `Contacted` or later) |
| **Qualified lead** | A lead not marked `Not a fit`. Leads you never reached count as qualified, because you do not know otherwise and they were yours to win |
| **Booked** | A first appointment with a date and time was created |
| **Due** | A booked first appointment whose date has passed |
| **Kept** | The customer arrived and was served |
| **No-show** | Did not arrive and gave no notice before the appointment time |
| **Late cancel** | Cancelled inside your notice window (48 hours for grooming; other trades often use 24) and was not rescheduled |
| **Rebooked** | A kept first visit followed by a second appointment on the calendar |

## Response metrics

| Metric | Formula | Example |
|---|---|---|
| **Answer rate** (calls) | Calls answered live ÷ inbound calls in opening hours | 85 ÷ 100 = 85% |
| **Missed-call rate** | 1 − answer rate | 15% |
| **Reach rate** | Reached leads ÷ leads | 52 ÷ 60 = 87% |
| **Response time** | First human (or approved automated) reply time − inquiry time, in minutes, per lead | 14:41 − 14:35 = 6 min |
| **Median response time** | The middle value of response times for the period. Use the median, not the average: one lead left over a weekend distorts an average | e.g. 9 min |
| **% within 5 minutes** | Leads with response time ≤ 5 min ÷ leads with a response | 31 ÷ 52 = 60% |

Report response time separately for opening hours and after hours. Measurement detail: [../speed-to-lead/measuring-response-time.md](../speed-to-lead/measuring-response-time.md).

## Conversion metrics

| Metric | Formula | Example |
|---|---|---|
| **Lead rate** | Leads ÷ inquiries | 60 ÷ 64 = 94% |
| **Qualification rate** | Qualified leads ÷ leads | 52 ÷ 60 = 87% |
| **Booking rate (qualified)** — the standard | Booked ÷ qualified leads | 28 ÷ 52 = 54% |
| **Booking rate (all leads)** | Booked ÷ leads. Use when comparing with ad benchmarks | 28 ÷ 60 = 47% |
| **Booking rate (reached)** | Booked ÷ reached leads who were a fit. Isolates the skill of the conversation | 28 ÷ 44 = 64% |
| **First-contact booking rate** | Leads booked during the first conversation ÷ reached qualified leads | 20 ÷ 44 = 45% |
| **Follow-up recovery rate** | Leads booked after first contact ÷ leads that entered `Offered` without booking | 8 ÷ 24 = 33% |
| **Show rate** | Kept ÷ due | 23 ÷ 26 = 88% |
| **No-show rate** | No-shows ÷ due | 2 ÷ 26 = 8% |
| **Late-cancel rate** | Late cancels not rescheduled ÷ due | 1 ÷ 26 = 4% |
| **Lead-to-kept rate** | Kept ÷ qualified leads (wait until appointments are due) | 23 ÷ 52 = 44% |
| **Rebook rate** | Rebooked ÷ kept | 14 ÷ 23 = 61% |
| **Lead-to-client rate** | Rebooked ÷ qualified leads | 14 ÷ 52 = 27% |

Why three booking rates: the gap between booking rate (reached) and booking rate (qualified) is the cost of leads you never reached. Here 64% versus 54%: ten points lost to unanswered inquiries, which is a response problem, not a sales problem. Show-rate edge cases (reschedules, same-day cancels) are settled in [show-rate.md](show-rate.md).

## Cost metrics

| Metric | Formula | Example |
|---|---|---|
| **Cost per lead (CPL)** | Marketing spend ÷ leads | $1,200 ÷ 60 = $20.00 |
| **Cost per qualified lead** | Spend ÷ qualified leads | $1,200 ÷ 52 = $23.08 |
| **Cost per booked appointment (CPBA)** | Spend ÷ booked | $1,200 ÷ 28 = $42.86 |
| **Cost per kept appointment (CPKA)** | Spend ÷ kept | $1,200 ÷ 23 = $52.17 |
| **Customer acquisition cost (CAC)** | (Marketing spend + lead-handling labor + tools + new-client discounts) ÷ new customers | See below |
| **Cost per client** | Total acquisition cost ÷ rebooked | See below |

Shortcut identities, useful for checking and for what-if questions:

```
CPBA = CPL ÷ booking rate (all leads)
CPKA = CPBA ÷ show rate = CPL ÷ (booking rate × show rate)
Cost per client = CPKA ÷ rebook rate
```

Check: $20.00 ÷ 0.467 = $42.86; $42.86 ÷ 0.821 = $52.17. The show rate in this identity uses all bookings as the base (23 ÷ 28 = 82%), because two bookings in the example are not yet due. Once every appointment is due the two versions agree.

**What goes into CAC.** "Marketing spend" on its own understates what a customer costs. Fully loaded CAC adds:

- Paid media and agency fees
- Lead-handling labor: minutes per lead × leads × hourly wage
- Tools used to capture and convert leads (call tracking, texting, CRM)
- First-visit discounts and free add-ons

Example: $1,200 spend + (60 leads × 12 min = 12 hours × $18 = $216) + $50 tools + (23 × $10 new-client discount = $230) = $1,696. CAC = $1,696 ÷ 23 = **$73.74** per new customer; cost per client = $1,696 ÷ 14 = **$121.14**. The full worked chain, with break-even, is in [cost-per-booked-appointment.md](cost-per-booked-appointment.md).

State which definition of "customer" you use. In this graph, **CAC is per kept first appointment** and **cost per client is per rebooked customer**.

## Value metrics

| Metric | Formula | Notes |
|---|---|---|
| **First-visit revenue** | Sum of first tickets ÷ kept | From the tracker's `First ticket $` |
| **Contribution per visit** | Ticket − variable costs of that visit (commission or direct labor, supplies, card fees) | Use this, not revenue, for payback |
| **Expected first-year contribution per new customer** | First-visit contribution + rebook rate × further visits in year × contribution per visit | The ceiling for what you can pay to acquire |
| **Payback (visits)** | CAC ÷ contribution per visit | How many visits before a customer has repaid their acquisition |
| **Return on ad spend (ROAS)** | Revenue from the cohort ÷ ad spend | State the time window |
| **LTV:CAC** | Lifetime contribution per customer ÷ CAC | Lifetime value methods belong to [../../../01-marketing/_taxonomy.md](../../../01-marketing/_taxonomy.md) (customer lifetime value) |

## Per-source and per-person cuts

Every conversion and cost metric can be cut by `Source`, `Channel` or `Owner`. Rules:

- Compare sources on **cost per kept appointment** and **lead-to-kept rate**, not on CPL.
- Do not rank sources or people on fewer than about 20–30 leads each (rule of thumb, unsourced).
- Organic and referral sources have no media spend; compare them on volume and conversion, and assign labor cost if you want a CAC.

## Common definition traps

| Trap | Effect | Rule |
|---|---|---|
| Existing clients counted as leads | Booking rate inflated | Leads are non-clients only |
| Unreached leads dropped from the denominator | Booking rate inflated; hides the response problem | Use booking rate (qualified) as the headline |
| Rescheduled appointments counted as no-shows | Show rate deflated | A reschedule made before the appointment time moves the due date |
| Show rate calculated on appointments not yet due | Show rate deflated | Divide by due, not booked |
| Calendar numerator ÷ different-period denominator | Rates over 100% or meaningless | Cohort counting |
| Average response time | One weekend lead ruins the month | Median |
| Ad platform "conversions" treated as leads | Platform counts clicks-to-call and form views differently, and may count existing clients | Use your tracker's lead count as the denominator for CPL |
| CAC on ad spend only | Understates cost | Fully loaded |

## Spreadsheet formulas

The `Summary` tab in [../lead-tracking-crm-pipeline/minimum-viable-tracker.md](../lead-tracking-crm-pipeline/minimum-viable-tracker.md) implements leads, qualified leads, booked, kept, no-shows, rebooked, booking rate (qualified), show rate, lead-to-kept rate, rebook rate, median response time and percent within five minutes, plus cost per lead, per booked and per kept by source.

## How a groomer makes money with this

- Adopt these definitions exactly, so that your numbers can be compared month to month and against the benchmark table.
- Report **booking rate (qualified)** as the headline, and look at **booking rate (reached)** beside it; the gap is revenue lost to unanswered inquiries.
- Calculate fully loaded CAC once, using your real wage, tool and discount costs. It is usually 30–50% above the ad-spend-only figure (in the example, $73.74 versus $52.17).
- Use the identities to answer what-if questions in seconds: "if booking rate goes from 47% to 60%, CPBA falls from $42.86 to $33.33."
- Put the five core metrics on the weekly scorecard ([scorecard-template.md](scorecard-template.md)).
