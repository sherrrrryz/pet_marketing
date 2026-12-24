---
title: Rebooking and Retention Metrics
domain: pet-marketing
type: rebooking-and-retention
angle: metrics
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, fundamentals.md, churn-diagnosis.md, revenue-impact.md, ../marketing-metrics-and-benchmarks/_overview.md, ../grooming-marketing-software-stack/_overview.md, ../reminders-email-sms-winback/_overview.md, ../../04-ai/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Rebooking and Retention Metrics

Eight numbers describe the health of a grooming book. Two are weekly, six are monthly. Domain-wide KPI definitions live in [../marketing-metrics-and-benchmarks/_overview.md](../marketing-metrics-and-benchmarks/_overview.md); this file covers only the retention set.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The eight metrics

| # | Metric | Formula | Cadence |
|---|---|---|---|
| 1 | Checkout rebook rate | Visits that left with a next appointment ÷ completed visits | Weekly |
| 2 | 7-day rebook rate | Visits with a next appointment within 7 days ÷ completed visits | Weekly |
| 3 | Standing share | Appointments in the next 8 weeks that belong to a recurring series ÷ all appointments in the next 8 weeks | Monthly |
| 4 | Average interval | Mean weeks between consecutive visits, per pet, last 12 months (report haircut and bath dogs separately) | Monthly |
| 5 | Visits per active pet | Completed visits in last 12 months ÷ active pets | Monthly |
| 6 | Second-visit rate | New pets from 12 to 24 weeks ago with a second completed visit ÷ new pets in that window | Monthly |
| 7 | Annual retention | Pets active 12 months ago that are still active ÷ pets active 12 months ago | Monthly, rolling |
| 8 | Lapsed count and lapsed revenue | Pets past 1.5× interval with nothing booked; multiply by average ticket × visits per year | Monthly |

Supporting numbers: no-show rate, weeks booked out, kept-rebook rate (rebooked appointments that were completed ÷ rebooked appointments made).

MoeGo's own list of what to track overlaps closely: share of repeat versus new clients, visits per client per year, share rebooked at checkout, no-show rate for new and repeat clients, weeks booked out and share of recurring appointments ([MoeGo, 2026](https://www.moego.pet/blog/does-rebooking-reduce-no-shows-pet-grooming)). Gingr's KPI guide lists retention rate, repeat booking rate and churn without formulas ([Gingr, 2026](https://www.gingrapp.com/blog/pet-business-kpis)).

## Definitions that trip people up

- **Count pets, not households**, for interval and retention; a household with two dogs on different schedules is two records.
- **Exclude from the rebook denominator** visits where rebooking is impossible: the pet has died, the client told you they are moving, or you have dismissed the client.
- **Standing clients count as rebooked.** Otherwise a salon with a large standing book looks worse than it is.
- **"Active" needs a fixed rule.** Use: a completed visit in the last 12 months or a future appointment.
- **Retention is not the rebook rate.** A client can decline at checkout and still come back; that is why metric 2 and metric 7 exist.

## Benchmarks: what exists and how far to trust it

No audited, grooming-specific benchmark set was found. These are the reference points, weakest caveats first:

| Metric | Reference point | Source and quality |
|---|---|---|
| Checkout rebook rate | Above 70% healthy; below 50% a warning | Trade newsletter opinion: [The Daily Groomer, 2026](https://thedailygroomer.beehiiv.com/p/stop-asking-clients-to-rebook-do-this-instead) |
| On-the-spot rebook rate, mobile | No usable figure. A 70% claim circulates | AI-written page with no sources; not evidence and not a target: [Pulse RevOps](https://pulserevops.com/industry-kpis/ik0271) |
| Rebook within 24 hours, human hair salons | 10% average, 17% high achievers, 30% top earners | Platform data, 2024: [Zenoti, 2025](https://www.zenoti.com/en-uk/thecheckin/beauty-wellness-industry-statistics-2025). A floor, not a target, for grooming |
| Rebook within 24 hours, membership spas | 33% average, 43% top | Same Zenoti report |
| Visits per year, professional grooming users | Nearly 5 | [GlobalPETS, 2018](https://globalpetindustry.com/article/pet-grooming-booming/); old, and the article names no source |
| Professional grooms per dog per year | About 4 (3.2 to 4.6 by income) | [2020 APPA survey data in Frontiers](https://www.frontiersin.org/articles/10.3389/fvets.2022.827348/full) |
| New clients still active after one year, mobile | No usable figure. A 55 to 70% claim circulates | AI-written page with no sources; not evidence and not a target: [Pulse RevOps](https://pulserevops.com/industry-kpis/ik0271) |
| New clients not returning after visit 1 | 30 to 50% | Vendor claim with no method: [MoeGo](https://www.moego.pet/crm-roi) |
| Annual retention | 60 to 80% | Business-plan site: [Dojo Business](https://dojobusiness.com/blogs/news/pet-grooming-customer-retention); a [sister page](https://dojobusiness.com/blogs/news/pet-grooming-salon-customer-retention) says 60 to 70% return within 12 months. No method on either |
| No-show rate | 5 to 15%; under 5% strong; 10% or more a problem | A vendor's estimate, no data shown: [MoeGo, 2026](https://www.moego.pet/blog/does-rebooking-reduce-no-shows-pet-grooming) |

## Suggested targets

These are my working targets, built from the references above and the unavoidable-churn floor in [churn-diagnosis.md](churn-diagnosis.md). All are unsourced estimates; replace them with your own trailing numbers plus a stretch.

| Metric | Needs work | Solid | Strong |
|---|---|---|---|
| Checkout rebook rate (incl. standing) | Under 40% | 55 to 70% | 75%+ |
| 7-day rebook rate | Under 50% | 65 to 80% | 85%+ |
| Standing share, salon | Under 25% | 40 to 60% | 70%+ |
| Standing share, mobile and home-based | Under 50% | 70 to 85% | 90%+ |
| Average interval, haircut dogs | Over 9 weeks | 6 to 8 weeks | Under 6 weeks |
| Visits per active pet | Under 5 | 6 to 7 | 8+ |
| Second-visit rate | Under 50% | 60 to 70% | 75%+ |
| Annual retention | Under 65% | 70 to 78% | 80%+ |
| No-show rate | Over 10% | 5 to 10% | Under 5% |

## How to get the numbers

**With grooming software.** Look for these reports (names vary): rebook or retention report, clients without upcoming appointments, last-visit-date export, recurring appointments list, new-versus-returning. If a report is missing, export appointments to a spreadsheet: one row per completed visit with pet ID, date, groomer and "next appointment date." Everything above can be computed from that. Feature comparison is in [../grooming-marketing-software-stack/_overview.md](../grooming-marketing-software-stack/_overview.md).

**With paper or a basic calendar.** Keep a tally sheet at checkout with three columns: Rebooked, Declined, Not asked. Once a quarter, go through the client list and mark last visit date. That gives metrics 1, 7 and 8, which is enough to start.

**With a spreadsheet.** Given columns `PetID`, `VisitDate`, sorted by pet and date:

- Interval per visit: `=IF(A3=A2,(B3-B2)/7,"")`
- Average interval: average of that column
- Lapsed flag per pet: `=AND(TODAY()-LastVisit > 1.5*AvgInterval*7, NextAppt="")`

An AI assistant can write the formulas or summarize an export; see [../../04-ai/_taxonomy.md](../../04-ai/_taxonomy.md). Remove client names and phone numbers before uploading data to any outside tool.

## The scorecard

**Weekly (5 minutes, Monday)**

| | This week | Last week | 4-week avg | Target |
|---|---|---|---|---|
| Completed visits | | | | |
| Checkout rebook rate | | | | |
| 7-day rebook rate | | | | |
| By groomer / desk person | | | | |
| No-shows and late cancels | | | | |

**Monthly (30 minutes, first Monday)**

| | This month | 3 months ago | 12 months ago | Target |
|---|---|---|---|---|
| Active pets | | | | |
| Standing share | | | | |
| Average interval (haircut / bath) | | | | |
| Visits per active pet | | | | |
| Second-visit rate | | | | |
| Annual retention | | | | |
| Lapsed count / lapsed revenue | | | | |
| Lost this month, by reason | | | | |

## Reading the scorecard

| What you see | What it means | Go to |
|---|---|---|
| Checkout rate low, 7-day rate fine | Clients book later online; acceptable, but ask anyway | [rebooking-at-checkout-scripts.md](rebooking-at-checkout-scripts.md) |
| Both rebook rates low, retention fine | Clients return but on long gaps: a frequency problem | [visit-frequency-programs.md](visit-frequency-programs.md) |
| Rebook rate high, kept rate low | Bookings entered to hit a target, or weak reminders | [../reminders-email-sms-winback/_overview.md](../reminders-email-sms-winback/_overview.md) |
| Second-visit rate low | First-visit experience or offer quality | [churn-diagnosis.md](churn-diagnosis.md) |
| One groomer far below the others | Coaching or quality issue | [by-business-type.md](by-business-type.md) |
| Interval lengthening while retention holds | Owners stretching visits to save money | Between-groom visits, interval pricing |
| Lapsed count rising | Rebook nudges not firing, or capacity too tight | [churn-diagnosis.md](churn-diagnosis.md) |

## Dollar value of one point

Convert each metric to money so priorities are obvious. These are revenue; with commissioned groomers you keep a bit under half. They count only if you have open slots for the extra visits. Using the model in [revenue-impact.md](revenue-impact.md) for a 400-dog salon at an $85 ticket:

- One point of checkout rebook rate is worth about $1,250 a year.
- One point of annual retention is worth about 4 dogs, or roughly $2,000 a year at 6 visits each.
- Half a week off the average interval (8.0 to 7.5 weeks) is worth about 0.43 visits per dog: about $14,700 a year across 400 dogs.

## How a groomer makes money with this

- Start with one number this week: the checkout rebook tally. Post it.
- Next month add the lapsed list and annual retention.
- Put the dollar value of one point beside each metric on the scorecard so staff see why it matters.
- Review by groomer monthly and pair the lowest with the highest for a day.
- Re-baseline every January and set targets for the year from your own trailing numbers.
