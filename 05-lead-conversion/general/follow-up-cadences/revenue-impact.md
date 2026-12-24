---
title: Revenue impact of a follow-up cadence — worked dollar math
domain: lead-conversion
layer: general
type: follow-up-cadences
angle: revenue-impact
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [follow-up-data.md, cadence-playbook.md, ../funnel-metrics-and-benchmarks/revenue-impact.md, ../speed-to-lead/revenue-impact.md, ../../pet-industry-specifics/groomer-dollar-math/_overview.md, ../../../01-marketing/customer-lifetime-value-unit-economics/_overview.md]
builds_on: []
sourcing: mixed
last_updated: 2026-12-24
---

# Revenue impact of a follow-up cadence

A model you can copy into a spreadsheet, with a salon worked through line by line, then a mobile groomer and a solo home-based groomer. Every input is stated. Inputs marked (unsourced estimate) are assumptions to replace with your own counts. Grooming-specific unit economics are refined in Layer 2: [groomer-dollar-math](../../pet-industry-specifics/groomer-dollar-math/_overview.md).

## The one sourced anchor

There is no published recovery rate for follow-up in grooming or any similar local service. The closest traceable figure: across 8,280 dental locations in 2025, of every 100 inbound calls 4.8 received a follow-up call after leaving without an appointment and 0.7 came back and booked, about 15% of those followed up ([Patient Prism Dental Patient Access Report](https://www.patientprism.com/report/dental-patient-access-report/); vendor data; the 15% is my calculation from the report's funnel). That was one phone call, not a week of texts and calls, and dental is not grooming. The practices also chose whom to call back, so 15% may be too high for every un-booked lead. I use it as the base case and show 5% to 25%.

## Inputs

| Input | Salon example | Source |
|---|---|---|
| New inquiries per month | 60 | (unsourced estimate) |
| Booked on first contact | 45% → 27 | (unsourced estimate) |
| Un-booked leads | 33 | 60 − 27 |
| Average first ticket | $85 | [Standard assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md) (unsourced estimate) |
| First-visit show rate | 88% | Same |
| Share of kept first-timers who become regulars | 55%, at 7 visits in year one | Same |
| First-year revenue per booked new client | $322 | 0.88 × $85 × (1 + 0.55 × 6) |
| First-year margin per booked new client | $135 | $322 × 42% |
| Recovery rate with cadence | 15% | Base case, anchored on the dental figure above |
| Recovery rate today (no cadence) | 3% | (unsourced estimate: the few who call back by themselves after one attempt) |

## Step-by-step: salon

1. Un-booked leads: 60 − 27 = **33 a month**.
2. Recovered today: 33 × 3% = **1.0**.
3. Recovered with cadence: 33 × 15% = **4.95**, call it 5.
4. Extra bookings: 5 − 1 = **4 a month**.
5. First-visit revenue gained: 4 × 88% × $85 = **$299 a month**.
6. First-year revenue gained: 4 × $322 = **$1,288 a month** (this includes the first visit), or **$15,456** for a year of new clients. The margin on it is 4 × $135 = $540 a month.
7. Follow-up also lifts the effective booking rate of the whole funnel: (27 + 5) ÷ 60 = 53% instead of (27 + 1) ÷ 60 = 47%.

## What it costs

**Labor.** The grooming track in [cadence-playbook](cadence-playbook.md), if nobody replies: 4 texts × 30 seconds + 2 calls × 90 seconds = 2 + 3 = 5 minutes per lead. Many leads reply or opt out early, so use an average of 4 minutes (unsourced estimate).

- 33 leads × 4 minutes = 132 minutes = **2.2 hours a month**.
- At a $20 an hour front-desk wage (unsourced estimate): **$44 a month**.

**Texting.** 33 leads × about 4 texts = 132 messages. On a typical small-business texting plan this is inside the base allowance; budget **$25–$50 a month** for the tool if you do not already have one (unsourced estimate; check vendor pricing in [text-and-sms-conversion tools](../text-and-sms-conversion/tools-and-vendors.md)).

**Total:** roughly **$70–$95 a month**; the figures below use $85.

## Return

- First-visit revenue alone: $299 ÷ $85 ≈ 3.5× the cost.
- First-year revenue: $1,288 ÷ $85 ≈ **15×**. First-year margin: $540 ÷ $85 ≈ 6.4×.
- Per hour of follow-up work: $1,288 ÷ 2.2 hours ≈ **$585 of first-year client revenue per hour**.

## Sensitivity

Salon, 33 un-booked leads a month, baseline 1 recovered without a cadence:

| Recovery rate | Recovered | Extra bookings | First-visit revenue / month | First-year revenue / month | First-year revenue / year of new clients |
|---|---|---|---|---|---|
| 5% | 1.65 | 0.65 | $49 | $209 | $2,500 |
| 10% | 3.3 | 2.3 | $172 | $741 | $8,900 |
| 15% (base) | 5.0 | 4.0 | $299 | $1,288 | $15,500 |
| 20% | 6.6 | 5.6 | $419 | $1,803 | $21,600 |
| 25% | 8.25 | 7.25 | $542 | $2,335 | $28,000 |

Break-even at $85 a month: about 0.6 extra bookings a month on first-year margin ($85 ÷ $135), or about one every four months on first-year revenue ($85 ÷ $322).

## Compared with buying more leads

If a new inquiry costs $20 to generate (unsourced estimate; your real cost per lead is in [cost-per-booked-appointment](../funnel-metrics-and-benchmarks/cost-per-booked-appointment.md)), four extra clients from new leads at a 45% booking rate would need 4 ÷ 0.45 ≈ 9 more leads = $180 of ad spend, plus the time to handle them. The cadence gets the same four clients from leads already paid for, for about $85. Do both, but fix follow-up first.

## Mobile groomer

Inputs (unsourced estimates): 30 inquiries a month, 50% booked on first contact, so 15 un-booked; ticket $125, 95% show, 70% become regulars at 8 visits a year, as in the [mobile model](../../pet-industry-specifics/groomer-dollar-math/model-mobile.md). First-year revenue per booking = 0.95 × $125 × (1 + 0.70 × 7) = $701.

- Recovered at 15%: 15 × 0.15 = 2.25; less 0.45 baseline = **1.8 extra bookings a month**.
- First-year revenue: 1.8 × $701 = **$1,262 a month**, about **$15,100** for a year of new clients.
- Labor: 15 leads × 4 minutes = 1 hour a month, done while parked between stops, with no pet on board.
- Check capacity first: a mobile route with no open stops should run a waitlist, not a cadence (see [waitlists-and-full-book](../waitlists-and-full-book/_overview.md)).

## Solo home-based groomer

Inputs (unsourced estimates): 16 inquiries a month, 40% booked on first contact because many calls are missed while working, so about 10 un-booked; ticket $70, 90% show, 65% become regulars at 7 visits a year, as in the [home-based model](../../pet-industry-specifics/groomer-dollar-math/model-home-based.md). First-year revenue per booking = 0.90 × $70 × (1 + 0.65 × 6) = $309.

- The solo track (three attempts) at a 12% recovery rate: 10 × 0.12 = 1.2; less 0.3 baseline = **0.9 extra bookings a month**.
- First-year revenue: 0.9 × $309 = **$278 a month**, about **$3,300** for a year of new clients.
- Labor: 10 leads × 3 minutes = 30 minutes a month.
- Over a year that is about 11 extra bookings, 10 kept visits and 6 new regulars. At 7 visits a year, 6 regulars fill about 42 slots, most of one slot a week.

## Limits of the model

- **Capacity.** Extra clients are only worth this if you have slots for them. If you are full, the gain shows up as pricing power instead; see [capacity-signals-to-raise-price](../waitlists-and-full-book/capacity-signals-to-raise-price.md).
- **Revenue is not profit.** Multiply by your contribution margin to get profit; see [customer lifetime value and unit economics](../../../01-marketing/customer-lifetime-value-unit-economics/_overview.md).
- **Recovered leads may retain differently** from leads who booked at once. No data either way; track it.
- **The recovery rate is the weak input.** Measure it within 60 days and rerun the table.

## Measure your own in 60 days

1. Count inquiries and first-contact bookings for a month. The difference is your un-booked number.
2. Run the cadence on every un-booked lead you may contact (not anyone who said no or stop, nor a pet sent to a vet or declined for a bite or health problem; in Pennsylvania only with an OK). Follow the safety and texting rules in the [cadence playbook](cadence-playbook.md). Allow about 45 days for the last message, and record the touch on which each one books.
3. Recovery rate = bookings from follow-up ÷ un-booked leads.
4. Replace the 15% above. Replace $322 with your own first-year figure once the cohort is 12 months old.

## How a groomer makes money with this

- Put your own four numbers into the model: inquiries, first-contact bookings, ticket, share who become regulars.
- If you have open slots and the base case shows more than about $500 a month of first-year revenue (about $210 of margin at 42%), the cadence deserves a fixed daily slot in the schedule.
- Assign the 2 or so hours a month to a named person and pay attention to whether it is done; the model only works if nearly every lead you may contact gets followed up, leaving out pets sent to a vet or declined.
- Recheck quarterly. If the recovery rate is under 5% after 100 leads, look at speed of first response and quote wording before adding touches.
