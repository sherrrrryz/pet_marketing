---
title: New versus existing call mix — measuring what share of your calls are new-client inquiries
domain: lead-conversion
layer: pet-industry-specifics
type: grooming-funnel-benchmarks
angle: new-vs-existing-call-mix
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, measuring-in-grooming-software.md, scorecard.md, ../groomer-dollar-math/cost-of-a-missed-call.md, ../solo-groomer-hands-busy-problem/_overview.md]
builds_on: [../../general/funnel-metrics-and-benchmarks/metric-definitions.md, ../../general/funnel-metrics-and-benchmarks/benchmarks.md, ../../general/missed-calls-and-after-hours/missed-call-text-back.md]
sourcing: mixed
last_updated: 2026-12-24
---

# New versus existing call mix

**There is no published figure for grooming.** This domain uses 25–30% new-client calls `(unsourced estimate)`. That one guess sets the cost of a missed call, so it is worth replacing with your own count. It takes two weeks. General definitions are in Layer 1 [metric definitions](../../general/funnel-metrics-and-benchmarks/metric-definitions.md), and cross-industry call figures in [benchmarks](../../general/funnel-metrics-and-benchmarks/benchmarks.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Why the number matters

**1. It prices the ringing phone.** Cost of any missed call = share new × cost of a missed new-client call, $294 in the salon model ([cost of a missed call](../groomer-dollar-math/cost-of-a-missed-call.md)).

| Share of calls that are new clients | Cost of an average missed call |
|---|---|
| 20% | $59 |
| 25% | $74 |
| 30% | $88 |
| 35% | $103 |

A salon missing 140 calls a month loses $8,232 of three-year revenue at a 20% share and $12,348 at 30%, before allowing for a full book. That difference can decide whether a receptionist pays, once you apply your margin (42% in the salon model).

**2. It stops a blended book rate fooling you.** Suppose you book 80% of regulars who call to book and 45% of new callers. At 30% new, the blended rate is 69.5%. Run a good ad, new callers rise to 40%, and the blend falls to 66%. Nobody got worse on the phone.

## The nearest honest analog

Patient Prism, a call-analysis vendor, scored 568,309 calls to 384 veterinary locations in 2025 ([report, July 2026](https://www.patientprism.com/report/veterinary-patient-access-report/)):

| Per 100 calls | |
|---|---|
| Hung up before reaching anyone | 26 |
| Reached the desk, nothing to book | 40 |
| Real booking opportunity | 34 |
| …booked | 22 |

It says roughly 80% of returning clients with a booking opportunity were booked, against fewer than half of new ones.

What carries over to grooming: many calls have nothing to book, and new callers are harder to book than regulars. What does not: vets get prescription, results and emergency calls that groomers do not. The report also **does not give the new-versus-returning share of calls**, and these are the vendor's customers, not a random sample. Do not take your 25% from here.

## The categories

Four letters, decided by one question: *is this household in our client list?*

| Code | Means | Examples |
|---|---|---|
| **N** | New-client inquiry | "How much for a doodle?", "Are you taking new clients?" |
| **E-B** | Existing client, wants to book or move a booking | Rebook, reschedule, add a second dog |
| **E-O** | Existing client, other | "Is he ready?", running late, a question about shampoo |
| **O** | Everything else | Suppliers, sales calls, wrong numbers, job seekers |

Edge cases, settled in advance:

- A lapsed client is **E**, however long the gap. Mark it "L" if you want to count them.
- A new caller who rings three times is one N *lead* but three N *calls*. For call mix, count calls. For book rate, count leads.
- A caller referred by a client is N.
- Hung up or silent: look the number up. Not in your list = "N?".

## The tally sheet

Print one a day and tape it by the phone. Use strokes, not words.

```
CALL TALLY   Date ________  Day ____  Open ____ to ____

              | N new | E-B book | E-O other | O | 
Answered      |       |          |           |   |
Missed*       |       |          |           |   |
N answered -> booked ____  quoted, not booked ____  not a fit ____

* Fill in the missed row at closing from the call log:
  number in client list? yes = E   no = N?   known supplier = O
```

The missed row matters most. A count of answered calls alone is biased, because regulars know when you pick up and strangers do not.

For a hands-busy solo groomer: skip the live tally. At closing, open the call log, look up each number and mark the letter. Ten minutes a day. For missed unknown numbers, the reply to your missed-call text usually tells you which they were ([text-back](../../general/missed-calls-and-after-hours/missed-call-text-back.md)).

## How long to count

| Calls counted | If 28% were new, the true share is probably between |
|---|---|
| 50 | 18% and 42% |
| 100 | 20% and 38% |
| 200 | 22% and 35% |
| 300 | 23% and 33% |

(95% intervals.) **Count at least 100 calls, over at least two full weeks.** To pin the share within 5 points you need about 310 calls. A solo groomer with 8 calls a day reaches 100 in two and a half weeks; a salon with 25 a day does it in four days, but should still run two weeks, because Mondays and Saturdays differ.

Repeat in a second season. The weeks before Christmas are heavy with regulars, and spring brings strangers `(unsourced estimate)`. Do not count during a new ad campaign unless that is what you want to measure.

## A worked reading

**Invented data for one two-week tally:**

| | N | E and O | Total |
|---|---|---|---|
| Answered | 15 | 56 | 71 |
| Missed | 14 | 27 | 41 |
| Total | 29 | 83 | 112 |

- Share new, all calls: 29 ÷ 112 = **26%** (range 19–35%). Close to the default; no reason to change the model.
- Share new among answered calls: 15 ÷ 71 = 21%. Among missed calls: 14 ÷ 41 = **34%**. An answered-only tally would have understated the problem.
- New callers missed: 14 of 29, almost half. This is the finding to act on, whatever the exact mix.
- The missed-call gap (34% against 21%) rests on 14 and 15 calls. Treat it as a hint, not a fact.

## What to do with your number

| Your result | Read it as | Action |
|---|---|---|
| Under 15% new | Strangers are not calling, or are booking online | Compare with online requests before worrying. If both are low, the problem is demand |
| 15–35% | The usual working range `(unsourced estimate)` | Put your figure into the missed-call formula |
| Over 35% | A young business, an ad campaign, or regulars who book elsewhere | Protect live answering first |
| E-O above a third of all calls | Avoidable calls are blocking the line | "Ready for pick-up" texts, reminders with the address, online rebooking |

That last row is often the quickest gain. Each "is he ready?" call removed is a free line when a stranger rings.

Multi-location: tally each shop separately, with the same four letters. A central average hides the one shop where strangers reach voicemail.

## How a groomer makes money with this

1. Print ten sheets and start on Monday. Stop at 100 calls and two full weeks.
2. Multiply your share by your own cost of a missed new-client call and write the result on the phone.
3. If new callers are missed more often than regulars, fix that first: a text-back that tells owners of a hurt or unwell pet to call their vet now, then a named person for unknown numbers.
4. Report book rate for new callers alone on the [scorecard](scorecard.md), never blended.
5. Cut E-O calls with one automatic pick-up text, then recount for a week.
