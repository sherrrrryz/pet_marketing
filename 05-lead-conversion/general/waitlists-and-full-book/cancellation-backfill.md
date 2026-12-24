---
title: Cancellation backfill
domain: lead-conversion
layer: general
type: waitlists-and-full-book
angle: cancellation-backfill
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [waitlist-playbook.md, scripts-and-templates.md, fundamentals.md, mistakes.md, ../booked-to-show-conversion/no-show-data.md, ../booked-to-show-conversion/deposits-and-policies-for-new-clients.md, ../conversion-automation-and-ai/automation-map.md, ../../pet-industry-specifics/lead-times-and-next-opening-problem/cancellation-list-playbook.md, ../../../02-pet-grooming/no-shows-deposits/cost-of-no-shows-math.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Cancellation backfill

Backfill is the routine for the minutes after a slot opens: who gets offered it, in what order, by what channel, and how fast. It is the part of a waitlist that produces cash. Setting up the list itself is in [waitlist-playbook.md](waitlist-playbook.md); message wording is in [scripts-and-templates.md](scripts-and-templates.md). Preventing cancellations in the first place (reminders, deposits, policies) belongs to [booked-to-show-conversion](../booked-to-show-conversion/_overview.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## How big the prize is

Data on how often slots open:

| Figure | Source | Notes |
|---|---|---|
| Median salon cancellation rate 8–10% of appointments | Zenoti 2026 benchmark, cited in [Zenoti's pricing guide](https://www.zenoti.com/thecheckin/how-to-raise-salon-prices) | Platform data from Zenoti customers, mostly larger salons and spas |
| Salon no-show rate about 3% | Zenoti 2024 US/Canada platform data, via [SchedulingKit](https://schedulingkit.com/hub/industry-guides/salon-industry-scheduling-statistics) | Secondary summary of Zenoti's 2025 report |
| 30% of beauty businesses see cancellations or no-shows once or twice a week and 14% three or more times a week; owners estimate about 7% of monthly revenue lost in hair and beauty | [Fresha survey](https://www.fresha.com/blog/cancellations-cost-study), 200+ UK businesses, Dec 2025 | UK; self-reported |
| 62% of clients who cancel give less than 24 hours' notice | Same survey, 500 clients | This is why speed matters |
| Sellers who enabled cancellation fees saw 21% fewer cancellations and no-shows | Square 2024 beauty report, via [SchedulingKit](https://schedulingkit.com/hub/industry-guides/salon-industry-scheduling-statistics) | Observational comparison, not an experiment |

Data on how much can be recovered:

| Figure | Source | Notes |
|---|---|---|
| 44% of cancelled appointments filled automatically | [Doctible](https://www.doctible.com/blog/best-approach-handling-patient-cancellations), about its own EasyFill tool | Healthcare vendor; no sample size or period given |
| Targets: 50%+ fill rate after 60 days, 70%+ for mature programs; time to fill under 30 minutes for same-day or next-day openings | [Zocdoc](https://www.zocdoc.com/resources/blog/article/how-to-improve-patient-waitlist-management-and-fill-cancellations-faster/) | Vendor guidance for medical practices; no data behind the targets |

I found no independent or salon-specific fill-rate study. Treat 40–70% as the plausible range for a list that is actually worked, and measure your own.

### Worked math (grooming salon)

Assumptions (unsourced estimates unless noted): 60 appointments a week, $85 average ticket, 8% of appointments cancelled late enough to leave a gap (low end of the Zenoti range).

- Slots opened: 60 × 8% = 4.8 a week
- Revenue exposed: 4.8 × $85 = **$408 a week, $21,200 a year**

| Fill rate | Recovered per week | Recovered per year |
|---|---|---|
| 0% (no list) | $0 | $0 |
| 25% (list exists, worked sometimes) | $102 | $5,300 |
| 44% (Doctible's reported figure) | $180 | $9,300 |
| 70% (Zocdoc's mature target) | $286 | $14,900 |

What a recovered slot is worth in profit depends on how staff are paid. If the groomer is on commission only, an empty slot costs the salon its margin (about $36 on an $85 ticket; see [offer-math](../first-time-offers-and-risk-reversal/offer-math.md)). If the groomer is hourly or is the owner, labour is already spent and nearly the whole $85 is lost. Either way the groomer loses income, which matters for keeping staff.

## The routine

### 0. Before any cancellation

- The list exists, sorted by **shortest notice accepted**, with service length for each entry.
- Priority rules are written down ([waitlist-playbook.md](waitlist-playbook.md), step 4).
- Every new client on the list has answered the questions on bites, health, age and vaccines, and a named person has checked them. No answers, no offer.
- Offer templates are saved on the business phone.
- One named person owns backfill each shift.

### 1. When the cancellation arrives

1. **Rebook the canceller first**, while you have them. A cancellation with no new date is a client drifting away. If they cancelled because the pet is hurt or ill, vet first; rebook when the pet is well.
2. Note the slot: date, time, length, staff member.
3. Start the clock. Text offers only between 10 a.m. and 7 p.m., Monday to Saturday, never on a legal holiday; if someone cancels at 8 a.m., get the list ready and send at 10.

### 2. Choose the method by notice

| Notice | Method | Why |
|---|---|---|
| Under 24 hours (groomers: under 48) | **Batch text** to people who agreed to opening texts, fit the slot and accept that notice: first YES that's clear on health and bites wins. Groomers: three at a time | Speed beats fairness; there is no time to wait on one person |
| 1–3 days | **Small batches** of three to five, 30–60 minute window each, in priority order | Balances speed with your priority rules |
| More than 3 days | **Sequential**, one at a time in priority order, with a deadline (a few hours) | You have time to give the right person first refusal |

**Grooming default:** for any opening under 48 hours away, text three people at once; the first yes that's clear on health and bites gets it, with 30 minutes to answer (15 in peak weeks), then text the next three ([grooming house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md)). The table is the general version.

Zocdoc's guidance is the same in outline: notify a few at a time rather than blasting the whole list, first to confirm wins, and update the schedule immediately so nobody claims a filled slot ([source](https://www.zocdoc.com/resources/blog/article/how-to-improve-patient-waitlist-management-and-fill-cancellations-faster/)). Booksy suggests a claim window of no more than an hour before releasing the slot to the public ([source](https://biz.booksy.com/en-us/blog/waitlist-for-salon)).

### 3. Widen the net if the list comes up empty

Text only people who agreed to texts about openings. In order:

1. Clients already booked later **the same week** (moving them up opens a later slot, which is easier to fill).
2. Regulars who are **due or overdue** and have nothing booked.
3. Recent **unbooked leads** from the last two weeks who have answered the bite, health, age and vaccine questions ([follow-up-cadences](../follow-up-cadences/_overview.md)).
4. A **public post**: story or profile update, "2:30 today just opened". Ask new clients the same questions before you confirm.
5. If the slot is too short for a full service, offer a **shorter service** that fits without rushing to a client on the premises or nearby. A new pet answers the same questions first.

Do not discount the slot as a first move. A same-day opening is a convenience, and people on a cancellation list want it at full price. If you regularly cannot fill openings at full price, your list is too short or stale.

### 4. Close the loop

- Ask the winner: any change in health, or any bite, since last time? Then confirm and state what happens to their old appointment.
- Tell everyone else who replied that it has gone and that they keep their place.
- **Immediately work the slot the winner vacated.** One cancellation often produces a chain of two or three moves; each move pulls a client's visit forward, which also brings their next visit forward.

### 5. Log it

One line: date, slot, notice given, filled (Y/N), minutes to fill, filled by whom (list / moved-up client / lead / public / unfilled).

## Checking the quality of fills

A high fill rate can hide poor fills. The Medical Group Management Association warns that recovery rate alone is a vanity number because it counts wrong fills with right ones, and suggests tracking no-show rates on waitlist-filled slots ([MGMA](https://www.mgma.com/articles/designing-backfill-and-overbooking-by-specialty)). For a service business, check monthly:

- **No-show rate on backfilled slots** against normal bookings. Zocdoc's target is within two percentage points.
- **Net new revenue**: a slot filled by pulling forward a client from next week is only a gain if next week's slot is then refilled too.
- **Who is filling**: if the same three flexible regulars take every opening, new leads are not being served; adjust priority.

## Automation

Most booking systems can text a waitlist when a slot opens. Before relying on it, check:

- Does it match on service length and staff member?
- Does it notify everyone or a batch? Can you set the order?
- Does it auto-book the first responder or wait for you? Never let it auto-book a new pet whose answers nobody has checked.
- Does it message the people who missed out?
- Does it hold opening offers outside 10 a.m.–7 p.m., Sundays and legal holidays? (An opening offer is an offer; reminders have a wider window. See [state laws](../calling-texting-compliance/state-laws.md).)

Automated first-come systems are fastest and suit same-day gaps. Manual or semi-automatic offers suit recurring slots and new-client intake, where you want to choose. See [conversion-automation-and-ai/automation-map.md](../conversion-automation-and-ai/automation-map.md).

## By business type

| Type | Note |
|---|---|
| Salon with front desk | Front desk owns backfill; target under 30 minutes |
| Solo operator | Cannot stop mid-service: use automated batch texts, or check the phone between clients and accept a slower fill |
| Mobile | A slot is only usable by someone near that day's route; the list must be filtered by area. See Layer 2 [waitlist-by-zone](../../pet-industry-specifics/mobile-groomer-lead-conversion/waitlist-by-zone.md) |
| Multi-location | Offer the opening across nearby locations if clients will travel; report fill rate by location |

The grooming-specific routine (dog size, coat and time needed change who can fit a gap) is in Layer 2 [cancellation-list-playbook](../../pet-industry-specifics/lead-times-and-next-opening-problem/cancellation-list-playbook.md).

## How a groomer makes money with this

1. Count late cancellations for two weeks to size your own prize: slots a week × average ticket × 52. That is sales, not profit.
2. Name a backfill owner per shift and give them the saved templates and the notice-based method table.
3. Always rebook the canceller before hanging up, then work the list, then work the slot the winner vacated.
4. Log every opening. Review fill rate and minutes-to-fill weekly; aim for 50% within two months.
5. If openings regularly go unfilled, the fix is a longer, fresher list (capture every lead who could not get their preferred time), not a discount.
