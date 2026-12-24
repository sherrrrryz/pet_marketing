---
title: CRM Fundamentals for a Grooming Business
domain: marketing
type: marketing-automation-crm
angle: crm-fundamentals
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [./fundamentals.md, ./data-hygiene-and-fields.md, ./booking-software-as-crm.md, ./tools-and-vendors.md, ./lead-pipeline.md, ../email-sms-marketing/segmentation.md, ../customer-lifetime-value-unit-economics/clv-calculation.md, ../customer-lifetime-value-unit-economics/cohort-analysis.md, ../../04-ai/ai-x-marketing/ai-crm-and-marketing-automation/all-in-one-smb-crms.md, ../../02-pet-grooming/]
sourcing: mixed
last_updated: 2026-12-24
---

# CRM Fundamentals for a Grooming Business

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What a CRM has to do here

A generic CRM is built around salespeople closing deals. A groomer's CRM job is different: **keep several hundred households on a repeating cycle and notice when one falls off.** That needs six capabilities, in order of importance:

1. **Hold the client and the pet as linked records** with the fields in [data-hygiene-and-fields.md](./data-hygiene-and-fields.md).
2. **Know the dates**: last completed visit, next booked visit, and the target interval, per pet.
3. **Store consent** per channel with a timestamp and source.
4. **Filter**: return "everyone whose dog is past due with nothing booked and who agreed to texts" in one step.
5. **Act on a trigger**: send or create a task when a date or event arrives.
6. **Get data out**: a full export with consent flags, whenever you want.

Reports, loyalty points and campaign designers are useful but secondary. A tool that does 1-6 well and nothing else beats a tool with forty features that cannot do number 4.

## The two-record model

```
CLIENT (household)  1 ──── many  PET  1 ──── many  APPOINTMENT
   contact + consent              coat, interval,        date, services,
   + source + value               health, behaviour      price, groomer, status
```

Why it matters:

- **Timing belongs to the pet.** A Shih Tzu on 4 weeks and a Lab on 12 in the same household need different prompts. If both are due in the same fortnight, a good system sends one message naming both.
- **Money and consent belong to the client.** Lifetime spend, card on file, opt-ins and the referral source are household facts.
- **Outcomes belong to the appointment.** Completed, cancelled, no-show, rebooked-at-checkout. These roll up into client fields like `no_show_count`.

Grooming-specific platforms model this natively. General appointment tools (Square, Acuity and similar) are built around one person per booking; the pet usually ends up in a note or a custom attribute, which works for a solo groomer and gets painful past a few hundred clients. Compare in [booking-software-as-crm.md](./booking-software-as-crm.md).

## Do you need a separate CRM?

Most small businesses do not use one at all: 56% of 1,500+ US small businesses in a 2023 Bigin (Zoho) / SMB Group survey, with "too small to need one" the top reason ([Bigin](https://www.bigin.com/lp/state-of-customer-operations-2023.html), vendor-sponsored). For a groomer the honest answer is usually **no, you need to use the one you have**.

| Situation | Recommendation |
|---|---|
| Solo or small shop, grooming-specific software | Booking software is the CRM. Add a spreadsheet or the vendor's lead feature for inquiries |
| On a general tool (Square, Acuity, paper) with under ~150 clients | Stay, add custom attributes for pet and interval, run the due list from a monthly export |
| Booking software cannot filter by last visit / future appointment or cannot store consent | Switch software before bolting on a second tool |
| High inquiry volume from ads, multiple people answering | Add a lead pipeline tool (free CRM tier or shared sheet); see [lead-pipeline.md](./lead-pipeline.md) |
| Multi-location, a marketing person on staff, need for branded email design and cross-location reporting | Booking software as system of record, one-way sync to an email/SMS platform; see [integrations-and-zapier.md](./integrations-and-zapier.md) |
| Considering an all-in-one "AI CRM" (GoHighLevel, Podium, etc.) | Read [../../04-ai/ai-x-marketing/ai-crm-and-marketing-automation/all-in-one-smb-crms.md](../../04-ai/ai-x-marketing/ai-crm-and-marketing-automation/all-in-one-smb-crms.md) first; the question is always "does it see my calendar?" |

**The test for a second tool:** can it read *last visit date* and *next appointment date* from the booking system automatically? If not, every retention message it sends is blind, and you will text "we miss you" to someone booked for Thursday.

## System-of-record decisions (make each once)

| Fact | System of record | Never maintain it in |
|---|---|---|
| Appointments, services, prices | Booking software | A paper diary "as backup" that drifts |
| Client and pet profile | Booking software | The email tool (it receives a copy) |
| Saved cards | Payment processor | Anywhere else, ever |
| Marketing consent and opt-outs | Whichever tool sends the messages; copy back to the client record | Staff memory |
| Unbooked leads | Lead tracker or the booking tool's lead feature | Sticky notes, the phone's recent-calls list |
| Reviews | Google / the platform | — |
| Accounting | QuickBooks or similar | The booking tool's reports as the tax record |

## The five views every groomer's CRM should produce

If the software can show these five lists on demand, it is functioning as a CRM:

1. **Due this fortnight, nothing booked** → the rebook prompt list ([../retention-loyalty-memberships/rebooking-systems.md](../retention-loyalty-memberships/rebooking-systems.md)).
2. **Overdue by cycle ratio** (1.25x, 2x, 4x) → win-back segments ([../lapsed-customer-reactivation/lapsed-segmentation.md](../lapsed-customer-reactivation/lapsed-segmentation.md)).
3. **First visit in the last 60 days, no second visit booked** → the second-visit flow.
4. **Top 20% by trailing-12-month spend** → the people who get a phone call, not a blast ([../email-sms-marketing/segmentation.md](../email-sms-marketing/segmentation.md)).
5. **Open leads by age** → the follow-up list ([lead-pipeline.md](./lead-pipeline.md)).

## Access, privacy and ownership

- **Role-based access.** Groomers need pet notes and today's schedule; they rarely need the export button. Restrict "download client list" to the owner. Client lists walking out with a departing groomer is a business risk; non-solicitation terms are a matter of state employment law, so check with a local attorney.
- **Minimum data.** Store what you use. A groomer holds names, contact details, addresses (mobile), pet health notes and sometimes card tokens. State comprehensive privacy laws mostly exempt businesses this small by threshold, but breach-notification laws apply in every state; see [../legal-compliance/privacy-laws-by-state.md](../legal-compliance/privacy-laws-by-state.md). Not legal advice.
- **Two-factor login** on the booking software and the email account that resets it.
- **You own the list; the vendor hosts it.** Confirm in writing that you can export clients, pets, appointment history and consent flags, and ask who owns the texting number.

## How a groomer makes money with this

- Run view 1 every Monday. Ten minutes of texting the "due, nothing booked" list can fill holes two weeks out. Text only clients with written marketing consent, 10am-7pm, Monday to Saturday.
- Run view 3 every Friday. A personal call within a week costs nothing. Text instead only if the client gave written consent to marketing texts.
- Call the top 20% (view 4) when they go overdue instead of automating them. Twenty households at $85 every 5 weeks is roughly $17,700 a year in sales, about $7,000 kept in a commission salon (hypothetical: 20 x 10.4 visits x $85, or x $33.89). Do not call anyone who has opted out.
- Do not pay for a second CRM until the first one produces all five views; spend the money on the plan tier that unlocks rebook automation instead.
