---
title: What a no-show really costs — worked dollar math
domain: pet-grooming
type: no-shows-deposits
angle: cost-of-no-shows-math
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./benchmarks.md, ./metrics-and-revenue-impact.md, ./policy-design.md, ../unit-economics/levers-ranked-by-profit-impact.md, ../unit-economics/break-even-and-contribution-margin.md, ../capacity-scheduling/waitlists-and-fill-the-gaps.md, ../capacity-scheduling/capacity-math-dogs-per-day.md]
sourcing: mixed
last_updated: 2026-12-24
---

# What a no-show really costs — worked dollar math

A grooming slot is perishable inventory: a table hour that is not sold today cannot be sold tomorrow. This file gives the formulas and three worked models so an owner can put a dollar figure on the problem before deciding how strict a policy to run.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## 1. The three numbers you need

| Number | How to get it | Example |
|---|---|---|
| Appointments booked per year | Booking software report, or dogs/day x days worked | 6 x 5 x 48 = 1,440 |
| Average ticket | Service revenue / completed appointments | $85 |
| Net unfilled rate | (No-shows + late cancels that were NOT refilled) / appointments booked | 8% |

**Annual revenue lost = appointments booked x net unfilled rate x average ticket.**

Count late cancellations, not only no-shows. A cancellation at 7 pm for an 8 am slot costs the same as a no-show unless the waitlist fills it. "Net unfilled" is the honest number.

## 2. Why the loss is almost pure profit

When a dog does not arrive, the rent, insurance, software, loan payment and (for hourly staff) wages are still paid. The only costs avoided are shampoo, a blade's wear and card fees, which is a few dollars per dog (unsourced estimate: $2 to $5). So:

| Pay model | What the owner loses per $93 no-show | What the groomer loses |
|---|---|---|
| Solo owner-groomer | about $93 (all of it) | same person |
| Hourly groomer | about $93 (wage still paid) | nothing, unless sent home |
| 50% commission groomer | about $41 (44%, after 12% payroll burden on the commission) | $46.50 plus the tip |
| Mobile van | ticket plus the drive, fuel and a hole in the route | same |

A commissioned groomer who loses two dogs a week to no-shows loses roughly 2 x $46.50 x 48 weeks = $4,464 a year plus tips. That is a retention problem as well as a revenue problem (see `../staffing-compensation/commission-rates-and-math.md`).

## 3. Worked model A — three-groomer salon

MoeGo's own illustrative salon profile uses 3 groomers, about 15 appointments a day and an average ticket near $93, and estimates about 18 lost appointments and $1,600 to $1,700 a month ([MoeGo, April 2026](https://www.moego.pet/blog/reduce-no-shows-pet-grooming)). That is vendor modelling, not a survey, and 18 of 330 is only about 5.5%. Using the same profile at 22 working days a month (330 appointments), with a range of rates because no measured one exists:

| Net unfilled rate | Lost appts / month | Lost revenue / month | Lost revenue / year |
|---|---|---|---|
| 3% | 9.9 | $921 | $11,048 |
| 5% | 16.5 | $1,535 | $18,414 |
| 10% | 33 | $3,069 | $36,828 |
| 15% | 49.5 | $4,604 | $55,242 |

Annual revenue at full attendance is 330 x 12 x $93 = $368,280. On a 50% commission with 12% payroll burden, the owner's share of a 10% unfilled rate is about $16,200, and of a 5% rate about $8,100. For scale, the [salon P&L](../unit-economics/salon-pnl-model.md) shows $27,018 of true profit on a similar-sized shop.

## 4. Worked model B — solo home-based or salon-suite groomer

6 dogs a day, 5 days, 48 weeks = 1,440 appointments at $85 (unsourced estimate) = $122,400 potential.

| Net unfilled rate | Lost dogs / year | Lost income |
|---|---|---|
| 10% | 144 | $12,240 |
| 5% | 72 | $6,120 |
| 3% | 43 | $3,672 |

Moving from 10% to 3% is worth $8,568 a year, with no extra hours worked. At a starting rate of 6% it is $3,672. Measure before you count on either.

## 5. Worked model C — mobile van

One van at 5 stops a day, 5 days, 48 weeks = 1,200 stops, at the $125 ticket the [van P&L](../unit-economics/mobile-van-pnl-model.md) assumes. (MoeGo's profile uses $159, and mobile groomers in a 2023 survey reported $107.)

- Each point unfilled = 12 stops x $125 = **$1,500 a year**. At 5% that is $7,500; at 8%, $12,000.
- Add the wasted drive: at an operating cost of, say, $1.00 a mile, an 8-mile leg each way (unsourced estimate) is another $8 to $16 per miss, and the slot cannot be refilled by a walk-in.
- A mobile no-show is usually a "nobody home" or "dog not ready" — which is why some mobile operators publish fees up to 100% (see `./by-business-type.md`).

## 6. The hidden costs on top

Gingr's list of knock-on costs is a good checklist: prep time wasted, missed add-ons, retail and tips, a slot another client wanted, lower team morale ([Gingr](https://www.gingrapp.com/blog/the-hidden-costs-of-no-shows-and-how-to-prevent-them-gingr)). Put numbers on two of them:

- **Add-ons and retail.** If the average visit carries $8 of add-ons and $4 of retail (unsourced estimate), a $93 no-show is really $105.
- **A broken cycle.** A client who no-shows often slides from a 6-week to a 9-week cycle. On an $85 ticket that is 8.7 visits a year dropping to 5.8 — $246 less per year from that client, and a harder, more matted dog.

In a UK survey of 200+ beauty and wellness businesses (December 2025), 55% of owners said they work longer hours because of cancellations and 46% said they turn away other clients because of the unpredictability ([Fresha, 2026](https://www.fresha.com/blog/cancellations-cost-study)). Not grooming, but the same mechanics.

## 7. The "will I lose clients?" break-even

The usual objection to a fee is fear of losing clients. Test it with model B. These are sales, before card fees and admin time, and a recovered slot counts only if that client would not have rebooked anyway. In Quebec, leave out the fees in steps 3 and 7.

1. Today: 1,440 slots, 10% unfilled = 144 lost dogs.
2. After card on file plus a 50% fee, assume unfilled falls to 4% (58 dogs). Recovered: 86 dogs x $85 = **$7,344**.
3. Fees collected on half of the remaining 58 misses: 29 x $42.50 = **$1,233**.
4. Total gain: about **$8,577 a year**.
5. One client on a 6-week cycle is worth 8.7 x $85 = $737 a year.
6. Break-even: $8,577 / $737 = **11.6 clients**. The policy would have to drive away 12 regular clients, with none replaced, before it loses money.
7. From a 6% start, the same policy recovers 2 points: 29 dogs x $85 = $2,465 plus about $1,233 in fees, or $3,698. Break-even falls to **5 clients**.

Swap in your own figures; your starting rate and the 4% result are the ones to stress-test (see `./benchmarks.md` for what is realistic).

## 8. What a fee recovers versus what it prevents

A 50% fee on a $93 ticket recovers $46.50, never the whole loss. The money is in prevention: the fee and the card on file change behaviour, the reminders remove forgetting, and the waitlist refills what is left. Rank the fixes by dollars, not by how satisfying they feel:

| Fix | What it does | Rough share of the gain (unsourced estimate) |
|---|---|---|
| Reminders with confirm/cancel reply | Converts no-shows into early cancels | 30-40% |
| Card on file / deposit | Removes casual bookers | 30-40% |
| Waitlist refill | Sells the early cancels again | 15-25% |
| Fee actually charged | Recovers cash, signals seriousness | 5-10% |

## How a groomer makes money with this

- Pull last quarter's booked, completed, no-show and late-cancel counts tonight and compute your net unfilled rate and annual loss with the formula in section 1.
- Translate the loss into profit, not revenue: for a 50% commission shop, take 44% of it; for solo or hourly, take all of it. Write that number where you will see it when a client argues about a fee.
- Run the break-even in section 7 with your own ticket and cycle. If you would need to lose more than 5% of your client list for the policy to fail, adopt it.
- Show commissioned groomers their personal annual loss (section 2). It turns staff into enforcers of the policy rather than apologists for clients.
- Set a target of under 5% net unfilled and track it monthly (`./metrics-and-revenue-impact.md`).
