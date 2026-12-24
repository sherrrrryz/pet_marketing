---
title: Metrics — Measuring Trust, Habit and Price Sensitivity
domain: marketing
type: consumer-psychology-buyer-behavior
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [playbook.md, benchmarks.md, revenue-impact.md, habit-and-switching-costs.md, price-sensitivity.md, ../marketing-analytics-attribution/kpi-dashboard.md, ../marketing-analytics-attribution/how-did-you-hear.md, ../retention-loyalty-memberships/metrics.md, ../booking-funnel/metrics.md, ../customer-experience-service-recovery/nps-csat-feedback.md, ../customer-lifetime-value-unit-economics/cohort-analysis.md, ../experimentation-testing/small-sample-testing.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Metrics — Measuring Trust, Habit and Price Sensitivity

Psychology cannot be observed directly; behavior can. Each concept in this folder has a behavioral number that a booking system or a tally sheet can produce. Target ranges are unsourced planning estimates; your own trend matters more than any target. Funnel and retention metrics are defined fully in [../booking-funnel/metrics.md](../booking-funnel/metrics.md) and [../retention-loyalty-memberships/metrics.md](../retention-loyalty-memberships/metrics.md); this file covers only the ones that diagnose buyer psychology.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The scorecard

| Concept | Metric | Formula | Weak | Good | Cadence |
|---|---|---|---|---|---|
| **Trust (pre-contact)** | Profile-to-contact rate | Calls + messages + booking clicks ÷ Google profile views | Under 3% | 6%+ | Monthly |
| **Trust (pre-contact)** | Screening status | Rating ≥ 4.5; reviews ≥ 20; newest review ≤ 30 days old; all replied | Any miss | All four | Weekly |
| **Trust (contact)** | Inquiry-to-booking rate | New-client bookings ÷ new-client inquiries | Under 50% | 70%+ | Monthly |
| **Trust (trial)** | First-to-second-visit rate | New clients who return within 2× their recommended interval ÷ new clients | Under 45% | 65%+ | Monthly, lagged 3 months |
| **Habit** | Pre-book rate | Visits ending with a next appointment ÷ visits | Under 40% | 70%+ | Weekly, by staff member |
| **Habit** | Standing-slot share | Clients with a recurring appointment ÷ active clients | Under 10% | 30%+ | Quarterly |
| **Habit** | Interval adherence | Median days between visits ÷ recommended interval | Over 1.3 | 1.0-1.1 | Quarterly |
| **Habit** | No-show + late-cancel rate | Missed or cancelled under 24h ÷ booked | Over 8% | Under 4% | Monthly |
| **Switching cost** | Same-groomer rate | Visits with the client's usual groomer ÷ visits | Under 60% | 85%+ | Quarterly |
| **Switching cost** | Style-card coverage | Dogs with photo and notes ÷ active dogs | Under 30% | 90%+ | Quarterly |
| **Emotion** | Review rate | New reviews ÷ visits | Under 1% | 4%+ | Monthly |
| **Emotion** | Referral share | New clients naming a person ÷ new clients | Under 20% | 40%+ | Quarterly |
| **Emotion / candor** | Review themes | Tally of last 30 reviews mentioning gentleness, honesty, communication | n/a | Rising | Quarterly |
| **Price sensitivity** | Quote acceptance | Bookings ÷ quotes given, by price band | Falling | Stable after increase | Monthly |
| **Price sensitivity** | Post-increase attrition | Active clients lost in 90 days after increase, minus the same 90 days a year earlier | Above break-even | Under a third of break-even | Per increase |
| **Price sensitivity** | Price complaints | Per 100 visits | Over 3 | Under 1 | Monthly |
| **Fairness** | Surprise-fee incidents | Fees charged without prior agreement | Any | 0 | Monthly |
| **Push factors** | Exit reasons | Lost clients tagged by the eight switching categories | Unknown | Top cause known | Quarterly |

## The five to watch if you only watch five

1. **Pre-book rate**, weekly, by person. The leading indicator of everything else and the quickest to move.
2. **First-to-second-visit rate.** Tells you whether the first visit earns trust.
3. **Screening status.** Four yes/no checks on your Google profile.
4. **Inquiry-to-booking rate.** Tells you whether first contact reduces risk or raises it.
5. **Exit reasons.** Tells you what is pushing people out.

## How to collect each without new software

- **Pre-book rate:** a tally sheet at the desk or on the van dashboard: one mark per checkout, a second mark if rebooked. Most booking systems can also report "clients with a future appointment".
- **First-to-second-visit rate:** export clients whose first visit was 3-6 months ago; count those with a second visit. Fifteen minutes a month. Cohort method: [../customer-lifetime-value-unit-economics/cohort-analysis.md](../customer-lifetime-value-unit-economics/cohort-analysis.md).
- **Inquiry-to-booking:** a notepad by the phone: date, source, booked yes/no, and if no, the reason given. The reasons column is the valuable part.
- **Review themes:** read the last 30 reviews with three columns (competence, care, candor) and tick.
- **Exit log:** a spreadsheet with name, last visit date, category, and a note. Fill it monthly from the list of clients overdue by twice their interval; phone five.
- **Referral share:** ask every new client "who can we thank for sending you?" ([../marketing-analytics-attribution/how-did-you-hear.md](../marketing-analytics-attribution/how-did-you-hear.md)).

## Asking clients directly

Three questions, sent once a year or after the third visit, cover what behavior cannot show:

1. "How likely are you to recommend us to a friend with a dog?" (0-10) — the standard recommendation question; method and caveats in [../customer-experience-service-recovery/nps-csat-feedback.md](../customer-experience-service-recovery/nps-csat-feedback.md).
2. "How easy is it to book and visit us?" (1-5) — effort.
3. "What is one thing that would make you trust us even more with [dog's name]?" (open text) — the most useful of the three.

With 100-300 clients, read every answer; do not average them.

## Reading small numbers honestly

A shop with 20 new clients a month will see first-to-second-visit rates bounce between 40% and 70% from noise alone. Rules of thumb:

- Judge a rate on at least 30 cases, preferably 50; use rolling three-month totals.
- Change one thing at a time and keep it for at least 30 affected clients.
- A move of under 10 percentage points on fewer than 50 cases is not evidence of anything.
- Seasonality distorts before/after comparisons (December and early summer): compare with the same weeks last year where possible.

More: [../experimentation-testing/small-sample-testing.md](../experimentation-testing/small-sample-testing.md).

## Metric traps

- **Compliments are not a metric.** Count behavior.
- **A high pre-book rate with a high cancel rate** means bookings are being pushed, not chosen. Watch both together.
- **Average rating hides recency.** A 4.8 whose newest review is five months old fails the recency screen.
- **Staff comparisons need context.** The groomer who takes the difficult dogs will have lower rebooking; compare like with like.
- **Do not turn the review rate into a bonus tied to star ratings**; that pushes staff toward gating or pressuring reviews ([../legal-compliance/ftc-reviews-and-endorsements.md](../legal-compliance/ftc-reviews-and-endorsements.md)).

## Linking metrics to money

Hypothetical shop with 300 regulars at $85 and room for 138 more visits. Every move is an assumption. Each row stands alone, in the first calendar year; do not add them, because they share slots and clients.

| Metric | Move | Revenue | Owner keeps at 50% commission | Gain counted in |
|---|---|---|---|---|
| Pre-book rate | 40% → 70% | About $7,650 | About $3,050 | [Retention](../retention-loyalty-memberships/revenue-impact.md) |
| Kept new clients who become regulars | 55% → 65% | About $3,500 ($7,000 over their first 12 months) | About $1,400 ($2,790) | [Retention](../retention-loyalty-memberships/revenue-impact.md) |
| No-show + late-cancel rate | 8% → 4% | About $4,000 | About $1,590 | [Booking funnel](../booking-funnel/revenue-impact.md) |
| Inquiry-to-booking | 50% → 65% | About $9,280 (26 inquiries a month) | About $3,700 | This folder |

Workings: [revenue-impact.md](revenue-impact.md).

## How a groomer makes money with this

- Start the pre-book tally sheet tomorrow. Posting the weekly number where staff see it usually lifts it before any other change (unsourced observation).
- Pull the first-to-second-visit rate for the last three cohorts; if it is under 55%, make the first-visit work in [playbook.md](playbook.md) Weeks 2-3 your priority over any advertising.
- Keep the inquiry notepad for one month and read the "reason not booked" column; it will name your biggest unrelieved risk.
- Check screening status every Monday; one "no" means a review push that week.
- Start the exit log and call five lapsed clients a month. Leave out anyone who opted out, has an open complaint or whose pet has died, and ask about health, bites and vaccines before you give a time. Besides diagnosis, some of them rebook on the call ([../lapsed-customer-reactivation/win-back-sequences.md](../lapsed-customer-reactivation/win-back-sequences.md)).
