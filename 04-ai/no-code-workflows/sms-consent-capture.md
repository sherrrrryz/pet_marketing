---
title: SMS consent capture - wording, proof and the sheet that gates every text
domain: ai
type: no-code-workflows
angle: sms-consent-capture
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [setup-and-tools.md, troubleshooting-and-maintenance.md, rebooking-reminder.md, winback-lapsed-clients.md, vaccine-expiry-reminder.md, no-show-backfill-waitlist.md, birthday-and-gotcha-day.md, ../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../risks-and-compliance/compliance-checklist.md, ../risks-and-compliance/deceased-pet-and-suppression-list.md, ../../05-lead-conversion/general/calling-texting-compliance/consent-language-templates.md, ../../02-pet-grooming/client-policies-forms/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# SMS consent capture

Every workflow in this folder that starts a text conversation checks a consent column first. This file covers how a `YES` gets there: what to put on the booking form, the paper form and in a groomer's mouth, and how to keep proof.

**Not legal advice.** In two lines: appointment texts need the client's agreement to be texted about appointments; marketing texts should have written opt-in that is separate and optional. The rules, state differences and penalties are in [TCPA and AI calls and texts](../risks-and-compliance/tcpa-and-ai-calls-texts.md). The wording below is sample text; have it reviewed in your state.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## Which permission does each workflow need?

| Permission | Covers | Does not cover |
|---|---|---|
| **A. Appointment texts** | Confirmations, reminders, "Bella is ready", vaccine record needed for a booked visit, a report card with no offer or booking link | Anything that sells a visit or an add-on |
| **B. Offers and rebooking texts** | [Rebooking reminders](rebooking-reminder.md), [win-back](winback-lapsed-clients.md), [birthday texts](birthday-and-gotcha-day.md), [review requests](review-request-and-reply.md) (the law is unsettled, so take the safer column), promotions | n/a |
| **C. Opening alerts** | [Waitlist offers](no-show-backfill-waitlist.md) the client asked for | Any other promotion |

"Bella is due for a groom, book here" feels like a service message. Treat it as B: it promotes a paid visit. When unsure, use B.

## Exact wording

Use your business name as registered with your texting provider. Leave every box unticked, and let people book without ticking B.

### Online booking or lead form

```
[ ] Appointment texts. I agree to receive texts from [BUSINESS NAME] about my
    pet's appointments (confirmations, reminders, pickup notices) at the mobile
    number above. Message frequency varies. Message and data rates may apply.
    Reply STOP to opt out, HELP for help.

[ ] Rebooking reminders and offers (optional). I agree to receive marketing
    texts from [BUSINESS NAME], including rebooking reminders and offers, at the
    mobile number above. Messages may be sent using automated technology.
    Consent is not a condition of purchase. Up to [4] messages a month. Message
    and data rates may apply. Reply STOP to opt out, HELP for help.
    Terms: [LINK]  Privacy: [LINK]
```

In Google Forms, make each one its own **Checkboxes** question with a single option, not required. One question with two options makes the Zapier filter harder to read. Put the full text in the option or directly in the question description, not behind a link.

### Paper intake form

```
Mobile number: ____________________

APPOINTMENT TEXTS. [BUSINESS NAME] may text me at this number about my pet's
appointments (confirmations, reminders, pickup notices).   Initial: ______

REBOOKING REMINDERS AND OFFERS (optional). I agree to receive marketing texts
from [BUSINESS NAME] at this number, including rebooking reminders and offers,
which may be sent using automated technology. Consent is not a condition of
purchase. Up to [4] messages a month. Message and data rates may apply. I can
reply STOP at any time, or HELP for help. Terms and privacy: [SHORT URL]
                                                          Initial: ______

Signature: ____________________   Date: ____________   Form version: [2027-01]
```

### In person or on the phone

A spoken yes is enough to start appointment texts. For permission B, turn the spoken yes into a written one:

> "Can I text you reminders for Milo's appointments? Great. We also text when he's due, and now and then an offer. That one's optional. I'll send you a text; reply YES if you'd like those."

Send at once, from the business number:

```
[BUSINESS NAME]: Reply YES to get rebooking reminders and offers by text (up to
[4]/month, may be automated). Not a condition of purchase. Msg & data rates may
apply. Reply STOP to opt out, HELP for help. Terms/privacy: [SHORT URL]
```

Send it only to someone who just said yes aloud. No reply means no: leave B blank and do not resend. Carriers push the same way: Telnyx's guidance says marketing opt-ins taken verbally need a confirming text, and that SMS consent cannot be bundled with email or phone consent ([Telnyx](https://developers.telnyx.com/docs/messaging/10dlc/compliance-and-submission.md)).

### Waitlist (permission C)

> "Want me to text you if something opens sooner?" 

An offer of a slot is marketing, so get the yes in writing: a ticked box, or a text at once saying "[BUSINESS NAME]: Reply YES to get texts when an earlier opening comes up. Not a condition of purchase. Msg & data rates may apply. Reply STOP to opt out." Text openings only after that YES. Write "asked for opening alerts" and the date on the waitlist row.

Longer versions, including keyword signs and Canada, are in [consent language templates](../../05-lead-conversion/general/calling-texting-compliance/consent-language-templates.md).

## Store the proof (20 minutes)

A `YES` in a column is a switch, not evidence. Keep a separate log that you only ever add to.

1. In `Salon Automation`, add a tab `Consent log` with headers:
   `Date and time | Client name | Mobile | Permission (A/B/C) | Action (GRANTED/REVOKED) | Method (web/paper/text reply/spoken) | Wording version | Proof link or quote | Staff initials`
2. Add a tab `Consent wording`: `Version | In use from | In use until | Full text | Screenshot link`. When you change a word on the form, add a row. Never overwrite the old one.
3. In `Clients`, keep `OK to text` for **permission B only**; the rebooking, win-back and birthday builds all filter on it as marketing consent. Permission A goes in `OK appt texts` (column AO in the [shared sheet](setup-and-tools.md)).
4. Fill the log:

| Source | What counts as proof |
|---|---|
| Web form | The form response row with its timestamp, plus the wording version |
| Paper | A photo of the signed form in a restricted Drive folder, linked in the row |
| Text reply | Screenshot or export showing your message and the client's YES |
| Spoken (A only) | Date, time, staff initials, what was asked |

Quo's own guide also lists date, time, campaign type, phone number and name as the records to keep ([Quo](https://www.quo.com/blog/sms-consent/)). The compliance file suggests at least four years.

**Automate the web row (optional, one Zap):** trigger **Google Forms, New Form Response**; **Filter** on the box B answer **Exists**; **Google Sheets, Create Spreadsheet Row** in `Consent log`. Then have a person set `OK to text` to `YES`. One or two tasks per new client.

### Clean up the list you already have

Any existing `YES` with no known source is a guess. Work through it once:

- Signed or ticked marketing consent found: keep `YES`, add a log row.
- Only gave a number for appointments: set `OK appt texts` to `YES`, blank `OK to text`.
- Nothing on file: blank both, and ask at the next visit. Do not text the old list asking for marketing permission.

## Keep reminders and marketing apart

1. **Different columns.** Marketing Zaps filter on `OK to text`. The [vaccine reminder](vaccine-expiry-reminder.md) and the welcome texts filter on `OK appt texts`, so clients who declined offers still get them, but only for a booked visit.
2. **Different templates.** No "add a teeth cleaning for $15" in a reminder. One offer turns it into marketing.
3. **Know what STOP does on your number.** Phone providers commonly block every further text to someone who replies STOP, reminders included. If reminders and offers share one number, a STOP to an offer can silence the reminder too. The simplest fix is to let your booking software send reminders from its number and use Quo only for the workflows here. Ask both vendors how they handle it.
4. **When unsure what a STOP covers, stop everything** and call about the next appointment.

### When someone opts out

Same day: blank `OK to text` on every row with that number (and `OK appt texts` if they mean all texts), add the number to the `Opt-outs` tab and a `REVOKED` row to the log, and tell any other tool that texts. Spoken requests at pickup count. The Zap that catches STOP replies is in [troubleshooting](troubleshooting-and-maintenance.md); syncing across tools is in the [suppression list file](../risks-and-compliance/deceased-pet-and-suppression-list.md).

## Test before you rely on it

- [ ] Submit the form with neither box ticked. The booking goes through; no text arrives.
- [ ] Tick A only. A reminder arrives; your name never appears in the rebooking queue.
- [ ] Tick both. The log row shows time, method and wording version.
- [ ] Reply STOP to a marketing text. Check whether the next reminder still delivers, and write down the answer.
- [ ] Pick three clients marked `YES`. Can you find proof for each within two minutes?

## What it is worth

Assumptions (unsourced estimates): a home-based groomer sees 10 new clients a month. Offering box B at booking and once in person lifts marketing opt-in from 40% to 70%. That is 3 more reachable clients a month, 36 a year. If a third of them make one extra visit a year because a reminder reached them, that is 12 visits x $70 contribution = **$840 a year**, for about an hour of setup. It only pays if you have open slots.

## How a groomer makes money with this

1. **Add both boxes to the booking form today** and the two initial lines to the paper form.
2. **Give staff the one-sentence ask** for clients who booked by phone. They are the group missing from most lists.
3. **Clean the existing list before the first win-back send.** A smaller list you can prove is worth more than a large one you cannot use.
4. **Track one number monthly:** share of active clients with proven permission B. Every point is more clients you can reach when Tuesday is empty.
