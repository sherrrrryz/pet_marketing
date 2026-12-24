---
title: No-show prevention — documented results and worked cases
domain: ai
type: no-show-prediction-and-prevention
angle: examples-and-case-studies
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./_overview.md, ./numbers-and-benchmarks.md, ./deposit-and-policy-automation.md, ./reminder-sequences.md, ./no-show-economics.md, ./metrics-and-mistakes.md, ./difficult-cases-and-scripts.md, ./platform-setup-walkthroughs.md, ../../case-studies/, ../../ai-x-pet-marketing/ai-rebooking-and-winback/examples-and-case-studies.md, ../../../02-pet-grooming/no-shows-deposits/benchmarks.md, ../../../02-pet-grooming/no-shows-deposits/chargebacks-and-legal-limits.md, ../../../01-marketing/booking-funnel/fundamentals.md]
sourcing: mixed
last_updated: 2026-12-24
---

# No-show prevention: examples and case studies

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What exists

Searched December 2026 for documented, measured results from deposits, card-on-file and reminders, in grooming first and then in comparable appointment businesses.

- **Grooming:** vendor customer stories only. No baseline, no method.
- **Restaurants:** the largest dataset on deposits and card holds, from reservation platforms. Observational.
- **Human salons and veterinary practices:** vendor platform data, one association survey, vendor stories.
- **Healthcare:** the only randomized evidence, and it covers reminders, not deposits. That evidence is in [numbers-and-benchmarks.md](./numbers-and-benchmarks.md) and is not repeated here.

This file adds the named cases and platform datasets, labels each by source type, and ends with three **hypothetical** worked cases that show how to measure a policy change in a small shop.

## Real examples

### Deposits and card holds

| Setting | Result reported | Source type and limits | Source |
|---|---|---|---|
| Restaurants, 2,417 venues, 3.77 million reservations, Aug 2025-Jul 2026 | No-show rate 0.80% for reservations with a deposit or card hold, 2.47% without. Overall recorded rate 2.33% | Reservation-platform data (Resos No-Show Index) reported by a trade outlet. Observational: venues that take deposits differ from those that do not. Counts only staff-recorded no-shows | [GCN, Oct 24, 2026](https://gcn.com/restaurants-deposits-no-show-reservations/22729) |
| Restaurants on one booking platform, Dec 2023-Mar 2024 | 1.7% no-shows for reservations with a deposit, 3% with a card hold only | Platform's own figures (Tock). The page refused automated access; seen as a search summary, **not verified first-hand** | [Tock resource page](https://www.exploretock.com/join/resources/eliminate-no-shows-3-tock-tools) |
| Restaurants | Deposits cut no-shows by 57% on average | Platform claim (OpenTable) quoted without sample or period | Same GCN article |
| Hair salons | About 29% fewer cancelled or no-show appointments where a 100% deposit is required, against none | Vendor platform data (Kitomba); method not detailed | [Kitomba](https://www.kitomba.com/blog/deposits-vs-cancellation-fees-salons/) |
| Veterinary practices, 304 surveyed, Nov 2020 | About 7% charged a no-show fee after the fact; about 10% required a deposit from new clients. Fewer practices said the fee helped than said so of new-client deposits | Association survey (VHMA) of manager perceptions, not measured rates. Seen as a search summary of a [Today's Veterinary Business](https://todaysveterinarybusiness.com/?p=9746) column, **not verified first-hand** | — |

**Reading these.** The restaurant numbers are the best available on deposits: large, recent and consistent across two platforms. They say a booking with money or a card attached fails roughly a third to a half as often, and that a deposit does somewhat better than a hold. They are not experiments, and a dinner reservation is not a 2-hour groom. Use the direction; measure your own size.

### Reminders

| Setting | Result reported | Source type | Source |
|---|---|---|---|
| Restaurants, 257 venues, 46,884 reservations | No-show rate 16% lower (relative) with an SMS reminder | Platform data, observational | [GCN, Oct 2026](https://gcn.com/restaurants-deposits-no-show-reservations/22729) |
| Bluemound Animal Hospital (veterinary) | No-show rate down 38% using automated reminders | Vendor story; no period, sample or baseline | [PetDesk, July 2024](https://petdesk.com/blog/reduce-no-shows-veterinary-practice) |
| A family clinic in Charlottetown, PEI | Missed appointments fell from highs near 80 a month to about 25 after reminder calls began | Medical-journal news feature; one clinic, before/after. Seen as a search summary, **not verified first-hand** | [CMAJ, 2020](https://cmaj.ca/content/192/6/E151) |

The restaurant figure (16%) sits below the healthcare meta-analysis (about 25%, see the benchmarks file) and far below vendor stories (38% and up). The measured studies are the ones to plan on.

### Grooming, vendor-published customer stories

| Business | What was reported | What is missing | Source |
|---|---|---|---|
| Pampered Tails, Camarillo and West LA; 2 salons and 11 vans | Requires a card on file at online booking, verified by a 50-cent charge that is refunded at once. One no-show from January to August 2023 | No appointment count, no rate before the policy, self-reported | [MoeGo blog, Sept 2023](https://www.moego.pet/blog/pampered-tails) |
| The Ruff Life Mobile Grooming, Long Island, NY; 13 vans | An 80% reduction in no-shows | No baseline, period, or statement of which feature produced it | [MoeGo blog, Jan 2023](https://www.moego.pet/blog/the-ruff-life-booked-over-average-of-1000-appointments-a-month-with-moegos-online-booking) |
| D.O.G. Nail Care Professionals, mobile | Confirmation at booking, reminders 2 days and 1 day before; a "No" reply triggers a call to reschedule | No no-show figures at all; useful as a description of practice | [MoeGo blog, Feb 2026](https://www.moego.pet/blog/dog-nail-care-professionals-rebooking) |
| Paragon School of Pet Grooming's salon | Cancellations stayed near 10% despite sustained effort | First-hand, one business, 2017 | [Paragon](https://paragonpetschool.com/2017/07/13/how-to-handle-tardy-and-no-show-clients/) |

One no-show in eight months across thirteen units is a striking claim. It may well be true; it cannot be checked, and a shop that marks missed appointments as "cancelled" would show the same number.

### A caution from healthcare

Commentary on missed-appointment fees in medicine reports that fees can discourage some patients from returning at all, and fall hardest on people dealing with events outside their control ([Becker's Hospital Review](https://www.beckershospitalreview.com/quality/hospital-physician-relationships/no-show-fees-in-healthcare-are-they-effective/), seen as a search summary). The grooming parallel is the long-standing client charged without a conversation; see hypothetical 3 and [difficult-cases-and-scripts.md](./difficult-cases-and-scripts.md).

## What the evidence supports, and what it does not

- **Supported:** attaching a card or deposit is associated with a failure rate a third to a half of the unprotected rate; a deposit beats a hold; reminders give a smaller, well-measured gain.
- **Not supported:** any specific percentage for grooming; any claim about "AI" reducing no-shows; the idea that a fee charged after the fact works as well as money taken up front.
- **Unmeasured anywhere I could find:** how much a deposit step reduces completed online bookings. Hypothetical 1 shows why that number belongs in your own test.

## Worked examples (hypothetical)

**The three cases below are invented to show method and arithmetic. They are not real businesses and their results are not benchmarks.**

### Hypothetical 1: two-groomer salon turns on card-on-file

*Setup.* About 260 booked appointments a month, $80 average ticket. Reminders already go out once, 24 hours ahead.

*Baseline, three months.* 780 booked; 39 no-shows and 31 late cancels that went unfilled. Failed-slot rate 70 / 780 = 9.0%.

*Change.* Card required for online booking, written policy accepted at booking, second reminder to unconfirmed appointments, $40 fee after a heads-up message.

*Next three months.* 790 booked; 41 failed (5.2%). Fees collected on 14.

```
Failed slots avoided:  9.0% of 790 = 71 expected, 41 actual  = 30 slots
Revenue recovered:     30 x $80                              = $2,400
Fees collected:        14 x $40                              = $560
Quarter:               $2,960        Per month: about $990
```

*The cost side.* Online-booking completion fell from 71% to 66% of people who started a booking. On about 100 starts a month that is 5 fewer bookings; the owner phoned the people who had left a number and recovered 2. Net loss 3 bookings x $80 = $240 a month.

```
Net gain: $990 - $240 = about $750 a month of revenue
Kept on 50% commission, fees to the house:  about $430 a month
```

*Is it real or noise?* 70 failures against 41 on about 785 appointments each is a gap of roughly three standard errors, so chance is an unlikely explanation. But it is a before/after comparison across different seasons; check that the same quarter a year earlier did not show the same dip.

### Hypothetical 2: mobile groomer, deposit for new clients only

*Setup.* One van, $120 average ticket, $50 deposit introduced for first-time clients.

| | 6 months before | 6 months after |
|---|---|---|
| New-client first appointments booked | 54 | 47 |
| Failed (no-show or door not answered) | 9 (16.7%) | 2 (4.3%) |
| Completed | 45 | 45 |
| Deposits kept | — | 2 x $50 = $100 |

*Reading it.* New-client revenue did not change: 45 completed visits both times. Seven fewer people booked, and about seven fewer failed, which suggests the deposit mostly screened out people who were not going to be home. The gain is elsewhere: seven route holes that never opened. If five of those slots went to regulars or the short-notice list at $120, that is $600 of revenue over six months (about $520 kept before paying yourself), plus $100 in deposits.

*Caution.* Nine failures against two is a small sample. The direction is clear; the size will move.

### Hypothetical 3: the fee that cost $1,680

*Setup.* Home-based solo groomer, $70 ticket. Policy: $35 fee (50%), charged automatically by the software when an appointment is marked no-show.

*Event.* A five-year client on an 8-visit-a-year schedule misses a Tuesday appointment. The card is charged that afternoon with no message. Her dog had been at the emergency vet overnight. She disputes the charge with her bank, leaves a one-star review and does not come back.

```
Fee collected, then lost in the dispute:   $35 -> $0, plus a dispute fee
Lost client: 8 visits x $70 x 3 more years = $1,680
```

*What the rule should have been.* A heads-up message before any charge, a stated one-waiver-per-year courtesy, and no automatic charging: a person checks each case first. The wording is in [deposit-and-policy-automation.md](./deposit-and-policy-automation.md) and the decision rules in [difficult-cases-and-scripts.md](./difficult-cases-and-scripts.md).

## Running your own test

1. Three months of baseline with no-shows and late cancels recorded separately and honestly.
2. Change one thing, or one bundle, on a known date.
3. Track failed-slot rate, fees collected, online-booking completion and new-client count together.
4. Compare with the same months last year.
5. Wait for at least 30 failures in each period before trusting a sub-group comparison ([numbers-and-benchmarks.md](./numbers-and-benchmarks.md), section 6).

## How a groomer makes money with this

1. Take the direction from the restaurant data: money or a card attached to the booking is the strongest single measure. Start with card-on-file; add a deposit for new clients and peak dates.
2. Discount every vendor percentage. Ask for the baseline, the period and what was counted as a no-show.
3. Measure booking completion alongside the no-show rate so the cost of the extra step is visible.
4. Never let software charge a fee before a human has sent a message. One lost regular wipes out roughly 48 collected fees in the example above ($1,680 / $35).
5. Write your own before/after down. It is the only grooming case study you will be able to verify.
