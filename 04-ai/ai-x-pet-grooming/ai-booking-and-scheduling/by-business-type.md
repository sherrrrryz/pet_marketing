---
title: Booking and scheduling AI by business type — salon, mobile, home-based, multi-location
domain: ai
type: ai-booking-and-scheduling
angle: by-business-type
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, playbook.md, capacity-math.md, revenue-impact.md, tools-and-vendors.md, smart-online-booking.md, waitlist-and-gap-filling.md, groomer-dog-matching.md, ../mobile-route-optimization/_overview.md, ../ai-multi-location-and-franchise-ops/_overview.md, ../grooming-software-ai-features/selection-guide-by-business-type.md, ../../adoption-roadmap/roadmap-by-business-type.md, ../../../02-pet-grooming/capacity-scheduling/capacity-by-business-type.md, ../../../02-pet-grooming/licensing-regulation/zoning-and-home-occupation.md]
sourcing: mixed
last_updated: 2026-12-24
---

# By business type

The same five layers apply everywhere (durations, rules, assignment, slack, refill — see [fundamentals.md](fundamentals.md)), but the scarce resource differs, and so does the order of work.

| | Independent salon | Mobile / house-call | Home-based solo | Multi-location |
|---|---|---|---|---|
| Scarce resource | Groomer table minutes; tub and dryers at peaks | Minutes per stop including driving | The owner's own hands and energy | Consistency and management attention |
| Biggest scheduling leak | Flat-length slots; unfilled cancellations | Zig-zag routes; gaps in wrong zones | Under-priced long dogs; phone time | Each location's own durations and rules; idle capacity in one shop while another is full |
| First fix | Duration table | Zone days + arrival windows | Acceptance rules + request-mode booking | One standard service menu and duration table |
| Typical ticket assumed here | $65-$95 | $90-$140 | $60-$90 | $65-$95 |

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Independent salon (2-6 groomers, bathers, front desk)

**Priorities, in order**
1. Duration table with per-staff adjustments ([appointment-duration-estimation.md](appointment-duration-estimation.md)).
2. Skills matrix and hard limits in the booking page ([groomer-dog-matching.md](groomer-dog-matching.md)).
3. Drop-off waves capped by size or minutes; two Flex blocks per groomer ([overbooking-and-buffers.md](overbooking-and-buffers.md)).
4. Standby list plus software waitlist, texting only clients who agreed to marketing texts ([waitlist-and-gap-filling.md](waitlist-and-gap-filling.md)).
5. Google Book button, once the form asks about bites, health, age and vaccines ([booking-from-google-and-ai-assistants.md](booking-from-google-and-ai-assistants.md)).

**Settings that matter:** Book By Slots for regular drop-off waves with pets-per-slot caps and size limits; exact times for seniors, puppies and reactive dogs; client staff selection on for requested groomers, auto-assign for everyone else.

**Tooling:** a grooming-native system on a tier with waitlist and Reserve with Google (MoeGo Growth at $149/month per location as of Dec 2026, [MoeGo pricing](https://www.moego.pet/pricing?companyType=1)) or your current system plus a $20/month assistant for analysis.

**Watch:** commission fairness when you start routing by speed; bather as the hidden bottleneck.

**Dollar picture (only if you are booked ahead):** 3 groomers x 0.5 extra dogs a day x 250 days = 375 dogs, $30,000 a year revenue at $80. At 50% commission and 7% supplies and card fees the shop keeps $34.40 a dog, about $12,900 ([revenue-impact.md](revenue-impact.md)).

## Mobile / house-call

**Priorities, in order**
1. Zone days and route order — the dominant lever; covered in [mobile-route-optimization](../mobile-route-optimization/_overview.md). Do this before anything here.
2. Duration table including setup and handoff minutes per stop.
3. Booking rules: firm weight cap (no second person in a van), behavior question required, service area enforced, arrival windows rather than exact times.
4. Standby list by zone; never fill a gap outside the day's zone unless the ticket covers the drive.
5. Recurring pre-booked appointments as the backbone; online booking only into the right zone day.

**Settings that matter:** Book By Time; arrival windows; zone-to-day assignment (MoeGo describes assigning areas to days and tying shifts to service areas on its [scheduling page](https://moego.pet/scheduling)); lead time of at least one day so routes can be fixed the evening before.

**Tooling:** MoeGo mobile plans are $49 (Basic), $99 per van (Growth, adds route optimization and waitlist) and $159 per van (Ultimate) as of Dec 2026 ([MoeGo pricing](https://www.moego.pet/pricing)).

**Google:** the featured Book button requires a displayed address under MoeGo's stated requirements; if you hide your address as a service-area business, use the plain booking link.

**Never overbook.** Nobody can absorb the overflow.

**Dollar picture:** a fifth stop on two more days a week, 92 a year, at $115 = $10,580 revenue, about $9,300 after fuel, supplies and card fees and before paying yourself ([revenue-impact.md](revenue-impact.md)). See [capacity-math.md](capacity-math.md) for the minutes.

## Home-based solo groomer

**Priorities, in order**
1. Acceptance rules: decide weight, breed, behavior and coat-condition limits and put them on the booking page. Alone, never lift over 30 lb: use a ramp, steps or a lift table, or decline the visit. A dog you should not have taken can cost you two you could have.
2. Request-mode booking for new clients; instant booking for regulars. You are the front desk; let the page do the interview.
3. Per-dog durations in the pet note; you know your regulars, so write the number down and book to it.
4. Revenue per minute table and a minimum price per hour of your time ([capacity-math.md](capacity-math.md)).
5. A short standby list (5-8 clients nearby) for cancellations.
6. Google booking link, once the form asks about bites, health, age and vaccines (not the featured button if your home address is hidden).

**Settings that matter:** one dog at a time (Book By Time), generous lead time, limited start times (e.g. 8:30, 10:30, 1:00, 3:00) rather than every 15 minutes, a hard daily cap on large dogs.

**Tooling:** the cheapest tier that holds multiple service durations and intake questions — a grooming-native basic plan or a general scheduler. Square Appointments has a free plan; its waitlist needs Plus ([Square help](https://squareup.com/help/us/en/article/7923)). The $20 assistant does the analysis.

**Local rules:** home-based businesses are subject to zoning, home-occupation permits and sometimes limits on client visits per day; these are city and county rules (see [zoning and home occupation](../../../02-pet-grooming/licensing-regulation/zoning-and-home-occupation.md)). Check locally before raising daily volume. Not legal advice.

**Dollar picture:** capacity is 3-4 dogs a day, so the gain is in mix and price, not count. Replacing one $75, 135-minute dog a week with two $50 baths, or pricing it at $110, adds $25-$35 a week, or $1,200-$1,700 over 48 weeks. Booking rules may also remove about half an hour a day of phone and text time. That is rest, not income, unless you sell something in it.

## Multi-location and franchise

**Priorities, in order**
1. **One service menu and one duration table** across locations, with a local speed adjustment. Without this you cannot compare locations or move demand between them.
2. **Central rules, local staff settings.** Booking limits, intake questions and vaccine policy are set once; skills matrices are per shop.
3. **Cross-location availability.** When a shop is full, the booking page or the call handler should offer the nearest shop's opening. MoeGo's site summary mentions calendars auto-syncing across locations ([moego.pet/llms.txt](https://moego.pet/llms.txt)); whether online booking proactively offers another location is not verified — test it.
4. **Benchmark monthly:** utilization, revenue per groomer hour, fill rate, late-day share by location ([metrics.md](metrics.md)). The spread between best and worst location is your improvement plan. Benchmarking methods are in [ai-multi-location-and-franchise-ops](../ai-multi-location-and-franchise-ops/_overview.md).
5. **Google at scale:** one Business Profile per location, each with its own Book button, once the form asks about bites, health, age and vaccines; check that each location's address and phone match exactly, since that is the first thing to check when the button does not appear.
6. **A named owner for scheduling rules** so local managers cannot quietly lengthen every slot.

**Tooling:** MoeGo Enterprise is by quote; Gingr publishes per-location prices ([pricing file](../grooming-software-ai-features/pricing-and-ai-add-on-costs.md)). Ask for exportable timestamps and an API or scheduled export so analysis can run centrally ([data and integrations](../../data-and-integrations/_overview.md)).

**Dollar picture:** 8 locations x 4 groomers x 0.25 extra dogs a day x 250 days = 2,000 dogs: $160,000 a year revenue, of which the group keeps about $68,800 before the manager time to run it. It applies only to shops that are booked ahead.

## By stage

- **Launch / filling the book:** scheduling optimization is premature. Set honest durations, simple rules and the Google link; put your time into acquisition and rebooking.
- **Mostly full (booked 1-2 weeks out):** this folder is your priority; every recovered slot sells.
- **Full and turning people away:** raise prices first ([ai-dynamic-pricing-and-quoting](../ai-dynamic-pricing-and-quoting/_overview.md)), then use capacity math to decide between a bather, a groomer or a second van ([ai-business-planning-and-finance](../ai-business-planning-and-finance/_overview.md)).

## How a groomer makes money with this

- **Salon:** build the duration table and skills matrix; plan on half an extra dog per groomer per day.
- **Mobile:** fix zones first, then cap weight, use arrival windows and fill gaps only in-zone; target a reliable fifth stop.
- **Home-based:** write acceptance rules, move new clients to request mode and price by the minute; target half an hour a day of admin returned and no under-priced marathon dogs.
- **Multi-location:** standardize the menu and durations, benchmark locations monthly and close the gap between your best and worst shop.
- **All:** match the effort to your stage — if you are not yet full, sell first and optimize later.
