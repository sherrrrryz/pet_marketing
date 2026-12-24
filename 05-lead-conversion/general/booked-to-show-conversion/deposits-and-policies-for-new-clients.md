---
title: Deposits and Policies for New Clients
domain: lead-conversion
layer: general
type: booked-to-show-conversion
angle: deposits-and-policies-for-new-clients
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [fundamentals.md, no-show-data.md, templates.md, confirmation-and-reminder-sequence.md, ../online-booking-flow/deposits-and-card-on-file.md, ../objection-handling/trust-and-risk-objections.md, ../first-time-offers-and-risk-reversal/guarantee-design.md, ../../pet-industry-specifics/grooming-booking-policies-at-first-contact/deposit-for-new-clients.md, ../../../01-marketing/booking-funnel/deposits-and-card-on-file.md, ../../../02-pet-grooming/no-shows-deposits/deposits-and-card-on-file.md]
builds_on: []
sourcing: mixed
last_updated: 2026-12-24
---

# Deposits and Policies for New Clients

A deposit is the strongest commitment lever and the one with a real conversion cost. This file is the decision: whether to require one from first-time clients, how much, and how to say it. Checkout mechanics inside the booking flow are in [online-booking-flow / deposits-and-card-on-file](../online-booking-flow/deposits-and-card-on-file.md); grooming-specific wording and data are in [grooming-booking-policies-at-first-contact](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/deposit-for-new-clients.md); policy for existing clients is in [02-pet-grooming/no-shows-deposits](../../../02-pet-grooming/no-shows-deposits/deposits-and-card-on-file.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## What the evidence says, and does not

- Salon software vendor Kitomba reports that salons requiring full deposits see 29% fewer cancelled or no-show appointments on average than salons taking none, and that about one in ten salon appointments ends in a cancellation or no-show. The article gives no sample size, period or method ([Kitomba, 2024](https://www.kitomba.com/blog/deposits-vs-cancellation-fees-salons/)).
- Other figures in circulation ("deposits cut no-shows 50–55%") trace to vendor blogs without a recoverable source; I could not verify any of them and do not use them.
- I found no randomized trial of deposits in salons or comparable services. The healthcare trials in [no-show-data.md](no-show-data.md) test reminders, not payments.
- Missing from all the vendor data: how many people abandon the booking when asked for a deposit. That number decides whether a deposit makes or loses money, so you have to measure it yourself.

Treat "deposits reduce no-shows" as well supported in direction and unknown in size.

**Quebec: do not use the forfeited-deposit or no-show fee wording in this file.** Section 13 of the [Consumer Protection Act](https://www.legisquebec.gouv.qc.ca/en/document/cs/P-40.1) prohibits making a consumer pay a fixed amount or percentage for not meeting an obligation. That reaches fixed no-show and late-cancellation fees, and a law firm says a reservation deposit must be returned too. What to do instead: [02 Quebec](../../../02-pet-grooming/canada-specifics/quebec.md). Get local legal advice.

## Options, lightest to heaviest

| Option | What the client does | Effect on no-shows | Effect on booking conversion | Best when |
|---|---|---|---|---|
| A. Policy only, no payment detail | Reads and accepts a cancellation policy | Small | None | No-show rate already under 6–8% |
| B. Card on file, fee charged only for no-show or late cancel | Enters card; nothing charged now | Moderate to strong | Small drop | Default choice for most salons |
| C. Small flat deposit ($15–$25) applied to the service | Pays now | Strong | Moderate drop | New-client no-shows above 15%, or visits booked two or more weeks out |
| D. Percentage deposit (25–50%) | Pays now | Strong | Larger drop | High-ticket or long appointments; Saturdays and holidays |
| E. Full prepayment | Pays now | Strongest | Largest drop | Peak-demand slots, repeat no-showers |

Effect sizes in the table are directional judgments (unsourced). The deposit trigger is the one in the [grooming house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## Break-even math

The question is not "do deposits reduce no-shows?" but "do the saved appointments outnumber the bookings scared off?"

Let:
- `N` = first-time bookings a month without a deposit = 25
- `n` = no-show plus late-cancel rate without a deposit = 15%
- `r` = relative reduction in no-shows from the deposit
- `d` = share of would-be bookers who abandon because of the deposit

Kept appointments without deposit: `N × (1 − n)` = 25 × 0.85 = **21.25**

Kept appointments with deposit: `N × (1 − d) × (1 − n × (1 − r))`

| Scenario | r | d | Kept appointments | Versus 21.25 |
|---|---|---|---|---|
| Card on file | 40% | 3% | 25 × 0.97 × 0.91 = 22.07 | +0.82 |
| $25 deposit, low friction | 60% | 6% | 25 × 0.94 × 0.94 = 22.09 | +0.84 |
| $25 deposit, clumsy checkout | 60% | 12% | 25 × 0.88 × 0.94 = 20.68 | −0.57 |
| 50% deposit | 75% | 18% | 25 × 0.82 × 0.9625 = 19.73 | −1.52 |

Break-even abandonment: `d* = 1 − (1 − n) ÷ (1 − n × (1 − r))`. With `n` = 15% and `r` = 60%, `d*` = 1 − 0.85 ÷ 0.94 = **9.6%**. If more than about one in ten prospects walk away at the deposit step, the deposit loses appointments. With `n` = 8%, `d*` falls to about 5%: the lower your no-show rate, the less a deposit can be worth. These are break-even points for the math, not the trigger; the trigger stays at 15%, or two or more weeks out.

All `r` and `d` values are assumptions to be replaced with your numbers. Two adjustments push toward a deposit: forfeited deposits are some revenue, and a full book means a prevented no-show protects a slot another client wanted. One pushes against: a prospect lost at the deposit step may have become a regular worth $595 in the first year.

## How to measure your own `d`

1. For four weeks, count new-client booking starts and completions without a deposit (online: funnel report; phone: tally of quotes given versus booked).
2. Turn on the deposit for four weeks and count again.
3. Compare completion rates and first-timer show rates. With small numbers, look for big differences only; see [small-sample methods](../ab-testing-booking-funnel/small-sample-methods.md).
4. Keep the phone path open: let staff waive or explain the deposit by phone, and count how often that saves a booking.

## Design choices that keep conversion up

- **Apply it to the service.** "A $25 deposit holds your spot and comes off your total" is read as a prepayment; "a $25 booking fee" is read as a charge.
- **Keep it small and flat.** The job is commitment, not compensation. $15–$25 on an $85 service is enough to deter a casual double-booking (unsourced judgment).
- **Make it refundable or transferable with notice.** "Reschedule or cancel up to 48 hours before and it moves with you or is refunded." Grooming uses 48 hours, and 72 in holiday weeks ([grooming house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md)); other trades often use 24.
- **Give the reason.** "We hold this time for your pet alone and turn others away."
- **New clients only.** Tell them it ends: "After your first visit, no deposit is needed." This turns the policy into a benefit of becoming a regular.
- **Offer a no-deposit path with a trade-off**: weekday mornings, or a same-week slot, need no deposit; Saturdays do.
- **Use a frictionless method**: a payment link in the confirmation text, with wallet payments enabled. Never ask for a card number by text or email.

## When not to require a deposit

- Your new-client no-show rate is 15% or lower and the visit is less than two weeks out. Use a card on file.
- Your book has open capacity most days; an empty slot costs little and every lost booker costs a lot.
- You are in launch or fill-the-book stage and need volume and reviews.
- The lead came by referral from a good client (waive it and say so).
- The appointment is within 24 hours; lead time is short and the risk is low.
- Your payment tool makes the step clumsy. Fix the tool first.

## Policy wording

**Short form, shown at booking:**

> **New-client booking policy.** We reserve this time for your pet only. New clients place a $25 deposit, which comes off your total at checkout. Need to change? Reschedule or cancel at least 48 hours ahead and your deposit moves with you or is refunded. Inside 48 hours, or if you miss the appointment, we'll move the deposit to a new date once; after that it is kept. Sick pet or an emergency? Tell us and we'll move it free. After your first visit, no deposit is needed.

**Card-on-file version:**

> We hold a card to reserve your first appointment. Nothing is charged today. If you need to cancel, tell us 48 hours ahead. The first missed appointment or cancellation inside 48 hours is free. After that we charge $[amount, at most half the visit price], except for a sick pet or an emergency. By booking you agree to this policy.

**Phone script** (once bites, health, age and vaccines are checked):

> "I've got Thursday at 10 for Milo. Because we hold that time just for him, we take a $25 deposit for first visits. It comes straight off your total, and if anything changes just let us know two days ahead and we'll move it. Inside two days we'll move it once; after that we keep it, unless he's sick or it's an emergency. I'll text you a secure link with those terms now; once you've accepted them you're all set. After this visit you won't need one."

**If they push back:**

> "Totally understand. It's only for the first visit, and it's fully refundable or movable with two days' notice. If you'd rather not, I can offer you [Tuesday at 2], which doesn't need a deposit."

More objection handling: [trust-and-risk objections](../objection-handling/trust-and-risk-objections.md).

## Legal and payment notes (not legal advice)

- Card networks expect a no-show or cancellation fee to be disclosed before the booking and agreed to by the cardholder; keep proof of the policy shown and accepted, or you will lose chargebacks (Visa lets a merchant process a no-show charge only under a "disclosed and agreed" cancellation policy: [Visa rules, October 2026](https://usa.visa.com/content/dam/VCOM/download/about-visa/visa-rules-public.pdf); check your processor's terms).
- Some states regulate deposit refunds, gift-certificate-like prepayments and fee disclosure. If you take prepayments in volume, check your state's rules; see `pricing-and-fee-disclosure` in [01-marketing/legal-compliance](../../../01-marketing/legal-compliance/_overview.md).
- Do not store card numbers yourself. Use the processor's vault.
- Say "deposit" only if you will honor the stated refund terms. Keeping a deposit someone thought was refundable invites a bad review.

## How a groomer makes money with this

- Start with a card on file for new clients; in the model above it adds about 0.8 kept first appointments a month, roughly $70 in first tickets and $300 in first-year client revenue (0.82 × $365.50 per kept client, an unsourced estimate; [standard assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md)).
- Use true deposits for visits booked two or more weeks out and for Saturday and holiday slots, where a no-show hurts most, and for every new client if more than 15% do not show.
- Measure abandonment before and after. Keep the deposit only if `d` stays under your break-even (about 10% at a 15% no-show rate).
- Script the deposit sentence and train everyone who answers the phone to say it without apologizing.
- Waive it for referrals and tell them why. It costs nothing and rewards the referring client.
