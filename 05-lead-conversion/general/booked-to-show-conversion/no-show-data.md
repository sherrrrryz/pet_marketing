---
title: No-Show Data — What the Evidence Shows
domain: lead-conversion
layer: general
type: booked-to-show-conversion
angle: no-show-data
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, confirmation-and-reminder-sequence.md, deposits-and-policies-for-new-clients.md, ../funnel-metrics-and-benchmarks/show-rate.md, ../funnel-metrics-and-benchmarks/benchmarks.md, ../../pet-industry-specifics/grooming-funnel-benchmarks/benchmark-table.md, ../../../02-pet-grooming/no-shows-deposits/benchmarks.md]
builds_on: []
sourcing: web-researched
last_updated: 2026-12-24
---

# No-Show Data — What the Evidence Shows

This file collects the numbers behind the tactics in this type and says how far each can be trusted. Two kinds of source exist: randomized trials from healthcare, which are rigorous but from a different setting, and salon-industry figures from software vendors, which are from the right setting but rarely explain their method. Grooming-specific benchmarks belong to [grooming-funnel-benchmarks](../../pet-industry-specifics/grooming-funnel-benchmarks/benchmark-table.md) and [02-pet-grooming/no-shows-deposits](../../../02-pet-grooming/no-shows-deposits/benchmarks.md).

## Summary table

| Finding | Number | Source | Type | Trust for a salon |
|---|---|---|---|---|
| Text reminder vs no reminder | Attendance RR 1.14 (95% CI 1.03–1.26); 7 trials, 5,841 participants | [Cochrane review, 2013](https://www.cochrane.org/CD007458) | Systematic review of RCTs | Direction: high. Size: moderate |
| Text vs phone-call reminder | RR 0.99 (0.95–1.02); 3 trials, 2,509 participants | [Cochrane, 2013](https://www.cochrane.org/CD007458) | Same | High: texts are as good and cheaper |
| Two reminders vs one | Missed visits 4.4% (3-day + 1-day) vs 5.8% (3-day) vs 5.3% (1-day); n = 54,066 | [AJMC, 2018](https://www.ajmc.com/view/optimizing-number-and-timing-of-appointment-reminders-a-randomized-trial) | Randomized trial, Kaiser Permanente Colorado, 25 clinics | High for direction |
| Two reminders in high-risk patients | 20.5% vs 25.0% / 24.2%; number needed to treat 25 | Same | Same, subgroup | High for direction |
| Two reminders in low-risk patients | Baseline 0.4% missed; number needed to treat 1,328 | Same | Same | Shows reminders add little where risk is already tiny |
| New vs established patients | Adjusted odds of no-show 1.78 (95% CI 1.44–2.20) for new patients | [PMC7970619](https://pmc.ncbi.nlm.nih.gov/articles/PMC7970619/) | One US sleep center, 2,532 visits; observational | Moderate; direction matches operator experience |
| Reminder stating the cost of a missed appointment | Missed appointments 11.1% → 8.4% | [PLOS ONE trial, PMC4569397](https://pmc.ncbi.nlm.nih.gov/articles/PMC4569397/) | Two randomized trials in UK hospitals; 284 of 2,566 vs 206 of 2,445 missed, and the second trial repeated the result at 8.2% | Suggestive; public-health framing may not transfer |
| Salon appointments lost to cancellation or no-show | About 1 in 10 | [Kitomba, 2024](https://www.kitomba.com/blog/deposits-vs-cancellation-fees-salons/) | Vendor data, no method given | Low to moderate |
| Full deposits vs no deposits in salons | 29% fewer cancelled or no-show appointments | Same | Vendor data, no method; not a controlled comparison | Low to moderate |

## Reading the reminder evidence

**Cochrane review (2013).** Eight randomized trials, 6,615 participants. Against no reminder, texts improved attendance by a relative 14%. The authors still judged the evidence insufficient to settle policy and asked for more high-quality trials ([Cochrane](https://www.cochrane.org/CD007458)). Two cautions when you translate this:

- It is a ratio of *attendance*, not a cut in no-shows. If 80% attend without reminders, 14% more is about 91%: the no-show rate roughly halves. If 93% already attend, there is little room left.
- The trials predate smartphones being universal, and the patients were not paying customers.

**Kaiser Permanente trial (2018).** The cleanest evidence on *how many* reminders. Patients were randomized to a reminder 3 days before, 1 day before, or both. Both was best (4.4% missed), and the gain concentrated in the highest-risk quarter of patients, where missed visits fell from about 25% to 20.5%. Satisfaction did not drop with the extra message. Reminders were texts for 76% of patients and automated calls for 15% ([AJMC](https://www.ajmc.com/view/optimizing-number-and-timing-of-appointment-reminders-a-randomized-trial)).

What this means for a service business:

1. A second reminder is worth sending.
2. It matters most for the people most likely to miss, and first-time clients are that group.
3. Even with two reminders, one in five high-risk bookings still missed. Reminders alone do not solve the first-timer problem; that is what commitment and onboarding are for.

**Things I looked for and did not find:** a randomized comparison of reminder timing in salons or any personal-care service; a trial of same-day (2-hour) reminders; a controlled test of "reply C to confirm". Those parts of the [sequence](confirmation-and-reminder-sequence.md) rest on practice, not evidence.

## Reading the salon and vendor figures

Common claims and what stands behind them:

| Claim | Status |
|---|---|
| "Salons lose about 10% of appointments to no-shows and cancellations" | Kitomba's own customer data, no sample or period stated ([Kitomba](https://www.kitomba.com/blog/deposits-vs-cancellation-fees-salons/)). Plausible; the same article's worldwide loss figure has no source |
| "Deposits reduce no-shows by 29%" | Same source; compares salons that require full deposits with salons that require none. Those salons differ in other ways (clientele, price, location), so this is correlation |
| "Deposits reduce no-shows by 50–55%" | Seen in vendor blogs citing trade magazines; I could not trace it to data. Do not rely on it |
| "Reminders reduce no-shows by 30–40%" | Attributed in blogs to booking-software vendors; not traced |
| "Typical service-business no-show rates are 10–20%" | Widely repeated; no primary source found |

None of these separates first-time clients from regulars, and none reports how many bookings were lost because a deposit was required.

## A working model for first-timers

Until you have your own data, these planning figures are reasonable (all unsourced estimates built from the sources above plus operator experience):

| Setup | First-timer no-show + late-cancel rate |
|---|---|
| No reminder, no policy | 18–25% |
| One generic automated reminder | 12–18% |
| Confirmation + two reminders + reply-to-confirm | 8–12% |
| Plus personal welcome and intake form | 6–9% |
| Plus card on file or small deposit | 3–6% |

Replace them with your numbers within 90 days.

## How to produce your own data

1. **Tag new clients** in your booking system.
2. **Record five outcomes** for every first appointment: attended, no-show, late cancel, early cancel (refilled or not), rescheduled.
3. **Record lead time** (days from booking to appointment) and **source** (web booking, phone, DM, referral).
4. After 60–90 first appointments, cut the data three ways:
   - by lead time: 0–3 days, 4–10 days, 11+ days;
   - by source;
   - by confirmed versus not confirmed.
5. Act on the biggest gap. Typical patterns (unsourced): long lead time and anonymous online bookings miss most; referrals and phone bookings miss least.

Sample size caution: with 60 appointments, a 10% rate is 6 events. A difference between 3 no-shows in one group and 5 in another is noise. Look for gaps of two-to-one or more, or keep collecting.

## Dollar translation

For 300 first-time bookings a year, $85 first ticket and $365.50 of first-year revenue per kept client, first visit included ([standard assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md), unsourced estimates):

| No-show + late-cancel rate | Lost first visits / year | Lost first tickets | Lost first-year client revenue |
|---|---|---|---|
| 20% | 60 | $5,100 | $21,930 |
| 12% | 36 | $3,060 | $13,158 |
| 8% | 24 | $2,040 | $8,772 |
| 5% | 15 | $1,275 | $5,483 |

Each point of first-timer no-show rate is worth about $255 in first tickets and $1,097 in first-year client revenue per year at this volume.

## How a groomer makes money with this

- Use the trial-backed moves first: text reminders, two of them, 3 days and 1 day ahead. They are free and the evidence is as good as it gets for this topic.
- Do not expect reminders to fix first-timers by themselves; the high-risk group in the best trial still missed one visit in five. Add the welcome message, the form and, if needed, a card on file.
- Quote vendor deposit statistics with caution when deciding policy, and run your own four-week before-and-after instead ([how to measure](deposits-and-policies-for-new-clients.md)).
- Build the five-outcome log. In three months you will know your own lead-time effect, which tells you how many near-term new-client slots to hold each week.
