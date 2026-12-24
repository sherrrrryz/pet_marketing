---
title: Deposits, card on file and cancellation-policy automation
domain: ai
type: no-show-prediction-and-prevention
angle: deposit-and-policy-automation
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./_overview.md, ./no-show-economics.md, ./risk-scoring-methods.md, ./reminder-sequences.md, ./tools-and-vendors.md, ./prompts-and-templates.md, ./metrics-and-mistakes.md, ../ai-dynamic-pricing-and-quoting/, ../../risks-and-compliance/, ../../../02-pet-grooming/no-shows-deposits/, ../../../01-marketing/booking-funnel/fundamentals.md, ../../../01-marketing/offers-pricing-psychology/, ../../../02-pet-grooming/no-shows-deposits/deposits-and-card-on-file.md, ../../../05-lead-conversion/pet-industry-specifics/grooming-booking-policies-at-first-contact/policy-wording.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Deposits, card on file and cancellation-policy automation

Reminders fix forgetting. They do nothing about the client who remembers and decides not to come. For that you need something at stake, agreed in advance, and collected by software so that you are not chasing anyone. Nothing here is legal advice; rules differ by state and province.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The four levels of commitment

| Level | What the client does at booking | Friction | Protection | Best for |
|---|---|---|---|---|
| 1. Card on file | Enters a card; nothing is charged | Low | You can charge the stated fee after a no-show or late cancel | Default for all online bookings |
| 2. Pre-authorization | A hold is placed on the card near the appointment; nothing is captured unless needed | Low-medium | Confirms the card works and funds exist | Large tickets, mobile |
| 3. Deposit | Pays a fixed amount or a percentage now; applied to the bill | Medium | Money is already in hand; forfeited under the policy | New clients, prior no-shows, peak days |
| 4. Full prepayment | Pays the whole service now | High | Complete, but on a no-show keep the stated 50% and refund the rest | Holiday weeks, repeat offenders, packages |

The mistake is choosing one level for everyone. Match the level to risk, using the bands from [risk-scoring-methods.md](./risk-scoring-methods.md):

| Client situation | Level |
|---|---|
| Established regular, clean record | 1 (card on file), fee waived once a year as goodwill |
| New client, first visit | 3: deposit of $20-$30 or 25-50% of the service (unsourced estimate of common practice) |
| One missed appointment in the last 12 months | 3 for the next two bookings, then back to 1 |
| Two or more missed | 4 (prepay) or decline to pre-book; offer same-day openings only |
| The two weeks before Thanksgiving, Christmas and Easter; Saturdays if they sell out | 3 for everyone |
| Long or high-ticket jobs (doodle de-mat, giant breeds, mobile multi-pet) | 2 or 3 |

Publish this as a rule, not as a judgment about the person: "New clients, and anyone who misses an appointment, for their next two bookings, book with a deposit."

## Setting fees and windows

- **Window.** 24 hours is the most common; 48 hours is better if you can only refill slots with a day's notice, and for mobile where the route is built ahead. Whatever you choose, send the confirm-request reminder a day before the window closes ([reminder-sequences.md](./reminder-sequences.md)).
- **Late cancel.** A typical structure is 50% of the scheduled service (unsourced estimate of common practice).
- **No-show.** 50% of the scheduled service, the same as a late cancel. A consumer-law guide says the fee generally cannot equal the full price ([FindLaw](https://www.findlaw.com/consumer/consumer-transactions/can-businesses-charge-appointment-deposits-and-cancellation-fees.html)), and 50% is close to what a commission salon really loses. Get local advice before going higher. In Quebec do not charge a fixed or percentage no-show fee and do not keep a deposit ([chargebacks and legal limits](../../../02-pet-grooming/no-shows-deposits/chargebacks-and-legal-limits.md)).
- **Late arrival.** After 15 minutes, the service may be shortened or rescheduled and treated as a late cancel.
- **Mobile lock-out.** No one home 10 minutes after arrival = no-show.
- **Exceptions, written in.** Death or illness of the pet (you do not want a coughing or vomiting dog in the salon, so never make showing up sick the cheaper option), genuine emergencies, and one waived fee per client per year.
- **If the slot is refilled, waive the fee.** It costs you nothing and removes the main fairness complaint.

## Policy wording template

Adapt, then have a local attorney or your state's small-business resources review it.

```
APPOINTMENT POLICY — [SALON NAME]

Your appointment reserves [GROOMER]'s time for [PET] alone. When a visit is
missed we usually cannot fill it.

1. Changes: Please cancel or reschedule at least [48] hours before your
   appointment by replying to your reminder text, calling [PHONE], or using
   your booking link. There is no charge.
2. Late cancellation (less than [48] hours' notice): [50]% of the scheduled
   service.
3. Missed appointment (no notice, or not home for a mobile visit within
   [10] minutes of arrival): the first is waived, then [50]% of the scheduled service. Your next
   two visits are booked with a deposit.
4. Late arrival: after [15] minutes we may need to shorten the service or
   reschedule under item 2.
5. Deposits: New clients, holiday-period bookings, and the next two
   bookings after a missed appointment need a [$25] deposit. It is applied
   to your bill. It is refundable if you cancel with [48] hours' notice and
   goes toward the fee under items 2 and 3. Anything you have paid above
   the fee is refunded.
6. We never charge when: your pet is ill or hurt (call your vet first, then
   tell us), your pet has died, in a genuine emergency, or when we are able to fill your
   spot. Your first missed or late-cancelled visit in any 12 months is free.
7. Card on file: By booking you authorize [SALON NAME] to charge the card on
   file for fees under items 2 and 3. We will notify you by text or email
   before any charge.

I have read and agree to this policy.  Name / signature / date
```

**Not for Quebec.** Items 2, 3, 5 and 7 do not fit Quebec consumer law. Use the [Quebec guide](../../../02-pet-grooming/canada-specifics/quebec.md).

## Automating it by platform (checked December 2026)

**MoeGo.** No-show protection (card on file, prepayment, pre-authorization) is listed in every plan including Basic ([MoeGo pricing](https://www.moego.pet/pricing)).
- Card on file: Online Booking > Settings > Payment > Payment requirement > "Require card on file (No-show protection)". The policy and card field appear at the last booking step ([MoeGo help: online booking payment settings](https://help.moego.pet/en/articles/13779228-online-booking-setting-payment)).
- Deposit or full prepay: the same screen's prepayment option ([MoeGo help: prepayment](https://help.moego.pet/en/articles/11381543-online-booking-prepayment)). Processing fees are taken from the prepaid amount.
- Pre-authorization: available to MoeGo Pay users; your cancellation policy is shown before the client submits ([MoeGo help: pre-authorization](https://help.moego.pet/en/articles/12839117-moego-pay-pre-authorization)).
- Charging: when cancelling, tick "Mark as No-Show" and add the fee, or do it later from Clients & Pets > client profile > Bookings. MoeGo's article states the client needs a card on file and a signed cancellation policy ([MoeGo help: cancel and no-show](https://www.moego.pet/help/en/articles/13928127-appointment-cancel-no-show)).
- Different rule for new clients: supported. The same payment screen has "Add Additional Payment Options", which applies a second method to "New visitors" or to existing clients matching filters such as "Has no-show appointments"; one customized rule is allowed besides the general one (same help article, re-read Dec 24, 2026). Click path in [platform-setup-walkthroughs.md](./platform-setup-walkthroughs.md).

**Square Appointments.** Card-hold no-show protection and cancellation fees need a paid plan (Plus or Premium); free plans can only display a policy ([Square help: custom cancellation policy](https://squareup.com/help/us/en/article/5493-set-a-custom-cancellation-policy-for-square-appointments)).
- Fee can be flat per appointment, per service, or a percentage; the cancellation window can be set from one hour to two weeks.
- The card is held for that single appointment, not saved for future charges unless the client chooses to save it.
- A fee can be charged up to 14 days after the appointment.
- Prepayment for fixed-price services is a separate setting.

**Vagaro.** Deposits as a fixed amount or a percentage, an option to require them only above a set booking value, and a "capture credit card" option that reserves a slot without charging; these require Vagaro's own card processing and its Online Shopping Cart ([Vagaro: deposits vs capturing a card](https://www.vagaro.com/learn/beauty/deposits-vs-capture-cc); [Vagaro: using deposits](https://www.vagaro.com/learn/use-deposits-to-nip-cancellations-and-no-shows-in-the-bud)). Exact menu paths not verified.

**Gingr.** Deposits, prepayments and cards on file are part of Integrated Payments ([Gingr pricing](https://www.gingrapp.com/pricing)); Gingr's blog describes automatic deposit collection at booking with different rules by service or peak period ([Gingr blog](https://www.gingrapp.com/blog/how-to-implement-pet-care-deposits)). Setup steps not verified.

**DaySmart Pet.** Online deposits are listed in every plan from Basic ([DaySmart Pet pricing](https://www.daysmart.com/pet/prices/)); its product page describes collecting deposits and storing cards to cover cancellation fees ([DaySmart Pet](https://daysmart.com/pet)).

**Where AI helps.** Drafting the policy in your voice; drafting the three or four messages around a charge (heads-up, receipt, reply to a complaint); listing who your published deposit rule covers (the risk score never adds anyone to it); and a weekly check that every High-risk appointment actually has a deposit attached. Prompts are in [prompts-and-templates.md](./prompts-and-templates.md).

## Charging a fee without losing the client

1. Mark the no-show in the software the same day.
2. If the client accepted the policy before booking, this is not their first miss, the pet was not ill and has not died, and the slot was not refilled, a person sends the fee notice below on a later day. Otherwise charge nothing. The day of the miss, send only: "Hi [FIRST NAME], we missed you and [PET] today. Is everything all right? If [PET] is unwell, please call your vet; there's no charge for that." Keep the rebooking link only for clients who agreed to marketing texts:
```
Hi [FIRST NAME], it's [NAME] at [SALON]. [PET]'s visit on [DATE] was missed.
Under the policy you agreed to on [AGREEMENT DATE], the fee is [$40]. If
[PET] is ill, please call your vet. There is no fee if [PET] is ill or has died. If something else came
up, tell me by [REPLY-BY DATE] and I won't charge it. After that I'll charge the card on file.
To rebook when all is well: [LINK]
```
3. If they reply with illness or an emergency, tell them to call their vet, waive it, say so and offer no date. If the pet has died, stop every message. If it is their first miss in a year, waive it and tell them it is their one waiver.
4. Otherwise, if they accepted the policy before booking, the pet has not died and the slot was not refilled, charge, send the receipt, and require a deposit for the next two bookings.
5. Note everything in the client record: date, texts, policy version signed.

## Legal and card-network caveats (check locally)

- **Agreement comes first.** A fee is defensible when the client saw and accepted the policy before booking. Have it accepted at online booking and signed on the intake form, and keep the timestamp.
- **Penalty vs reasonable estimate.** In both California and New York, a contract fee that works as a punishment, bearing no reasonable relationship to the likely loss, can be struck down as an unenforceable penalty; in California consumer contracts fall under Civil Code section 1671(d). A study of more than fifty decisions in each state found courts in both apply similar scrutiny, including for consumers ([Southern California Law Review, 2021](https://southerncalifornialawreview.com/2021/09/10/an-empirical-study-of-the-enforcement-of-liquidated-damages-clauses-in-california-and-new-york-by-luca-s-marquard/)). Practical reading: 50% of the missed service, waived when the slot is refilled, is close to a commission salon's real loss. A fee at or near the full price is much harder to defend, and in California get local advice even at 50%. More in [chargebacks and legal limits](../../../02-pet-grooming/no-shows-deposits/chargebacks-and-legal-limits.md).
- **"Non-refundable" must be stated.** Call it a deposit, say exactly when it is refunded and when it is kept, and show that before payment.
- **Chargebacks.** A client can dispute the charge with their bank. Visa's guidance centers on showing that the cancellation policy was properly disclosed and agreed to at the time of sale ([Visa Dispute Management Guide for Merchants](https://usa.visa.com/dam/VCOM/global/support-legal/documents/merchants-dispute-management-guidelines.pdf), condition 13.7; your processor's current terms govern). Keep: the signed policy, the booking record, reminder texts and delivery status, and the no-show note. Square gives the same advice in its help article above.
- **Sales tax** on forfeited deposits and no-show fees varies by state; ask your accountant.
- **Canada** has provincial consumer-protection rules on prepayments and fees; check your province. In Quebec do not charge a fixed or percentage no-show fee and do not keep a deposit (same file).
- **Fairness.** Apply the published rule to everyone it covers. Do not set deposits by neighborhood, name or anything else that could track a protected class.

Amounts and card handling are in [deposits and card on file](../../../02-pet-grooming/no-shows-deposits/deposits-and-card-on-file.md); client wording is in [policy wording](../../../05-lead-conversion/pet-industry-specifics/grooming-booking-policies-at-first-contact/policy-wording.md).

## How a groomer makes money with this

1. Turn on "require card on file" for online booking: today for new clients; for existing clients after 30 to 60 days' notice and their written agreement (no no-show fee in Quebec). It is the lowest-friction step and it is included in the plans most groomers already have.
2. Add a deposit for first-time clients and holiday weeks. Measure the new-client no-show rate for 60 days before and after, and online-booking completion alongside it.
3. Put the policy in three places: the booking flow, the intake form, the booking-confirmation text. For existing clients, give 30 to 60 days' notice and get written agreement before a new fee starts.
4. Use the heads-up message before any charge and the one-waiver-per-year rule. You keep the fee revenue from repeat offenders and the goodwill of everyone else.
5. Decide the commission split on fees ([no-show-economics.md](./no-show-economics.md)) and write it into your pay policy.
6. File the evidence so a chargeback takes five minutes to answer.
