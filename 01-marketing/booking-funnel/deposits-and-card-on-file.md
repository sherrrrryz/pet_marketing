---
title: Deposits and Card on File
domain: marketing
type: booking-funnel
angle: deposits-and-card-on-file
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [../legal-compliance/deposits-cancellation-fees-and-unclaimed-property.md, ./frameworks.md, ./reminders-and-confirmations.md, ./scripts-and-templates.md, ./online-booking-ux.md, ../retention-loyalty-memberships/no-show-and-cancellation-policy.md, ../retention-loyalty-memberships/prepaid-packages-and-gift-cards.md, ../legal-compliance/pricing-and-fee-disclosure.md, ../offers-pricing-psychology/guarantees-and-risk-reversal.md, ../customer-experience-service-recovery/complaint-handling.md, ../../02-pet-grooming/]
sourcing: mixed
last_updated: 2026-12-24
---

# Deposits and Card on File

Scope: the *mechanics* of securing a booking with money or a stored card. What the cancellation policy should say (windows, fee amounts, exceptions) lives in [no-show-and-cancellation-policy](../retention-loyalty-memberships/no-show-and-cancellation-policy.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Three tools, not one

| Tool | What happens at booking | Client feels | Protects against |
|---|---|---|---|
| **Card on file (CoF)** | Card stored, nothing charged; client accepts a policy allowing a stated fee | Low friction, like a hotel | No-shows and late cancels, if you actually charge |
| **Deposit** | A flat amount or percentage is charged and applied to the service | Some friction; signals a serious business | No-shows; filters out unserious bookers |
| **Full prepayment** | Whole service paid | Highest friction | Everything; common for packages and holiday slots |

A card on file without a deposit is the best default for regulars. A deposit is the right tool for the clients who cause most no-shows: first-timers, prior offenders, and peak-day bookings.

## What the evidence says

The figures below are vendor-reported, without disclosed methods. The one randomized trial I found points the other way: a €34 fine did not reduce missed appointments at Danish public hospitals, where about 4% were missed with or without it ([BMJ Open, 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5988103), abstract). A fine billed later differs from a card held at booking, but if your rate is already low, expect little.

- Salons taking 100% deposits saw 29% fewer cancellations and no-shows than salons taking none; the average salon loses about 1 in 10 appointments ([Kitomba](https://www.kitomba.com/blog/deposits-vs-cancellation-fees-salons/)).
- No measured grooming no-show rate exists. The common "8-15% without systems" is a vendor's estimate, no data shown ([MoeGo](https://www.moego.pet/blog/reduce-no-shows-pet-grooming)). Count your own before you set a policy.
- Booksy reports 20% fewer cancellations among businesses with cancellation fees, from average usage data ([Booksy](https://biz.booksy.com/en-us/features/no-show-protection)).
- A pet-care software vendor describes the usual deposit as roughly 20-25% of the service price ([DaySmart Pet](https://www.daysmart.com/pet/blog/the-benefits-of-using-deposits-at-your-pet-care-business/)). Hair salons commonly go to 50% ([Vagaro](https://www.vagaro.com/learn/deposits-for-hair-appointment-service)).
- A beauty-software vendor reports a 32% increase in "successful appointments" for businesses using deposits, baseline not stated ([GlossGenius](https://glossgenius.com/no-shows-protection-card-on-file)).

There is no independent study of grooming deposits. Run your own before/after ([small-sample-testing](../experimentation-testing/small-sample-testing.md)).

## Who pays what: a segmented policy

| Segment | Requirement | Why |
|---|---|---|
| Regular, clean record | Card on file | Do not tax your best clients |
| New client | Card on file **plus** $20-$25 flat deposit, or 25% | Highest no-show risk; nothing invested yet |
| Any client with 1 prior no-show | Deposit of 50% | Restores trust both ways |
| 2 prior no-shows | Full prepayment, or release the client | Protects table time |
| Saturdays and the two weeks before Thanksgiving, Christmas and Easter | Deposit for everyone | Scarce slots; see [peak-season-yield](../seasonal-promotional-calendar/peak-season-yield.md) |
| Long or high-ticket services (hand-strip, large double-coat de-shed, multi-dog mobile stop) | 25-50% deposit | One no-show wipes out a half day |
| Members / prepaid packages | None — already paid | See [membership-design](../retention-loyalty-memberships/membership-design.md) |

Deposit sizes are working recommendations (unsourced) consistent with the vendor ranges above.

**Flat vs percentage.** A flat $25 is easier to explain and automate, and is large enough to matter on an $85 groom. Percentages scale better for $150+ mobile or large-breed tickets.

## What the software does, and what it costs

Read from vendor pages on 2026-12-24. Prices are US dollars a month.

| Software | Card and deposit options | Price and catch |
|---|---|---|
| **MoeGo** | Full, fixed or percentage prepayment; card on file; or a hold on the full amount 24 hours ahead. One separate rule for new visitors or for a filtered group such as past no-shows ([help](http://help.moego.pet/en/articles/13779228-online-booking-payment-settings)) | Salon from $79, mobile from $49 ([pricing](https://www.moego.pet/pricing)). Needs MoeGo Pay. **A deposit does not save the card**, so it cannot fund a later fee |
| **Gingr** | Flat or percentage deposits, with rules by service or peak date ([Gingr](https://www.gingrapp.com/blog/reduce-no-shows-with-these-simple-pet-care-booking-policies)) | Grooming plan $109, or $100 billed annually. Deposits and stored cards are listed under integrated payments ([pricing](https://www.gingrapp.com/pricing)) |
| **DaySmart Pet** | Online deposits on every plan ([pricing](https://www.daysmart.com/pet/pricing/)); "Require Card to Book" ([guide](https://help.daysmartpet.com/en/articles/12553378-daysmart-booking-start-guide-new-cloud)); its blog says stored cards can be charged for no-shows | $29 to $199 with its payments, $10-$20 more without. Card collection needs its payments |
| **Square Appointments** | Full prepayment on the free plan; card hold with a flat or percentage fee, charged up to 14 days later, on Plus or Premium ([Square](https://squareup.com/help/us/en/article/5493-set-a-custom-cancellation-policy-with-square-appointments)) | $0, $49 or $149 a location ([pricing](https://squareup.com/us/en/appointments/pricing)). The hold covers one appointment. The help page describes no partial deposit |
| **Booksy** | Percentage deposits, cancellation fees, exemptions for trusted clients ([Booksy](https://biz.booksy.com/en-us/features/no-show-protection)) | $34.99 plus $20 per extra user; keyed-in cards 2.69% + $0.30 ([pricing](https://biz.booksy.com/en-us/pricing)). Built for beauty, not pets |

Bookings made inside Google through Square skip the card and prepayment ([reserve-with-google-and-booking-links.md](./reserve-with-google-and-booking-links.md)).

## Card-network and processor basics

You are bound by your payment processor's terms, which implement the card networks' rules. The principles that recur:

- **Disclose and get acceptance.** Card networks' stored-credential rules require the merchant to show how a stored card will be used and to obtain the cardholder's agreement before storing it ([Checkout.com summary of Visa's framework](https://support.checkout.com/hc/en-us/articles/34282256010642-What-is-Visa-s-stored-credential-framework); [requirements for unscheduled payments](https://www.checkout.com/docs/business-operations/ensure-regulatory-compliance/requirements-for-unscheduled-payments)). A no-show charge is a merchant-initiated transaction on a stored credential.
- **The policy must be delivered, not just posted.** Visa's guidance on guaranteed reservations (written for travel-type merchants, dated 2015, so indicative only) ties the right to bill a no-show to a properly disclosed cancellation policy and allows written notice by email or text ([Visa PDF](https://usa.visa.com/content/dam/VCOM/download/merchants/Guaranteed%20Reservations%20for%20Merchants%20VBS%2018.AUG.15.pdf)).
- **Never store card numbers yourself** — no paper, notes app or spreadsheet. Use the tokenized vault in your booking or payment software; that is what keeps you inside PCI requirements.
- **Chargebacks.** If a client disputes a no-show fee, you win with evidence: the timestamped policy acceptance, the reminder messages sent, and the appointment record. Software that logs these is worth paying for. Full method: [chargeback-defense](../payments-checkout-tipping/chargeback-defense.md).

Ask your processor two questions in writing: "Am I permitted to charge no-show fees to a stored card under my agreement?" and "What evidence do you need to defend a dispute?"

## Legal notes (US; not legal advice)

How to size a fee from your real loss, when you must refund, and what to do with deposits nobody claims are in [deposits, cancellation fees and unclaimed property](../legal-compliance/deposits-cancellation-fees-and-unclaimed-property.md). Two rules from there matter most: the fee should not exceed what the empty slot cost you, and **a forfeited deposit counts toward the no-show fee**, not on top of it.

- **Disclosure before commitment.** A no-show fee the client did not see before booking is a chargeback you will lose and may raise unfair-practice issues under state consumer law. California's price-transparency law (SB 478, in force July 2024) requires advertised prices to include mandatory fees; a conditional no-show fee is not a mandatory fee, but hiding any fee is the wrong side of the trend. Check your state ([pricing-and-fee-disclosure](../legal-compliance/pricing-and-fee-disclosure.md)).
- **"Non-refundable" deposits.** State treatment varies; a fee that looks like a penalty rather than a reasonable estimate of your loss is easier to challenge. Safer framing: "Deposits are applied to your service. If you cancel with less than 24 hours' notice or do not arrive, the deposit is retained to cover the reserved time. We waive the first time, and always if your pet is ill or has died."
- **Sales tax and bookkeeping.** A deposit is generally a liability until the service is performed or the deposit is forfeited; ask your accountant how your state treats forfeited deposits.
- **Canada.** Consumer-protection rules are provincial; check locally.
- **Quebec.** Its Consumer Protection Act bars charging a consumer a fixed amount or percentage for not keeping an agreement, so do not charge no-show fees or keep deposits there; rely on reminders and a waitlist ([legal limits](../../02-pet-grooming/no-shows-deposits/chargebacks-and-legal-limits.md)).

## Rollout without losing clients

1. **Announce 30 days ahead** by text and email and on a counter card. Lead with the benefit: "so the clients who show up can always get in."
2. **Grandfather regulars** to card on file only.
3. **Start with new clients and peak days.** Expand only if the data says you need to.
4. **Make it one tap.** Apple Pay / Google Pay or a secure link sent by text; never read card numbers over the phone if you can avoid it.
5. **Be consistent, with one grace.** Once a person has checked that the pet was not ill and the slot was not refilled, charge every time after one documented "first one's on us" waiver. Inconsistency is what makes fees feel personal.
6. **Refund fast for real emergencies** (vet visit, owner hospitalised). Generosity here buys loyalty ([service-recovery](../customer-experience-service-recovery/service-recovery.md)).

Wording for the announcement, the checkbox and the fee message is in [scripts-and-templates.md](./scripts-and-templates.md).

## Will deposits reduce bookings?

Some. The honest trade: you lose a share of bookings that were disproportionately likely to no-show. Test it — compare new-client booking completion and kept rate for four weeks before and after. Hypothetical break-even: if a $25 deposit cuts new-client bookings from 40 to 37 a month but lifts the kept rate from 85% to 95%, kept visits go from 34 to 35 and empty tables fall from six a month to two; you also keep deposits from those two.

## How a groomer makes money with this

- Turn on card-on-file capture for every new client this week, with the written policy accepted at the same time; without that agreement you cannot charge a fee. Give existing clients 30 to 60 days' notice first.
- Add a $25 new-client deposit and a peak-day deposit; leave regulars alone.
- Put the two-sentence policy and a required checkbox in the booking flow and repeat the policy in the confirmation text, so there is a record.
- Charge the fee only if the client agreed in writing. Waive the first miss, and have a person check first that the pet was not ill and the slot was not refilled. Quebec bars fixed and percentage fees. Hypothetical: 4 chargeable no-shows a month at a 50% fee on an $85 groom recovers $170 a month. If deposits were forfeited on those visits, subtract them.
- Review disputes quarterly; if you lose any, fix the evidence trail (acceptance timestamp, reminder log).
