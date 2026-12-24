---
title: Deposits and card on file — effect on no-shows and on booking completion
domain: lead-conversion
layer: general
type: online-booking-flow
angle: deposits-and-card-on-file
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [benchmarks.md, mistakes.md, ../booked-to-show-conversion/deposits-and-policies-for-new-clients.md, ../booked-to-show-conversion/no-show-data.md, ../../pet-industry-specifics/grooming-booking-policies-at-first-contact/deposit-for-new-clients.md, ../../../02-pet-grooming/_taxonomy.md]
builds_on: []
sourcing: mixed
last_updated: 2026-12-24
---

# Deposits and card on file — effect on no-shows and on booking completion

This file covers the payment step **inside the booking flow**: what it does to completion, and how to decide. Policy design for first-time clients after they book is in [deposits and policies for new clients](../booked-to-show-conversion/deposits-and-policies-for-new-clients.md); grooming wording is in [deposit for new clients](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/deposit-for-new-clients.md).

**Everywhere,** charge a card, or keep a deposit, only on terms (amount and cutoff) the client accepted in writing before you took the card. Terms added later do not count.

**In Quebec,** do not charge a fixed no-show or late-cancellation fee or keep a deposit ([why, and what to do instead](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/deposit-for-new-clients.md)).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## The trade

A payment step does two opposite things:

1. It **lowers no-shows** among people who book, because they now have something to lose.
2. It **lowers the number of people who book**, because it adds effort, a trust question and a commitment.

The first effect is documented, loosely. The second is almost undocumented. The decision turns on both.

## What the evidence says about no-shows

| Source | Finding | Limits |
|---|---|---|
| [Kitomba](https://www.kitomba.com/blog/deposits-vs-cancellation-fees-salons/) (2024) | Salons requiring 100% deposits had 29% fewer cancelled or no-show appointments than salons taking none; about 1 in 10 appointments at an average salon is cancelled or missed | Vendor's own customer data, sample and period not stated, not a controlled comparison |
| [Phorest](https://phorest.com/features/online-booking/) | 49% fewer no-shows, attributed to deposits and automated reminders together | Vendor product page; deposit effect not separated |
| [Zenoti](https://www.zenoti.com/thecheckin/medspa-cancellation-rate) (2026 benchmark, 2025 data) | Medspa no-show rate 4%, cancellation rate 14%; a claim that deposit users cut no-shows and cancellations by 95% | The 4% and 14% are benchmark data; the 95% is an unsupported vendor claim with no method |
| [Square](https://squareup.com/ca/en/the-bottom-line/inside-square/say-goodbye-to-missed-appointments-with-no-show-protection-2) (2015) | States that merely instituting a card-backed policy reduces no-shows | No number given |

Reading: deposits and card-backed policies reduce no-shows; the believable range from published vendor data is roughly a third to a half, and figures above 90% have no visible evidence behind them. No peer-reviewed study comparing deposit, card on file and no payment in salon-type businesses was found.

One related, better-specified number: Zocdoc reported that each extra 24 hours between booking and appointment raised the odds of cancellation by 4% ([TechTarget](https://www.techtarget.com/patientengagement/news/366584263/Zocdoc-Sheds-Light-on-User-Appointment-Scheduling-Trends)). Long lead times are when deposits matter most.

## What the evidence says about completion

No public data was found on how much a deposit or card requirement lowers booking completion in appointment businesses; a search of vendor help centers and blogs returned opinion only. Two indirect signals:

- In retail checkout, 19% of abandoning shoppers said they did not trust the site with their card details ([Baymard Institute](https://baymard.com/lists/cart-abandonment-rate)). A small local site asking for a card before any relationship exists faces that doubt.
- Kitomba's own article concedes deposits may deter some clients and offers no figure ([Kitomba](https://www.kitomba.com/blog/deposits-vs-cancellation-fees-salons/)).

So you must measure the completion effect yourself. The formula below tells you how big it can be before the deposit stops paying.

## Break-even formula

Let `n0` = no-show rate without a deposit, `n1` = no-show rate with one, `d` = share of bookings lost because of the payment step. Kept appointments are equal when:

```
(1 − d) × (1 − n1) = (1 − n0)      →      d_max = 1 − (1 − n0) / (1 − n1)
```

| No-show rate now (n0) | With deposit (n1) | Largest booking loss you can accept (d_max) |
|---|---|---|
| 5% | 2% | 3.1% |
| 10% | 4% | 6.3% |
| 15% | 5% | 10.5% |
| 25% | 8% | 18.5% |

Check for row three: 0.85 ÷ 0.95 = 0.8947; 1 − 0.8947 = 10.5%.

Two adjustments, both in the deposit's favour:

- **A no-show burns a slot; a non-booking does not.** The person who declined to book left the slot open for someone else. If you have a waitlist or steady demand, you can accept a larger `d` than the table shows.
- **Kept deposits.** Forfeited deposits offset part of the loss, though not on a first miss if you follow our [house rule](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md) and move the deposit once.

And one against: if your book has empty slots anyway, a lost booking is pure loss, and a deposit that deters 10% of new clients is expensive.

## Worked example

A salon takes 40 new-client online bookings a month, first ticket $85, new-client no-show rate 15% (unsourced estimate; first-timers miss more often than regulars).

| | No deposit | $25 deposit |
|---|---|---|
| Bookings | 40 | 36 (assume 10% lost) |
| No-show rate | 15% | 5% |
| Kept appointments | 34.0 | 34.2 |
| Burned slots | 6.0 | 1.8 |
| Service revenue (kept × $85) | $2,890 | $2,907 |
| Forfeited deposits (1.8 × $25) | — | $45 |
| 4 unbooked slots refilled from waitlist at 50% (2 × $85) | — | $170 |
| **Total** | **$2,890** | **$3,122** |

Difference: about **$232 a month** in sales, not profit ($187 if first misses are moved rather than kept, or about $80 at a 42% margin), plus 4.2 fewer wasted slots, each of which is roughly an hour of a groomer standing idle. If the same salon had no waitlist and lost 20% of bookings instead of 10%, kept appointments would fall to 30.4 and the deposit would lose money. The assumption about `d` decides it, which is why you test.

## The options, lightest to heaviest

| Option | Friction | Protection | Use when |
|---|---|---|---|
| Policy stated, no card | None | Weak | Low no-show rate, empty slots to fill |
| Card on file, charged only on no-show or late cancel, on terms accepted in writing | Medium | Good | Default for most new-client flows |
| Small flat deposit ($15–$25), applied to the service | Medium | Good | New clients, long lead times, peak slots |
| Percentage deposit (20–50%) | Higher | Strong | High-ticket or long appointments |
| Full prepayment (if missed, keep no more than half) | Highest | Strongest | Events, packages, chronic no-show segments |

Amounts are working ranges (unsourced estimate). Zenoti suggests $25–$50 for standard medspa treatments as practice guidance, not measured results ([Zenoti](https://www.zenoti.com/thecheckin/medspa-cancellation-rate)).

**Target it.** The cheapest design applies the payment step only where no-shows concentrate: new clients, Saturdays, appointments over two hours, bookings more than two weeks out, and anyone with a prior no-show. Regulars with a clean record book without it.

## Making the payment step cost fewer bookings

1. Say it early: amount and rule on the service screen, not sprung on the last one.
2. Say where the money goes: "$25 deposit, comes off your bill on the day."
3. Give a fair exit: "Free to cancel or move up to 48 hours before."
4. Offer Apple Pay / Google Pay so nobody types 16 digits on a phone.
5. Show who processes the card (Square, Stripe) to borrow their trust.
6. Offer a fallback: "Prefer not to pay online? Text us."

## Compliance notes

Card-network rules and state consumer laws govern storing cards and charging no-show fees; the customer must agree to the policy before the card is stored, and the agreement should be recorded. In California, an advertised price must include mandatory fees ([California Attorney General](https://oag.ca.gov/hiddenfees)); a deposit that is applied to the service is not an extra fee, but a non-refundable "booking fee" on top of the price would need to be in the advertised price. Check your state and your processor's terms. This is not legal advice.

## How a groomer makes money with this

- Pull your no-show and late-cancel rate for new clients over the last 90 days. If it is under about 6–8%, skip deposits and state the policy. Above that, start with a card on file. If it is over 15%, or the visit is two or more weeks out, take a small deposit ($15–$25) from new clients only. The full decision is in [deposits and policies for new clients](../booked-to-show-conversion/deposits-and-policies-for-new-clients.md); the grooming default is in [house rules at a glance](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).
- Have the client accept the amount and cutoff in writing first. Waive a first miss, then charge no more than half the price, and have a person check each charge (pet ill? slot refilled?). In Quebec, charge no fixed or percentage fee and keep no deposit.
- Before switching it on, record four weeks of booking starts and completions; record four weeks after. Compute `d` and compare with the table.
- Apply the payment step to the segments that actually no-show, not to your regulars.
- Put the deposit line where people see it first, and say it comes off the bill.
