---
title: Assistant-only versions - every workflow with just a chat assistant
domain: ai
type: no-code-workflows
angle: assistant-only-versions
applies_to: [home-based, mobile, salon]
revenue_lever: retention
related: [_overview.md, setup-and-tools.md, sms-consent-capture.md, rebooking-reminder.md, winback-lapsed-clients.md, inbox-triage-assistant.md, groom-notes-by-voice.md, weekly-report.md, ../prompt-library/_overview.md, ../risks-and-compliance/privacy-and-client-data.md, ../../05-lead-conversion/pet-industry-specifics/solo-groomer-hands-busy-problem/_overview.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Assistant-only versions

No Zapier, no connected sheet. One saved project in ChatGPT, Claude or Gemini, your phone, and an export from your booking software. The assistant sorts and drafts; you paste in, check, and press send. Cost: $0 on a free plan, about $20 a month if you hit its limits or need larger files.

Each workflow file has a short manual version. This page joins them into one setup with one weekly timetable.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What you give up

A chat assistant used this way does not notice a missed call, send a text or remember to run on Monday. So:

- **It suits batch jobs:** rebooking, win-back, reviews, captions, the weekly report.
- **It does not suit instant jobs.** A missed call answered at 1:30 p.m. is not a missed call answered in ten seconds. Turn on your phone system's built-in auto-reply first ([missed-call text-back, Level 1](missed-call-text-back.md)); it needs no automation tool either.

## Set up once (30 minutes)

1. Create a project (Claude, ChatGPT) or a skill (Gemini; skills replaced Gems) called `Front desk`. Turn off model training in the account's privacy settings.
2. Paste this as its instructions:

```
You are the back-office assistant for [BUSINESS], a [home-based / mobile /
salon] dog grooming business in [CITY]. You draft; I check and send. You cannot
see my calendar or send anything, so never say you have.

FACTS (use only these; if something is missing, say "ask [NAME]")
Services and price ranges: [PASTE]
Hours / service area: [PASTE]
Booking link: [LINK]   Review link: [LINK]
Policies: deposit [X], cancellation [X], vaccines [X], matting [X]

VOICE: warm, plain, short. No emojis, no exclamation marks, no "fur baby".

ALWAYS
- Texts under 300 characters, starting with the business name.
- Marketing texts (DUE, GAP, WINBACK, BIRTHDAY, REVIEW ASK, any text with a
  rebooking link) end "Reply STOP to opt out".
  Skip any row without marketing-text consent and list it under "CALL INSTEAD".
- A hurt or sick pet in any message (bleeding, eye injury, trouble breathing,
  collapse, seizure, cannot stand, swollen belly, sudden lameness): write no draft. Put it
  first as "CARE AND A VET FIRST, THEN CALL THE OWNER".
- A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or
  maggots: no price, no slot. List it next as "VET FIRST, NO CLIPPING, CALL
  THE OWNER".
- A nick, a bite to anyone, a complaint, a refund request or a pet that has
  died: write no draft,
  only "PERSON NEEDED". A request to stop texts: "OPT OUT, BLOCK TODAY".
- New client or new pet: draft questions about bites, health, age and vaccines.
  Offer no time and no booking link until I say I have read the answers.
- When a regular asks to book, or says yes to DUE, GAP or WINBACK, first draft:
  "Any change in health, or any bite, since last time?" Give no time or booking
  link until I have read the answer.
- Never offer a discount, diagnose, promise a result or give a fixed price for a
  dog I have not seen.
- Skip pets marked deceased, inactive, opted out or do not contact.
- For dates and counts use code, and show the rows you used. If you cannot run
  code, say so.

COMMANDS
MISSED: caller notes -> one reply each, most urgent first.
INBOX: a message -> STANDARD / PRICE / PERSON NEEDED, then a draft reply.
DUE: client rows -> pets due in the next 10 days or up to 3 weeks overdue with
  nothing booked; one text each offering the two slots I give you.
GAP: an opening plus my waitlist -> top five who fit, one offer text.
WINBACK: client rows -> 8-11, 12-25 and 26-30 weeks since last visit, nothing
  booked; one text each for the group I pick.
WELCOME: new client -> confirmation, day-before note (asks about any change in
  health or any bite; if ill, vet first), same-day thank-you, care
  note (rebooking link only if they agreed to marketing).
REVIEWS: new reviews -> a reply each, using only what the review says.
POST: pet, breed, service, one detail -> caption and four hashtags.
NOTE: my dictated notes -> record, then a message for the owner.
VAX: pet, expiry date, visit date -> who expires before the visit; one text each.
BIRTHDAY: names and occasions -> one line each.
WEEK: my weekly numbers -> what changed, whether it is likely noise, ONE action.
```

3. Save your sending templates as phone text shortcuts.
4. Test with five invented clients, including one with no consent and one marked deceased. Both must be skipped.

The assistant's rules are a second check, not the safeguard. **Remove clients without consent, clients who opted out and deceased pets from the export before you paste it.** Check the opt-out list again just before you send, and send marketing texts only 10am-7pm Monday to Saturday, not on legal holidays. Proof of consent: [sms-consent-capture.md](sms-consent-capture.md).

## What to paste, and what stays in your hands

| Command | Paste | You do | Time | Full version |
|---|---|---|---|---|
| MISSED | Time, what they said; label callers A, B, C | Send each text; three fixed times a day | 45 min/wk | [Missed calls](missed-call-text-back.md) |
| INBOX | The message, surname removed | Paste reply back; take PERSON NEEDED yourself | 40 min/wk | [Inbox triage](inbox-triage-assistant.md), [leads](lead-form-to-booking.md) |
| DUE | First name, pet, breed, last visit, usual weeks, next booking, consent, plus two open slots | Send, mark "nudged [date]" | 30 min/wk | [Rebooking](rebooking-reminder.md) |
| WINBACK | Same columns | 15 a week, never the same client within 3 weeks | 20 min/wk | [Win-back](winback-lapsed-clients.md) |
| REVIEWS | Review text | Ask every client who agreed to marketing texts, not only the happy ones, before 7pm; post replies on Friday | 65 min/wk | [Reviews](review-request-and-reply.md) |
| WELCOME | Pet, service, date | Two calendar reminders per new client | 15 min/wk | [Welcome](new-client-welcome-sequence.md) |
| GAP | Opening, waitlist with first names | Text five, wait 20 minutes, next five | 10 min each | [Waitlist](no-show-backfill-waitlist.md) |
| NOTE | Dictate after each dog | Paste into the pet record | 1 min/dog | [Groom notes](groom-notes-by-voice.md) |
| VAX | Pet, expiry, visit date | Type dates only after seeing the certificate | 10 min/wk | [Vaccines](vaccine-expiry-reminder.md) |
| POST | Four facts per pet | Check photo permission, schedule in Meta Business Suite | 20 min/wk | [Social](social-content-pipeline.md) |
| BIRTHDAY | Pet names and occasions | Send on the day | 5 min/wk | [Birthdays](birthday-and-gotcha-day.md) |
| WEEK | Last eight weeks of totals | Write the one action down | 5 min/wk | [Weekly report](weekly-report.md) |

Times are unsourced estimates for a one-groomer shop. Keep phone numbers, addresses, gate codes and card details out of the chat; match names back to numbers on your phone.

## Do not run all twelve

Together they take four to five hours a week, which nobody will sustain. Run this instead:

| When | Commands | Minutes |
|---|---|---|
| Daily, 10:30 / 1:30 / 4:30 | MISSED and INBOX | 5 each time |
| Monday, before the first dog | WEEK, then DUE (send after 10am) | 35 |
| Wednesday | WINBACK if next week has gaps; otherwise skip | 20 |
| Friday | REVIEWS replies | 15 |

Three checks a day is too slow for a hurt pet. Your voicemail and every auto-reply must say "If your pet is hurt or ill, go to your vet or an emergency clinic now", and at each check read any hurt or ill pet first.

About two and a half hours. If the book is full, drop DUE and WINBACK texts and rebook at checkout instead.

## When it goes wrong

| Problem | Fix |
|---|---|
| Wrong people on the DUE list | It estimated dates. Say "use code and show the calculation", check five rows, or sort by date in a spreadsheet first |
| Old clients leak into a new list | Start a new chat each week |
| It invents a policy or slot | Add the fact to the instructions; paste open slots every time |
| Drafts pile up unsent | Cut the batch to five. A sent plain text beats a polished draft |
| You text someone twice | Write the date on the client record as you send, not afterward |

## When to automate

Move a workflow to Zapier when all three hold: you have run it by hand for four weeks, it produced bookings you can name, and you have skipped it at least once because you were busy. Zapier's entry plan is about $30 a month ([setup and tools](setup-and-tools.md)), less than one salon groom's $34 contribution, so the question is not cost. It is whether the message and the list are already right.

**Worked example (unsourced estimates).** A home-based groomer sends 10 DUE texts a week. Two in ten book a visit that would otherwise have slipped, and half of those slots would have been filled anyway: 1 extra groom a week x $70 x 48 weeks = $3,360 a year, for 24 hours of work.

## How a groomer makes money with this

1. **Set up the project tonight** and run DUE on Monday with ten clients who have agreed to texts.
2. **Count bookings by name for four weeks.** That tally decides what to automate, and what to drop.
3. **Give every DUE text to a regular two real times, and confirm only after the health and bite answer.** The assistant writes the sentence; the open slot is what sells.
