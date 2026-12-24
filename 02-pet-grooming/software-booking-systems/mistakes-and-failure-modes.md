---
title: Grooming software mistakes and failure modes
domain: pet-grooming
type: software-booking-systems
angle: mistakes-and-failure-modes
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [./category-overview-and-must-have-features.md, ./pricing-of-software.md, ./payments-and-processing-fees.md, ./surcharging-and-cash-discount-rules.md, ./online-booking-pros-and-cons.md, ./migration-playbook.md, ./roi.md, ../no-shows-deposits/mistakes-and-failure-modes.md, ../capacity-scheduling/mistakes-and-failure-modes.md, ../hiring-training-retention/non-competes-and-client-ownership.md, ../staffing-compensation/compensation-mistakes.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Mistakes and failure modes

Most software failures in grooming businesses are not bad products. They are good products half set up, chosen on the wrong number, or switched at the wrong time. Each item below gives the symptom, the cost and the fix. Dollar figures are illustrative (unsourced estimates) unless linked.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Buying mistakes

### 1. Choosing on subscription price
**Symptom:** picked the cheaper subscription; never asked about processing.
**Cost:** on $20,000 a month of card sales, the gap between two published rate cards was $108.75 a month, more than many subscriptions (worked in `./payments-and-processing-fees.md`).
**Fix:** compare all-in monthly cost: subscription + texts + processing at your mix.

### 2. Buying for the business you imagine
**Symptom:** a solo groomer on an "Ultimate" tier for multi-location and API features.
**Cost:** $60 to $110 a month for unused capability; MoeGo's published mobile tiers run $49, $99 and $159 ([MoeGo](https://www.moego.pet/pricing), page seen).
**Fix:** buy for the next 18 months. Upgrading takes a click; a refund does not.

### 3. Using a generic salon tool past its limit
**Symptom:** pet notes in the client notes box; "Bella/Max/Luna Smith" as a client name; durations wrong for every large dog.
**Cost:** mis-timed appointments and missed behaviour warnings.
**Fix:** move to a tool with a native pet record when you hire a second groomer or pass about 150 active clients (unsourced threshold).

### 4. Trusting the demo
**Symptom:** the salesperson drove; you never touched it.
**Fix:** during the trial, book a two-dog household, take a deposit, send a reminder to your own phone, check out with a tip and an add-on, charge a no-show fee to your own card, run the commission report and export your client list. Seven tasks, one hour (script in `./scripts-and-templates.md`).

### 5. Signing annual before going live
**Symptom:** prepaid 12 months for a $60 to $108 discount; staff rejected the tool in week three.
**Fix:** monthly for 90 days, then annual.

### 6. No export, no exit
**Symptom:** the vendor can export "on request", for a fee, as a PDF.
**Cost:** you do not own your client list, which is most of what your business is worth (see `../buying-selling-valuation/client-list-and-goodwill.md`).
**Fix:** make self-serve CSV export of clients, pets, notes and appointments a condition of purchase. Export quarterly and store it off the platform.

## Set-up mistakes

### 7. One duration per service
**Symptom:** "Full groom, 90 minutes" for a Yorkie and a standard poodle alike.
**Cost:** one overrun a day at $80 is about $1,700 a month per groomer in lost or rushed slots.
**Fix:** durations by breed and size (`../capacity-scheduling/time-standards-by-breed.md`).

### 8. Reminders on, confirmation off
**Symptom:** texts go out; nobody tracks who did not reply.
**Fix:** reply-to-confirm plus a morning list of unconfirmed appointments to call (`../no-shows-deposits/reminder-cadence.md`).

### 9. A policy with no card behind it
**Symptom:** the cancellation policy is on the website; no cards on file; fees never charged.
**Fix:** card and signed policy as a condition of booking (`../no-shows-deposits/deposits-and-card-on-file.md`). Existing clients need 30 to 60 days' notice and must agree in writing. Waive the first miss, then 50% at most, with a person checking each charge. Quebec bars these fees. Also know your platform's quirk: on MoeGo, a client who prepays online has the card saved only if they choose to save it ([MoeGo help](https://help.moego.pet/en/articles/11381543-online-booking-prepayment), page seen).

### 10. Open online booking with no screening
**Symptom:** a matted doodle in a 60-minute bath slot on Saturday.
**Fix:** two lanes: instant for existing clients who report no change in health and no bite since last time, request with photos for new ones (`./online-booking-pros-and-cons.md`).

### 11. Notes nobody sees
**Symptom:** "bites for nails" is in the record, three taps deep.
**Cost:** an injury claim (see `../insurance-liability/claims-scenarios.md`).
**Fix:** use alert or pinned-note fields that pop up at booking and check-in; test it.

### 12. Everyone is an admin
**Symptom:** every groomer can export the client list, edit prices, issue refunds and see everyone's pay.
**Cost:** a departing groomer leaves with the list (`../hiring-training-retention/non-competes-and-client-ownership.md`); untraceable discounts.
**Fix:** role permissions; individual logins, never a shared one; review the discount and refund log monthly.

### 13. Commission rules left at default
**Symptom:** commission paid on tips, on retail at the service rate, or on no-show fees by accident, or not paid on add-ons the groomer sold.
**Fix:** configure and test against one hand-calculated pay period (`../staffing-compensation/commission-rates-and-math.md`).

### 14. Tax settings guessed
**Symptom:** sales tax charged on grooming where it is not taxable, or not charged where it is.
**Fix:** set tax per service and per product by state or province (`../licensing-regulation/sales-tax-on-grooming-by-state.md`); check locally.

## Payment mistakes

### 15. Keying cards or defaulting to card on file
**Symptom:** staff charge the stored card for convenience when the client is standing at the counter.
**Cost:** Square lists 3.5% + 15¢ for card on file against 2.6% + 15¢ tapped ([Square](https://squareup.com/us/en/appointments/pricing), page seen): $9 per $1,000.
**Fix:** tap at pickup by default.

### 16. Surcharging without checking the rules
**Symptom:** a 4% "card fee" on everything, including debit.
**Cost:** over the 3% Visa ceiling, illegal on debit, and prohibited outright in Connecticut ([DCP](https://portal.ct.gov/dcp/legal/credit-card-surcharge)), Massachusetts ([statute](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXX/Chapter140D/Section28A)) and Maine ([statute](https://legislature.maine.gov/statutes/9-A/title9-Asec8-509.html)), pages seen. Risk: fines and loss of your merchant account.
**Fix:** `./surcharging-and-cash-discount-rules.md`; for most shops a price increase is simpler. With groomers on commission, about half of the rise goes to them.

### 17. Never reconciling payouts
**Symptom:** deposits "look about right".
**Fix:** monthly: sales report = payouts + fees + refunds + chargebacks. Compute the effective rate while you are there.

## Migration mistakes

### 18. Switching in peak season
**Fix:** slow fortnight, quiet weekday (`./migration-playbook.md`).

### 19. Not freezing the old calendar
**Symptom:** bookings taken in both systems for a week; double reminders from two numbers.
**Fix:** hard cut-over with a paper sheet for the gap.

### 20. Assuming cards and recurring appointments migrate
**Symptom:** go-live with zero cards on file and standing appointments that end after one occurrence.
**Fix:** ask in writing; plan a card re-collection drive; rebuild series by hand. Stop membership billing in the old system before the new one starts, or clients pay twice.

### 21. Forgetting liabilities
**Symptom:** package balances and gift cards did not come across.
**Fix:** reconcile every balance before cancelling the old system (`../recurring-revenue-programs/billing-and-breakage.md`).

## Operating mistakes

### 22. Software as a substitute for a decision
A deposit feature does not write your policy; a route optimiser does not create zone days; a membership module does not design the offer. Decide the policy first (`../no-shows-deposits/policy-design.md`, `../recurring-revenue-programs/membership-models.md`), then configure.

### 23. Automations that annoy
**Symptom:** five texts per appointment, a review request after a complaint, a rebook nudge the day after they rebooked.
**Fix:** pause all automatic messages for a client the moment there is an injury, illness or complaint. Send marketing texts only to clients with a written marketing opt-in, with a STOP line. Read every automated message as a client would, quarterly. Texting consent and opt-out rules apply in both countries (unsourced; see `../../03-pet-marketing/reminders-email-sms-winback/`).

### 24. Staff on personal phones
**Symptom:** groomers text clients from their own numbers.
**Cost:** the relationship and the history leave with the groomer.
**Fix:** one business number with a shared inbox. One named person scans it through the day for a hurt or ill pet first and phones those owners at once. The auto-reply says "If your pet is hurt or ill, call a vet now."

### 25. Never looking at the reports
**Fix:** ten minutes every Monday on five numbers: no-show rate, rebook rate, utilisation, average ticket, card-on-file coverage (`./roi.md`).

## Quick self-audit

Score one point for each "yes". Under 7: fix set-up before considering a new vendor.

1. Durations vary by breed and size.
2. Reminders require a reply and someone works the unconfirmed list.
3. Over 90% of active clients have a card and signed policy on file.
4. Behaviour alerts pop up at booking and check-in.
5. New clients cannot instant-book a prime slot.
6. Each staff member has their own login with limited permissions.
7. Commission report matches a hand calculation.
8. You know last month's effective processing rate.
9. You exported your client list in the last 90 days.
10. You reviewed five KPIs in the last week.

## How a groomer makes money with this

- Run the ten-point audit today. Each "no" in items 1 to 5 is costing appointments now.
- Fix item 7 on the list (durations) first: it is the largest silent capacity loss and takes one evening.
- Lock down permissions and export your data this week; it costs nothing and protects the asset you would sell.
- Before blaming the product, check adoption. A switch costs $1,300 to $2,800 (`./migration-playbook.md`); a set-up afternoon costs nothing.
