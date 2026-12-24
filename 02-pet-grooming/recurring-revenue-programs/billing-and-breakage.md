---
title: Billing mechanics, breakage and prepaid-law caveats (US and Canada)
domain: pet-grooming
type: recurring-revenue-programs
angle: billing-and-breakage
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [./membership-models.md, ./bath-packages-and-prepaid-bundles.md, ./scripts-and-templates.md, ./mistakes-and-failure-modes.md, ../no-shows-deposits/deposits-and-card-on-file.md, ../no-shows-deposits/chargebacks-and-legal-limits.md, ../financial-management-taxes/prepaid-and-gift-card-revenue.md, ../licensing-regulation/sales-tax-on-grooming-by-state.md, ../canada-specifics/quebec.md, ../software-booking-systems/]
sourcing: mixed
last_updated: 2026-12-24
---

# Billing mechanics, breakage and the law

The moment you take money before doing the work, you have three new jobs: collecting it reliably, accounting for what you owe, and complying with rules written for gift cards and subscriptions. None of this is legal or tax advice; it is a map of the questions to take to your accountant and to your state or provincial consumer agency.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Billing mechanics for memberships

### Setup choices

| Choice | Options | Recommendation |
|---|---|---|
| Billing date | Anniversary of sign-up, or one fixed date (the 1st) for everyone | Anniversary spreads cash and support load; a fixed date simplifies reconciliation for a small shop. Pro-rate the first month if fixed |
| Credit release | On each billing date, or on a cycle that matches the visit interval | For a 6-week groom plan, release credits every 6 weeks while billing monthly, and explain the mismatch in writing |
| Unused credits | Expire at period end, roll over with a cap, or convert to store credit | Roll over up to two or three credits, then **pause billing** until one is used. Do not cancel paid visits (cap from [Franpos](https://franpos.com/grooming-membership-program)). Uncapped rollover builds a liability; hard expiry may raise legal questions |
| Minimum term | None, or 3 months | Three months for plans that include a full groom, to stop groom-and-cancel ([same source](https://franpos.com/grooming-membership-program)); only where lawful and disclosed. In British Columbia a plan that auto-renews monthly must be cancellable at any time without penalty (below) |
| Pause | Not offered, or 1-2 months a year | Offer it. A paused member is easier to restart than a cancelled one is to re-sell |
| Enrollment fee | $0-50 | Useful filter; Petbar has listed a $50 enrollment fee ([Google listing](https://business.google.com/v/petbar-boutique-austin-four-points/08571345902753646855/7d44/_/lp/3419690265174037705/), an older post) |
| Who the membership belongs to | Client or pet | Price per pet. Note some software attaches it to the client profile, not the pet |

### What the software does and does not do

Using MoeGo as the documented example ([MoeGo memberships overview](http://help.moego.pet/en/articles/13526611-memberships-overview)): memberships require its top plan tier and its own payment processing; each plan sets price, tax, charge frequency and when unused benefits expire; pausing stops billing and freezes benefits; cancellation can be immediate or at period end; a cancelled membership cannot be reactivated and must be repurchased; a subscription can be cancelled by a payment failure; and clients cannot pause, cancel or change their card themselves, only staff can. That last point matters legally: if the client cannot cancel online, you need a documented, easy alternative (see auto-renewal rules below). Compare vendors in [`../software-booking-systems/`](../software-booking-systems/).

### Failed payments (dunning)

Some members leave only because a card failed. Recurly says 90% of recovered transactions come back within 10 days of the failure ([Recurly](https://recurly.com/blog/failed-payment-recovery-data-based-strategy/)), and Paddle estimates failed payments cause 20-40% of subscription churn ([Chargeflow, citing Paddle](https://www.chargeflow.io/blog/what-is-involuntary-churn.md)). These are software-subscription figures, not grooming.

A workable sequence for a salon:

| Day | Action |
|---|---|
| 0 | Charge fails. Automatic retry next day. Text: "Hi [Name], it's [Shop]. The card for Bella's membership didn't go through. Please call us on [number] or update it at [link]. If Bella is no longer with you, tell us and we'll stop billing. If she is hurt or ill, call a vet first, then tell us and we'll pause it." |
| 3 | Second retry. Personal text from the shop number |
| 7 | Third retry. Phone call. This month's unpaid benefits frozen; credits already paid for stay usable |
| 10-14 | Cancel for non-payment; standard prices apply at next visit; card updated at the counter reinstates. Credits already paid for are still owed: honour or refund them |

Do not deliver the month's service against a failed charge without taking payment at the counter.

## Bookkeeping and tax: the short version

In your books, money received for services not yet delivered is a liability, not revenue. For US income tax on the cash method it generally counts when received; ask your accountant. A $270 six-bath pack is $270 owed on the day of sale; each bath delivered moves $45 from liability to revenue, so after four baths you have earned $180 and still owe $90. With a membership, a rolled-over credit stays a liability until it is used or lawfully expires.

Keep a ledger (unused paid visits x price paid) and reconcile it monthly. Income-tax timing, GST/HST and sales tax on gift cards and packages, the commission rule and a reconciliation form are in [prepaid and gift-card revenue](../financial-management-taxes/prepaid-and-gift-card-revenue.md). Which states tax grooming at all is in [sales tax on grooming by state](../licensing-regulation/sales-tax-on-grooming-by-state.md). I found no source that settles whether tax on a grooming membership is due at billing or at the visit: ask your state.

Where unclaimed-property law requires unused balances to be handed to the state, you cannot book them as revenue ([RevenueHub](https://revenuehub.org/article/unexercised-rights)).

## Breakage: do not build the model on it

Breakage is real (some credits go unused) but as a profit strategy it is weak in grooming:

1. Paid value often cannot legally expire (below).
2. Members who do not use credits have no reason to stay. Vendor guidance treats monthly churn above 5-6% as a sign of scheduling friction ([Franpos](https://franpos.com/grooming-membership-program)): an unused credit is often your failure to get the dog on the calendar.
3. Scenthound's public numbers show the opposite strategy working: members generate add-on revenue on top of fees ([Franchise Chatter](https://www.franchisechatter.com/2024/06/11/fdd-talk-scenthound-franchise-costs-fees-average-revenues-and-or-profits-2024-review/)), which only happens if they show up.

Operational rule: every member has a future appointment at all times. Track "members with no visit in 45 days" weekly and call them. Before you offer a date, ask about any change in health, or any bite, since last time. A hurt or ill pet goes to a vet first.

## Gift-card and prepaid law

### United States

- **Federal.** Gift certificates and store gift cards may not expire earlier than five years after issue or last load ([15 U.S.C. 1693l-1](https://uscode.house.gov/us/usc/119-124/t15/s1693l-1/)). The rule covers cards issued "in a specified amount". The official commentary says a card for a specific good, service or experience, such as a spa treatment, is generally not covered, but one that states a dollar value ("a $50 value") is ([Regulation E commentary, comment 20(a)-3](https://www.federalreserve.gov/frrs/regulations/consumer-financial-protection-bureaus-official-staff-commentary-on-regulation-e.htm)). So a "six baths" package generally falls outside the federal rule and a "$270 credit" inside it. Promotional and loyalty value is excluded.
- **States can be stricter** ([Consumer Reports advocacy fact sheet](https://advocacy.consumerreports.org/research/fact_sheet_on_state_gift_card_protection_laws/), older; check the current statute). California bars expiry dates on gift certificates and, since 1 April 2026, requires cash on request for a balance under $15 ([Civil Code 1749.5](https://california.public.law/codes/ca_civ_code_section_1749.5)). Texas sets no minimum period of its own, only disclosure of any expiry; the five years there comes from federal law ([Texas State Law Library](https://www.sll.texas.gov/faqs/can-gift-cards-expire/)).
- **Unclaimed property.** Some states treat unredeemed balances as property to be reported after a dormancy period; ask your accountant whether service credits count.

### Canada

Rules are provincial.

| Province | Dollar-value card | Card for one named service |
|---|---|---|
| British Columbia | Cannot expire | May expire ([Consumer Protection BC](https://www.consumerprotectionbc.ca/consumer-help/consumer-information-gift-cards/)) |
| Alberta | Cannot expire | Exempt if sold for a specific service with no dollar amount ([Alberta](https://www.alberta.ca/information-about-gift-cards)) |
| Ontario | Most cannot expire | May expire ([Ontario](https://www.ontario.ca/page/buying-or-using-gift-cards)) |
| Quebec | Cannot expire | No exception found |

Whether a multi-visit package counts as a "card" in BC, Alberta or Ontario is not addressed on those pages; ask.

**Quebec is different.** The Consumer Protection Act defines a prepaid card as any certificate, card or other medium paid in advance for goods or services (s. 187.1), bars expiry unless the contract gives unlimited use of a service (s. 187.3) and bars fees (s. 187.4). It requires a refund on request when the balance is $5 or less (s. 187.5 and the regulation). Read plainly, a paid bath package cannot expire there ([Consumer Protection Act](https://www.legisquebec.gouv.qc.ca/en/document/cs/P-40.1)). See [Quebec](../canada-specifics/quebec.md).

### The safe pattern

Split every prepaid product into **paid value** and **promotional value**. Paid value never expires and is refundable or convertible to credit. Only the bonus (the free sixth bath, the discount) expires. PetSmart's package terms follow this shape: free services lapse after 15 months, while its Canadian FAQ says paid services remain redeemable for up to five years ([PetSmart Canada FAQ](https://services.petsmart.ca/content/ultimate-savings-package-faq); search excerpt, page not opened).

## Auto-renewal (subscription) law

- **US federal:** the "click to cancel" rule is not in force. The Eighth Circuit vacated it on 8 July 2025. The FTC restarted the process with an advance notice on 11 March 2026, with comments closing 13 April; I found no proposed or final rule since. The existing law on online subscriptions (ROSCA) and the FTC Act still apply and are being enforced ([Gibson Dunn](https://www.gibsondunn.com/ftc-restarts-negative-option-rulemaking-after-eighth-circuit-vacatur-enforcement-under-rosca-continues/)).
- **California** ([B&P Code 17602](https://california.public.law/codes/ca_bus_and_prof_code_section_17602)): get express consent to the renewal terms; let anyone who joined online cancel online; accept cancellation in the medium the client used to join; send an annual reminder; give notice of a fee change no less than 7 and no more than 30 days ahead.
- **Other states and cities:** the list keeps growing. Connecticut's tougher rules took effect 1 July 2026 ([Connecticut AG](https://portal.ct.gov/ag/press-releases/2026-press-releases/attorney-general-tong-highlights-new-click-to-cancel-consumer-protections)). New York City's rule took effect 1 October 2026: if the client signed up in person, offer online cancellation too, where practical. Louisiana's act starts 1 January 2027 ([Kelley Drye](https://www.kelleydrye.com/viewpoints/blogs/ad-law-access/summer-2026-autorenewal-roundup-nyc-and-louisiana-enact-new-regulatory-requirements)).
- **British Columbia**, since 1 August 2026: clients can cancel a renewing subscription at any time, before or after renewal, without penalty. Terms over 60 days need 30-60 days' notice before renewal ([BC government](https://news.gov.bc.ca/releases/2026AG0057-000915)). Price changes need 30-60 days' notice, and the rules apply once payments pass $50 in total ([Consumer Protection BC](https://www.consumerprotectionbc.ca/consumer-help/subscription-contracts/)).
- **Quebec:** a contract made online needs an online way to cancel, and clients must be told before a promotional price ends ([Consumer Protection Act](https://www.legisquebec.gouv.qc.ca/en/document/cs/P-40.1), ss. 187.28-187.29).
- **Ontario** has its own renewal rules, and a replacement act passed in December 2023 but was not in force in December 2026 ([details](../../03-pet-marketing/memberships-and-subscriptions/legal-and-cancellation.md), [Osler on the older rules](https://www.osler.com/en/insights/updates/automatic-renewals-in-canadian-consumer-protection-law/)). Check the current Act.

**When to send notice of a fee change.** US: **15 to 20 days before.** That fits California (7 to 30 days) and New York (whose window closes at 30 days). British Columbia: 30 to 60 days before, so 35 to 40 is safe. No single date fits all of them. Notice alone may not be enough: New York also needs the member's yes, or a right to cancel with a refund of the unused part ([rules](../../03-pet-marketing/memberships-and-subscriptions/legal-and-cancellation.md)). Check your state or province before you charge the new fee.

Minimum practice everywhere: disclose price, billing date, renewal and how to cancel before taking the card; get a signature or checkbox; send a written confirmation; make cancelling as easy as joining (a text or email must be enough); send notice before any price change; keep the signed terms.

## How a groomer makes money with this

- Choose software that stores cards, retries failed payments and reports unused credits before you sell the first membership.
- Run the four-step failed-payment sequence; most recoverable money comes back in the first ten days (software-billing data).
- Keep a liability ledger for packages and rolled-over credits and move that cash to a separate account.
- Structure every prepaid product as paid value that does not expire plus a bonus that does; have the terms checked once by a local lawyer (a few hundred dollars, unsourced estimate).
- Make cancellation easy and documented. A chargeback or a consumer complaint costs more than one month's fee ([`../no-shows-deposits/chargebacks-and-legal-limits.md`](../no-shows-deposits/chargebacks-and-legal-limits.md)).
- Call every member with no visit in 45 days. Before you offer a date, ask about any change in health, or any bite, since last time. A hurt or ill pet goes to a vet first. If the pet has died or cannot be groomed, stop billing that day and refund unused visits, minimum term or not.
