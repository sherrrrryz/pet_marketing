---
title: Route optimization mistakes and failure modes
domain: ai
type: mobile-route-optimization
angle: mistakes-and-failure-modes
applies_to: [mobile, multi-location]
revenue_lever: capacity
related: [_overview.md, routing-fundamentals.md, zone-day-scheduling.md, tools-and-vendors.md, metrics.md, ../ai-booking-and-scheduling/overbooking-and-buffers.md, ../ai-booking-and-scheduling/appointment-duration-estimation.md, ../../risks-and-compliance/_overview.md, ../../../02-pet-grooming/capacity-scheduling/mistakes-and-failure-modes.md, ../../../02-pet-grooming/capacity-scheduling/overbooking-and-buffer-rules.md, ../../../02-pet-grooming/safety-animal-handling/, ../../../02-pet-grooming/mobile-grooming-operations/maintenance-and-downtime.md, ../../../02-pet-grooming/mobile-grooming-operations/weather-winter-and-heat.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Route optimization mistakes and failure modes

Fourteen ways route optimization fails for groomers, grouped by cause, each with a symptom, a rough cost and a fix. Costs use the reference van from [drive-time-economics.md](drive-time-economics.md) ($110 a groom, $1.11 a road minute, $0.44 a mile) and are estimates.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Strategy mistakes

### 1. Buying a sequencer when the problem is day assignment

- **Symptom:** the app says the route is optimal and you still drive 170 minutes.
- **Why:** six scattered stops have no good order. Sequencing is the smallest of the three routing decisions ([routing-fundamentals.md](routing-fundamentals.md)).
- **Cost:** the subscription ($240-$1,200 a year) plus the 60-85 minutes a day you did not recover.
- **Fix:** zones first. Only pay for a tool that filters slots at booking.

### 2. Optimizing miles when the scarce thing is the 90-minute block

- **Symptom:** you saved 8 minutes on five legs and nothing changed.
- **Why:** 40 scattered minutes cannot be sold. A seventh dog needs one contiguous 85-90 minute block.
- **Fix:** decide up front where the freed block sits (end of day, or before lunch) and set booking rules so it stays whole.

### 3. Territory creep

- **Symptom:** your service area is "wherever someone asked."
- **Why:** early on, every inquiry feels like one you cannot refuse.
- **Cost:** one outlier at a 36-minute round-trip detour costs about $47 a visit, $405 a year on a 6-week cycle. Ten of them is $4,000, of which about $570 is fuel and wear and the rest is road time equal to most of a lost slot each week.
- **Fix:** a written boundary, a travel-fee table and an out-of-area waitlist. Trade advice is the same: market to a smaller area ([Groomer to Groomer](https://www.groomertogroomer.com/4-biggest-challenges-of-mobile-grooming/)).

### 4. Zones drawn by distance, not demand

- **Symptom:** Monday is overbooked three weeks out; Thursday has two dogs.
- **Fix:** size zones by weekly slot demand (about 6.0 each); method in [zone-day-scheduling.md](zone-day-scheduling.md).

## Booking and enforcement mistakes

### 5. Rules that live only in your head

- **Symptom:** the route was fine until your assistant, your online booking page or your AI receptionist started taking bookings.
- **Fix:** put the zone table in the software and in every agent's instructions. Re-check after any change. A booking agent that does not ask for zip first will rebuild the scattered calendar.

### 6. Drive limits set too tight on a thin calendar

- **Symptom:** online booking shows no availability; inquiries drop.
- **Why:** a slot filter needs a nearby appointment to anchor to. MoeGo's documentation states that when nothing fits the route limits, no availability is displayed ([MoeGo help](https://help.moego.pet/en/articles/11116739-online-booking-mobile-grooming-setup)).
- **Fix:** on a book under about 70% full, enforce zones only, or set the limit at 20-25 minutes and tighten as the day fills. Test your own booking page weekly from a client's view with three different zips.

### 7. Exceptions with no price

- **Symptom:** "just this once" clients now make up a fifth of the book.
- **Fix:** every exception is either inside the flex block or pays the fee. Track out-of-zone share in [metrics.md](metrics.md); alarm at 10%.

### 8. Announcing the change to everyone at once

- **Symptom:** a mass text about "new route days" produces a wave of pushback and a few angry reviews.
- **Fix:** migrate at rebooking, one conversation at a time, over a full cycle. Lead with the client's benefit (tighter arrival window).

## Daily-operation mistakes

### 9. Letting the optimizer break promised times

- **Symptom:** the client was told 9:00, the optimized route arrives at 11:40, nobody told her.
- **Why:** reordering changes times. I could not find documentation that MoeGo's optimizer locks specific appointments or notifies clients of moves (unverified — check vendor site), and general route apps know nothing about what you promised.
- **Cost:** a missed-window no-answer is a lost $110 groom plus a dead 75 minutes.
- **Fix:** quote windows, review every moved stop before saving, and send the new window the evening before.

### 10. Fixed service times for variable dogs

- **Symptom:** the route is perfect on paper and 50 minutes late by stop 3.
- **Why:** the optimizer assumed 75 minutes for a doodle that needed 130.
- **Fix:** per-dog duration from history, buffer after new clients and known problem coats. See [`appointment-duration-estimation.md`](../ai-booking-and-scheduling/appointment-duration-estimation.md) and [`overbooking-and-buffers.md`](../ai-booking-and-scheduling/overbooking-and-buffers.md).

### 11. Forgetting the van's own stops

- **Symptom:** the route is optimal and you ran out of water at stop 5.
- **Fix:** add dump, refill and fuel as fixed stops or as the end location. Add lunch. No general optimizer models tank capacity.

### 12. Trusting a chatbot's drive times

- **Symptom:** the assistant said "about 12 minutes"; it is 31 with the bridge.
- **Why:** a language model without a maps tool is guessing. Research on LLMs and routing problems found direct answers unreliable without code and verification ([arXiv 2403.10795](https://arxiv.org/pdf/2403.10795.pdf)).
- **Fix:** you supply minutes from Google Maps; the model does arithmetic, clustering and drafting only.

### 13. Chasing fills across town

- **Symptom:** a mid-route cancellation gets filled by a waitlist client 30 minutes away.
- **Cost:** 60 minutes of round-trip driving ($67 of road time, $11 of vehicle cost) to earn $110, and the rest of the day runs late.
- **Fix:** fill from the same zone only, or pull forward a neighbour. Otherwise take the time back.

## Data and people mistakes

### 14. Bad addresses, stale data, no measurement

- **Symptom:** pins in the wrong place; a client who moved still sits in the old zone; nobody knows whether routes improved.
- **Fix:** confirm address and access notes at every rebooking; re-run the zone table quarterly; keep the Friday scorecard.

Three more that apply mainly to fleets:

| Mistake | Fix |
|---|---|
| Paying groomers per dog only, so a groomer with a bad territory earns less through no fault of their own | Balance zone demand across vans, or guarantee a day rate. No bonus for speed, stops or on-time arrival: it rewards rushing a dog |
| Tracking vans by GPS without telling employees | Written notice and policy; rules differ by state, check locally and see [`risks-and-compliance`](../../risks-and-compliance/_overview.md) |
| Uploading full client records (addresses, gate codes) to a route app or chat tool with no thought for where the data goes | Send the minimum fields; read the vendor's data terms; keep gate and alarm codes out of third-party tools |

## Safety is not a routing variable

Do not let a tighter route push grooming speed. A seventh dog should come from removed driving, never from rushing a dog on the table or skipping a break. Heat is the other limit: a route that leaves a dog waiting in a van while you handle a problem at the door is a risk no schedule justifies. Handling and heat guidance: [`02-pet-grooming/safety-animal-handling/`](../../../02-pet-grooming/safety-animal-handling/).

## Where routing software is not worth it

| Situation | Why |
|---|---|
| Legs already average under 12 minutes | Nothing material left to save |
| Fewer than 4 stops a day (large-breed or cat specialists) | Three stops have six possible orders |
| House-call groomer in one small town | Everything is 8 minutes from everything |
| Book under half full | The constraint is demand; spend on marketing in one or two zones |
| You will not enforce zones | The tool cannot fix a calendar you keep overriding |

## Early-warning table

| Signal in the weekly numbers | Likely failure | Number above |
|---|---|---|
| Average leg rising two weeks running | Exceptions creeping in | 7 |
| One day far worse than the others | Zone drawn badly or one outlier client | 3, 4 |
| Late arrivals on days with new clients | Fixed service times | 10 |
| Inquiries down after a settings change | Drive limit too tight | 6 |
| Good route metrics, flat revenue | Freed time is scattered, not a sellable block | 2 |
| Complaints about changed times | Optimizer moving promises | 9 |

No route survives a van in the shop or an ice storm: plan for [maintenance and downtime](../../../02-pet-grooming/mobile-grooming-operations/maintenance-and-downtime.md) and [winter and heat](../../../02-pet-grooming/mobile-grooming-operations/weather-winter-and-heat.md).

## How a groomer makes money with this

1. Check mistakes 1, 3 and 5 first; they account for most lost value on a solo van.
2. Price every exception. Ten unpriced outliers cost about $4,000 a year in detours, mostly road time you could sell if the book is full.
3. Test your own online booking with three zips each week so a tight filter is not silently turning clients away.
4. Review every optimizer move against the promised window before saving; one prevented no-answer a month is $1,320 a year of revenue.
5. Keep the scorecard, and use the early-warning table when a number slips.
