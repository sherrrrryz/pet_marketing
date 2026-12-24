---
title: Building a clean, consented client contact list
domain: pet-marketing
type: reminders-email-sms-winback
angle: list-building
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [fundamentals.md, compliance-pointer.md, tools-and-vendors.md, ../marketing-compliance-and-legal/_overview.md, ../inquiry-and-phone-conversion/_overview.md, ../website-and-online-booking-conversion/_overview.md, ../launch-and-grand-opening/_overview.md, ../grooming-marketing-software-stack/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Building a clean, consented client contact list

For a groomer, "list building" is mostly not about collecting strangers' emails. It is about making sure that **every existing client record is complete, accurate and carries recorded permission** for each channel. A typical established salon has hundreds of records with a landline, a dead email or no consent flag. Those clients cannot be reminded, nudged or won back.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## The target: what a complete record holds

| Field | Why |
|---|---|
| Owner first and last name | Personalization |
| Mobile number (confirmed as mobile) | SMS |
| Email | Backup channel, long-form messages |
| Pet name, breed, coat type, birthday or gotcha day | Merge fields, segments, birthday message |
| Grooming interval in weeks, per pet | Drives every nudge ([rebook-nudge-templates.md](rebook-nudge-templates.md)) |
| Last visit date and groomer | Win-back timing |
| Consent: appointment texts (yes/no, date, how) | Informational messages |
| Consent: marketing texts (yes/no, date, how, wording shown) | Nudges, win-back, broadcasts |
| Consent: marketing email (yes/no, date, how) | Newsletter; essential for Canadian clients |
| Preferred channel | Respect it |
| Status: active / lapsed / inactive (moved, pet deceased, fired) | Stops painful mistakes |

Goal: **95%+ of active clients with a working mobile and marketing-text consent** (unsourced target).

## Consent: capture it once, in writing, separately

The short version (details and law in [compliance-pointer.md](compliance-pointer.md)):

- **Appointment reminders** are informational. In the US, a client giving you their mobile number for appointments is generally treated as consent to appointment texts ([Apptoto's summary of FCC rulings](https://www.apptoto.com/best-practices/fcc-tcpa-consent-appointment-reminders)).
- **Marketing texts** (rebook nudges, win-back, offers, broadcasts) need prior express **written** consent when sent with automated tools. A checkbox counts; Florida's law, for example, explicitly accepts checking a box or replying affirmatively ([Greenberg Traurig on the 2023 Florida amendment](https://www.gtlaw.com/en/insights/2023/5/florida-legislature-passes-bill-that-would-narrow-liability-under-florida-telephone-solicitation-act)).
- **Keep the two consents as separate checkboxes**, unticked by default, and keep the record ([Franpos](https://franpos.com/pet-grooming-marketing-campaigns) gives the same advice for groomers).
- **Canada:** CASL covers email and text. You need express consent, or implied consent from an existing business relationship that lasts two years from the last purchase and six months from an inquiry ([CRTC guidance on implied consent](https://crtc.gc.ca/eng/com500/guide.htm)).

### Intake form wording (paste into paper or digital form)

> **Stay in touch**
>
> ☐ **Appointment texts.** Yes, text me appointment confirmations, reminders and pickup notices for my pet at the mobile number above.
>
> ☐ **Grooming reminders and offers by text.** Yes, [Salon Name] may send me automated marketing texts (time-to-book reminders, openings, occasional offers) at the number above. Consent is not a condition of purchase. Message frequency varies, about [2 to 6] per month. Message and data rates may apply. Reply STOP to cancel, HELP for help.
>
> ☐ **Email.** Yes, send me [Salon Name]'s email updates (booking reminders, seasonal tips, news). Unsubscribe any time.
>
> Signature / date: ____________

The disclosure elements (program description, frequency, rates notice, STOP/HELP) follow carrier and CTIA expectations as summarized by [Infobip's US messaging requirements](https://www.infobip.com/docs/essentials/usa-and-canada-compliance/usa-messaging-content-requirements). Have your texting vendor confirm the wording matches what they registered for your number.

### First text after opt-in (confirmation)

> [Salon Name]: You're signed up for grooming reminders and offers for [Pet Name]. About [4] msgs/mo. Msg & data rates may apply. Reply HELP for help, STOP to cancel.

## Seven capture points, in order of yield

1. **New-client intake form** (paper at the desk or the online booking form). Make mobile and email required, consents optional.
2. **Online booking flow.** Same checkboxes. See `../website-and-online-booking-conversion/_overview.md`.
3. **Check-in "record refresh"**, the big one for established businesses. Script below.
4. **Phone and text inquiries.** "What's the best mobile number for appointment texts?" Marketing consent still needs the written step, so follow with a text: "Reply YES to also get time-to-book reminders and occasional offers from [Salon Name]."
5. **Keyword and QR sign at the desk or on the van.** "Text GROOM to [Number] to get openings and offers by text from [Salon Name]. Optional, not required to book. Msg and data rates may apply. Reply STOP to opt out." A keyword opt-in is a written record only for what the sign says.
6. **Website waitlist / "notify me of openings" form** for full books and pre-launch (see `../launch-and-grand-opening/_overview.md`). Joining the list is not consent to marketing texts; add the separate, unticked box. Remember the Canadian six-month limit on inquiries.
7. **Events and partner referrals** (nail clinics, adoption days): a paper sheet with the same wording and a signature column. Never add a partner's list or a purchased list; those people have not consented to you.

## The record-refresh sprint (existing clients)

Run for one full grooming cycle (8 weeks) so nearly every active client passes the desk once.

**Check-in script**
> "While I've got you, I'm updating everyone's file. Is [number ending 1234] still the best mobile? And your email is still [email]? There are two separate choices here: appointment reminders by text, and texts when [Pet Name] is coming due, with openings and offers. You can pick either, both or neither. The second is optional and never needed to book."

Hand over the tablet or printed card so the client ticks or initials each box themselves. Never tick one for them. Log date and staff initials.

**For clients who drop off in a hurry or use mobile service: one-time email** (add your postal address and an unsubscribe link; in Canada, only to clients who said yes to email or paid in the last two years)
> Subject: Quick update for [Pet Name]'s file
>
> We're moving reminders to text. Tap below to confirm your mobile number and choose which messages you'd like. Takes 20 seconds.
>
> [Update my preferences] (button to a form with the three checkboxes)
>
> [Business Name], [postal address] · [Unsubscribe link]

Incentive, if needed: entry into a monthly draw for a free add-on, open to everyone who updates their file, whichever boxes they tick. Do not make marketing consent a condition of service. Giveaway rules vary by state; see `../marketing-compliance-and-legal/_overview.md`.

Track weekly during the sprint: percentage of active clients with mobile, with marketing-text consent, with email. A staff target with a small team reward (lunch when you hit 90%) moves this faster than any software (unsourced estimate).

## List hygiene

| Task | Frequency |
|---|---|
| Process STOP replies and unsubscribes | Automatic; verify monthly. US rules require honoring opt-outs within 10 business days for both texts and email ([FTC CAN-SPAM guide](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business); [FCC order 26-67, in force since November 25, 2026](https://www.federalregister.gov/documents/2026/10/26/2026-21821/enhancing-the-ability-of-consumers-to-control-the-robocalls)) |
| Fix bounced emails and undelivered texts (ask at next visit) | Monthly |
| Mark inactive: moved, pet deceased, fired | Same day you learn it |
| Merge duplicates (two owners, one dog) | Quarterly |
| Remove hard bounces and non-openers for 12+ months from newsletters | Twice a year; keeps spam-complaint rates under Gmail's 0.3% ceiling ([Google sender guidelines](https://support.google.com/a/answer/81126)) |
| Canadian clients: check 2-year implied-consent clock or get express consent | Twice a year |
| Export a backup of the list with consent fields | Quarterly |

## Buying a book or switching software

When you buy a grooming business or migrate systems, consent does not automatically travel in a usable form. **Switching software:** copy every opt-out into the new system before it sends anything, or people who said STOP get texts again. **Buying a business:** ask the seller for the consent records. If there are none, treat the list as appointment-reminder-only, send one introduction letter or email (in Canada, a letter or call unless the client said yes or [paid in the last two years](../marketing-compliance-and-legal/canada-marketing-rules.md#texts-and-emails)), and re-collect marketing consent at each client's next visit using the refresh script. See `../launch-and-grand-opening/_overview.md` for buying an existing book.

## How a groomer makes money with this

- Run the 8-week record-refresh sprint. Every client moved from "no mobile / no consent" to "textable" becomes reachable by the reminder, nudge and win-back systems that drive the dollar model in [revenue-impact.md](revenue-impact.md). If 100 of 500 active clients are currently unreachable, a fifth of the opportunity is locked out.
- Add the three checkboxes to intake and online booking today so the problem stops growing.
- Put a keyword/QR sign at the desk or on the van for walk-by and inquiry capture.
- Mark inactive records the same day; one "time to book!" text to a grieving owner can cost you a review and a referral network.
