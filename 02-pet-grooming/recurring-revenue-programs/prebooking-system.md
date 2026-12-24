---
title: Prebooking at checkout — the system, the numbers, the calendar rules
domain: pet-grooming
type: recurring-revenue-programs
angle: prebooking-system
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [./standing-appointments.md, ./maintenance-schedule-by-coat.md, ./scripts-and-templates.md, ./metrics-ltv-and-rebook-rate.md, ../capacity-scheduling/, ../no-shows-deposits/reminder-cadence.md, ../customer-service-experience/pickup-and-report-card.md, ../software-booking-systems/]
sourcing: mixed
last_updated: 2026-12-24
---

# Prebooking at checkout

Prebooking means the next appointment is on the calendar before the dog leaves the building (or the van pulls away). It is the cheapest recurring-revenue program there is: no discount, no billing system, little legal exposure (follow the texting and card rules below). Everything else in this folder (standing appointments, memberships, packages) is a way of making the prebook automatic.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Why it is worth the 30 seconds

Dogs that are professionally groomed go about four times a year, from 3.2 in the lowest-income households to 4.6 in the highest (APPA 2020 survey data, reported in [Frontiers in Veterinary Science, 2022](https://www.frontiersin.org/journals/veterinary-science/articles/10.3389/fvets.2022.827348/pdf)). A haircut breed on a six-week cycle should come 8.7 times. Part of the gap is dogs that do not need a haircut, and part is owners who meant to call and did not; no source splits the two.

| Interval the client actually keeps | Visits per year | Revenue at $85 ticket |
|---|---|---|
| "When he looks shaggy" (about 13 weeks, the national average) | 4.0 | $340 |
| 8 weeks | 6.5 | $553 |
| 6 weeks | 8.7 | $737 |
| 4 weeks | 13.0 | $1,105 |

Moving one client from drifting at 13 weeks to a booked 6 weeks adds about $397 of revenue a year at the same price. An owner-groomer keeps most of it; a shop paying 50% commission keeps about $167 after product and card fees (42%, as in [metrics](./metrics-ltv-and-rebook-rate.md)).

## Benchmarks: what a good prebook rate looks like

There is no audited grooming-industry benchmark. What exists:

- Vendor guidance for groomers puts a realistic checkout rebook rate at 60-70%, with 60% as the floor target ([Franpos, grooming scheduling guide](https://franpos.com/grooming-appointment-scheduling-best-practices)). The same range appears in an unattributed retention table from [Dojo Business](https://dojobusiness.com/blogs/news/pet-grooming-salon-customer-retention), which also says automated reminders recover another 15-20% of the clients who did not book at the counter. Neither cites primary data; treat as practitioner targets.
- In human hair and beauty, Zenoti's 2025 data put top-earning salons at about 30% of clients rebooked within 24 hours versus about 10% for the average salon ([Zenoti benchmark report](https://www.zenoti.com/en-uk/thecheckin/beauty-wellness-industry-statistics-2025); not grooming). Zenoti credits the gap to prompts built into the checkout workflow rather than individual staff behaviour.
- Booking discipline shows up in utilization: Franpos describes salons with consistent booking practices running 80-90% booked versus 55-70% for ad hoc phone booking ([same guide](https://franpos.com/grooming-appointment-scheduling-best-practices)).
- No-shows: MoeGo says typical grooming no-show rates run 5-15% and that under 5% indicates strong rebooking ([MoeGo](https://www.moego.pet/blog/does-rebooking-reduce-no-shows-pet-grooming)). That is a vendor's estimate with no data shown; no published grooming no-show rate exists, so measure yours. It also tells groomers to track the checkout rebook percentage.

Working targets (unsourced estimate, based on the above): under 40% is a leak; 60% is competent; 75%+ on haircut breeds is where a full book lives.

## The six parts of a prebooking system

1. **A recommended interval on every pet record.** Set at the first visit from coat type (see [maintenance-schedule-by-coat](./maintenance-schedule-by-coat.md)). Software can store it: MoeGo, for example, keeps a per-client grooming frequency, computes the expected next date as last visit plus frequency, and suppresses the rebook reminder if a future appointment already exists ([MoeGo help](https://help.moego.pet/en/articles/12833982-client-grooming-frequency)).
2. **A calendar open far enough.** If the book only opens four weeks ahead, a six-week client cannot be prebooked at all. Open at least 12 weeks so a six-week client can take the next two visits ([Franpos](https://franpos.com/grooming-appointment-scheduling-best-practices)); open the holiday weeks by September ([Groomer to Groomer, Kathy Hosler, 2015](https://www.groomertogroomer.com/pre-booking/)).
3. **An assumptive ask by a named person.** Whoever takes payment owns the ask. The ask offers a date, not a question about whether: see [scripts-and-templates](./scripts-and-templates.md).
4. **A physical or digital takeaway.** Date on the invoice, on the report card, or on an appointment card ([Groomer to Groomer](https://www.groomertogroomer.com/pre-booking/)); plus the automated confirmation text.
5. **A health question and a reminder cadence.** Before every visit ask: any change in health, or any bite, since last time? Check that vaccines are still current. A sick or hurt pet goes to the vet, with no fee; offer a new date only once the vet agrees. Reminders make sure a booking made six weeks ago still shows up: detail in [`../no-shows-deposits/reminder-cadence.md`](../no-shows-deposits/reminder-cadence.md).
6. **A catch net for the "I'll call you" clients.** Phone them, or text only those who agreed in writing to marketing texts, with a STOP line: an invitation to book can count as marketing. A rebook reminder on the expected date, then a second touch two weeks later, then the lapsed list (see [metrics](./metrics-ltv-and-rebook-rate.md)).

## Calendar rules that stop prebooking from hurting you

Prebooking fills the book weeks out, which is the point, but it creates three problems to design around.

| Problem | Rule |
|---|---|
| New clients cannot get in for 5 weeks and go elsewhere | Hold back 10-15% of slots (unsourced estimate) as "new client / short notice" until 7 days out, then release. Raise prices once new clients wait four weeks |
| Prebooked clients forget and no-show | Card on file plus reminders; repeat no-shows lose prebooking privileges ([`../no-shows-deposits/`](../no-shows-deposits/)) |
| A price increase lands on appointments booked at the old price | State in policy that the price at the time of service applies; announce increases 30-60 days ahead ([`../pricing/price-increase-playbook.md`](../pricing/price-increase-playbook.md)) |
| Groomer leaves or goes on holiday | Book to the business, note the preferred groomer; never promise a named groomer in writing |
| December is fully prebooked by loyal 8-weekers, 4-weekers squeezed | Book the whole fourth quarter for standing clients in September |

## Who does not get prebooked

Prebooking every client is not the goal. Do not prebook (or prebook only with a deposit): dogs you intend to refer out, clients with two no-shows, clients who dispute matting fees every time, and aggressive dogs that need a specific handler and time slot you have not agreed. A full book of the wrong clients is worse than gaps.

## Mobile and home-based notes

- **Mobile:** prebooking is also route design. Prebook into the day of the week you serve that neighbourhood, so every rebook tightens the route instead of scattering it ([`../capacity-scheduling/`](../capacity-scheduling/) route planning). Once the van is full, a prebook-only book is a reasonable rule.
- **Home-based solo:** the groomer is the front desk. Do the ask at drop-off, not pickup, when hands are free and the client is not wrangling a clean dog: "Any change in his health, or any bite, since last time? No? Shall I put him down for the 14th at 9 again?" Book it only on a yes. Silence is not a booking, and you cannot fairly charge a no-show fee on a date the client never accepted.

## How a groomer makes money with this

- Measure your current rate this week: completed appointments that left with a future booking, divided by completed appointments. Write it on the wall.
- Set a recommended interval on every active pet record and open the calendar 12 weeks ahead (16 before the holidays).
- Make the ask assumptive and assign it to one role; add the date to the report card and the receipt.
- Turn on an automatic rebook reminder for the expected date for clients who leave without a booking and have agreed in writing to marketing texts. Phone the rest.
- Hold back a slice of the week for new clients so a full prebook does not choke acquisition.
- Expected result for a shop moving from about 35% to 65% prebooked: perhaps one to two extra visits per haircut-breed client per year (unsourced estimate); see the dollar model in [revenue-impact-estimate](./revenue-impact-estimate.md).
