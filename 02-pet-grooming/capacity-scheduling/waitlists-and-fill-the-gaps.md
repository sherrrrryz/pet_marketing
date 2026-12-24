---
title: Waitlists and Filling the Gaps
domain: pet-grooming
type: capacity-scheduling
angle: waitlists-and-fill-the-gaps
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [overbooking-and-buffer-rules.md, rebooking-cadence-and-standing-appointments.md, scripts-and-templates.md, metrics.md, ../no-shows-deposits/cost-of-no-shows-math.md, ../no-shows-deposits/reminder-cadence.md, ../software-booking-systems/category-overview-and-must-have-features.md, ../service-menu/nails-teeth-ears-express-services.md, ../seasonality/slow-season-tactics.md, ../../03-pet-marketing/]
sourcing: mixed
last_updated: 2026-12-24
---

# Waitlists and Filling the Gaps

An unsold slot is the most expensive thing in a grooming business: the rent, the insurance and any hourly groomer are already paid for. How often that happens in grooming is not known. The widely quoted 5% to 15% no-show range is a vendor's estimate, no data shown ([MoeGo, May 2026](https://www.moego.pet/blog/does-rebooking-reduce-no-shows-pet-grooming)), so count your own holes for a month. Preventing the hole is the job of [`../no-shows-deposits/`](../no-shows-deposits/policy-design.md). This file is about reselling it.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What a hole costs

| Holes per week (one groomer) | Sales lost at $75 | Sales lost per year (48 weeks) |
|---|---|---|
| 1 | $75 | $3,600 |
| 3 | $225 | $10,800 |
| 5 | $375 | $18,000 |

Arithmetic on an illustrative $75 ticket. **These are sales, not profit.** A 50% commission shop loses about $28 per empty slot, or $1,344 a year for one hole a week. An owner who grooms loses about $70, or $3,360. Filling even half of them is one of the cheapest revenue gains available, because the tool is a list and a text message.

## Three lists, not one

| List | Who is on it | Used when | Fill speed |
|---|---|---|---|
| **Waitlist** | Clients who wanted a specific date or range you could not give | A slot opens days ahead | Hours to a day |
| **Short-notice ("ASAP") list** | Existing clients who agreed in writing to opening texts. Flexible people: retirees, remote workers, people who live close | Same-day and next-day holes | Minutes |
| **Move-up list** | Clients already booked 2-6 weeks out who would rather come sooner and agreed in writing to opening texts | Any hole; moving them up re-opens a later slot you have more time to sell | Minutes to hours |

Most shops only keep the first. The second fills same-day cancellations; the third converts an unsellable hole today into a sellable hole next month.

## What to capture for each request

Good software captures these fields; MoeGo's grooming waitlist, for example, records pet and service, expected date and a valid-until date, preferred time, preferred staff and client type ([MoeGo help](https://help.moego.pet/en/articles/14011383-grooming-calendar-waitlist)). On paper or a spreadsheet, keep the same columns:

- **Any change in health, or any bite, since last time** (new client: hurt or ill now, bites, health, medicines, age, vaccines). Ask again before you confirm a slot. A hurt or ill pet goes to a vet, not onto the list
- Pet, breed, service and **units needed** (so you can match the hole's size; see [`time-standards-by-breed.md`](time-standards-by-breed.md))
- Earliest and latest acceptable date; days and times that work
- Preferred groomer, or "any"
- How much notice they need (same day / next day / 48 hours)
- For mobile: address or zone
- Date added and an expiry date, so the list does not fill with stale requests

## Matching rules

- **Match on size first.** A 3-unit hole cannot take a 4.5-unit doodle. Sort the list by units.
- **Salon: first come, first served** within those who fit. This is also the default order in MoeGo's salon waitlist ([same help page](https://help.moego.pet/en/articles/14011383-grooming-calendar-waitlist)).
- **Mobile: nearest first.** The same tool ranks mobile suggestions by shortest drive distance and time, and shows up to four recommended requests per open slot. A hole filled by a client 25 minutes off-route is not really filled ([`route-planning-for-mobile.md`](route-planning-for-mobile.md)).
- **Priority tiers (optional).** Members and standing clients get first offer; it is a tangible perk of [`../recurring-revenue-programs/`](../recurring-revenue-programs/membership-models.md).
- **New clients last for same-day holes.** They need intake time and their dog is an unknown; give them holes at least a day out.

## The 15-minute fill routine

When a cancellation arrives:

1. **Minute 0-2.** Mark the slot open; note its units and, for mobile, its location on the route.
2. **Minute 2-5.** Text the top three matches at once (written yes to opening texts only) from the short-notice list: first to reply gets it, once the owner has answered "any change in health, or any bite, since last time?" (script in [`scripts-and-templates.md`](scripts-and-templates.md)). Texting one at a time and waiting loses the slot.
3. **Minute 5-10.** No reply: text the move-up list for that groomer.
4. **Minute 10-15.** Still open: convert the slot. Options in order of value:
   - Two or three walk-in nail trims or face-feet-fanny tidies. Ask each owner about bites, health, age and vaccines first ([`../service-menu/nails-teeth-ears-express-services.md`](../service-menu/nails-teeth-ears-express-services.md)).
   - Offer an add-on upgrade to a dog already in the building (de-shed, teeth, conditioning treatment) with a phone call to its owner, or a text only if they gave written consent to marketing texts ([`../add-ons-upsells/check-in-upsell-scripts.md`](../add-ons-upsells/check-in-upsell-scripts.md)).
   - Pull forward tomorrow's first dog if the owner is flexible, which gives you a longer runway to sell tomorrow's slot.
   - Use it for the buffer you did not schedule: equipment maintenance, a training rep for the bather, client callbacks.
5. **Always.** Log the hole and whether it was filled ([`metrics.md`](metrics.md)).

A vendor of daycare and grooming software gives the same operational advice: add clients to the waitlist every time capacity is hit, turn on alerts for openings, and follow up fast when a spot opens ([Gingr](https://www.gingrapp.com/blog/how-gingrs-waitlist-feature-keeps-you-fully-booked)).

## Building the short-notice list

- Ask at every checkout and every "we're full" call: one question. If yes, have them tick a box agreeing to marketing texts (not pre-ticked), and keep the date.
- Tag the client record so the list can be pulled as a text group.
- Aim for 20 to 30 names per groomer; with fewer than 10 the same people get asked every week and stop answering (unsourced estimate).
- Do not discount by default. The offer is speed, not price. A last-minute opening is a favour to a client who has been waiting, and most will take it at full price. Reserve incentives for genuinely slow weeks ([`../seasonality/slow-season-tactics.md`](../seasonality/slow-season-tactics.md)).
- **Treat opening texts as marketing.** Get written consent first, name your business, and add "Reply STOP to opt out". A spoken yes is not enough. In the US each wrong text can cost $500 to $1,500 ([47 USC 227](https://www.law.cornell.edu/uscode/text/47/227)). Follow our [texting rules](../../03-pet-marketing/marketing-compliance-and-legal/sms-tcpa.md); Canada has its own law, CASL. In Canada, each marketing message also needs your mailing address and a phone, email or web address ([CASL](../../01-marketing/legal-compliance/canada-casl.md)).

## The public "we're booked" problem

Telling callers "we're booked for five weeks" and hanging up throws away demand. Instead:

1. Ask the health and bite questions first. Hurt or ill: a vet now, not a date. Otherwise book the first real opening anyway.
2. Add them to the waitlist with their date range.
3. Offer the short-notice list.
4. If they are a new client and you are over 85% utilised with 4+ weeks out, that is a pricing signal, not a scheduling problem ([`../pricing/price-increase-playbook.md`](../pricing/price-increase-playbook.md)).

A long waitlist is also evidence for a hiring or bather decision ([`assistant-bather-leverage.md`](assistant-bather-leverage.md)). Report its length monthly.

## Software vs paper

MoeGo and Gingr both document a waitlist function (vendor pages linked above); other platforms may too. Features and plan limits change, so confirm before buying ([`../software-booking-systems/vendor-comparison.md`](../software-booking-systems/vendor-comparison.md)). The software's advantage is automatic matching and one-tap texting. A solo groomer with 30 names can run this from a phone contact group and a notes file. What matters is that the first text goes out within five minutes of the cancellation.

## Targets

| Measure | Target | Basis |
|---|---|---|
| Same-day holes refilled | 50%+ | Unsourced estimate |
| Holes with 24h+ notice refilled | 80%+ | Unsourced estimate |
| Time from cancellation to first outreach | under 5 minutes | Operating rule |
| Short-notice list size | 20-30 per groomer | Unsourced estimate |

## How a groomer makes money with this

1. Start the short-notice list today: ask the next 20 clients at checkout.
2. Add a units column to your waitlist so holes and requests can be matched by size.
3. Print the 15-minute fill routine and tape it by the phone; whoever takes the cancellation runs it.
4. Keep a standing menu of 15-minute services (nails, tidy, teeth) to drop into any hole that cannot be resold.
5. Count holes and fills weekly. At $75 a dog, recovering two a week is about $7,200 a year in sales per groomer. A 50% commission shop keeps about $2,700 of it.
