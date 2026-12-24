---
title: Workflow 10 - Vaccine expiry reminder before the next appointment
domain: ai
type: no-code-workflows
angle: vaccine-expiry-reminder
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [setup-and-tools.md, rebooking-reminder.md, new-client-welcome-sequence.md, sms-consent-capture.md, ../ai-x-pet-grooming/ai-client-communication-and-records/, ../risks-and-compliance/privacy-and-client-data.md, ../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../02-pet-grooming/licensing-regulation/facility-licences-and-inspections.md, ../../02-pet-grooming/licensing-regulation/compliance-checklist.md, ../../02-pet-grooming/safety-animal-handling/sanitation-and-disease-control.md, ../../01-marketing/booking-funnel/new-client-intake.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Workflow 10 - Vaccine expiry reminder before the next appointment

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What it does

The sheet holds one date per pet: when the rabies certificate on file expires (and, if your policy requires it, one more date for Bordetella or another vaccine). Each week the sheet lists pets whose certificate will have expired by their next visit. Those clients get one plain text or email asking for an updated certificate before the appointment, with a way to send a photo. When the new certificate arrives you read the new date and type it in; an AI assistant can read the date off the photo for you.

The point is to stop finding out at drop-off. A lapsed certificate at the door means either turning the dog away (a lost slot) or grooming against your own policy.

**Check first:** several grooming platforms store vaccination records with expiry dates and can warn at booking or remind the client. Which ones do, on which plan, was not verified for this file. Look in your software's pet profile and reminder settings; if it does this, turn it on and skip the build.

## Why a groomer tracks this at all

- Rabies vaccination of dogs is required by law in most states, with intervals set by state and local rules ([state table, Animal Legal & Historical Center](https://www.animallaw.info/topic/table-rabies-vaccination-laws)). Some places put a duty on the grooming business to check: New York City's Health Code Article 161 and Colorado's facility rules are covered with sources in [facility-licences-and-inspections.md](../../02-pet-grooming/licensing-regulation/facility-licences-and-inspections.md) and [new-client-intake.md](../../01-marketing/booking-funnel/new-client-intake.md). Check locally; this is not legal advice.
- Rabies boosters are given at one-year or three-year intervals depending on the product, the dog's history and local law; core distemper/parvo/adenovirus boosters are at three-year intervals after the first adult booster; Bordetella is a non-core vaccine boosted annually for dogs at risk of exposure ([AAHA canine vaccination guidelines](https://www.aaha.org/canine-vaccinations), 2022, and the [2024 update abstract](https://pubmed.ncbi.nlm.nih.gov/39480742/); taken from search summaries of AAHA's pages, the full table was not opened, so treat the intervals as not verified first-hand). So "expires" is whatever date the vet wrote on the certificate. Never calculate it yourself.
- After a bite, a current rabies certificate on file is what your insurer, the client and animal control will ask for.

Which vaccines to require is a policy decision covered in [sanitation-and-disease-control.md](../../02-pet-grooming/safety-animal-handling/sanitation-and-disease-control.md). This workflow tracks whatever you require; it does not decide it, and it never gives a client medical advice.

## What you need

| Item | Cost (Dec 2026) |
|---|---|
| `Salon Automation` sheet with `Appointments raw` and its `Key` and `Kind` columns from [rebooking-reminder.md](rebooking-reminder.md) | Free |
| A written vaccine policy (one paragraph on your intake form and website) | Free |
| A way for clients to send a certificate: reply to the text with a photo, email, or a Google Form | Free |
| Zapier Professional | $29.99/mo billed monthly ([Zapier pricing](https://zapier.com/pricing)) |
| Quo with carrier registration | 1 cent per segment through Zapier ([Quo pricing](https://www.quo.com/pricing)) |
| Consent to appointment-related texts | A reminder tied to an upcoming visit is informational, not promotional, so keep it free of offers. See [sms-consent-capture.md](sms-consent-capture.md). Not legal advice. |

## Part 1: the sheet (25 minutes, once, plus data entry)

Column letters assume the `Clients` tab from [setup-and-tools.md](setup-and-tools.md), which already has `Status` (AA), `OK appt texts` (AO) and `Text block` (AP).

1. Add headers to `Clients`: AB `Rabies expires`, AC `Other vaccine expires`, AD `Vaccine reminder sent`, AE `Next appt date`, AF `Vaccine flag`.
2. Format AB, AC, AD and AE as dates (**Format > Number > Date**).
3. `AE2` (`Next appt date`), then drag down. This reads the earliest future appointment from the weekly export in `Appointments raw`:
   `=IF(C2="","",LET(d,MINIFS('Appointments raw'!D:D,'Appointments raw'!G:G,RIGHT(REGEXREPLACE(TO_TEXT(C2),"\D",""),10)&"|"&LOWER(TRIM(E2)),'Appointments raw'!H:H,"BOOKED"),IF(d=0,"",INT(d))))`
   Cancelled visits are ignored.
4. `AF2` (`Vaccine flag`), then drag down:
   `=IF(OR(NOT(OR(AA2="",AA2="Active")),AE2="",AND(AD2<>"",AD2>=TODAY()-45)),"",IF(AE2>TODAY()+30,"",IF(AB2="","MISSING",IF(MIN(AB2,AC2)<AE2,"EXPIRING",""))))`
   In words: look only at pets with a visit booked in the next 30 days. Flag `MISSING` when no rabies date is on file. Flag `EXPIRING` when the earlier of the two dates falls before the visit. Do not flag again within 45 days of the last reminder. A pet with nothing booked is never flagged: the appointment-text permission only covers a real appointment.
5. Add a tab `Vaccines due`. Row 1 headers: `Client first name | Mobile | Email | Pet name | Expires | Appt date | Flag | OK appt texts | OK to email`. In `A2`:
   `=IFERROR(FILTER({Clients!A2:A,Clients!C2:C,Clients!D2:D,Clients!E2:E,ARRAYFORMULA(IF(Clients!AB2:AB="","",TEXT(IF((Clients!AC2:AC<>"")*(Clients!AC2:AC<Clients!AB2:AB),Clients!AC2:AC,Clients!AB2:AB),"mmm d, yyyy"))),ARRAYFORMULA(IF(Clients!AE2:AE="","",TEXT(Clients!AE2:AE,"mmm d"))),Clients!AF2:AF,ARRAYFORMULA(IF(Clients!AP2:AP="",Clients!AO2:AO,"")),Clients!N2:N},(Clients!AF2:AF="EXPIRING")+(Clients!AF2:AF="MISSING")),"")`
6. Add a tab `Vaccine send` with the same headers plus `Queued on`.

### Filling the dates the first time

Do not try to back-fill 200 pets in one evening. Start with pets booked in the next four weeks, then fill the rest as each dog comes in.

To read a date off a certificate photo, first crop out the owner's name, address and phone. Then open ChatGPT, Claude or Gemini, attach the photo and paste:

```
This is a pet vaccination certificate. Return only: pet name, vaccine
name(s), date given, and the expiry or "next due" date for each, exactly
as written on the document. If a date is unclear or missing, say
"UNREADABLE" for that field. Do not calculate or guess any date.
```

Check the date against the photo yourself before typing it in. Use a business or team plan, or an account with model training turned off, and see [privacy and client data](../risks-and-compliance/privacy-and-client-data.md).

## Part 2: the Zap (Level 1, you release the list)

1. Zapier: **Create > Zap**.
2. **Trigger:** **Google Sheets**, **New Spreadsheet Row**, worksheet `Vaccine send`.
3. **Action:** **Google Sheets**, **Lookup Spreadsheet Row** in `Clients` (lookup `Mobile`, supporting `Pet name`), then **Paths by Zapier** on that fresh row:
   - **Path A:** `OK appt texts` **Exactly matches** `YES` and `Text block` **Does not exist**.
   - **Path B:** `OK appt texts` **Does not exist** AND `OK to email` **Exactly matches** `YES`.
4. **Path A:** **Quo**, **Send a Message** with the text below. **Path B:** **Gmail**, **Send Email** with the same wording and the subject `[Pet name]'s vaccine record before [Appt date]`.
5. **Both paths:** **Google Sheets**, **Update Spreadsheet Row** on the row from step 3: `Vaccine reminder sent` = today.
6. **Publish.**

```
EXPIRING
Hi [Client first name], it's [NAME] at [SALON]. A vaccine record we have
on file for [Pet name] shows an end date of [Expires]. The next visit is
[Appt date]. If you have a newer record, could you reply with a photo?
We can't go ahead until we've seen it. If it isn't up to date, ask your vet and
we'll move the visit at no charge.
Any health change or bite since last time? Tell us here. If [Pet name] is
hurt or unwell, call your vet now. Reply STOP to opt out.
```

```
MISSING
Hi [Client first name], it's [NAME] at [SALON]. We don't have a current
rabies certificate on file for [Pet name]. Could you reply with a photo
before the visit on [Appt date]? Your vet can email you a copy.
We can't go ahead until we've seen it. If it isn't up to date, ask your vet and
we'll move the visit at no charge.
Any health change or bite since last time? Tell us here. If [Pet name] is
hurt or unwell, call your vet now.
Reply STOP to opt out.
```

Use a second Paths split on `Flag`, or a single template that works for both. Keep these texts fixed; there is no reason to put an AI step in the sending path.

Each week, in the same sitting as the rebooking export: open `Vaccines due`, copy the rows, paste values into `Vaccine send`.

### Level 2: scheduled

After four clean weeks: **Schedule by Zapier**, **Every Week**, Tuesday 10:00; **Google Sheets**, **Get Many Spreadsheet Rows (Advanced)** on `Vaccines due`; **Looping by Zapier**, **Create Loop From Line Items**; then the same lookup, send and update steps. Same pattern and same caveats as Level 2 in [rebooking-reminder.md](rebooking-reminder.md).

### Receiving the new certificate

Read every reply the same day. If a pet is hurt or ill, phone at once, send them to a vet and hold the visit.

| Route | How | Notes |
|---|---|---|
| Photo reply to the text | Arrives in the Quo conversation | Simplest. Picture messages are billed and limited differently from plain texts; confirm on your Quo plan |
| Email | Client forwards the vet's PDF | Add a Gmail filter that labels anything with "vaccin" or "rabies" in the subject or body |
| Google Form with a **File upload** question | Link in the text | Google requires respondents to sign in to a Google account to upload a file (model knowledge; confirm when you build the form), which some clients will not do |

Optional helper Zap for the email route: **Gmail**, **New Attachment** (it checks emails from the last hour, per the [Zapier Gmail page](https://zapier.com/apps/gmail/integrations)); **Filter** on your label; **Google Drive**, **Upload File** to a `Vaccine records` folder; **Gmail**, **Send Email** to yourself: "New certificate from [sender], update the sheet". You still type the date. Do not let an automation write an AI-read expiry date into the sheet unreviewed: a misread year turns into a dog groomed without a current certificate.

## Test plan

1. Add yourself with a fake pet: `Rabies expires` 10 days from now, a future appointment 20 days from now in `Appointments raw`. Expect `EXPIRING`.
2. Change the expiry to next year. Flag clears.
3. Blank the expiry. Expect `MISSING`.
4. Put the expiry back to 10 days out and change the appointment's status to `Cancelled`. Expect a blank flag. Change it back to booked.
5. Paste the row into `Vaccine send`. Expect one text, `Vaccine reminder sent` stamped, row gone from `Vaccines due`.
6. Clear `OK appt texts`. Expect the email path.
7. Reply to the text with a photo from your phone and confirm it reaches the Quo inbox.

## Cost per month

220 pets, about 12 reminders a month (roughly one in eighteen pets has a certificate lapsing before a visit in any month; unsourced estimate).

| Item | Tasks | Dollars |
|---|---|---|
| 12 reminders x 3 tasks | 36 | inside the 750-task plan |
| 12 texts x 3 segments at 1 cent | - | $0.36 |
| Certificate helper Zap, 10 x 3 tasks | 30 | - |

## Worked revenue example

Assumptions (unsourced estimates; count your own for a month before building): a 220-pet book has 12 certificates lapsing ahead of a visit each month. Without a reminder, 3 of those are discovered at drop-off. One client goes home (lost $75 slot that cannot be refilled at 9 a.m.), one is groomed after a 15-minute phone chase to the vet, one is waved through against policy.

- Lost slots avoided: about 1 a month. Kept after costs, that is about $70 for an owner-groomer, $32 for a commission salon or $99 for a van; roughly $380-$1,190 a year.
- Front-desk time avoided: about 30 minutes a month of chasing vets at drop-off.
- The larger number is the one you hope never to see. A bite from a dog with a lapsed rabies certificate can mean a quarantine order, a staff medical bill and an insurance question about why your written policy was not followed. See the [compliance checklist](../../02-pet-grooming/licensing-regulation/compliance-checklist.md) and [incident response protocol](../../02-pet-grooming/safety-animal-handling/incident-response-protocol.md).

This is a small-dollar workflow. Build it after rebooking, win-back and backfill, unless you are in a jurisdiction that requires verification, in which case it is a compliance task and comes first.

## Failure points

| What goes wrong | Why | Fix |
|---|---|---|
| Client says "the vet said it's good for three years" | You typed a one-year expiry by assumption | Enter only the date written on the certificate |
| Everyone flagged `MISSING` | Dates never back-filled | Expected at first; fill pets with bookings in the next four weeks, then release the list |
| Reminder sent, certificate received, client reminded again | New date not typed in | Update `Rabies expires` the day the photo arrives |
| Flag never appears | Expiry stored as text | Reformat column AB as a date |
| Wrong pet in a multi-dog home | Lookup matched on mobile only | Keep the supporting lookup on `Pet name` |
| Text reads like medical advice | Template edited to recommend vaccines | Say only what your records show and what you need; the vet advises |
| Titre or exemption letter | No expiry date fits | Put the review date your policy sets in `Rabies expires` and note it in `Notes` |

**Make / n8n:** the same tabs work. A scheduled Make scenario or n8n workflow reads `Vaccines due` weekly and iterates rows; see [make-and-n8n-builds.md](make-and-n8n-builds.md).

## The no-automation manual version

1. Keep columns AB, AE and AF and the `Vaccines due` tab. They need no Zapier.
2. Every Monday, open `Vaccines due` and send the template from your business phone to each row where `OK appt texts` is `YES`, and email or call the rest.
3. Write the date in `Vaccine reminder sent`.
4. At check-in, glance at the pet's `Rabies expires` on a tablet. Anything within 60 days gets a spoken reminder: "Bella's rabies is due in March; send me the new one when she's been in." Already expired or missing: do not start the groom until the certificate arrives.

## How a groomer makes money with this

- Add the expiry date to your intake form today and fill it for every pet booked in the next four weeks. That alone removes most drop-off surprises.
- Send the reminder two to four weeks ahead, not the day before. Vets need notice for an appointment, and the client needs time.
- Keep the message about your records and your requirement. No vaccine advice, no offers, no AI rewriting.
- Use an assistant to read dates off certificate photos, then check each one by eye before it goes in the sheet.
- If your city or state requires groomers to verify rabies status, print the `Vaccines due` tab monthly and keep it with your compliance records.
