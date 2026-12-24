---
title: Marketing Automation and CRM — Scripts and Templates
domain: marketing
type: marketing-automation-crm
angle: scripts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [./data-hygiene-and-fields.md, ./automation-map.md, ./lead-pipeline.md, ./booking-software-as-crm.md, ./playbook.md, ./metrics.md, ../email-sms-marketing/scripts-and-templates.md, ../booking-funnel/scripts-and-templates.md, ../lapsed-customer-reactivation/scripts-and-templates.md, ../retention-loyalty-memberships/scripts-and-templates.md, ../sales-phone-scripts/inbound-call-framework.md, ../email-sms-marketing/list-building-and-consent.md, ../legal-compliance/scripts-and-templates.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Scripts and Templates

Templates for the **system**, not the messages. Client-facing message copy lives with its owner: [email/SMS scripts](../email-sms-marketing/scripts-and-templates.md), [booking-funnel scripts](../booking-funnel/scripts-and-templates.md), [win-back scripts](../lapsed-customer-reactivation/scripts-and-templates.md), [retention scripts](../retention-loyalty-memberships/scripts-and-templates.md). Consent wording: [list-building-and-consent](../email-sms-marketing/list-building-and-consent.md) and [legal templates](../legal-compliance/scripts-and-templates.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## 1. Staff scripts for collecting data

**Counter: verifying contact details (every third visit)**
> "Quick check while I've got you — is the best mobile still the one ending 0142? And the email still dana.r@…? Perfect."

**Counter: asking for marketing consent (do not tick it for them)**
> "We text appointment reminders automatically. Would you also like a text when Mochi's due again and when a last-minute spot opens up? It's a couple a month at most, and you can reply STOP any time. Great, just tick here." → Hand over the tablet or paper form. **A spoken yes is not written consent.** The client ticks, initials or texts your keyword, and the record saves the date and the wording. Form wording: [legal templates](../legal-compliance/scripts-and-templates.md) (US; not legal advice).

**Checkout: setting the interval (groomer says it, desk enters it)**
> "Mochi's coat does best at five weeks. I'm putting five weeks on her file, which makes it the week of the 12th. Tuesday or Thursday? We'll check in about her health before the day."

**Phone: capturing a lead in 30 seconds**
> "Happy to help. First, is your pet hurt or unwell? If so, please hang up and call your vet now, don't wait for us. … Can I grab your name and the best number in case we get cut off? … What kind of dog, and roughly how big? … When was the last groom? … And how did you hear about us? … If you don't decide today, is it OK if I check back by text this week?" → six fields, entered while talking. Log the yes or no. Before you offer a time, also ask age, vaccines, health problems, bites and mats; a worrying answer goes to [named person]. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no time.

**Flexible list**
> "If a spot opens the same week, would you want a text? Some people love it, some hate it." → `flexible_short_notice`, with a marketing-text tick, because an opening is an offer.

**When a pet has died (never automated)**
> "I'm so sorry. We loved having Mochi here." Then, before the next client: set `pet_status = deceased` and work through the [hard stop](./automation-map.md#hard-stop-when-a-pet-has-died): future appointments, queued messages, other tools, membership billing. A person writes the card. If the pet died during or soon after a visit with you, say and send nothing from this script: the owner of the business phones, after calling the insurer.

## 2. Entry-rules card (laminate, put by the computer)

```
BEFORE YOU ADD A CLIENT
1. Search by MOBILE NUMBER first. Found? Use that record.
2. One household = one client record. Each animal = its own pet record.
3. Mobile: digits only. Email: lower case. Name: Proper Case.
4. Source, breed, coat type: choose from the list. Never type a new value.
5. Marketing consent: the CLIENT ticks, initials or texts in. Not you.
6. At checkout: enter the interval in weeks for EVERY pet.
7. Pet died: mark it NOW, cancel future visits, clear queued texts.
   "Stop texting me", in any words: opt them out NOW. Tell the owner.
8. Hurt or unwell pet: "Please call your vet now." No booking.
   New pet: ask bites, health, age, vaccines, mats BEFORE any time.
9. If it matters next time, it goes in a field or a dated note - not your memory.
```

## 3. Automation spec sheet (one per automation)

```
MAP ID / NAME:     R1 - Due-date rebook prompt
PURPOSE:           Bring each pet back at its interval
TOOL / ACCOUNT:    [booking software] / owner login
TRIGGER:           last_visit_date + target_interval_weeks - 10 days, 10:00 am
SEND WINDOW:       10am-7pm client's time zone, Mon-Sat, no legal holidays;
                   otherwise wait for the next allowed morning
CONDITIONS:        next_appt_date blank; consent_sms_marketing = yes + date;
                   no opt-out; pet_status = active; no open complaint;
                   status not do-not-contact; no marketing text in last 3 days
                   (check again at the moment of sending)
ACTION:            SMS template "Rebook 1" (copy: email-sms scripts file)
MUST SAY:          "Any change in health, or any bite, since last time? We'll
                   confirm once you reply. If {pet_name} is unwell, please
                   call your vet instead."
FOLLOW-UP:         +5 days if no booking: "Rebook 2"; then hand to R2
EXIT:              booking created; "no"; any request to stop;
                   pet marked deceased; 2 messages sent
FOOTER:            business name + "Reply STOP to opt out"
REPLIES GO TO:     front desk inbox; a person reads the answer before
                   booking. Hurt or unwell: vet now, no slot
MERGE FIELDS:      {first_name} {pet_name} {opening_1} {opening_2}
CONSENT CLASS:     Marketing
OWNER:             [name]      LAST TESTED: [date]
SUCCESS MEASURE:   % of prompted pets booked within 14 days
```

## 4. Automation inventory (one page)

| Map ID | Name | Tool | Account that owns it | Status | Last tested | Notes |
|---|---|---|---|---|---|---|
| B1 | Confirmation | | | On | | |
| B5 | 48h/24h reminder | | | On | | |
| R1 | Rebook prompt | | | On | | |
| P1 | Review request | | | On | | |
| L1 | Missed-call text-back | | | On | | |
| H1 | Opt-out sync | | | Manual, same day | | |
| H3 | Pet-has-died hard stop | | | Manual, at once | | |

## 5. Lead tracker header row (paste into row 1 of a sheet)

```
Date/time in | Name | Mobile | Channel in | Source | Dog (breed/size/age/last groom) | Safety (bites, health, vaccines) | Wants | Quote | Stage | Next action date | Owner | Touches | Outcome date | Lost reason | First visit $ | Follow-up OK (yes/no + date)
```

Drop-down values: **Channel in** = Call, Text, Web form, DM, Walk-in, Booking abandon. **Stage** = New, Contacted, Quoted, Booked, Showed, Nurture, Lost, Not a fit. **Lost reason** = Price, No availability, No reply, Outside area, Service not offered, Requirements, Competitor, Spam/duplicate.

Useful formulas (Google Sheets, assuming Stage in column I and Next action date in column J):

```
Open leads:            =COUNTIFS(I2:I,"<>Booked",I2:I,"<>Showed",I2:I,"<>Lost",I2:I,"<>Not a fit",I2:I,"<>")
Overdue actions:       =COUNTIFS(J2:J,"<"&TODAY(),I2:I,"<>Lost",I2:I,"<>Showed",I2:I,"<>Not a fit")
Booked rate (all time):=(COUNTIF(I2:I,"Booked")+COUNTIF(I2:I,"Showed"))/COUNTA(A2:A)
```

## 6. Monday due-list routine (when R1 cannot be automated)

1. Filter: last visit between (interval − 1 week) and (interval + 2 weeks) ago; no future appointment; SMS marketing consent = yes; pet active.
2. Sort by 12-month spend, highest first.
3. Before confirming any reply, ask "Any change in health, or any bite, since last time?" Top 10: call or personal text. The rest: mass text with the rebook template and two openings. Send 10am-7pm; on a legal holiday, wait until the next allowed day. Skip anyone who opted out, calls included, and anyone with an open complaint. If a pet is unwell: "Please call your vet now," and no booking.
4. Log count sent and, next Monday, count booked.

## 7. Monthly hygiene checklist

- [ ] Export clients, pets, appointments; save dated copy in two places
- [ ] Sort by mobile; merge duplicates
- [ ] Count blanks: mobile, email, SMS consent, interval, source → scorecard
- [ ] Review failed texts and bounced emails; correct or flag
- [ ] Check that every opt-out reached the client record the same day it came in; fix any missed one now
- [ ] Self-test each automation in the inventory from your own phone
- [ ] Read every live template for stale prices, hours, links
- [ ] Check the software invoice: plan tier, message overage, unused add-ons

## 8. Questions for a booking-software vendor (email these; keep the written answers)

1. On which plan can I send an automatic text X weeks after a pet's last visit **only if no future appointment exists**? Is the interval stored per pet?
2. Can that automation be limited to clients with marketing consent, stored separately from reminder consent, with a date?
3. What happens when a client replies STOP — where do I see it, and does it block marketing texts while still allowing reminders?
4. Can a contact exist as a lead before a first booking? Can I record a lost reason?
5. Can I create custom fields or tags and use them in filters and automations?
6. Does the review request go to every client, and can I pause it for a client with an open complaint?
7. How many texts are included, what counts as one, and what is the overage price?
8. Who owns the texting number? Is it registered under my business name? Can I port it out?
9. Can I export clients, pets, appointment history and consent flags myself, in CSV or Excel, at any time?
10. Do you have a public API, webhooks or a Zapier / Make app? On which plan?
11. Which third-party tools do you integrate with natively (accounting, email, Google booking)?
12. If I downgrade, which automations switch off, and am I warned?
13. When I mark a pet deceased, which messages stop, including birthday, vaccine and review requests? Do the owner's other pets still get reminders?
14. Can I limit marketing texts to 10am-7pm in the client's time zone, Monday to Saturday, and skip holidays?

## 9. Owner alert templates (internal)

- **New lead:** `NEW LEAD {time}: {name} {mobile} — {dog} — via {channel}/{source}. Reply within 5 min.`
- **Complaint flag:** `ATTENTION: {client} replied "{first 80 chars}" after today's visit. Review request paused. Pet hurt or unwell? Call NOW and send them to a vet first. Otherwise call today.`
- **A-tier overdue:** `CALL TASK: {client} / {pet} is {n} weeks past due, no booking. 12-mo spend ${x}.`
- **Weekly digest:** `Week of {date}: {n} leads, {b} booked ({r}%). {u} open >2 days. Due-not-booked: {d}. Failed texts: {f}. Reviews: {v}.`

## How a groomer makes money with this

- Put the entry-rules card up today and use the checkout interval script from the next groom; those two alone make the rebook engine possible.
- Send the vendor questions before renewing or switching. Question 1 shows which plan tier to price; questions 8 and 9 protect the asset.
- Paste the tracker header and start logging. The booked-rate formula turns a vague sense of "busy" into a number you can improve.
- Use the Monday routine until the automation exists. It takes about ten minutes a week.
