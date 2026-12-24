---
title: CASL Consent Workflows for AI and Automation - Fields, Filters, Forms
domain: ai
type: ai-in-canada
angle: casl-consent-workflows
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, casl-records-and-list-cleanup.md, ../risks-and-compliance/canada.md, ../../01-marketing/legal-compliance/canada-casl.md, ../ai-x-pet-marketing/ai-rebooking-and-winback/winback-sequences.md, ../no-code-workflows/winback-lapsed-clients.md, ../no-code-workflows/setup-and-tools.md, ../data-and-integrations/data-you-need-to-capture.md, ../risks-and-compliance/deceased-pet-and-suppression-list.md]
sourcing: mixed
last_updated: 2026-12-24
---

# CASL consent workflows

The rules and their sources are in [the Canada legal file](../risks-and-compliance/canada.md) and [CASL in brief](../../01-marketing/legal-compliance/canada-casl.md). This file is the build: what to store, how to filter and what to send. In one line: marketing messages need express consent, or implied consent that is still inside its window (two years after a purchase, six months after an enquiry).

**Design principle: the consent check is a rule in a spreadsheet or automation, never an AI's opinion.** AI may write the message. It may not decide who receives it.

Already have hundreds of clients and no consent dates? Start with [records and list clean-up](casl-records-and-list-cleanup.md), then come back.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Step 1: seven fields per client

| Field | Example | Filled by |
|---|---|---|
| `consent_type` | express / implied-purchase / implied-inquiry / none | Form or import |
| `consent_date` | 2026-12-24 | Form |
| `consent_source` | Booking form v3 | Form |
| `consent_wording` | Link to the exact text shown | You, once per version |
| `last_paid_visit` | 2026-11-02 | Grooming software |
| `last_inquiry` | 2026-10-15 | Lead form |
| `unsubscribed_on` | blank or date | Any channel |

If your software has no custom fields, use tags ("CASL-EXPRESS") and keep the dates in a sheet matched by phone number. Record consent by channel if your form offers email and text separately.

## Step 2: the sheet that does the maths

Columns: A name, B phone, C consent_type, D last_paid_visit, E last_inquiry, F unsubscribed_on, G expiry, H status.

**G2, expiry of implied consent**
```
=IF(C2="express","none",IF(D2<>"",IF(E2<>"",MAX(EDATE(D2,24),EDATE(E2,6)),EDATE(D2,24)),IF(E2<>"",EDATE(E2,6),"")))
```

**H2, may we send marketing today?**
```
=IF(F2<>"","NO - unsubscribed",IF(C2="express","YES",IF(G2="","NO - no basis",IF(G2>TODAY()+7,"YES - implied","NO - expired or too close"))))
```

The 7-day cushion is my choice, so a campaign scheduled today cannot land after expiry. An active membership has a different clock (two years from when it ends, per the 01 file), so give members express consent at sign-up and avoid the case.

**Test rows.** Check all six before trusting the sheet, using today as Dec 24, 2026:

| Case | Expected |
|---|---|
| Express, last visit 2022 | YES |
| Implied, paid visit 2025-06-10 | YES - implied (to 2027-06-10) |
| Implied, paid visit 2024-11-30 | NO (ended 2026-11-30) |
| Enquiry only, 2026-10-15 | YES - implied (to 2027-04-15) |
| Enquiry only, 2026-05-01 | NO |
| Express, unsubscribed | NO - unsubscribed |

## Step 3: put the filter first in every automation

1. **Trigger:** due for rebooking, lapsed or campaign date.
2. **Look up** the client's status, live, not from a list exported last month.
3. **Stop** unless it begins with YES.
4. **Stop** if the pet is deceased, the client has an open complaint, or they are on the do-not-contact list. A blank or unexpected status also stops. If the message offers a time and the pet's vaccines have lapsed or its record shows a bite or health flag, send it to a person instead.
5. AI drafts using pet name, service and season.
6. **Append fixed text** after the AI's draft: business name, contact line, opt-out. Never let the model write or shorten this part.
7. **Check steps 3 and 4 again at the moment of sending**, after any approval or delay. Send 10 am to 7 pm, Monday to Saturday, not on holidays, then log date, text and status used.

In Zapier or Make, step 3 is a Filter. If your grooming software sends campaigns itself and cannot filter on a field, export the YES list, upload it as the audience and do not use its "all lapsed clients" button.

**Marketing or service message?**

| Message | Treat as |
|---|---|
| "Reminder: Miso, Tuesday 9:30" | Service |
| "Biscuit is ready" | Service |
| "Reminder: Tuesday 9:30. Add a de-shed for $20?" | **Marketing** |
| "It's been 8 weeks, book again?" | Marketing |
| Missed-call text answering that caller | Reply to their enquiry; keep offers out |
| Review request | Uncertain; send only to YES contacts |

When unsure, treat it as marketing. Service messages still carry your name and an opt-out (see the legal file).

## Step 4: capture express consent

**Booking or intake form, unticked box, English**
> ☐ Yes, [Salon Name] may send me grooming reminders, offers and news by ☐ text ☐ email. I can withdraw at any time by replying STOP or using the link in any email. [Salon Name], [mailing address], [phone or email].

**French** (have a fluent person check it)
> ☐ Oui, j'accepte de recevoir de [Nom du salon] des rappels de toilettage, des offres et des nouvelles par ☐ texto ☐ courriel. Je peux retirer mon consentement en tout temps en répondant ARRÊT ou au moyen du lien de désabonnement dans chaque courriel. [Nom du salon], [adresse postale], [téléphone ou courriel].

Do not make it a condition of booking, combine it with your terms or pre-tick it.

**At the counter:** "Can we text you when [Biscuit] is due, and about the odd offer? You can stop any time." If yes, the client ticks the box on your tablet. For spoken consent, note who asked, when and the words used ([log and script](casl-records-and-list-cleanup.md)). A tick is easier to prove.

**On the AI phone agent:** do not collect marketing consent by voice at first. Have the agent send the booking link, where the box is. That gives a clean written record.

## Step 5: the consent-upgrade campaign

Send only while implied consent is live, to clients marked "YES - implied", starting with those expiring in the next 90 days. Apply the step 3 stops first: no opt-out, no deceased pet, no open complaint.

> Hi [Sam], it's [Salon Name]. We'd like to keep sending you reminders when [Biscuit] is due, plus occasional offers. OK to continue? Tap yes: [link]. You can stop any time. [Address / contact page]. Reply STOP to opt out.

The link opens a page with the full wording and an unticked box. One reminder after 14 days is enough, and only if the status is still YES that day. No reply means no express consent, so the original date still applies.

**What it is worth.** Take 300 clients on implied consent; 40% agree (unsourced estimate) = 120 kept permanently. If 15 of those later lapse beyond two years and 10% return, that is 1.5 clients. At C$95 and an assumed five visits a year, about C$700 a year in sales, C$300 kept in a commission salon, for one message and an hour of set-up. The list grows more valuable each year.

## Step 6: opt-outs across tools

One unsubscribe must reach every sender: grooming software, text tool, email tool, AI agent. Make one sheet the master. Any STOP, ARRÊT, UNSUBSCRIBE, DÉSABONNER or "please don't text me" adds a date in `unsubscribed_on`, and each tool checks it. The limit is 10 business days ([government page](https://fightspam-combattrelepourriel.ised-isde.canada.ca/site/canada-anti-spam-legislation/en/getting-consent-send-email), read Dec 2026); aim for the same day. The government also says that offering STOP is not enough if you do not act on it ([texting page](https://ised-isde.canada.ca/site/canada-anti-spam-legislation/en/node/35), read Dec 2026). Setup: [suppression list](../risks-and-compliance/deceased-pet-and-suppression-list.md).

## Using AI safely around the list

```
Check this campaign text for a Canadian grooming business. Answer in a
table: (1) business named? (2) contact details or link present? (3) opt-out
present? (4) any offer or upsell, quoted? (5) anything false or urgent
without reason? Do not decide whether we have consent and do not rewrite.
TEXT: [paste]
```

Do not paste client names or numbers into it. The status column answers the consent question.

## Monthly check, 15 minutes

- [ ] Ten random sent messages: was each contact a YES on that day? Can you show the record?
- [ ] Opt out from your own phone; confirm nothing arrives.
- [ ] Count implied contacts expiring in 90 days and send the upgrade.
- [ ] New clients this month with express consent: aim for 70% or more (my target).
- [ ] Contact details in the footer are still correct.

## How a groomer makes money with this

- Turn on the consent box today. Every express yes keeps a client marketable for good.
- Run rebooking at full speed for YES contacts. The step 3 filter checks consent, opt-outs, deceased pets and complaints for you, at the moment of sending.
- Upgrade active clients before their date passes. A lapsed client you may still message costs far less to win back than a new one.
- Keep reminders free of offers. They protect tomorrow's booked revenue for every client, whatever their consent status.
