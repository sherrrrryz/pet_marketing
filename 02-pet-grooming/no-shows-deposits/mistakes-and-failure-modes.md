---
title: No-show policy mistakes and failure modes
domain: pet-grooming
type: no-shows-deposits
angle: mistakes-and-failure-modes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./policy-design.md, ./enforcement-scripts.md, ./chargebacks-and-legal-limits.md, ./reminder-cadence.md, ./software-implementation.md, ./metrics-and-revenue-impact.md, ../capacity-scheduling/overbooking-and-buffer-rules.md, ../pricing/pricing-mistakes.md]
sourcing: mixed
last_updated: 2026-12-24
---

# No-show policy mistakes and failure modes

Fourteen ways a no-show system fails, what each costs, and the fix. The dollar examples use the solo model from `./cost-of-no-shows-math.md` (1,440 appointments a year at $85) unless stated.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## A. Policy mistakes

### 1. A policy that exists but is never enforced
The most common failure. Clients learn within one or two misses that the sign on the wall means nothing; staff stop mentioning it.
- **Cost:** the whole gap between your rate and a 3% rate — $3,672 a year at 6%, $8,568 at 10%.
- **Fix:** enforce from a published start date, only on clients who have signed or ticked the policy, with a written waiver rule (one pass a year; illness, emergencies and a pet's death free). Trade advice is the same: record every no-show, then refuse bookings or require prepayment ([Groomer to Groomer, 2018](https://www.groomertogroomer.com/no-more-no-shows/)).

### 2. A fee with no way to collect it
A $25 fee "payable at your next visit" is collected only from clients who come back — the reliable ones.
- **Fix:** card on file or a deposit first, fee second (`./deposits-and-card-on-file.md`).

### 3. A deposit smaller than the fee
A $15 deposit against a $46 fee leaves $31 to chase.
- **Fix:** deposit = fee.

### 4. One rule for everyone
Requiring a deposit from a client of ten years with a perfect record costs goodwill for no gain. About half of clients never miss (53% in a December 2025 UK survey of salon and wellness clients — [Fresha, 2026](https://www.fresha.com/blog/cancellations-cost-study)).
- **Fix:** segment — deposit for new clients and peak dates, card on file for regulars, prepay for offenders.

### 5. Penalty-sized fees
Charging more than the service, or 100% in a storefront for a slot you then refilled, invites disputes and, in some jurisdictions, an unenforceable clause. A consumer-law guide says the fee generally cannot be as much as the full price and lists 100% or more as a red flag ([FindLaw](https://www.findlaw.com/consumer/consumer-transactions/can-businesses-charge-appointment-deposits-and-cancellation-fees.html)); California voids liquidated-damages clauses in consumer service contracts except in narrow conditions ([Cal. Civ. Code § 1671](https://california.public.law/codes/civil_code_section_1671)).
- **Fix:** 50%, mobile included unless you have local advice; refund the fee when the slot is refilled. In Quebec, no fixed or percentage fee at all.

### 6. Vague wording
"A fee may apply." "Please give adequate notice." Neither states an amount or a time.
- **Fix:** a number and a deadline in every sentence: "50% of the booked service if cancelled after 9 am the day before."

## B. Process mistakes

### 7. The reminder arrives after the deadline
A 24-hour window with a 24-hour reminder means the client learns about the appointment at the moment it becomes chargeable.
- **Cost:** disputes, bad reviews, and cancellations that arrive too late to refill.
- **Fix:** reply-to-confirm message at 48-72 hours (`./reminder-cadence.md`).

### 8. Phone and walk-in bookings skip the card
Online bookings carry a card and checkbox; the half of bookings made by phone carry nothing. Software may not enforce the card on staff-created appointments (`./software-implementation.md`).
- **Fix:** ask first: "Any change in her health, or any bite, since last time?" (new pet: hurt or ill now, bites, health, medicines, age, vaccines; hurt or ill goes to a vet, not into the book; a bite or health problem waits until a named person decides). Then: "I'll text you a link to add a card — the appointment is confirmed once that's done."

### 9. No acknowledgement record
The policy is on the website but nobody ticked or signed anything. Processors ask for proof that the customer acknowledged the policy before purchase ([Square](https://squareup.com/help/us/en/article/8561-respond-to-disputes-for-canceled-goods-or-serv)).
- **Cost:** you have little to defend a disputed fee with; on Stripe each also costs a $15 dispute fee ([Stripe, 2025](https://support.stripe.com/questions/june-2025-pricing-updates-for-disputes)).
- **Fix:** required checkbox online; signature on the same page as the policy on paper.

### 10. Charging without telling the client
A fee that appears on a statement with no message looks like fraud.
- **Fix:** message first, charge second, receipt attached (`./enforcement-scripts.md`).

### 11. Inconsistent waivers
The owner waives for friends; the receptionist waives for anyone who sounds upset; the groomer never waives. Clients compare notes.
- **Fix:** two written waiver cases, a log, and a monthly review of the log.

### 12. No waitlist behind the policy
The policy generates early cancellations, and nobody resells them. The slot is still empty; you have only swapped a no-show for a cancellation.
- **Cost:** on 60 early cancellations a year refilled at 0% instead of 60%, 36 dogs x $85 = $3,060.
- **Fix:** a short-notice list and an instant "slot opened" text that asks about any change in health, or any bite, since last time, sent only to clients who gave written marketing consent, with your business name and "Reply STOP to opt out" (`../capacity-scheduling/waitlists-and-fill-the-gaps.md`).

## C. Strategy mistakes

### 13. Overbooking instead of fixing the cause
Double-booking to "cover" no-shows works in a clinic waiting room; in grooming, when everyone shows, a dog gets rushed or a client waits two hours. Use overbooking only as a deliberate, limited buffer rule (`../capacity-scheduling/overbooking-and-buffer-rules.md`), never as a substitute for a card on file.

### 14. Not measuring, or measuring the wrong thing
Counting only no-shows hides late cancels; counting cancellations without refills hides the real loss.
- **Fix:** track net unfilled rate monthly, by client segment and by groomer (`./metrics-and-revenue-impact.md`).

## D. Other traps worth a line each

- **Storing card numbers on paper or in notes.** A security and card-rule problem; use the processor's vault.
- **Fining the dog's welfare.** Refusing to rebook a matted dog until a $25 fee is paid can leave the dog worse off. If it is hurt or ill, or a mat circles a leg, tail, ear or neck, or there are open sores, swelling, a bad smell or maggots, send it to a vet now. Otherwise take prepayment for the next visit instead and collect the fee with it.
- **A fee that brings sick pets in.** Illness was the top reason for missing in one UK survey (`./benchmarks.md`). Tell clients in the policy and reminders: if your pet is ill or hurt, call the vet, stay home, no fee.
- **Charging when it was your fault.** Groomer ran late, wrong date in the system, reminder never sent — waive, apologise, note.
- **Trading waivers for reviews**, or caving at the first threat of one.
- **Forgetting commissioned staff.** If the owner keeps 100% of fees, the groomer who lost the income has no stake in the policy.
- **Launching in December.** Announce in a quiet month; clients are least forgiving and staff least available during the holiday rush (`../seasonality/holiday-rush-playbook.md`).
- **Assuming the vendor's numbers.** Published effects of deposits and fees are vendor claims and one survey of vet managers' opinions. Nobody has measured the effect in grooming (`./benchmarks.md`); measure your own.
- **Ignoring local law.** Quebec prohibits fixed and percentage no-show fees in consumer contracts ([Quebec](../canada-specifics/quebec.md)), and California voids many (`./chargebacks-and-legal-limits.md`).
- **Asking for the CVV on a paper form.** Visa's rules bar it (`./deposits-and-card-on-file.md`).

## Self-audit: score your system in five minutes

| # | Question | Yes = 1 |
|---|---|---|
| 1 | Is there a card or deposit behind at least 90% of booked appointments? | |
| 2 | Does every client tick or sign the policy before the first booking? | |
| 3 | Does the policy state an amount and a deadline? | |
| 4 | Is the confirmation request sent before the cancellation deadline? | |
| 5 | Are unconfirmed appointments called at 24 hours? | |
| 6 | Was a fee charged the last time a client who had signed the policy missed a second time without an emergency? (Quebec: skip) | |
| 7 | Is there a written waiver rule and a waiver log? | |
| 8 | Is there a short-notice list that was texted in the last two weeks? | |
| 9 | Do you know last month's net unfilled rate? | |
| 10 | Do you have a list of clients with two or more misses this year? | |

**8-10:** maintain. **5-7:** you have a policy but leak at collection or refill; fix the zeros. **0-4:** start with questions 1, 2 and 4 — they probably deliver most of the gain.

## Failure-mode quick reference

| Symptom | Likely cause | First fix |
|---|---|---|
| High rate despite reminders | No financial commitment | Card on file / deposit |
| Fees are charged but reversed | No acknowledgement record | Checkbox + same-page signature |
| Lots of same-day cancellations | Reminder too late | 48-72 h confirm request |
| Regulars complain about deposits | Unsegmented rule | Exempt clean-history clients |
| Staff avoid charging | No script, no authority, no stake | Script card, waiver rule, fee split |
| Early cancels but empty slots | No waitlist | Short-notice list |
| One location or groomer far worse | Local non-enforcement | Report by location/groomer |

## How a groomer makes money with this

- Take the ten-question audit today; each "no" is a specific leak with a specific fix in this folder.
- Fix collection first (mistakes 2, 8, 9): a fee you cannot collect or defend is worth nothing.
- Move the confirmation text ahead of the deadline and build a short-notice list — together they turn late surprises into resold slots, worth about $3,000 a year for a solo groomer in the example above.
- Enforce on the announced date, with the written waiver rule, and review the waiver log monthly.
- Stop overbooking as a workaround; put the card on file in place and schedule honestly.
