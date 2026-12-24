---
title: Per-location lead scorecards for grooming chains — metrics, worked example and review cadence
domain: lead-conversion
layer: pet-industry-specifics
type: multi-location-grooming-lead-handling
angle: scorecards-by-location
applies_to: [multi-location, salon, mobile]
revenue_lever: acquisition
related: [mystery-shopping-program.md, routing-and-overflow.md, central-vs-local-booking.md, ../grooming-funnel-benchmarks/_overview.md, ../groomer-dollar-math/model-multi-location.md, ../first-visit-to-standing-appointment/_overview.md]
builds_on: [../../general/funnel-metrics-and-benchmarks/scorecard-template.md, ../../general/funnel-metrics-and-benchmarks/metric-definitions.md, ../../general/front-desk-training-and-accountability/incentives-and-scorecards.md, ../../general/lead-tracking-crm-pipeline/pipeline-stages.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Per-location lead scorecards for grooming chains

Layer 1 defines the funnel metrics ([funnel-metrics-and-benchmarks/metric-definitions.md](../../general/funnel-metrics-and-benchmarks/metric-definitions.md)), gives a single-business scorecard ([scorecard-template.md](../../general/funnel-metrics-and-benchmarks/scorecard-template.md)) and covers staff incentives ([front-desk-training-and-accountability/incentives-and-scorecards.md](../../general/front-desk-training-and-accountability/incentives-and-scorecards.md)). Grooming-specific benchmark values belong to [grooming-funnel-benchmarks](../grooming-funnel-benchmarks/_overview.md). This file is the multi-location layer: one row per salon, the same definitions everywhere, and a way to turn the gaps between locations into dollars.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Principle: compare locations with each other, not with an industry number

No reliable public benchmark for grooming lead-to-booking rates by location was found during research. The most useful benchmark a chain has is its own best location, operating in the same brand, with the same prices and software. The scorecard's job is to show the spread and make the top location's practice the standard.

## The ten metrics

| # | Metric | Definition | Where it comes from |
|---|---|---|---|
| 1 | New leads | New-client inquiries from all channels in the month (calls from numbers not on file, texts, DMs, forms, walk-ins, abandoned online bookings if captured) | Phone platform + inbox + lead list |
| 2 | Live answer rate | Inbound calls answered by a person at the salon ÷ inbound calls in opening hours | Phone platform |
| 3 | Overflow share | Calls answered by central, AI or service ÷ inbound calls | Phone platform |
| 4 | Median first-response time, messages | Minutes from a text/DM/form to the first human reply, opening hours | Inbox timestamps or mystery shops |
| 5 | Lead-to-booked rate | New clients booked ÷ new leads | Booking system (new-client flag) ÷ metric 1 |
| 6 | First-appointment show rate | New clients who arrived ÷ new clients booked for dates in the month | Booking system |
| 7 | First-visit rebook rate | New clients who left with, or made within 7 days, a second appointment ÷ new clients who arrived | Booking system |
| 8 | Mystery-shop score | Average of the month's shops, out of 100 | [mystery-shopping-program.md](mystery-shopping-program.md) |
| 9 | New-client reviews | Count and average rating of reviews mentioning a first visit, or all reviews if that is impractical | Google Business Profile |
| 10 | New-client lead time | Days from inquiry to the first available new-client slot (median) | Calendar audit on the 1st and 15th |

Metrics 2–4 measure access. Metric 5 measures conversation skill and availability together; metric 10 separates them. Metrics 6–7 show whether the booking turned into a client ([first-visit-to-standing-appointment](../first-visit-to-standing-appointment/_overview.md)).

**Definitions to lock before comparing**

- What counts as a "new lead" (include missed calls from unknown numbers, or locations that miss the most calls will show the best conversion).
- Opening hours used for answer rate (the published ones, not when staff arrive).
- A booked new client is counted in the month the booking was made; show rate is counted in the month of the appointment.
- Who logs walk-in inquiries, and how.

## Worked example: five salons, one month (illustrative, unsourced figures)

| | A | B | C | D | E |
|---|---|---|---|---|---|
| New leads | 120 | 110 | 140 | 95 | 130 |
| Leads reached by a person (answered, or replied to in time) | 88% | 71% | 92% | 64% | 85% |
| Booked, of those reached | 62% | 55% | 48% | 60% | 66% |
| **Lead-to-booked rate** (reached × booked) | **54.6%** | **39.1%** | **44.2%** | **38.4%** | **56.1%** |
| New clients booked | 65.5 | 43.0 | 61.8 | 36.5 | 72.9 |
| Show rate | 91% | 88% | 90% | 84% | 93% |
| First-visit rebook rate | 58% | 49% | 41% | 52% | 63% |
| Mystery-shop score | 86 | 72 | 68 | 61 | 90 |
| New-client lead time (days) | 6 | 5 | 4 | 12 | 7 |

**Reading it**

- **E is the model.** Not the best at being reached (C is), but the best at booking once in conversation, and the best at rebooking.
- **B and D have an access problem.** They reach 71% and 64% of leads. Fix with overflow routing and missed-call text ([routing-and-overflow.md](routing-and-overflow.md)). D also has a 12-day lead time: it may be short of a groomer, in which case the fix is capacity and new-client slot reservation ([lead-times-and-next-opening-problem/new-client-slot-reservation.md](../lead-times-and-next-opening-problem/new-client-slot-reservation.md)), not phone coaching. B also books only 55% of the people it reaches, against E's 66%, and that costs as much as its access gap.
- **C has a conversation problem.** It reaches almost everyone and books under half, with the lowest shop score among salons that answer well and the lowest rebook rate. Listen to calls; check whether it quotes flat prices or fails to offer times.
- **A is fine.** Leave it alone.

**Dollar value of the gaps.** If every location matched E's 56.1% lead-to-booked rate:

| Location | Leads | Gap to 56.1% | Extra new-client bookings a month |
|---|---|---|---|
| A | 120 | 1.5 points | 1.8 |
| B | 110 | 17.0 points | 18.8 |
| C | 140 | 11.9 points | 16.7 |
| D | 95 | 17.7 points | 16.8 |
| **Total** | | | **54.1** booked |

- First-visit revenue: 54.1 × 85% show × $82 = **about $3,770 a month, $45,000 a year**. That is sales; at a 40% margin it is about $18,000.
- Year-one revenue, first visits included, at $261 per booked new client ($307.50 per kept client × 85% show, from the [canonical chain model](../groomer-dollar-math/model-multi-location.md)): 54.1 × $261 = **about $14,100 from each month of leads**, or about $5,650 at a 40% margin, if the salons have open slots.

Nobody closes the whole gap; neighborhoods and staffing differ. Closing a third of it is still about 18 bookings, or 15 first grooms, a month. The table tells the owner where to spend the next hour: B on access and on the call itself, C on the call itself, and D on access once you know it has open slots.

The same method applies down the funnel. C's rebook rate of 41% against E's 63%: C had 61.8 × 90% = 55.6 new clients arrive; 22 points more of them rebooking is 12 more a month with a second visit booked. If they all became regulars, each would add 5.5 more visits × $82 = $451 in year one, up to about $5,400 of revenue from each month the gap stays closed.

## Normalizing so the comparison is fair

- **Capacity.** A full salon should not be marked down for a low booking rate. Show lead time (metric 10) next to it, and for full locations track waitlist adds as a positive outcome.
- **Lead mix.** A location fed by paid ads gets colder leads than one fed by referrals. Where the system allows, split lead-to-booked by source ([grooming-funnel-benchmarks/by-lead-source.md](../grooming-funnel-benchmarks/by-lead-source.md)).
- **Small numbers.** Even at 110 leads a month, chance alone can move a location's rate by about 9 points either way. Use a rolling three-month figure for every location, and ignore small gaps.
- **Central desk credit.** If a central team books for the salon, report "booked by salon" and "booked by central" separately so the salon's own handling stays visible.
- **New locations.** Compare a salon in its first six months with other openings, not with mature sites.

## The one-page monthly scorecard (template)

```
[Brand] Lead Scorecard — [Month]            Group    Best    This location    Rank
New leads                                     ___     ___        ___           _/N
Live answer rate                              ___%    ___%       ___%          _/N
Overflow share                                ___%    ___%       ___%
Median message response (min)                 ___     ___        ___           _/N
Lead-to-booked rate                           ___%    ___%       ___%          _/N
First-appointment show rate                   ___%    ___%       ___%          _/N
First-visit rebook rate                       ___%    ___%       ___%          _/N
Mystery-shop score                            ___     ___        ___           _/N
New-client lead time (days)                   ___     ___        ___
Extra bookings/month at group-best rate:      ___   = $____ year-one revenue
One thing to fix this month: _______________________________
Who / by when: _____________________________________________
```

One page, one priority. A scorecard with fifteen red cells produces no action.

## Review cadence

| When | Who | What |
|---|---|---|
| Weekly (10 min) | Each manager | Missed calls, unanswered messages, unbooked quotes waiting for follow-up |
| Monthly (45 min) | Owner or ops lead with all managers | Scorecard ranked; best location explains one practice; each manager commits to one fix |
| Quarterly | Owner / franchisor | Targets reset to the previous quarter's best; routing and staffing decisions (new front-desk hire, move new-client calls central) |

In a franchise, publish the ranked table to all franchisees. Peer comparison is the franchisor's strongest tool when it does not employ the staff (model knowledge); software vendors sell the same idea as cross-location "leaderboards" ([MoeGo franchise page](https://www.moego.pet/franchise?hsLang=en)).

## Incentives

Keep them small, team-based and tied to things staff control.

- Pay on **access and behavior** (answer rate, response time, shop score), not on raw new-client counts, which depend on marketing and capacity.
- Example (unsourced), for desk staff only, never groomers or bathers, and after a wage and overtime check: a $150 team bonus per month for a location that hits a 90% answer rate and an 85+ shop average; cost $1,800 a year per location. One extra kept new client a week brings about $15,400 of year-one revenue (50 × $307.50), or about $6,150 at a 40% margin. First visits alone (50 × $82 × 40% = $1,640) would not cover the bonus. Never count a call missed because a dog was on the table; send those to overflow.
- Never reward bookings in a way that encourages taking unsuitable dogs or under-quoting matted coats. Pair any booking incentive with show rate and with complaints.

Design guidance is in Layer 1 [incentives-and-scorecards.md](../../general/front-desk-training-and-accountability/incentives-and-scorecards.md).

## How a groomer makes money with this

- Build the scorecard with five metrics first (new leads, live answer rate, lead-to-booked, show rate, rebook rate); add the rest when the first five are trusted.
- Compute "extra bookings at the group-best rate" for every location each month and put a dollar figure on it. That number sets the coaching priority.
- Separate access problems from conversation problems from capacity problems; each has a different fix and a different owner.
- Have the best location's manager teach one practice a month to the others.
- Recheck definitions twice a year. The usual way a scorecard goes wrong is a location quietly not logging the leads it missed.
