---
title: The data a grooming business needs to capture for AI and marketing to work
domain: ai
type: data-and-integrations
angle: data-you-need-to-capture
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, export-and-cleanup.md, prompts-and-templates.md, revenue-impact-and-metrics.md, mistakes-and-failure-modes.md, ../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../risks-and-compliance/privacy-and-client-data.md, ../ai-x-pet-grooming/ai-client-communication-and-records/voice-notes-to-records.md, ../../01-marketing/marketing-automation-crm/data-hygiene-and-fields.md, ../../05-lead-conversion/pet-industry-specifics/grooming-intake-before-quoting/required-fields.md, ../../01-marketing/marketing-analytics-attribution/how-did-you-hear.md, ../../01-marketing/email-sms-marketing/list-building-and-consent.md, ../../03-pet-marketing/rebooking-and-retention/churn-diagnosis.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# The data you need to capture

AI does not create information. A rebooking model, a win-back text, a churn warning or an AI receptionist's quote is only as good as the fields behind it. This file ranks the fields by what each one unlocks, so you fix the ones that pay first. Everything here is practice knowledge rather than researched statistics; figures are marked as estimates.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The four tiers

### Tier 1: reach and timing (without these, nothing else works)

| Field | Format to insist on | What it unlocks |
|---|---|---|
| Client first and last name | Two separate fields | Personalised messages; de-duplication |
| Mobile number | 10 digits, flagged as mobile, one primary per household | Reminders, rebook nudges, two-way text |
| Email | Lower case, validated at entry | Receipts, newsletters, a second channel when texts fail |
| Reminder-text consent | Yes / no, with date | Appointment messages |
| Marketing-text consent | Yes / no, with date and how it was given (form, checkbox, paper) | Promotions and win-back texts. Separate from reminder consent: see [TCPA rules](../risks-and-compliance/tcpa-and-ai-calls-texts.md) |
| Pet name | One pet per record, spelled as the owner spells it | Every message that gets a reply uses it |
| Last completed visit date | A real date, per pet | Overdue lists, churn detection |
| Next appointment date | A real date, or empty | Separates "booked" from "at risk" |
| Rebook interval | Number of weeks, per pet | Tells the system when "due" is. A doodle on 6 weeks and a lab on 12 are overdue on different days |

### Tier 2: price and time (what makes quotes and scheduling accurate)

| Field | Format | What it unlocks |
|---|---|---|
| Breed | Pick-list, not free text ("Goldendoodle", not "doodle mix golden") | Duration estimates, price bands, breed-specific marketing |
| Weight or size band | Pounds, updated yearly | Pricing, tub and table assignment |
| Coat type and usual condition | Pick-list: smooth, double, curly/wool, wire, long/silky; condition: maintained, tangles, matted | Time estimates; dematting quotes; rebook interval advice |
| Usual service and add-ons | From the service menu | Upsell suggestions: who has never had teeth brushing |
| Price last paid | Dollars | Price-increase planning; revenue per hour |
| Actual minutes on the table | Minutes, recorded at checkout | The single most useful field for scheduling AI, and the one almost nobody records |
| Behaviour and handling flags | Pick-list: has bitten, muzzle (owner agreed in writing), two-person, senior, anxious, no dryer | Scheduling the right groomer; safety |
| Assigned groomer | Staff name | Request rates, retention by groomer |

### Tier 3: where the money comes from

| Field | Format | What it unlocks |
|---|---|---|
| Lead source | Pick-list of 8-10 options, required for new clients | Marketing return. Method: [how did you hear](../../01-marketing/marketing-analytics-attribution/how-did-you-hear.md) |
| Referred by | Link to the referring client | Referral rewards; finding your best referrers |
| First visit date | Date | Cohort retention: of the clients who started in March, how many are still coming |
| Appointment status history | Completed, cancelled, no-show, late cancel | No-show risk; deposit rules by client |
| ZIP code | 5 digits | Route density for mobile; where to advertise |

### Tier 4: relationship and risk

| Field | Format | What it unlocks |
|---|---|---|
| Pet birthday or age | Date, or year | Birthday messages (opted-in clients only); puppy-to-adult and senior transitions |
| Vaccination expiry | Date per vaccine, where your state or policy requires it | Expiry reminders; fewer turned-away appointments |
| Health notes | Short text: allergies, skin, seizures, joints | Safety; never use these in marketing copy |
| Vet name and phone | Text | Emergencies |
| Signed waiver and photo permission | Yes / no with date; separate yes for paid ads | Using before-and-after photos legally |
| Preferred contact channel and language | Pick-list | Higher reply rates |

## What not to collect

More data is more liability. Skip or delete: Social Security or driver's licence numbers, full card numbers typed into notes (the payment processor holds cards; your notes field should never), gate and alarm codes kept in plain text for house-call clients once the relationship ends, and opinions about the client that you would not want read aloud. Privacy rules by state: [privacy and client data](../risks-and-compliance/privacy-and-client-data.md).

## Free text is the enemy

An AI assistant can read "matted bad, bites for nails, mom is always late" and make sense of it once. It cannot reliably count, filter or trend 900 notes written in nine styles. The rule:

- Anything you want to **count or filter** goes in a pick-list or a number field.
- Anything you want to **remember** goes in notes.
- If your software has no field for something you want to count (table minutes, coat condition), put a consistent tag in the notes: `MIN:95` or `COAT:matted`. Tags survive an export and an assistant can pull them out reliably.

Dictating notes after each groom and having AI file them into fields is covered in [voice notes to records](../ai-x-pet-grooming/ai-client-communication-and-records/voice-notes-to-records.md).

## Where each field gets captured

| Moment | Fields | Who |
|---|---|---|
| First contact (call, text, web form) | Name, mobile, pet name, breed, weight, coat condition, lead source | Whoever answers, or the form. Keep to seven questions: see [required intake fields](../../05-lead-conversion/pet-industry-specifics/grooming-intake-before-quoting/required-fields.md). Before offering a time, also ask about bites, health, age and vaccines; a named person reads the answers |
| Online booking or new-client form | Email, address/ZIP, both consents with separate checkboxes, vet, vaccines, waiver | Client |
| Check-in | Confirm mobile, update weight, coat condition today | Front desk or groomer |
| Checkout | Minutes on table, add-ons done, behaviour flags, next appointment, rebook interval | Groomer; 30 seconds |
| Once a year | Confirm phone, email, address, weight; re-ask photo permission | A "we're updating our records" text; template in [prompts-and-templates.md](prompts-and-templates.md) |

## The new-client form: copy this field list

```
Is your pet hurt or unwell today?*  [Yes / No]
  (If yes: please call your vet now, don't wait for us. End the form here.)

ABOUT YOU
First name*   Last name*
Mobile phone*   Email*
Home ZIP code*   (mobile groomers: full service address*)
How did you hear about us?*  [Google search / Google Maps / Instagram / Facebook /
  Nextdoor / Friend or family (who?) / Vet or pet store / Drove past / Other]

[the two text-consent boxes: copy the current wording from the compliance
 checklist linked below; both unticked, the marketing box optional]

ABOUT YOUR PET (one form per pet)
Name*   Breed (pick from list)*   Weight in lb*   Birthday or age*
Coat today*  [Brushed regularly / Some tangles / Matted / Not sure]
Any mat circling a leg, tail, ear or neck, or any sores, swelling, bad smell
  or maggots?*  [Yes / No]  (If yes: please see your vet first.)
Last professional groom  [Under 8 weeks / 2-6 months / Over 6 months / Never]
Ever bitten, snapped, growled or needed a muzzle?*  [Yes / No]
Health problems, medicines or recent surgery?*  [No / Yes: ____]
Anything else?  [Nervous / Dislikes nails / Dislikes dryer]
Vet clinic name and phone
Vaccines up to date?*  [Yes / No / Not sure]
Rabies vaccine expiry date (upload certificate)

We read your answers before we confirm any time.

PERMISSIONS
[ ] I agree to the grooming policies and waiver (link).*
[ ] You may share photos of my pet on social media.
[ ] You may also use them in paid ads.
```

The consent wording is kept in one place, the [compliance checklist](../risks-and-compliance/compliance-checklist.md), so your form does not drift from it. Keep the two boxes separate. Background in [list building and consent](../../01-marketing/email-sms-marketing/list-building-and-consent.md).

## The 10-minute data audit

Export your client and pet list (steps in [export-and-cleanup.md](export-and-cleanup.md)), then count. Benchmarks in the right column are targets from practice, not published statistics (unsourced estimates).

| Check | How to count | Target |
|---|---|---|
| Active clients with a valid mobile | Clients with a visit in the last 12 months and a 10-digit mobile / all active clients | 97%+ |
| Active clients with an email | Same | 80%+ |
| Marketing-text opt-in recorded | Opted in / active clients | 60%+ and every one dated |
| Pets with breed from the pick-list | Not blank, not "mixed" alone | 95%+ |
| Pets with weight | Not blank | 90%+ |
| Pets with a rebook interval | Not blank | 90%+ |
| New clients in the last 90 days with a lead source | Not blank, not "other" | 90%+ |
| Duplicate client records | Same mobile appearing twice | Under 1% |
| Appointments with final status | Past appointments not left as "booked" | 100% |

Paste the counts into an assistant with the audit prompt in [prompts-and-templates.md](prompts-and-templates.md) and it will rank the gaps by dollars.

## Worked example: what one missing field costs

Assumptions: 3-groomer salon, 700 active clients, $80 average ticket, 440 grooms a month, about $35,000 monthly revenue.

- 9% of active clients (63) have no valid mobile number, so they get no reminder and no rebook nudge.
- Suppose reachable clients average 7.5 visits a year and unreachable ones 6.0 because they rebook late (unsourced estimate; measure yours by comparing the two groups in your export).
- Gap: 1.5 visits x 63 clients = 95 visits a year, $7,560 in sales, of which the salon keeps $34 a visit: **about $3,200 a year**. Fixing the numbers recovers perhaps half ([revenue-impact-and-metrics.md](revenue-impact-and-metrics.md)).
- Fix: a front-desk rule to confirm the mobile at every check-in for one full cycle (about 8 weeks). Cost: 10 seconds per check-in.

The same arithmetic applies to the rebook-interval field: without it, "overdue" is a guess, and the win-back list in [revenue-impact-and-metrics.md](revenue-impact-and-metrics.md) cannot be built.

## How a groomer makes money with this

- **Run the audit this week.** Rank the gaps by clients affected x visits lost x ticket. Fix the top one only.
- **Add "confirm mobile and weight" to check-in and "minutes, add-ons, next date" to checkout** for one full grooming cycle. After 8 weeks most of the active book is clean without a data-entry project.
- **Make lead source a required pick-list for new clients.** After 90 days you can stop spending on the channel that brings nobody. See [lead source attribution](../../05-lead-conversion/general/lead-tracking-crm-pipeline/lead-source-attribution.md).
- **Split the two text consents on your form today.** It is what lets you run a win-back campaign later with far less legal risk.
- **Record minutes on the table.** Three months of it shows which breeds and services are underpriced per hour, which is the biggest lever when the book is already full: see [pricing](../../02-pet-grooming/pricing/).
