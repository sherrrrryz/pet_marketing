---
title: Standing appointments — recurring slots, rules and the book they build
domain: pet-grooming
type: recurring-revenue-programs
angle: standing-appointments
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [./prebooking-system.md, ./pricing-the-frequency-discount.md, ./scripts-and-templates.md, ./programs-by-business-type.md, ../capacity-scheduling/, ../no-shows-deposits/policy-design.md, ../mobile-grooming-operations/, ../client-policies-forms/service-agreement-template.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Standing appointments

A standing appointment is a recurring slot owned by one client: same weekday, same time, fixed interval, booked for the year (or rolling 6-12 months) without a conversation each visit. It is prebooking made permanent. It needs no billing engine and takes no money in advance, so it carries none of the prepaid-law issues covered in [billing-and-breakage](./billing-and-breakage.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What trade sources say

- Groomer to Groomer's pre-booking article notes that some shops put clients on standing appointments every 2 to 4 weeks and that the trade is split on rewarding them: some discount, others never discount and give a perk instead, such as a free spa add-on or upgraded bows ([Kathy Hosler, Groomer to Groomer, 2015](https://www.groomertogroomer.com/pre-booking/)).
- Paragon School of Pet Grooming material describes six weeks as probably the most common rebook interval, with four weeks as the ideal ([Paragon](https://paragonpetschool.com/?p=63965); search excerpt, page not opened).
- Scheduling guidance for groomers recommends recurring slots for loyal clients because they remove the rebooking conversation entirely ([Franpos](https://franpos.com/grooming-appointment-scheduling-best-practices)).
- Software supports it natively: MoeGo's repeat appointments pull their interval from the client's saved grooming frequency ([MoeGo help](https://help.moego.pet/en/articles/12833982-client-grooming-frequency)).

## What a standing client is worth

| Interval | Visits/yr | At $75 | At $95 | At $120 (mobile) |
|---|---|---|---|---|
| Weekly bath | 52 | $3,900 | n/a | n/a |
| 2 weeks | 26 | $1,950 | $2,470 | $3,120 |
| 4 weeks | 13 | $975 | $1,235 | $1,560 |
| 6 weeks | 8.7 | $650 | $823 | $1,040 |
| 8 weeks | 6.5 | $488 | $618 | $780 |

A solo groomer doing 6 dogs a day, 5 days a week, 48 weeks has 1,440 slots a year. Filled entirely by 6-week standing clients that is 1,440 / 8.7 = about 166 dogs. Filled by 4-week clients it is 111 dogs. That is the whole business: a solo groomer does not need a thousand customers, they need roughly 110-170 of the right ones on a schedule (arithmetic; the 6-dogs-a-day input is an unsourced estimate, see [`../capacity-scheduling/`](../capacity-scheduling/)).

The dollar columns are revenue. A shop paying 50% commission keeps roughly 42 cents of each dollar after product and card fees ([metrics](./metrics-ltv-and-rebook-rate.md)).

## Design decisions

### 1. Who qualifies
Offer standing slots to clients who have completed at least two on-time visits, have a card on file, and whose dog you want to keep. Do not offer them at the first visit to an unknown dog.

### 2. Interval options
Keep to 2, 4, 6 and 8 weeks. Odd intervals (5, 7) break the "same weekday" pattern only if you count in months; counted in weeks they are fine, but four options are easier for staff. Twelve-week "standing" slots are just prebooks: too far apart to hold a preferred time against.

### 3. Slot architecture
Standing clients take the prime inventory first. Decide deliberately which slots are for sale:

| Slot type | Share of week (starting point, unsourced estimate) | Notes |
|---|---|---|
| Standing 4-week or shorter | Up to 50% | First pick of Saturdays and early drop-offs |
| Standing 6-8 week | 20-25% | Assigned weekdays first, Saturdays only if available |
| Prebooked non-standing | 10-15% | |
| Held for new clients and squeeze-ins | 10-15% | Released 7 days out |

If Saturdays are oversubscribed, make Saturday standing slots conditional on a 4-week interval. This is a frequency incentive that costs nothing.

### 4. Reward: perk, price lock or discount
Options in ascending cost:

1. **Priority only.** Guaranteed slot, first call on holiday weeks. Try this first when you are full.
2. **Price lock.** Standing clients get price increases 60-90 days after everyone else, or once a year on a fixed date.
3. **Perk.** A low-cost add-on (teeth brushing, nail grind, paw balm) with a real cost of $1-3 in product and 3-5 minutes (unsourced estimate; see [`../add-ons-upsells/add-on-catalog-with-margins.md`](../add-ons-upsells/add-on-catalog-with-margins.md)).
4. **Maintenance rate.** A lower price for a shorter interval, justified by the shorter groom. Do the math in [pricing-the-frequency-discount](./pricing-the-frequency-discount.md) before offering one.

### 5. Rules (put them in writing)
- **Notice to move:** the same window as your general cancellation policy, 24 or 48 hours ([`../no-shows-deposits/policy-design.md`](../no-shows-deposits/policy-design.md)).
- **Moves per year:** a standing slot is not a flexible booking. Allow two or three reschedules a year (house rule, set your own); beyond that the client reverts to ordinary booking.
- **Health check before every visit:** ask about any change in health, or any bite, since last time, and check that vaccines are current. A sick or hurt pet goes to the vet, with no fee. Offer a new date only once the vet agrees. It does not count as a miss.
- **Missed-visit fee:** only if agreed in writing. First miss waived, then 50% of the groom, after a person has checked. Not in Quebec.
- **Forfeit:** two no-shows or late cancels in 12 months and the standing slot is released.
- **Holidays and closures:** you move the appointment and tell the client; they do not lose the slot.
- **Price:** the price in force on the day applies. A standing appointment is a reservation, not a price contract.
- **Condition clause:** the maintenance rate (if any) applies only when the dog arrives within the interval and in maintainable condition; otherwise the standard rate and any matting fee apply.

### 6. Booking horizon
Book the calendar year, or a rolling six months. Send each new batch of dates and get a yes: never charge a missed-visit fee on a date the client did not accept. Rolling is safer for staff changes; annual is better for the client and for selling the business (a book of standing appointments is evidence of recurring revenue: see [`../buying-selling-valuation/what-drives-value.md`](../buying-selling-valuation/what-drives-value.md)).

## Converting the existing book

1. Pull every client with three or more visits in the last 12 months.
2. Rank by visits, then by on-time record.
3. Offer the top third a standing slot in person at their next pickup, with a deadline: "I'm setting next year's standing schedule this month. Any change in his health, or any bite, since last time?"
4. In week four, open remaining prime slots to the next third.
5. Publish (internally) the number of standing slots left on Saturdays. Scarcity is real; say so.

A realistic first-year goal for a shop that has never done this: 30-40% of weekly capacity on standing appointments within six months (unsourced estimate).

## Failure modes specific to standing appointments

- **The frozen book.** At 90%+ standing, there is no room for new clients and no way to fire anyone gracefully. Keep the new-client holdback.
- **Underpriced legacy slots.** Standing clients are the ones most likely to be on old prices. Standing status is not an exemption from increases.
- **Groomer dependency.** If every standing client belongs to one groomer and that groomer leaves, the recurring revenue leaves too. See [`../hiring-training-retention/`](../hiring-training-retention/) on client ownership.
- **Standing no-shows.** A client who forgets a slot booked eleven months ago is predictable. Reminders plus card on file are not optional.

## How a groomer makes money with this

- List your top third of clients by visit count and offer each a standing slot at the next pickup, with a deadline.
- Reserve Saturdays and first-drop-off slots for 4-week standing clients; use the scarce slot, not a discount, as the incentive.
- Write the rules above (notice, moves, health check, missed visits, forfeit, price in force, condition) and get them signed.
- Book the full fourth quarter for standing clients in September.
- Track the share of weekly capacity on standing appointments; push it toward 50-75% and stop before the book freezes.
