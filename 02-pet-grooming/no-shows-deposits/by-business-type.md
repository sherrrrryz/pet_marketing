---
title: No-show policy by business type — salon, mobile, home-based, multi-location
domain: pet-grooming
type: no-shows-deposits
angle: by-business-type
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./policy-design.md, ./late-pickups-and-late-arrivals.md, ./cost-of-no-shows-math.md, ../mobile-grooming-operations/territory-and-route-density.md, ../home-based-grooming/capacity-limits-and-growth-path.md, ../scaling-multi-location/centralization.md, ../capacity-scheduling/capacity-by-business-type.md, ../business-models/model-comparison-matrix.md]
sourcing: mixed
last_updated: 2026-12-24
---

# No-show policy by business type

The same miss costs different amounts in different models, and the tools available differ. Use this file to pick settings; the reasoning behind each dial is in `./policy-design.md`. **In Quebec, skip every fixed or percentage fee and forfeited deposit below** ([Quebec](../canada-specifics/quebec.md)). In California, get advice on percentage fees first. Everywhere, charge only clients who agreed in writing.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Side-by-side settings

| Dial | Storefront salon | Mobile van / house-call | Home-based solo | Multi-location / franchise |
|---|---|---|---|---|
| Cost of one miss | About 44% of the ticket for the owner on a 50% commission; half for the groomer | Whole ticket + drive + route hole | Whole ticket | As salon, multiplied; plus brand inconsistency |
| Can it be refilled same day? | Sometimes (walk-in nails, waitlist) | Rarely | Rarely | Sometimes; call centre helps |
| Notice window | 24 h (48 h Saturdays/long grooms) | 48 h | 24-48 h | 24 h, uniform |
| Late-cancel fee | 50% | 50% | 50% | 50% or flat by size tier |
| No-show fee | 50% | 50% default; up to 100% is published but riskier | 50% | Same as late cancel, automated |
| Security | Card on file; deposit for new clients | Card on file + pre-auth or deposit for all | Deposit for new; card on file for regulars | Card on file mandatory in booking flow |
| Forgiveness | One pass / 12 months | One pass, at owner's discretion | One pass | One pass, system-tracked |
| Late issues | Late pickup | Nobody home / dog not ready | Early arrivals, late pickup in a residence | Late pickup; cross-location flags |

## Storefront salon

- **Biggest lever:** card on file at the front desk and online. The salon has the staff to make reminder calls and work a waitlist, so early cancels are recoverable.
- **Commission angle:** the groomer bears half the loss. Pay the groomer their split of collected fees. Commission must still reach the local minimum wage for all hours worked, checked each workweek, so a day of no-shows can leave you owing a top-up. Beyond that, consider a small guaranteed minimum for a day with two or more no-shows so good groomers do not leave over other people's missed appointments (`../staffing-compensation/pay-plan-design-playbook.md`).
- **Fill tactics:** keep a same-day list (nail trims, bath-only regulars who live close) and text it the moment a slot opens. Ask about any change in health, or any bite, since last time, before you confirm. These texts are marketing: send them only to clients who gave written marketing consent, with your business name and "Reply STOP to opt out" (`../capacity-scheduling/waitlists-and-fill-the-gaps.md`).
- **Walk-in services** (nails, face trims) partly absorb gaps; they are a hedge, not a substitute for the policy.
- **Illustration:** a 3-groomer salon at about 15 appointments a day and a $93 ticket is modelled by one vendor as losing about 18 appointments and $1,600-$1,700 a month ([MoeGo, 2026](https://www.moego.pet/blog/reduce-no-shows-pet-grooming)).

## Mobile van and house-call

- **Why stricter:** the slot includes travel, the route is sequenced by geography, and there is no lobby to pull a replacement from. A vendor profile of a 4-van fleet at a $159 average ticket estimates about 22 lost appointments and $3,400-$3,500 a month ([MoeGo, 2026](https://www.moego.pet/blog/reduce-no-shows-pet-grooming)).
- **Fees seen:** a multi-city mobile brand makes cancellations inside 24 hours subject to a charge of up to 100% ([Barkbus](https://www.barkbus.com/grooming-policy)); a mobile groomer quoted in trade press requires full payment without 24 hours' notice, gives one pass and waives for true emergencies ([Groomer to Groomer, 2018](https://www.groomertogroomer.com/no-more-no-shows/)). FindLaw warns that a fee generally cannot be as much as the full price ([FindLaw](https://www.findlaw.com/consumer/consumer-transactions/can-businesses-charge-appointment-deposits-and-cancellation-fees.html)). Start at 50%, or take local advice before going higher.
- **Use pre-authorization** where the software offers it: a hold on the full ticket the day before confirms the card works before you drive. After a miss, take only the agreed 50% and release the rest ([MoeGo help](http://help.moego.pet/en/articles/13779228-online-booking-payment-settings)).
- **Arrival protocol:** "on my way" text with ETA, 10-minute wait, two calls, timestamped photo (`./late-pickups-and-late-arrivals.md`).
- **Route defence:** when a stop cancels with notice, offer the freed time to the nearest client on the waitlist in that zone, not the first on the list. Ask about any change in health, or any bite, since last time, before you confirm (new pet: hurt or ill now, bites, health, medicines, age, vaccines) (`../capacity-scheduling/route-planning-for-mobile.md`).
- **Weather and breakdowns** are *your* cancellations: no fee, proactive rebooking, and priority on the next route day.
- **Worked example:** one van, 1,200 stops a year at $125 (the [van P&L](../unit-economics/mobile-van-pnl-model.md) assumption). Each point of misses is 12 stops, or $1,500. Cutting 8% to 3% recovers 60 stops = **$7,500** plus fuel and time; cutting 5% to 3% recovers $3,000.

## Home-based solo

- **Why it matters most here:** with 4 to 6 dogs a day, one miss is 17-25% of the day's income, and there is no receptionist to chase.
- **The social problem:** clients are often neighbours and friends who treat the appointment as casual. Fix it with structure, not confrontation — online booking with a required card and checkbox does the awkward part for you. The form must ask about hurt or ill now, bites, health, medicines, age and vaccines, and hold the booking for you when an answer worries you. One groomer profiled in trade press sends all new clients, and any regular who misses, through online booking where they must accept a 50% fee ([Groomer to Groomer, 2018](https://www.groomertogroomer.com/no-more-no-shows/)).
- **Deposits for new clients** double as a filter for price-shoppers.
- **Late pickup** matters more in a house: you may have 2 to 4 crates and zoning limits on how many animals can be on the premises at once (`../home-based-grooming/zoning-hoa-and-permits.md`). State a pickup window and a per-minute fee after your closing time.
- **No lobby, no walk-ins:** your only refill tool is a text list of flexible regulars. Build it deliberately — ask every retired or work-from-home client if they want "short-notice openings", and get a signed or ticked consent to marketing texts before you send any.
- **Worked example:** 1,440 slots at $85; 10% to 3% = **$8,568 a year**; 6% to 3% = $3,672 (`./cost-of-no-shows-math.md`).

## Multi-location and franchise

- **Uniform policy, local discretion only on waivers.** Clients who visit two locations must meet the same rule; managers may waive only under the written emergency/one-pass rule, and every waiver is logged.
- **Automate the charge, after a person checks.** At scale, manual fees are not charged. But an unchecked auto-charge also hits emergencies, owners whose pet has died, first misses, your own mistakes, open injury claims and Quebec clients. Have a manager clear each one and message the client first. Then use auto-charge where the platform supports it (Booksy offers automatic processing of cancellation fees — [Booksy](https://biz.booksy.com/en-us/features/no-show-protection)), or a daily manager task list of yesterday's no-shows.
- **Central reminder and confirmation desk.** Unconfirmed appointments at 24 hours get a call from a central team; released slots are offered across nearby locations (`../scaling-multi-location/centralization.md`).
- **Cross-location flags** so a client released at one site cannot book at another.
- **Report by location and by groomer.** A location at 9% beside one at 4% is a management problem, not a client problem. A vendor profile of a 6-groomer, multi-location business at 30 appointments a day estimates about 47 lost appointments and $4,500+ a month ([MoeGo, 2026](https://www.moego.pet/blog/reduce-no-shows-pet-grooming)).
- **Membership models** change the mechanics: a member who misses has already paid, so the issue becomes unused visits and churn, not lost revenue. Do not take the whole visit for a miss: waive the first, then at most 50%, and credit the rest. In Quebec, take nothing (`../recurring-revenue-programs/billing-and-breakage.md`).
- **Franchisees:** check the franchise operations manual before changing fees; the franchisor may dictate the policy.

## Special cases across all types

| Case | Suggested rule |
|---|---|
| Holiday weeks (two weeks before Christmas, week before Easter/Thanksgiving) | Deposit or prepay for everyone; 48-hour window; announce in November |
| First-time clients | Deposit equal to the fee |
| Long or specialty slots (hand-strip, giant breeds, de-matting, cats) | Deposit of 50%; 48-hour window (not forfeitable in Quebec) |
| Multi-pet households | Fee applies per pet booked; a mobile stop with 3 dogs is half a day |
| Standing appointments | One pass a year; second miss ends the standing slot (`../recurring-revenue-programs/standing-appointments.md`) |
| Low-income or highly competitive markets | Some groomers feel they cannot charge at all ([Groomer to Groomer, 2018](https://www.groomertogroomer.com/no-more-no-shows/)); use a small free add-on for clients who keep their appointments, plus prepay for offenders. Count a cancellation for illness as kept. A free twelfth groom is about 8% off: only for an owner who grooms and has empty slots, never where groomers earn commission |

## US and Canada

The operating settings above work in both countries. Except in Quebec: there, drop the fixed or percentage fee and the forfeited deposit, and rely on reminders and a waitlist ([Quebec](../canada-specifics/quebec.md)). California needs extra care with percentage fees (`./chargebacks-and-legal-limits.md`). Canadian shops should quote fees in CAD and confirm GST/HST treatment of forfeited deposits with an accountant.

## How a groomer makes money with this

- Find your column in the table and set the dials accordingly; do not copy a salon's lenient policy onto a van.
- Mobile: use a 50% fee with pre-auth and a documented arrival protocol — cutting misses from 8% to 3% is worth about $7,500 a van per year in sales in the example above, if the saved stops are really groomed. A hired groomer's pay comes out of that.
- Home-based: let online booking enforce the card and checkbox so you never have the conversation with a neighbour.
- Salon: share fees with groomers and build a same-day fill list of 20 flexible clients.
- Multi-location: automate charging after a manager's check, centralise confirmation calls, and publish the no-show rate by location every month.
