---
title: Deposits, card on file, pre-authorization and prepayment
domain: pet-grooming
type: no-shows-deposits
angle: deposits-and-card-on-file
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./policy-design.md, ./software-implementation.md, ./chargebacks-and-legal-limits.md, ./enforcement-scripts.md, ../software-booking-systems/, ../recurring-revenue-programs/bath-packages-and-prepaid-bundles.md, ../financial-management-taxes/]
sourcing: mixed
last_updated: 2026-12-24
---

# Deposits, card on file, pre-authorization and prepayment

There are four ways to make a booking "cost something". They differ in friction for the client, protection for you, and bookkeeping. Pick by client segment rather than one rule for everyone. **In Quebec, a deposit has to be returned even if the client does not come, and a fixed or percentage fee is prohibited** (see [Quebec](../canada-specifics/quebec.md)); there, use these tools only to confirm the booking.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The four mechanisms compared

| Mechanism | What happens at booking | Protection | Client friction | Best for |
|---|---|---|---|---|
| Card on file | Card is stored; nothing charged or held | You can charge the policy fee later; fails if the card is expired or declines | Low | Regular clients |
| Pre-authorization | A hold is placed on the card shortly before the visit | Confirms the card is live and funds exist | Low-medium (clients see a pending charge) | High-ticket grooms, mobile |
| Deposit | $25-$50 or a percentage is charged now, applied to the groom | Cash in hand; strongest behaviour change per dollar | Medium | New clients, holidays, Saturdays, doodles |
| Full prepayment | Whole service charged at booking | High; keep 50% at most after a miss | High | Repeat offenders, packages; check Visa's limits below |

How one grooming platform implements these: MoeGo's online booking can require full prepayment, a fixed deposit or a percentage deposit; or a pre-authorization that holds the full ticket 24 hours before the appointment and captures when the appointment is finished; or card on file with nothing charged at booking. All require its in-house payments product, and a separate rule can be set for new visitors or a filtered group of existing clients ([MoeGo help](http://help.moego.pet/en/articles/13779228-online-booking-payment-settings)). Note that in MoeGo a prepayment or deposit does *not* save the card to the profile — only card on file and pre-auth do — so a deposit alone will not let you charge a later fee. Details by vendor: `./software-implementation.md`.

## How big should the deposit be?

| Approach | Example | Comment |
|---|---|---|
| Flat, small | $20-$30 | Enough to create commitment; Gingr uses $20 as its illustration ([Gingr](https://www.gingrapp.com/blog/how-to-reduce-no-shows-cancellations-in-pet-grooming)). Simple to explain. |
| Flat, equal to your late-cancel fee | $45 on a $90 groom | Cleanest: the deposit *is* the fee, so there is never anything to collect afterwards. |
| Percentage | 50% | "Typically" 50% for hair appointments, per one vendor ([Vagaro](https://www.vagaro.com/learn/deposits-for-hair-appointment-service)); sensible for $150+ grooms and mobile. |
| Full prepay to rebook | $50 or the whole groom, a week ahead | What groomers profiled in trade press require after a miss ([Groomer to Groomer, 2018](https://www.groomertogroomer.com/no-more-no-shows/)). |

Rule of thumb: **set the deposit equal to the fee you would charge.** A $20 deposit against a $46 fee leaves you chasing $26 from the person least likely to pay.

### Worked example — new-client deposit
A salon takes 30 new-client bookings a month at an average first ticket of $95. New clients no-show at 20% (unsourced estimate; new bookers are the highest-risk group).

- Without a deposit: 6 misses x $95 = $570 a month lost, nothing recovered.
- With a $45 deposit: suppose 3 of the 30 decline to book (10%) and misses fall to 2. Lost bookings: 3 x $95 x 80% show rate = $228 of expected revenue not booked; lost to misses: 2 x $95 = $190, less 2 x $45 forfeited deposits = $100 net. Total leakage $328 versus $570 — **$242 a month better**.
- **The result hinges on that 20%.** If new clients miss at only 10%, you lose $285 a month without a deposit. With one, 3 lost bookings ($257) plus 1 miss ($95 less $45) cost $307, about $22 worse. Count your own new-client misses first.
- **These sums are sales and count each kept deposit.** If a new client's first miss gets the free pass, no deposit is kept: the gain falls to $152 a month at 20%, and at 10% you are $67 worse off.
- If the freed slots go to waitlisted regulars, the gain is larger.

## Processing cost of taking money early

Deposits and stored-card charges are card-not-present transactions and price higher than a tapped card. One beauty platform publishes 3.4% + $0.15 on deposits ([GlossGenius](https://glossgenius.com/no-shows-protection-card-on-file)); MoeGo deducts its standard processing fee from the prepaid amount ([MoeGo help](http://help.moego.pet/en/articles/13779228-online-booking-payment-settings)). On a $45 deposit at 3.4% + $0.15 that is $1.68. If you refund a deposit, check whether your processor returns its fee — many do not (verify with your processor).

## Consent wording that makes a stored card usable

A card on file is only as good as the authorization behind it. Square's dispute guidance asks for proof that the customer reviewed and acknowledged the policy before purchase — an "I agree" checkbox, or a signed contract with the policy on the signature page or initialled where it appears ([Square](https://squareup.com/help/us/en/article/8561-respond-to-disputes-for-canceled-goods-or-serv)). MoeGo says you may need both a card on file and a signed cancellation policy to charge a no-show fee ([MoeGo help](https://www.moego.pet/help/en/articles/13928127-appointment-cancel-no-show)).

Visa's rules go further. Before a card is stored, the client must agree to terms shown apart from your general terms: what the card will be used for, what triggers a charge, the amount or how it is set, the cancellation policy, your contact details, the card's last four digits, and how changes will be notified ([Visa rules, Oct 2026](https://usa.visa.com/dam/VCOM/download/about-visa/visa-rules-public.pdf), section 5.8.11.1). The same section limits charging the **full** price in advance on a stored card to certain cases, so ask your processor before you require 100% prepayment online or by phone. More in `./chargebacks-and-legal-limits.md`.

Paste this under the card field or on the intake form, as its own box:

> **Card authorization.** I authorize [Salon name, phone, email] to store my card ending [last four] and to charge it for (a) services and products I purchase, (b) a late-cancellation or no-show fee of 50% of the booked service price if I cancel with less than 24 hours' notice or do not arrive (waived for my first miss in 12 months, and for illness, a vet emergency or my pet's death; a person checks before any charge), and (c) late pickup at $[X] per [30 minutes] after [grace period]. You will message me before charging a fee and send a receipt. You will tell me by email or text at least 30 days before any change to these terms, and ask for my written agreement to any new kind of fee. I can update or remove this card at any time by contacting [Salon]; removing it cancels any appointment it is holding. ☐ I agree. Name / date: ____

Do not add a space for the CVV: Visa bars asking for it on any written form (section 5.4.3.1). In Quebec, delete (b) and take advice on (c).

Keep: the signed form or checkbox record with timestamp, the booking confirmation, and the reminder log. Never store card numbers yourself (paper, notes app, spreadsheet) — use the processor's vault; storing raw card data yourself breaches card-industry security rules (PCI DSS) and puts liability on you.

## Refundable, transferable or forfeited?

State it in one sentence at the point of payment. A workable set of rules:

| Situation | What happens to the deposit |
|---|---|
| Client attends | Applied to today's invoice |
| Client cancels or moves outside the window | Moved to the new date, or refunded on request |
| Illness, vet emergency or the pet's death | Refunded in full, whatever the notice |
| First miss or late cancel in 12 months | The free pass applies: moved to a new date, or refunded on request |
| Later miss or late cancel, no emergency, slot not refilled | Kept as the cancellation fee, after a person has checked (refunded in Quebec) |
| Salon cancels (groomer sick, van breakdown) | Refunded in full or moved, client's choice, same day |
| Pet cannot be groomed on arrival (fleas, aggression, health) | Applied to services performed; balance refunded or moved — see `../client-policies-forms/` |

Avoid the word "non-refundable" on its own; "refundable until 24 hours before your appointment" says the same thing and reads as fair. Rules on deposits and cancellation charges differ by state and province — see `./chargebacks-and-legal-limits.md` and check locally.

## Bookkeeping in two lines

- A deposit is a liability (customer deposits / unearned revenue) until the groom happens or the deposit is forfeited; then it becomes revenue. Most booking software handles this by applying the deposit to the invoice.
- Whether a forfeited deposit or no-show fee carries sales tax (US states that tax grooming) or GST/HST (Canada) depends on the jurisdiction — ask your accountant; do not assume it is tax-free (unverified; see `../financial-management-taxes/`).

## Commission on fees

Decide who gets the fee. By default MoeGo keeps no-show fees out of groomer commission; there is a workaround to include them ([MoeGo help](https://www.moego.pet/help/en/articles/13928127-appointment-cancel-no-show)). Paying the groomer their normal split of a collected fee (e.g., $23.25 of a $46.50 fee) is cheap (check that your pay plan and local wage rules allow it) and makes the groomer an ally in enforcement.

## How a groomer makes money with this

- Turn on card on file for every online and phone booking this week; it costs nothing until used and is the precondition for every fee.
- If your own count shows new clients miss more often, add a deposit equal to your late-cancel fee for new clients, Saturdays and the December rush.
- Use the consent paragraph above, with a checkbox, on the same screen or page as the policy.
- Move clients with two misses to prepay, after asking your processor whether full prepayment is allowed. If they miss again, keep 50% at most and refund the rest (all of it in Quebec); they either reform or leave; if they leave, you gain only when someone else takes the slot.
- Share collected fees with the commissioned groomer who lost the slot.
- Reconcile deposits monthly: deposits taken, applied, forfeited, refunded. Forfeited deposits are recovered revenue you should be able to name.
