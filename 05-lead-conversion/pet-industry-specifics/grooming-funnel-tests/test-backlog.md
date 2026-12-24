---
title: Ranked backlog of grooming funnel tests
domain: lead-conversion
layer: pet-industry-specifics
type: grooming-funnel-tests
angle: test-backlog
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [how-to-run-with-30-leads-a-month.md, worked-example.md, ../grooming-price-ranges-that-convert/how-much-scripts.md, ../lead-times-and-next-opening-problem/bridging-services.md, ../first-visit-to-standing-appointment/checkout-rebook-playbook.md, ../vaccination-requirements-as-barrier/collecting-records-playbook.md, ../groomer-dollar-math/sensitivity-table.md]
builds_on: [../../general/ab-testing-booking-funnel/test-backlog.md, ../../general/ab-testing-booking-funnel/what-to-test-first.md, ../../general/ab-testing-booking-funnel/small-sample-methods.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Ranked backlog of grooming funnel tests

Seventeen tests that only make sense for a groomer. The general ones (two-slot offer, missed-call text-back, reply speed, reminders) are in the Layer 1 [test backlog](../../general/ab-testing-booking-funnel/test-backlog.md). Selection rules are in [what to test first](../../general/ab-testing-booking-funnel/what-to-test-first.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## How to read the tables

- **Effect** is the baseline and the improvement worth looking for. Every figure is an `(unsourced estimate)`: a planning guess, not a forecast.
- **Min.** is leads per version, computed for that effect at the relaxed setting in [small-sample methods](../../general/ab-testing-booking-funnel/small-sample-methods.md) (20% false-alarm rate, 80% power), never below 30.
- **Months** is the time a salon with 90 new leads a month needs for both versions. With 30 leads, multiply by three.
- **Value** is year-one revenue per month of leads if *half* the effect proves real, at $365.50 per kept new client, with open slots.
- **Adopt at** follows the Layer 1 thresholds: 80% if free and reversible, 90% if it costs money, 95% if it is hard to undo.

Ranking weighs value, time to an answer, and effort. It is a judgment.

**Every B version that offers a time comes after the bite, health, age and vaccine questions.** Those are never part of a test. A pet that is hurt or ill, or has sores or a mat circling a leg, tail, ear or neck, goes to a vet and not into a test.

## Tier 1: free, fast, start here

| # | Test | A (now) | B (change) | Metric | Effect | Min. | Months | Value | Adopt at |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **Held slot plus bridge** | "We're booked three weeks out" | A held slot this week (once the bite, health, age and vaccine answers are clear), or a bath and tidy now (unmatted coats only) with the full groom later | Booked ÷ leads told of a 10+ day wait | 35→55% | 34 | 2.7 | $804 | 80% |
| 2 | **Last-groom question, then a range** | "Starts at $85, depends on the coat" | "How many weeks since his last groom?" then a range for that answer, then bites, health, age and vaccines, then a slot | Booked ÷ price askers | 50→65% | 61 | 3.5 | $844 | 80% |
| 3 | **Coat reason at first pick-up** | "Want to book the next one?" | "Feel behind his ears. At this length that mats by week seven, so I'd see him in six. Tuesday or Thursday? We'll check in about his health before the day." | First-timers rebooked ÷ kept | 40→60% | 34 | 1.9 | See note | 80% |
| 4 | **Vaccine proof after the hold** | Proof needed before booking | Slot held now, photo of certificate due 48 hours before. Visit sooner than that: photo before you confirm | Booked ÷ leads who want a slot | 60→75% | 54 | 3.6 | $724 | 80% |
| 5 | **Doodle reply** | Same reply as for any dog | Size row, brushing honesty, style photo request, price that assumes a brushed coat | Booked ÷ doodle leads | 40→60% | 34 | 3.4 | $643 | 80% |
| 6 | **Zone day (mobile)** | "We can come in two weeks" | "I'm on your street every other Wednesday. How old is he, any bites or health problems, and are his vaccines up to date?" Once clear: "The 10:30 is open" | Booked ÷ in-zone leads | 45→65% | 34 | 3.4* | $694* | 80% |

**Hypotheses**

1. Leads refuse the wait, not the salon. Something this week keeps them. *Guardrail:* bridge clients who return for the full groom.
2. A range tied to the owner's own answer sounds like expertise; "depends" sounds like evasion. *Guardrail:* new dogs finishing inside the quote.
3. Owners rebook when they feel the reason with their own fingers. *Guardrail:* second visit actually kept.
4. Leads who book at night do not have the certificate to hand, and give up. *Guardrail:* dogs arriving without proof. The rule itself does not change.
5. Doodle owners have been turned away or scolded before; a specific, unashamed answer stands out. *Guardrail:* mid-groom price calls.
6. A fixed day sounds like a service, a wait sounds like a queue. *Guardrail:* minutes of driving added.

*Test 6 uses 20 in-zone leads a month. At the mobile year-one value of $737.50 the figure is about $1,400 a month.

*Note on test 3:* half the effect is about 3.7 more rebooked first-timers a month. A regular's first year is worth $510 more than a single visit, so if half of them settle in, that is roughly $930 per month of new clients. It needs no extra leads, which makes it the best first test for a small shop.

## Tier 2: good tests, slower or with some cost

| # | Test | A (now) | B (change) | Metric | Effect | Min. | Months | Value | Adopt at |
|---|---|---|---|---|---|---|---|---|---|
| 7 | **On-schedule price card** | Verbal rebook only | Card: "$140 every 6 weeks. Overdue visits $215–$245" | First-timers rebooked ÷ kept | 55→70% | 58 | 3.2 | Like test 3 | 80% |
| 8 | **Short-notice list** | "We'll put you on the waitlist" | "Can you be here within two hours if someone cancels? OK if I text you when a spot opens? I'll ask about health and bites before I confirm." | Booked within 14 days ÷ leads who refused the wait | 25→50% | 30 | 4.0 | $630 | 80% |
| 9 | **Photo request in the first text** | Three typed questions | "If he's hurt or unwell, please call your vet now. If not, send me a side photo and I'll price him" | Reply ÷ text leads | 50→65% | 61 | 4.1 | $434 | 80% |
| 10 | **Hands-busy promise** | "We'll call you back" | "I'm grooming until 12:30 and will text you then. If your pet is hurt or unwell, call your vet now" (and do it) | Reached ÷ missed new callers | 30→50% | 33 | 3.1 | $405 | 80% |
| 11 | **Lapsed-client text with a price** | "We miss Charlie!" | "It's [Salon]. Charlie's due. After 5 months plan on $215–$245, then $140 on schedule. Tue or Thu? Tell us any health change or bite since last time and we'll confirm. If he's unwell, please call your vet instead. STOP to opt out" | Booked in 14 days ÷ lapsed clients texted | 10→25% | 35 | 1.8† | About $255† | 80% |
| 12 | **Groomer introduction before visit one** | Standard reminder | Reminder with the groomer's photo, name and what happens at drop-off | Kept ÷ booked first visits | 88→95% | 89 | 4.3 | $532 | 80% |

†Assumes 40 lapsed clients texted a month, only those who agreed to texts, with your business name and a STOP line, 10 a.m. to 7 p.m. Monday to Saturday. Ask about any health change or bite before you confirm; value is first tickets only (3 × $85).

**Hypotheses.** 7: a visible penalty for drifting, set beside a visible reward, holds the interval. 8: a job with a rule feels like a place in line; "waitlist" feels like no. 9: sending a photo is easier than describing a coat and commits the owner. 10: an honest time beats a vague promise, provided it is kept. 11: the unspoken worry is the price and the telling-off; say the price, skip the telling-off. 12: a known face lowers first-visit nerves.

## Tier 3: sticky, costly or low-volume

| # | Test | A (now) | B (change) | Metric | Effect | Min. | Months | Value | Adopt at |
|---|---|---|---|---|---|---|---|---|---|
| 13 | **Card on file for new clients** | None | Card saved, nothing charged, any fee accepted in writing | **Kept ÷ reached**, not show rate | 53→60% | 283 | 8.2 | $883 | 95% |
| 14 | **Matting line in the quote** | Fee mentioned at check-in | "If he's matted to the skin it's a short cut at $X, and I'll show you first and ask before I clip. Any sores, swelling, bad smell, or a mat circling a leg, tail, ear or neck? Then please see your vet first" | Booked ÷ price askers | 50→60% | 139 | 7.9 | $563 | 80% |
| 15 | **Puppy intro visit** | Full groom offered | 20–30 minute intro first, once the vet's puppy record shows shots up to date | Booked ÷ puppy leads | 50→70% | 33 | 6.6 | $322 | 90% |
| 16 | **Meet-and-greet for anxious dogs** | Straight to booking | Free 10 minutes, only when the owner raises fear | Kept first groom ÷ anxious leads | 40→60% | 34 | 8.5 | $257 | 90% |
| 17 | **Cat reply** | Dog reply with "cat" swapped in | Quiet slot, handling limits, price for a cat | Booked ÷ cat leads | 40→60% | 34 | 8.5 | $257 | 80% |

**Hypotheses.** 13: a card deters no-shows by more than it deters bookings. 14: telling the owner early costs few bookings and prevents most disputes, so B may be worth adopting even on a tie. 15: a small first step is easier to say yes to. 16: meeting the groomer replaces reassurance by phone. 17: cat owners expect to be refused.

Tests 13 to 17 are too slow for most shops to prove. Choose on cost and judgment, count before and after, and do not call the result proven.

## Picking yours

| Your situation | Start with |
|---|---|
| Booked out but with gaps most weeks | 1, then 8 |
| Many "how much?" calls that go nowhere | 2, then 5 |
| Plenty of first visits, few regulars | 3, then 7 |
| Online requests abandoned at the upload step | 4 |
| Van with scattered stops | 6 |
| Solo, most calls missed | 10 |
| Truly full with a waitlist | None. Look at price (30 to 60 days' notice for existing clients) ([capacity-constrained conversion](../groomer-dollar-math/capacity-constrained-conversion.md)) |

Scripts for the B versions: [how-much scripts](../grooming-price-ranges-that-convert/how-much-scripts.md), [bridging services](../lead-times-and-next-opening-problem/bridging-services.md), [checkout rebook](../first-visit-to-standing-appointment/checkout-rebook-playbook.md), [collecting records](../vaccination-requirements-as-barrier/collecting-records-playbook.md).

## How a groomer makes money with this

1. Match your situation to the table above and copy that row into the [test log](../../general/ab-testing-booking-funnel/test-log-template.md).
2. Write version B word for word on a card before you begin, with the bite, health, age and vaccine questions ahead of any time you offer.
3. If the minimum sample would take you more than four months, read [running tests with 30 leads a month](how-to-run-with-30-leads-a-month.md) first.
4. Do not add up the value column. Effects overlap, and some will turn out to be zero.
