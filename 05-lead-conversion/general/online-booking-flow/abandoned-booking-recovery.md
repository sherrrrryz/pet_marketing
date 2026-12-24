---
title: Abandoned booking recovery
domain: lead-conversion
layer: general
type: online-booking-flow
angle: abandoned-booking-recovery
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [benchmarks.md, forms-and-fields.md, friction-audit.md, deposits-and-card-on-file.md, ../follow-up-cadences/stopping-rules.md, ../calling-texting-compliance/tcpa-and-consent.md, ../calling-texting-compliance/consent-language-templates.md, ../lead-tracking-crm-pipeline/pipeline-stages.md, ../../pet-industry-specifics/grooming-software-lead-capture/feature-comparison.md]
builds_on: []
sourcing: mixed
last_updated: 2026-12-24
---

# Abandoned booking recovery

An abandoned booking is a person who opened your online booking flow, got part of the way, and left without a confirmed appointment. They are the warmest leads you will ever lose: they picked you, picked a service, and often typed in a phone number. This file covers what software can capture, when and what to send, what recovery to expect, and the math. The reasons people leave in the first place are in [friction-audit.md](friction-audit.md) and [benchmarks.md](benchmarks.md); fix those too, because recovery only wins back a share of the leak.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [house rules](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/house-rules-at-a-glance.md).

## What can be captured, and when

You can only recover someone you can contact. Whether you can depends on where in the flow the phone number or email is asked for and whether your software saves partial entries.

Two vendors document how their capture works:

| | MoeGo (pet grooming software) | Zenoti (salon, spa, medspa) |
|---|---|---|
| When a record is created | After the client has been away from the booking flow for 1 hour | When a guest leaves a booking unfinished |
| What is saved | Date and time, the step they left at, name, pet, phone number, service type, status | A pre-filled return page that takes the guest back to where they stopped |
| Automatic message | One text per abandoned attempt, sent 10 minutes to 24 hours after, or at a set daily time | Email reminder, typically about 2 hours after, with optional follow-ups and optional offer |
| Statuses | Abandoned, Contacted, Recovered | Dashboard of recovered bookings and revenue |
| Limits | Growth plan and above; list keeps 30 days; texts to brand-new visitors are US-only | No recovery rate published |
| Source | [MoeGo help centre](https://help.moego.pet/en/articles/13764433-online-booking-abandoned-booking), [scheduled recovery messages](https://help.moego.pet/en/articles/16730431-set-up-scheduled-recovery-messages) | [Zenoti product page](https://www.zenoti.com/platform/abandoned-cart-recovery) |

MoeGo records which step was abandoned: address, pet, service, staff, time, extra pet details, personal details, or the payment requirement. That step is the most useful field on the list, because it tells you both what to say and what to fix.

**If your software has no such feature,** you can get most of the benefit by design: make step one of the flow "first name and mobile number" and have the form notify you when step one is submitted without a booking following. This is a deliberate exception to the "ask as little as possible" rule in [forms-and-fields.md](forms-and-fields.md); a name and a mobile number are the two fields worth asking early. A comparison of what grooming platforms capture is in the Layer 2 [feature comparison](../../pet-industry-specifics/grooming-software-lead-capture/feature-comparison.md).

## Consent comes first

A text to someone who typed a number and then left is a text to a person who has not become a customer. MoeGo itself labels these messages "marketing SMS" and tells the business to confirm it has the right to contact the recipient. Put a consent box beside the phone field, unticked: "☐ [Business name] may text me about this booking, including automated messages if I don't finish it. Consent is not a condition of purchase. Msg frequency varies. Msg & data rates may apply. Reply STOP to opt out, HELP for help." Text only people who tick it, save the date it was accepted, and keep recovery messages about the booking they started, not about promotions. The rules and wording are in [tcpa-and-consent.md](../calling-texting-compliance/tcpa-and-consent.md) and [consent-language-templates.md](../calling-texting-compliance/consent-language-templates.md). This is not legal advice.

## Timing

Published guidance is thin and comes from vendors:

- Zenoti's default first reminder goes out about 2 hours after abandonment ([Zenoti](https://www.zenoti.com/platform/abandoned-cart-recovery)).
- In MoeGo's case study of a mobile groomer, the owner's rule was to message as soon as the abandoned booking appeared, late evening included ([MoeGo, December 2023](https://www.moego.pet/blog/ruff-life-abandoned-booking-list)).
- MoeGo's automation allows 10 minutes to 24 hours. Its help pages show no quiet-hours setting for that delay, so a late-night visitor could get a late-night text. Choose the weekday daily-time option at 10 a.m. instead.

A working schedule (unsourced estimate, built on the speed-to-lead logic in this domain):

| Touch | When | Channel | Purpose |
|---|---|---|---|
| 1 | 30–60 minutes after they leave (MoeGo's list shows them after 1 hour), between 10am and 7pm local time, Monday to Saturday, never on a legal holiday; otherwise 10am the next open day | Text, only if they ticked the consent box | Offer help with whatever stopped them |
| 2 | Day 1, same hours | Email, or a short call if you have no email address | Link back, and answer the most common question |
| 3 | Day 3, same hours | Text, same condition | Ask the safety questions, then offer two concrete times |
| Stop | After touch 3 | | Stop here. A "coat is due" message at day 35–45 is marketing: send one only if they also agreed to marketing texts, because the box above covers this booking only; see [stopping-rules](../follow-up-cadences/stopping-rules.md) |

This is Track C in the [cadence playbook](../follow-up-cadences/cadence-playbook.md). Do not message inside the first 10 minutes. Many people leave to check a calendar or find a card and come back on their own; a text at minute two feels like being watched.

## Templates by abandoned step

One generic message works. A message matched to the step works better because it answers the actual snag.

Add "Reply STOP to opt out" to the first text and to every automated one, unless your software adds it. In Canada, every one of these texts also needs your business name, a way to contact you and an unsubscribe line ([CASL](../calling-texting-compliance/canada-casl.md)).

The messages below that lead to a time ask about bites, health, age and vaccines first. If the form already has clear answers, send the times instead. Never automate a message that names a time. A bite that broke skin: refer to a vet clinic that grooms. Sick or hurt: vet first.

**Generic (any step)**

> Hi [Name], it's [You] at [Salon]. I saw you started booking for [pet] and didn't get to the end. Can I help finish it? Tell me a day that suits, plus [pet]'s age, any health problems or bites, and whether vaccines are up to date. If your pet is hurt or unwell, please call your vet instead. If that's all clear, I'll send you times.

**Left at the time step (no time suited them)**

> Hi [Name], [You] at [Salon]. Looks like the times online didn't work for you. I have a couple that aren't shown. How old is [pet], any health problems or bites, and are vaccines up to date? If your pet is unwell, please call your vet instead. If that's all clear, I'll send them over. Or shall I text you if something sooner opens?

**Left at the service or price step**

> Hi [Name], [You] at [Salon]. Not sure which service fits [pet]? Tell me the breed and when the last groom was and I'll tell you the right one and the price range.

**Left at the pet details or forms step**

> Hi [Name], [You] at [Salon]. The form's a bit long, sorry. We can finish by text: how old is [pet], any health problems, ever snapped or bitten, and are vaccines up to date? If your pet is hurt or unwell, please call your vet instead. If that's all clear, I'll send you two times.

**Left at the deposit or card step**

> Hi [Name], [You] at [Salon]. One thing people ask at the card step: the $[25] deposit comes straight off your bill and is refundable up to [48 hours] before. Want me to send the link again, or is something else in the way?

In Quebec, do not use this line: you may not keep a deposit ([why](../../pet-industry-specifics/grooming-booking-policies-at-first-contact/deposit-for-new-clients.md)).

**Touch 3 (day 3)**

> Hi [Name], it's [You] at [Salon], last note from me. I still have a couple of openings. How old is [pet], any health problems or bites, and are vaccines up to date? If your pet is hurt or unwell, please call your vet instead. If that's all clear, I'll send you two times. If now isn't the time, no problem at all.

Do not open with a discount. The person was booking at full price; the barrier is usually a snag, not the price. Zenoti lets you attach an offer to follow-ups; if you use one, keep it to touch 3, to new clients, and to people who agreed to marketing texts or by email.

## What recovery to expect

There is no independent benchmark. What exists:

- **One case.** The Ruff Life Mobile Grooming found 332 abandoned bookings on its list in 30 days and recovered 121 of them, worth $22,935 ([MoeGo, December 2023](https://www.moego.pet/blog/ruff-life-abandoned-booking-list)). That is 121 ÷ 332 = 36% and about $190 per recovered booking (mobile prices). It is a single business, chosen and published by the vendor, with an owner who replied within minutes at all hours. A later MoeGo post describes the 332 as bookings recovered ([MoeGo, March 2026](https://www.moego.pet/blog/abandoned-booking-recovery-pet-care)); the original case study says 332 were found and 121 recovered.
- **One vendor average.** Zenoti puts abandoned-booking recovery at about $800 per location per month for businesses that use it, from its 2026 benchmark report, with no sample or method given ([Zenoti](https://zenoti.com/thecheckin/salon-medspa-booking-flow-revenue/)).

Two cautions when reading "recovered". Some of those people would have come back and booked anyway, so the software's recovered count overstates what the message caused. And existing clients who abandon are nearly certain to rebook; the real prize is new visitors. For planning, assume 10–20% of contactable abandoners book because of your follow-up (unsourced estimate), and measure your own.

## Worked math

Assumptions (unsourced estimates unless noted): 120 booking starts a month; half complete, so 60 are abandoned; 60% of those left a mobile number, so 36 are contactable; half of the 36 are new visitors. First ticket $85. Expected first-year value of a booked new client $322 ([standard assumptions](../funnel-metrics-and-benchmarks/standard-assumptions.md)).

- Follow-up causes 15% of the 18 new visitors to book: 2.7 clients a month.
- First-year revenue: 2.7 × $322 = $870. First-year margin: 2.7 × $135 = **about $365**.
- Existing clients are left out, because most would have rebooked anyway.

So each month of follow-up adds about $365 of margin, collected over the following year. At 5% it is 0.9 clients and about $120; at the 36% of the MoeGo case, 6.5 clients and about $875. Compare the low case with the extra monthly price of the software tier before you upgrade for this feature.

## Use the list to fix the flow

Once a month, tally the abandoned step for every record.

| If most abandon at… | Likely cause | Fix |
|---|---|---|
| Time selection | Nothing soon enough, or prime times hidden | Hold back new-client slots; show the next three openings first |
| Service selection | Menu too long or unclear | Cut to 3–5 choices with one-line descriptions |
| Pet or personal details | Too many required fields | Move everything optional to after confirmation ([forms-and-fields](forms-and-fields.md)) |
| Account or login | Password wall | Guest booking ([account-creation-and-guest-checkout](account-creation-and-guest-checkout.md)) |
| Payment | Deposit unexplained, or distrust | Explain beside the field ([deposits-and-card-on-file](deposits-and-card-on-file.md)) |

A step that accounts for more than about 40% of abandonments (unsourced threshold) is the one to change first.

## Metrics

| Metric | Formula |
|---|---|
| Abandonment rate | Abandoned ÷ booking starts |
| Contactable share | Abandoned with phone or email ÷ abandoned |
| Contact rate | Contacted within 1 business hour ÷ contactable |
| Recovery rate | Booked within 7 days of contact ÷ contacted |
| Recovered revenue | Recovered bookings × ticket, new and existing shown separately |

Record abandoned bookings as leads in the pipeline with source "abandoned online booking" so they are not lost between the booking tool and the inbox ([pipeline-stages](../lead-tracking-crm-pipeline/pipeline-stages.md)).

## How a groomer makes money with this

- Check today whether your booking software has an abandoned-booking list. If it does and you have never opened it, open it: there may be a month of warm leads sitting there.
- Turn on the single automatic text only if you can keep it inside 10 a.m.–7 p.m., Monday to Saturday, and off on legal holidays. If your software cannot, use a fixed 10 a.m. weekday time. Add the consent box beside the phone field.
- Give one person the job of working the list twice a day: the first text if it was not automated, then the day-1 and day-3 follow-ups, then stop. Text only people who ticked the consent box.
- Use step-matched wording; offer to finish the booking by text rather than sending people back to the form that stopped them.
- Count recovered new clients separately from existing clients, and judge the routine on new clients.
- Tally the abandoned step monthly and change the worst step. Recovery returns a fraction; removing the snag returns all of it.
