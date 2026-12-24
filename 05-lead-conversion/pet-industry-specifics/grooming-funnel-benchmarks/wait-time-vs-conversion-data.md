---
title: Wait time versus conversion — measuring how many leads you lose for each week of wait
domain: lead-conversion
layer: pet-industry-specifics
type: grooming-funnel-benchmarks
angle: wait-time-vs-conversion-data
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [first-visit-show-rate-data.md, benchmark-table.md, ../lead-times-and-next-opening-problem/capacity-math.md, ../lead-times-and-next-opening-problem/new-client-slot-reservation.md, ../groomer-dollar-math/capacity-constrained-conversion.md, ../grooming-funnel-tests/test-backlog.md]
builds_on: [../../general/funnel-metrics-and-benchmarks/capacity-adjusted-funnel.md, ../../general/objection-handling/timing-and-availability-objections.md, ../../general/ab-testing-booking-funnel/small-sample-methods.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Wait time versus conversion

**Nobody has published how a groomer's booking rate falls as the wait grows.** The curve in [capacity math](../lead-times-and-next-opening-problem/capacity-math.md) is an illustration and says so. I searched for the same figure in medicine, where waits are studied heavily, and found no study linking days offered to the share who book. You can draw your own curve with one extra column in your lead log. Why the wait distorts booking rate is explained in Layer 1 [capacity-adjusted funnel](../../general/funnel-metrics-and-benchmarks/capacity-adjusted-funnel.md).

## What to record

Two dates, on the first contact, for every new-client lead you reach:

```
Lead date | First slot offered (date) | DAYS OFFERED | Day/time they asked for |
Dog type | Source | Booked? Y/N | If no: reason | Kept? Y/N
```

**Days offered** = first slot you actually offered this person, minus today. Not the slot they chose. Someone offered tomorrow who picks a Saturday in two weeks is a "1", not a "14". Recording the chosen slot makes long waits look as if everyone accepts them, because the people who refused have no date.

Reasons for no: **W** wait too long, **T** wrong day or time, **P** price, **F** not a fit, **Q** went quiet. Ask when you can:

> "No problem at all. Was it mainly the wait, or something else? It helps me plan the book."

If you quote only "we're about three weeks out" and offer no date, log 21 and mark it "no slot offered". Those leads test your wording as much as your wait.

## Nearest data, and its limits

| Finding | Source | What it does and does not tell you |
|---|---|---|
| About a third of appointments took place within 2 days of booking, and half within 4 days | Zocdoc platform data, reported by [TechTarget](https://www.techtarget.com/PatientEngagement/news/366617196/Zocdoc-Timeliness-is-key-patient-self-scheduling-preference) | People who book online tend to pick near dates. It covers only those who booked, so it cannot show how many a wait drove away. Medical |
| Among lost booking opportunities at vet practices, 68.1% were put down to "consideration and timing", which includes scheduling; 9.9% to money | [Patient Prism, 2025 calls, 384 locations](https://www.patientprism.com/report/veterinary-patient-access-report/) | Timing outranks price as a stated reason. The category also includes "still considering", so it is not a pure wait figure. Vendor data |
| No-shows rise as the wait between booking and visit grows, more so for new patients | [Veterans Health study, about 25 million appointments](https://www.mdpi.com/2227-9032/4/1/15) | Supports a second loss after booking. Size will differ for paid grooming |

Taken together: a long wait can cost you twice, once at booking and again at the door. Measure both.

## How many leads

Split at one week first: **7 days or fewer** against **8 or more**.

| True difference in booking rate | Leads needed in each group (relaxed rule) | Strict rule |
|---|---|---|
| 20 points (60% against 40%) | 34 | 94 |
| 10 points (60% against 50%) | 139 | 385 |

The rules are explained in [small-sample methods](../../general/ab-testing-booking-funnel/small-sample-methods.md). **Plan on 70 to 100 reached leads in total.** That is about six weeks for a salon reaching 69 a month and four months for a solo groomer reaching 24. Four or five narrow bands need several hundred leads; do not split that fine until you have them.

## A worked reading

**Invented data: 100 reached new-client leads.**

| Days offered | Leads | Booked | Book rate | Kept | Kept per lead |
|---|---|---|---|---|---|
| 0–3 | 22 | 16 | 73% | 15 | 68% |
| 4–7 | 26 | 17 | 65% | 16 | 62% |
| 8–14 | 28 | 14 | 50% | 12 | 43% |
| 15+ | 24 | 8 | 33% | 6 | 25% |
| **All** | **100** | **55** | **55%** | **49** | **49%** |

It looks like a clean curve, but the 0–3 rate could really be anywhere from 52% to 87%. Collapse it to two groups:

| | Leads | Booked | Kept |
|---|---|---|---|
| 7 days or fewer | 48 | 33 (69%) | 31 (65%) |
| 8 days or more | 52 | 22 (42%) | 18 (35%) |

The booking gap is 27 points, and the chance that shorter waits truly do better is above 99%. The *size* is less certain, so plan on half the gap in kept visits: 15 points. On 52 long-wait leads that is 7.8 more kept clients, or about **$2,850** of year-one revenue at $365.50 each, **if the slots exist**.

## Four ways this data misleads

1. **Busy seasons change two things at once.** Waits are longest in December, when callers are also more desperate. Compare leads within the same month.
2. **Dogs differ.** If doodles wait three weeks and Shih Tzus three days, you may be measuring doodle prices. Check that dog mix is similar in both groups, or read one dog type alone.
3. **Referrals wait.** A friend's recommendation survives a long delay. A month heavy in referrals flatters the wait.
4. **Selective offers.** If staff find an early slot for callers they like, the early group is better to begin with.

The remedy is a small experiment: hold two slots a week, and offer them to **every other** new lead regardless of who is calling. The design is in the [test backlog](../grooming-funnel-tests/test-backlog.md).

## From curve to decision

| What you find | Your book | Do |
|---|---|---|
| Gap of 15 points or more | Has gaps most weeks | Your wait is partly artificial. Offer cancellations and short services to new leads first |
| Gap of 15 points or more | Truly full | Hold one or two slots a week for best-fit leads ([slot reservation](../lead-times-and-next-opening-problem/new-client-slot-reservation.md)) and use the surplus demand to raise price, with 30 to 60 days' notice to current clients ([capacity-constrained conversion](../groomer-dollar-math/capacity-constrained-conversion.md)) |
| Little gap | Any | Your clients will wait. Stop apologizing for it, and look at price wording or follow-up |
| Reason codes mostly **T**, not **W** | Any | It is the day, not the delay. Look at Saturdays and early drop-offs |

One warning about full books: a high loss at 15+ days is not lost revenue if every slot is taken anyway. It tells you that you are choosing clients by patience.

Better words for the wait itself are in Layer 1 [timing and availability objections](../../general/objection-handling/timing-and-availability-objections.md).

## How a groomer makes money with this

1. Add a "days offered" column to the lead log today. It is the only new thing you have to write.
2. Always offer a date, once a new pet's bite, health, age and vaccine answers are clear. "Thursday the 14th at 9, or I'll text you if something opens sooner" can be logged and accepted; "about three weeks" cannot.
3. At 70 reached leads, make the two-row table and look at the gap in kept visits per lead.
4. Before acting, confirm your real openings: if two or more slots a week go unfilled, give those to new leads first.
5. Repeat after any change in capacity or price.
