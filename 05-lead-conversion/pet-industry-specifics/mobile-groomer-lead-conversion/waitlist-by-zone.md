---
title: Waitlist by zone
domain: lead-conversion
layer: pet-industry-specifics
type: mobile-groomer-lead-conversion
angle: waitlist-by-zone
applies_to: [mobile]
revenue_lever: capacity
related: [service-area-and-route-fit.md, scripts-and-templates.md, benchmarks-and-math.md, ../lead-times-and-next-opening-problem/cancellation-list-playbook.md, ../lead-times-and-next-opening-problem/new-client-slot-reservation.md, ../../../01-marketing/booking-funnel/waitlist-and-gap-filling.md, ../../../04-ai/ai-x-pet-grooming/ai-booking-and-scheduling/waitlist-and-gap-filling.md]
builds_on: [../../general/waitlists-and-full-book/waitlist-playbook.md, ../../general/waitlists-and-full-book/cancellation-backfill.md, ../../general/waitlists-and-full-book/capacity-signals-to-raise-price.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Waitlist by zone

Layer 1 describes how to run a waitlist and backfill cancellations for any appointment business ([waitlist-playbook](../../general/waitlists-and-full-book/waitlist-playbook.md), [cancellation-backfill](../../general/waitlists-and-full-book/cancellation-backfill.md)). A salon's waitlist is one list sorted by date. A mobile groomer's waitlist only works if it is sorted by **zone**, because a Tuesday opening in the north is useless to a lead in the south. This file covers the zone version: structure, the weekly routine, when a waitlist becomes a new route day, and how to use it to tighten routes.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## What mobile waitlists look like in practice

There is no survey of mobile grooming wait times. Full independents commonly run fixed four-, six- or eight-week rotations and take new clients from a waitlist (unsourced). Franchises steer clients toward recurring appointments for the same reason: Bark & Mane's recurring program is pitched as a way to keep a routine and secure a spot in busy seasons ([Bark & Mane](https://www.barkandmane.com/frequently-asked-questions/)). A full route with a rotation and a waitlist is the normal mature state of a mobile business, not an emergency.

## Structure: one list, six fields

Keep it wherever you will actually look — grooming software, a spreadsheet, or a notes app. Per lead:

| Field | Example |
|---|---|
| Zone / zip | B — 78726 |
| Pet and ticket estimate | Standard doodle, $165, 6-week cycle |
| Type | **Regular-spot** (wants a recurring place) or **Short-notice** (will take any cancellation) or both |
| Days and windows they can do | Tuesdays any time; home all day |
| Bites, health, age and vaccines asked (date) | 10/02, all clear |
| Date added, OK to text about openings (Y/N, date), card on file (Y/N), last contact | 10/02, Y 10/02, Y, texted 10/20 |

Text openings only to people whose yes is in writing, from 10 am to 7 pm, Monday to Saturday, never on a legal holiday. Before you confirm any opening, ask about any change in health, or any bite, since you spoke. Under 48 hours away, a new client also sends the rabies photo first.

Software can hold this. MoeGo's waitlist records expected date and time, preferred staff, a valid-until date, client type (new, recurring or prospect) and service area; for mobile it ranks matching requests by driving distance and time, and it can sort the list by ticket value ([MoeGo help](https://help.moego.pet/en/articles/14011383-grooming-calendar-waitlist)). The same help page does not describe automatic client notifications, so plan to send the text yourself. Other vendors and automation options: [01-marketing: waitlist and gap filling](../../../01-marketing/booking-funnel/waitlist-and-gap-filling.md), [04-ai: waitlist and gap filling](../../../04-ai/ai-x-pet-grooming/ai-booking-and-scheduling/waitlist-and-gap-filling.md).

## Three kinds of openings, three ways to fill them

1. **Same-week cancellation in Zone B.** Under 48 hours ahead, text the three best fits from the Zone B short-notice list (and existing Zone B clients who are due within two weeks and agreed to opening texts). Ask in the text about any change in health or any bite (new pets: age and vaccines too), and add STOP. The first yes with a clear answer, read by you, gets it, with 30 minutes to answer. The general routine is in [cancellation-list-playbook](../lead-times-and-next-opening-problem/cancellation-list-playbook.md); the mobile rule is *same zone only* — do not fill a north-side hole with a south-side dog.
2. **A permanent spot opens in Zone B** (a client moved, or changed from 4 to 8 weeks). Offer it to the Zone B regular-spot list in this order: fits the route best (nearest to the neighbors on that day), then highest annual value, then longest waiting. Be honest with leads that the list is not strictly first-come.
3. **No openings for months.** The waitlist itself is telling you to add capacity or raise the price (below).

## The weekly 15-minute routine

Every Friday:

1. Count waitlisted households per zone.
2. Text anyone with a Y added more than three weeks ago who has had no contact: "It's [Name] at [Business]. Still want a Tuesday spot? Reply YES to stay on my list, or STOP to opt out." Remove non-responders after two tries ([stopping-rules](../../general/follow-up-cadences/stopping-rules.md)).
3. Check next week's routes for holes and offer them to the matching zone list, asking about health and bites in the same text.
4. Check the triggers in the next section.

## Triggers: when a waitlist turns into a route day

| Signal | Action |
|---|---|
| 4+ households waiting in an unserved or fringe area | Open an alternating-week day there (template 15 in [scripts-and-templates](scripts-and-templates.md)). Run it only on weeks with at least 4 booked |
| 6+ households waiting for a full zone day | Split the zone, or add a second day for it every other week, moving the nearest existing clients to balance |
| New clients in a zone have waited more than three weeks for two months running, outside the holiday and spring rushes | Raise the price for new clients in that zone now, and for existing clients at the next scheduled increase |
| All zones waitlisted, 6+ months | You are at van capacity: raise prices across the board (30 to 60 days' notice for existing clients), then consider a second groomer or van (insurer's written yes before it takes a pet). Compare its cost with the margin, not the revenue, on a cautious count, and set a date to stop if it is not filling |

Why four: in the model in [benchmarks-and-math](benchmarks-and-math.md), a scattered day yields four to five grooms. Four confirmed households in one cluster match that from day one, and the day grows from there. The six-month rule follows Michell Evans' advice to raise prices when business has been overflowing for six months or more, by a meaningful $5–$10 rather than a dollar or two ([Groomer to Groomer](https://www.groomertogroomer.com/waiting-list-woes/)). Layer 1's version: [capacity-signals-to-raise-price](../../general/waitlists-and-full-book/capacity-signals-to-raise-price.md).

## Using the waitlist to tighten routes

A zone waitlist is what makes it safe to fix a bad route.

- **Swap.** When a Zone B waitlist has three or more households, look at Tuesday's worst outlier — the client who adds the most drive time. Offer them their correct zone day or a travel fee. If they decline, give notice and a referral (template 16), and fill the slot from the list.
- **Upgrade the mix.** If two leads fit a slot equally, take the one on the shorter cycle or with more pets. A 4-week client is worth twice an 8-week client at the same ticket.
- **Price the new entrants.** New clients from the waitlist come in at the current price, not the price your earliest clients pay.

## Honest wait estimates

Estimate the wait from your own turnover, then tell the lead.

- Expected permanent openings per zone per month ≈ households on that zone-day × monthly churn. With 36 households and 1.5% monthly churn (moves, pet deaths, schedule changes — unsourced estimate; use your own count from last year), that is about 0.5 a month: one spot every two months.
- A lead third in line for Zone B therefore waits about six months for a *regular* spot — but may get short-notice visits sooner.
- Say that: "A permanent Tuesday spot may take a few months. In the meantime I text my list whenever someone cancels."

If the honest answer is six months, also give a referral. A lead told the truth and helped is a future client and a referrer; a lead strung along is a bad review.

## Should the waitlist cost anything?

Options, from lightest to heaviest:

- **Free, no card** — largest list, most dead entries.
- **Card on file, no charge** — a good default; filters to serious leads and makes short-notice booking one text. Have them accept your cancellation terms in writing before you ever charge it.
- **Refundable deposit applied to the first groom** — reasonable when the wait is long and the list is over about 20; check your state's rules on deposits and say plainly when it is refundable. See [deposit-for-new-clients](../grooming-booking-policies-at-first-contact/deposit-for-new-clients.md).

## Worked example

Zone B, Tuesday, 6 slots, 36 households, full. Waitlist: seven households.

- Friday review shows two Tuesday clients live in Zone D (15 minutes south of the cluster), adding about 50 drive minutes to each Tuesday they appear on.
- Offer both a Thursday (Zone D day). One accepts; one declines and is given notice and a referral.
- Both Tuesday spots go to the two best-fitting waitlisted households (a two-dog home at $230 and a 4-week Maltese at $105).
- Result: about 50 fewer drive minutes on affected Tuesdays — worth about $75 at $1.50 a van-minute — plus higher-value clients in the slots, and five still waiting. Five is under the six-household trigger; at six, add an alternating second day for Zone B.

## How a groomer makes money with this

1. Add a "zone" column to whatever list you keep now and re-sort it today.
2. Tag each lead regular-spot, short-notice or both, and get a card on file, with your terms accepted in writing.
3. Put the Friday 15-minute review in your calendar.
4. Act on the triggers: four waiting households open a pop-up day, run only when four are booked; six split a zone; a wait of more than three weeks for two months running, outside the rushes, means a price increase for new clients.
5. Use each permanent opening to improve the route, not just to refill it.
