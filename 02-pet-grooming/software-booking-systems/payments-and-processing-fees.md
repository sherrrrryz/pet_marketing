---
title: Payments and processing fees — effective-rate math for a grooming business
domain: pet-grooming
type: software-booking-systems
angle: payments-and-processing-fees
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [./surcharging-and-cash-discount-rules.md, ./pricing-of-software.md, ./vendor-comparison.md, ./roi.md, ../no-shows-deposits/deposits-and-card-on-file.md, ../no-shows-deposits/chargebacks-and-legal-limits.md, ../staffing-compensation/tips-handling.md, ../pricing/price-increase-playbook.md, ../unit-economics/cost-structure-benchmarks.md, ../financial-management-taxes/]
sourcing: mixed
last_updated: 2026-12-24
---

# Payments and processing fees

On the volumes modelled below, card processing costs several times the subscription. It is also where booking vendors make much of their money: several pet-specific platforms tie features or the lowest price to their own payments product, and several do not publish the rate.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## How a card fee is built

Every published rate is `percentage + fixed fee per transaction`. Three things decide which rate applies:

1. **Card present vs not present.** Tap, dip or swipe is cheapest. Card on file, keyed entry, online prepayment and invoices are "card not present" and cost more.
2. **The fixed fee.** On a $150 groom it is noise. On a $20 nail trim it can double the cost.
3. **Your plan.** Some vendors cut the percentage on higher subscription tiers.

**Effective rate** = total fees ÷ total card volume. It is the only number that lets you compare vendors, and it depends on your ticket size and your mix.

## Published rates (December 2026)

| Processor / platform | Card present | Online | Card on file / keyed | Evidence |
|---|---|---|---|---|
| Square, US, Free plan | 2.6% + 15¢ | 3.3% + 30¢ | 3.5% + 15¢ | [Square pricing](https://squareup.com/us/en/appointments/pricing) (page seen); also on [Square help](https://squareup.com/help/us/en/article/6109-processing-fees) (page seen) |
| Square, US, Plus ($49/location) | 2.5% + 15¢ | 2.9% + 30¢ | 3.5% + 15¢ | [Square pricing](https://squareup.com/us/en/appointments/pricing) (page seen) |
| Square, US, Premium ($149/location) | 2.4% + 15¢ | 2.9% + 30¢ | 3.5% + 15¢ | Same |
| MoeGo Pay (Stripe-based), US | 2.9% + 50¢ | 3.4% + 30¢ | 3.4% + 30¢ | [MoeGo help](https://help.moego.pet/en/articles/11271883-moego-pay-processing-fee-by-client) (page seen; the article says rates can vary by payment method and plan, so confirm yours) |
| Square, Canada (CAD) | 2.5% credit; Interac debit 0.75% + 7¢ | 2.8% + 30¢ | 3.3% + 15¢ | [Square Canada fees](https://squareup.com/ca/en/payments/our-fees) (page seen); cards issued outside Canada add 1.5% |
| Gingr Payments | Not published | Not published | Not published | [Gingr pricing](https://www.gingrapp.com/pricing) (page seen) |
| Vagaro, US | 2.6% + 10¢ (small merchant); 2.29% + 19¢ and $10 a month (large) | Not found | Not found | [Pabau, Sept 2026](https://pabau.com/blog/vagaro-pricing/), a competitor; confirm with Vagaro |
| Time To Pet, US (USD) and Canada (CAD) | 3% + 30¢ | 3% + 30¢ | 3% + 30¢ | [Time To Pet help](https://help.timetopet.com/en/articles/11547742-credit-card-rates) (page seen; no separate in-person rate noted) |
| Pawfinity, Groomer.io, DaySmart | Not published on the pages seen | | | Ask for the rate sheet |

## Worked example 1: a US salon on Square Free

Assumptions (unsourced estimates): $20,000 a month on cards, 250 tickets, $80 average. Mix: 70% tapped at pickup, 20% charged to a card on file, 10% prepaid online.

| Channel | Volume | Tickets | Percentage fee | Fixed fee | Total |
|---|---|---|---|---|---|
| Tap / dip | $14,000 | 175 | 2.6% = $364.00 | 175 × $0.15 = $26.25 | $390.25 |
| Card on file | $4,000 | 50 | 3.5% = $140.00 | 50 × $0.15 = $7.50 | $147.50 |
| Online prepay | $2,000 | 25 | 3.3% = $66.00 | 25 × $0.30 = $7.50 | $73.50 |
| **Total** | **$20,000** | **250** | | | **$611.25** |

Effective rate: $611.25 ÷ $20,000 = **3.06%**, well above the 2.6% headline, because 30% of volume was card-not-present. Annual cost: $7,335.

**Does Square Plus pay for itself on fees alone?** Tap falls to 2.5% ($376.25) and online to 2.9% ($65.50); card on file stays at 3.5% + 15¢. Total $589.25, a saving of $22.00 against a $49 subscription. At this mix the saving is 0.11% of volume, so Plus breaks even on fees at about $49 ÷ 0.0011 = **$44,500 a month**. Below that, buy Plus for its features (no-show fees, multi-staff booking), not for the rate.

## Worked example 2: the same salon on MoeGo Pay

| Channel | Volume | Tickets | Percentage fee | Fixed fee | Total |
|---|---|---|---|---|---|
| Card present | $14,000 | 175 | 2.9% = $406.00 | 175 × $0.50 = $87.50 | $493.50 |
| Not present | $6,000 | 75 | 3.4% = $204.00 | 75 × $0.30 = $22.50 | $226.50 |
| **Total** | **$20,000** | **250** | | | **$720.00** |

Effective rate **3.60%**. Difference from Square Free: $108.75 a month, **$1,305 a year**. That is about three quarters of the $149 reported for MoeGo's salon Growth plan, on top of the plan itself. It may still be worth it for route optimisation, the pet record and no-show tooling, but the true price of the platform is subscription plus processing gap. Put both in the ROI calculation in `./roi.md`. These are the rates on a help article, not a quote: ask whether your volume qualifies for lower ones.

**The gap depends on ticket size.** On the tapped part of the volume, MoeGo costs 0.3 points plus 35¢ more per ticket: about 59¢ on an $80 groom and 80¢ on a $150 one. A salon with 250 tickets of $80 therefore loses more to the fixed fee than to the percentage.

**Vagaro US, tapped volume only:** $14,000 × 2.6% + 175 × $0.10 = $381.50, about $9 less than Square Free. Its card-on-file rate was not found, so no total is given.

## The fixed fee and small tickets

| Ticket | Square Free, tapped | MoeGo Pay, card present |
|---|---|---|
| $20 nail trim | $0.67 (3.35%) | $1.08 (5.40%) |
| $80 full groom | $2.23 (2.79%) | $2.82 (3.53%) |
| $150 large-breed groom | $4.05 (2.70%) | $4.85 (3.23%) |

A walk-in nail business with a $20 ticket pays almost twice the effective rate of a doodle salon. Fixes: bundle (nails + ears + teeth at $35), sell prepaid nail-trim punch cards so one card charge covers six visits (see `../recurring-revenue-programs/bath-packages-and-prepaid-bundles.md`), or accept that small tickets are a traffic driver.

## Tips are processed too

An $80 groom with a $15 tip is a $95 charge: $2.62 on Square Free, of which about $0.39 is the cost of processing the tip. On $3,000 of monthly card tips that is about $78 a month the business pays to pass tips through. Whether an employer may deduct the card fee from an employee's tip depends on jurisdiction: federal rules permit deducting the actual fee, while some states prohibit any deduction (unsourced; check your state labour agency and `../staffing-compensation/tips-handling.md`).

## Worked example 3: Canada

Canadian salons have a cheap rail the US lacks: Interac debit. Assumptions (unsourced estimates): CAD $20,000 a month, 250 tickets; 50% Interac tapped, 35% credit tapped, 15% card on file. Rates from [Square Canada](https://squareup.com/ca/en/payments/our-fees) (page seen).

| Channel | Volume | Tickets | Fee |
|---|---|---|---|
| Interac debit, in person | $10,000 | 125 | 0.75% = $75.00 + 125 × $0.07 = $8.75 → $83.75 |
| Credit, in person | $7,000 | 88 | 2.5% = $175.00 |
| Card on file | $3,000 | 37 | 3.3% = $99.00 + 37 × $0.15 = $5.55 → $104.55 |
| **Total** | **$20,000** | **250** | **$363.30** |

Effective rate **1.82%**, about 40% lower than the US example. The lever in Canada is channel mix: every $1,000 moved from card on file to Interac at the counter saves roughly $25. The tension is that card on file is also your no-show protection; keep the card on file for enforcement and let the client tap debit at pickup. Before choosing a US-built platform, confirm its terminal accepts Interac in person; what was found per vendor is in `./vendor-comparison.md`.

## Processor lock-in and the questions to ask

Most grooming platforms tie deposits, card on file and no-show fees to their own payments product. MoeGo's help centre states that its online-booking payment options (other than "no payment") require its in-house payments ([MoeGo help](http://help.moego.pet/en/articles/13779228-online-booking-payment-settings), as verified in `../no-shows-deposits/software-implementation.md`). Ask:

1. What are my card-present, online and card-on-file rates, in writing?
2. Is there a monthly minimum, PCI fee, statement fee or terminal rental?
3. How fast are payouts, and is instant payout extra?
4. What is the chargeback fee? (Square states none: see `../no-shows-deposits/chargebacks-and-legal-limits.md`.)
5. If I leave, can stored cards be migrated to my new processor? (See `./migration-playbook.md`.)
6. Can I bring my own processor, and which features stop working if I do?
7. At what volume do rates become negotiable?
8. Can the machine give a refund without a passcode, and how do I turn that off?

## Five ways to lower the effective rate without annoying clients

1. **Tap at pickup by default; charge the stored card only for no-shows, memberships and express checkouts,** and only where the client agreed in writing to that charge. A person checks each no-show fee first. In the US example, moving half the card-on-file volume ($2,000) to tap saves about $18 a month.
2. **Take deposits as part of the final bill,** not as a separate later charge, when the software allows a hold or pre-authorisation: one fixed fee instead of two.
3. **Sell packages and memberships** so one charge covers several visits. Keep the discount to 5% where groomers earn commission, and set the money aside: you owe those visits until they are done.
4. **In Canada, prompt for debit:** "Tap debit or credit?"
5. **Re-quote annually.** Above roughly $250,000 a year, ask for custom pricing; Square says it may be available at that level ([Square](https://squareup.com/us/en/appointments/pricing), page seen).

Passing the fee to clients is a separate decision with legal rules: `./surcharging-and-cash-discount-rules.md`.

## How a groomer makes money with this

- Compute your effective rate this week: last month's total fees ÷ total card volume from your processor report. Under 2.9% is good for a US salon with card on file in the mix (unsourced benchmark); above 3.3%, find out which channel is driving it.
- Before switching platforms, rerun worked example 1 with your own volume, ticket count and mix for each vendor. Add the difference to the subscription price.
- Raise (with 30 to 60 days' notice) or bundle any service under $25: the fixed fee is eating 3% to 5% of it.
- A salon doing $240,000 a year on cards that cuts its effective rate from 3.4% to 2.9% keeps $1,200 a year, the profit on roughly 33 extra $80 grooms at about $36 contribution each (the model in `./roi.md`).
