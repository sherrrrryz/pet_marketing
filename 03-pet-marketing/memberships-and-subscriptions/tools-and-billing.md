---
title: Membership Tools and Billing - Software, Fees and Failed-Payment Recovery
domain: pet-marketing
type: memberships-and-subscriptions
angle: tools-and-billing
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [launch-playbook.md, pricing-math.md, prepaid-bundles.md, legal-and-cancellation.md, sales-scripts.md, ../grooming-marketing-software-stack/_overview.md, ../reminders-email-sms-winback/_overview.md, ../../02-pet-grooming/_taxonomy.md, ../../04-ai/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Membership Tools and Billing

Software features and prices change often. Everything below was checked in December 2026 against the linked vendor pages; confirm before you buy. For the wider software comparison see [grooming-marketing-software-stack](../grooming-marketing-software-stack/_overview.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What the system must do

| Requirement | Why it matters | Ask the vendor |
|---|---|---|
| Store a card and charge it automatically on a schedule | The definition of a membership | Weekly, monthly, annual? Charge on signup date or a fixed day? |
| Track included visits or credits per client and apply them at checkout | Otherwise staff forget and charge twice or not at all | Are credits per pet or per client? Do they expire automatically? |
| Member discount applied automatically to add-ons | Removes checkout errors | Can discounts target specific services? |
| Pause, cancel, refund | Legal and service requirement | Can the client do it online, or only staff? |
| Failed-payment handling | About a third of subscription churn is payment failure ([Recurly, 2026](https://www.recurly.com/research/churn-rate-benchmarks)) | Automatic retries? Card updater? Alerts? |
| Recorded consent | Required for auto-renewal compliance | Is there a signed or ticked agreement stored with a timestamp? |
| Reports | You cannot manage churn you cannot see | MRR, active members, cancellations, failed charges, utilization |
| Proration | Mid-month joiners | Automatic or manual? |

## What specific tools do (as documented)

### MoeGo

- Memberships require the Ultimate+ plan, the Smarter Invoice feature and MoeGo Pay with a saved client payment method ([MoeGo Help Center](https://help.moego.pet/en/articles/13526611-memberships-overview)).
- Benefits can be discounts and service credits; unused benefits expire on a schedule the plan sets; eligible credits can be converted to store credit.
- Plans can be sold from the web app, a client-specific link or online booking. The mobile business app only shows a membership already applied at checkout; it cannot sell, apply or manage one, so mobile groomers need the web version for that.
- Pause freezes both billing and benefits. Cancellation can be immediate or at period end. A cancelled membership cannot be reactivated; the client buys a new one.
- **Clients cannot pause, cancel, refund or change their payment method themselves; staff must do it.** That makes your stated cancellation channel (text, email, in person) and response time important; see [legal-and-cancellation.md](legal-and-cancellation.md).
- Memberships attach to the client profile, not to individual pets.
- Packages (prepaid bundles) are a separate feature listed for Growth, Ultimate and Enterprise plans, in beta and desktop-only at the time of the help article ([MoeGo Help Center](https://help.moego.pet/en/articles/11381640-moego-package-beta-overview)).

### Gingr

- Memberships give recurring credits and perks with automated renewals; grooming memberships provide a set number of monthly credits, and daycare plans can renew weekly or monthly ([Gingr blog](https://www.gingrapp.com/blog/offer-pet-parents-more-value-with-memberships-gingr)).
- Mid-cycle joiners are charged a prorated amount with prorated benefits.
- Multi-pet household pricing is supported, with credits deducted across pets.
- Pet parents can manage credits through the Gingr app. The post does not say whether they can enroll there; ask.
- "Memberships and packages" appear as a plan feature on Gingr's pricing page ([Gingr pricing](https://www.gingrapp.com/pricing)).

### Square (Appointments)

- Packages (prepaid bundles) are available on Appointments Plus and Premium; expiry can be at most one year from purchase; quantity, contents and expiry cannot be edited after creation; the initial sale pays no staff commission unless you change the setting ([Square Help](https://squareup.com/help/us/en/article/8268-create-and-manage-packages-with-square-appointments)).
- Recurring charges can be run as Square subscriptions or recurring invoices. Square's help center lists subscription payments at 3.3% + 30 cents and card-on-file payments at 3.5% + 15 cents on legacy plans, with rates varying by plan ([Square Help](https://squareup.com/help/us/en/article/5068-fees-and-pricing); check your dashboard).
- Square does not track "one groom every six weeks" as a membership benefit the way a grooming platform does; you would track visits with a package or manually. (Author's reading of the help pages; verify in a trial.)

### Stripe Billing (behind many tools, or direct)

- Smart Retries is on by default for new accounts and retries a failed charge up to 8 times within 2 weeks; Stripe does not retry hard declines ([Stripe docs](https://docs.stripe.com/billing/revenue-recovery/smart-retries)).
- Stripe also offers automatic card updates when a customer's bank issues a new card number.

### Others

DaySmart Pet's and Pawfinity's membership billing was not checked for this file. Ask each the questions in the table above.

### Low-tech fallback

A home-based groomer with 10 to 20 members can run a plan with any processor that supports recurring invoices plus a spreadsheet: member, pet, plan, monthly amount, billing day, visits included, visits used, next visit, consent date. It works until about 25 members (unsourced estimate); beyond that, errors cost more than software.

## Processing cost per member

Example: $58 plan on a 3.3% + 30 cents rate.

- Per charge: $58 x 0.033 + $0.30 = **$2.21**
- Per year: 12 charges = **$26.57**
- The same client paying per visit, 8.67 visits at $85 on an in-person rate of 2.6% + 15 cents ([Square Help](https://squareup.com/help/us/en/article/5068-fees-and-pricing), Free and legacy plans): $2.36 x 8.67 = $20.46

A monthly plan costs about $6 a year more to process than pay-per-visit at the same cadence. That is small, but on a $39 plan the 30-cent fixed fee is noticeable (4.1% effective). Annual prepay removes 11 of the 12 fixed fees.

## Failed-payment (dunning) process

Involuntary churn is the easiest churn to fix. Car-wash operators, who run very large card-on-file programs, recommend retrying declined cards for 14 days or longer, warning members before a card expires, and using a processor-side card updater ([DRB](https://drb.com/resources/learning_library/stopping_the_silent_enemy_of_unlimited_car_wash_plans)).

| Day | Action |
|---|---|
| -30 | Automated "your card expires next month" message if your system knows the expiry |
| 0 | Charge fails. Automatic retry schedule begins. Friendly SMS with an update link |
| 3 | Second message |
| 7 | Phone call; offer to take a new card or pause |
| At next visit | Flag on the appointment: collect card at drop-off |
| 14 | Pause the plan, release future reserved slots, send the "nothing owed" message |

Scripts are in [sales-scripts.md](sales-scripts.md). Keep the dog's next appointment on the books during the 14 days; cancelling it turns a payment problem into a lost client.

## Monthly report to pull

| Metric | Source | Healthy direction |
|---|---|---|
| Active members and MRR | Membership report | Up |
| New, paused, cancelled | Membership report | New greater than cancelled |
| Failed charges and recovered charges | Payments report | Recovery above 70% within 14 days (unsourced target) |
| Visits redeemed / visits included | Appointment report | 85 to 100% |
| Add-on revenue per member visit | Sales report | At or above non-member |
| Outstanding package liability | Package report | Stable relative to monthly sales |

## Setup checklist

- [ ] Plans created with correct cadence (13 visits for 4-week plans)
- [ ] Terms attached to the signup flow and consent stored
- [ ] Test member run through every state: signup, renew, fail, retry, pause, resume, cancel, refund
- [ ] Staff permissions: who can cancel and refund
- [ ] Cancellation requests routed to one inbox or number and handled within one business day
- [ ] Failed-payment alerts go to a named person
- [ ] Calendar hold for the monthly report

## How a groomer makes money with this

- Before choosing software, run the eight-question table against two vendors; the answers on client self-cancel, per-pet credits and failed-payment retries decide more than price does.
- Turn on automatic retries and a card updater wherever available, and run the 14-day dunning table; every recovered $58 charge is a member you did not have to resell.
- Offer annual prepay to cut processing fees and eliminate card failures for those members. If you pay groomers commission, do not give a free month on groom plans ([why](pricing-math.md)).
- Pull the monthly report and compare visits redeemed with visits included; low utilization is an early warning of cancellations (our judgment, unsourced).
- Use AI assistance to draft dunning messages or reconcile exports if your tool lacks reports (see [04-ai](../../04-ai/_taxonomy.md)).
