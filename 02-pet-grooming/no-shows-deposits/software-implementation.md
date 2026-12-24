---
title: How booking software implements no-show protection (tools and vendors)
domain: pet-grooming
type: no-shows-deposits
angle: software-implementation
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [./deposits-and-card-on-file.md, ./reminder-cadence.md, ./chargebacks-and-legal-limits.md, ./metrics-and-revenue-impact.md, ../software-booking-systems/, ../capacity-scheduling/waitlists-and-fill-the-gaps.md, ../../04-ai/]
sourcing: web-researched
last_updated: 2026-12-24
---

# How booking software implements no-show protection

A policy on paper only works if the software collects the card, shows the policy, logs the consent, sends the reminders and lets you charge the fee in two clicks. This file covers what the main platforms do, checked against their own pages, and a setup checklist that applies to any of them. A full vendor comparison and pricing live in `../software-booking-systems/`.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The eight features that matter (requirements list)

| # | Feature | Why it matters |
|---|---|---|
| 1 | Card capture at online booking and by staff | No card, no fee |
| 2 | Policy shown with a required checkbox, logged with timestamp | Dispute evidence |
| 3 | Deposit / prepay options, fixed or percentage | New clients, peak days |
| 4 | Different rules by client group (new, flagged, trusted) | Protects regulars from friction |
| 5 | Automated reminders with reply-to-confirm | Converts no-shows to early cancels |
| 6 | One-click "mark no-show and charge fee" | Fees actually get charged |
| 7 | Waitlist with instant notify, where a person confirms only after asking about any change in health, or any bite, since last time | Refills cancelled slots |
| 8 | No-show / cancellation report by client and by groomer | Measurement, three-strike list |

## What specific platforms do

### MoeGo (pet-specific)
Verified from MoeGo's help centre:
- **Online-booking payment options:** full prepayment, fixed deposit or percentage deposit; pre-authorization that holds the full ticket amount 24 hours before the appointment and captures when the appointment is finished; card on file with nothing charged; or no payment. All except "no payment" require its in-house payments product ([MoeGo help](http://help.moego.pet/en/articles/13779228-online-booking-payment-settings)).
- **Client targeting:** one general rule plus one custom rule for a group — new visitors, or existing clients filtered by criteria including unpaid invoices, no-shows and cancellations ([MoeGo help](http://help.moego.pet/en/articles/13779228-online-booking-payment-settings)). This is how you require a deposit from new or flagged clients only.
- **Gotcha:** do not assume a prepayment or deposit puts a card on file. A client who prepays online has the card saved only if they choose to save it ([MoeGo help](https://help.moego.pet/en/articles/11381543-online-booking-prepayment)). Card on file and pre-auth do save it ([MoeGo help](http://help.moego.pet/en/articles/13779228-online-booking-payment-settings)).
- **Charging a fee:** tick "Mark as No-Show" when cancelling, optionally add a fee; or do it later from the client profile. MoeGo says you may need a card on file and a signed policy agreement ([MoeGo help](https://www.moego.pet/help/en/articles/13928127-appointment-cancel-no-show)).
- **Commission:** no-show fees are excluded from groomer commission by default, with a workaround using a "No-Show Fee" service ([MoeGo help](https://www.moego.pet/help/en/articles/13928127-appointment-cancel-no-show)).
- **Text cancellation:** clients can reply N to cancel if the reminder template includes that variable; remove it to prevent text cancellations. Cancelling a paid appointment does not refund automatically ([MoeGo help](https://www.moego.pet/help/en/articles/13928127-appointment-cancel-no-show)).

### Square Appointments (general, widely used by solo groomers)
Verified from Square's help centre:
- **Plans:** showing a policy and requiring full prepayment work on the free plan; holding a card for no-show protection needs Appointments Plus or Premium (or the equivalent Square plan with advanced bookings) ([Square](https://squareup.com/help/us/en/article/5493-set-a-custom-cancellation-policy-with-square-appointments)).
- **Window:** cut-off selectable from one hour to two weeks.
- **Fee types:** flat per appointment, flat per service (every service needs a fee set), or a percentage of each service price.
- **Timing:** a cancellation fee can be charged up to 14 days after the appointment.
- **Gotcha:** a held card covers that single appointment and is not saved for later charges unless the client chooses to save it ([Square](https://squareup.com/help/us/en/article/5493-set-a-custom-cancellation-policy-with-square-appointments)). A [Square community thread](https://community.squareup.com/t5/Appointments-Bookings/How-do-I-charge-my-client-with-a-no-show-or-cancellation-fee/m-p/849513) includes a user's report that appointments booked by hand on a phone or tablet bypass the card requirement (September 2026; a user's post, not Square documentation, so test it in your own account) — so phone bookings need a deliberate step: send the client a booking or card link.
- **Disputes:** no dispute fee; 7 days to respond ([Square](https://squareup.com/help/us/en/article/3882-payment-disputes-and-chargebacks)).

### Booksy (general beauty; some groomers use it)
From Booksy's feature page: deposits set as a percentage and applied at checkout; cancellation fees requiring a card on file, with your choice of services, percentage and notice period; fees processed, waived, or charged automatically; a "Trusted Clients" setting that lets loyal clients skip prepayments and cancellation fees ([Booksy](https://biz.booksy.com/en-us/features/no-show-protection)).

### Gingr (pet-care; stronger in daycare/boarding with grooming)
From Gingr's own articles: deposit collection and tracking at booking, cards on file, policy acknowledgement during booking, reminders with reply-YES confirmation and click-to-reschedule, a waitlist with instant notifications, and analytics for no-show patterns ([Gingr](https://www.gingrapp.com/blog/how-to-reduce-no-shows-cancellations-in-pet-grooming)).

### GlossGenius (beauty; for comparison)
Card on file can be required for new clients, all clients or nobody; deposits are set per service and processed at 3.4% + $0.15; the policy displays across booking, confirmations and reminders ([GlossGenius](https://glossgenius.com/no-shows-protection-card-on-file)).

### Groomer.io (pet-specific)
Its help centre describes "DePAWsits": a set-amount deposit, from new customers only or from everyone, taken with a card on file during online scheduling. Staff can also take one on a manual booking. The deposit comes off the bill if the client attends, and you choose to keep or refund it after a no-show or late cancel ([Groomer.io help](https://help.groomer.io/depawsits), iOS v2 article). Card on file runs through its Square connection ([Groomer.io help](https://help.groomer.io/square)). A separate no-show fee button was not seen.

### DaySmart Pet (pet-specific)
Its payments page advertises "No-Show Protection": collecting deposits and storing payment details for potential cancellation fees ([DaySmart Pet](https://www.daysmart.com/pet/solution/payments/)). It does not show the steps, limits or plan required.

### PetLinx and Pawfinity
PetLinx advertises SMS and email reminders and included online booking, and a client review mentions attaching the cancellation policy to boarding reminders ([PetLinx](https://www.petlinx.com/)). No deposit or no-show fee feature was seen. Pawfinity's [features page](https://www.pawfinity.com/features/) says nothing about deposits, stored cards or no-show fees. That does not mean they are absent: ask both vendors about the eight features above. 123Pet and Time To Pet were not checked.

## Feature matrix (verified items only)

| Feature | MoeGo | Square Appointments | Booksy |
|---|---|---|---|
| Card on file without charge | Yes | Yes (paid plan; per-appointment hold unless client saves card) | Yes |
| Deposit: fixed / percentage | Both | Full prepay on free plan; fee as flat or % | Percentage |
| Pre-auth hold | Full ticket, 24 h before | Not confirmed | Not confirmed |
| Different rule for new or flagged clients | Yes (one custom group) | Not confirmed | Trusted-client exemption |
| Auto-charge fee | Manual, at or after cancellation | Prompted; within 14 days | Auto or manual |
| Window options | Custom policy text | 1 hour to 2 weeks | Custom notice period |

"Not confirmed" means not seen in the pages read, not that the feature is absent.

## Setup checklist (any platform) — about two hours

**Before you switch anything on:**

- Leave automatic fee charging off. A person should first rule out an emergency, the pet's death, a refilled slot, a first miss, your own mistake or an injury, then message the client.
- In Quebec, set no fixed or percentage fee and no forfeited deposit ([Quebec](../canada-specifics/quebec.md)).
- Learn how to pause every message, charge and future booking for one pet. Do it the same day after a death, an injury or a complaint.
- Copy over existing text opt-outs. "Slot opened" texts are marketing: send them only to clients who gave written marketing consent, with your business name and "Reply STOP to opt out".
- Test with your own number (step 10) before real clients get any message.

1. Turn on integrated payments; confirm the card-not-present rate and the dispute fee.
2. Paste the policy (`./policy-design.md`) into the online-booking policy field; enable the required checkbox.
3. Set the cancellation cut-off (24 h; 48 h for long services if the software allows per-service rules).
4. Set the fee type: percentage of service at 50%, or a flat fee per service if percentage is not available across services.
5. Set the default rule to card on file; add a deposit rule for new clients; add a prepay rule for flagged clients (or tag them and handle manually).
6. Add the card-authorization paragraph (`./deposits-and-card-on-file.md`) to the intake form and require a signature.
7. Build the reminder sequence (`./reminder-cadence.md`): confirmation, 7-day, 48-72-hour reply-to-confirm, 24-hour, morning-of.
8. Turn on the waitlist, and the "slot opened" notification for clients with written marketing consent only.
9. Decide whether collected fees count toward commission and configure it.
10. Test as a fake client: book online, check what the client sees, cancel inside the window, charge the fee, read the receipt, refund it.
11. Train staff on the phone-booking gap: every phone booking gets a card link before it is confirmed.
12. Save the monthly report: no-shows and late cancels by client and by groomer.

## If you have no booking software

- Take cards through your processor's virtual terminal or invoice links (Square and Stripe both offer payment links); never write card numbers down.
- Send deposit requests as an invoice: "Deposit to hold [date]".
- Use a signed paper or e-sign service agreement with the policy on the signature page.
- Set reminders manually with scheduled texts; it works up to about 6 dogs a day, then becomes the reason to buy software.

## Cost versus payoff

Grooming software typically runs tens to low hundreds of dollars a month depending on seats and messaging (see `../software-booking-systems/pricing-of-software.md`). Against model B in `./cost-of-no-shows-math.md` — moving from 6% to 3% recovers $3,672 a year, or about $300 a month, and from 10% about $700 a month. Compare that with the subscription.

## How a groomer makes money with this

- Audit your current software against the eight-feature list; then switch on what is missing one feature at a time, after the checks above the setup list. Most shops are paying for no-show tools they never configured.
- Close the phone-booking gap: no card, no confirmed appointment.
- Use group rules so only new and flagged clients see a deposit.
- Run the fake-client test before going live; a broken checkbox or missing card step will leave you without evidence in a dispute.
- Pull the by-client report monthly and act on it (`./three-strike-and-firing-clients.md`).
