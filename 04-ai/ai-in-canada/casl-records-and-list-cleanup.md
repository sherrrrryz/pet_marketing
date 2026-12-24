---
title: CASL Records and List Clean-Up - Sort the Clients You Already Have, Keep Proof, Use the Right Words
domain: ai
type: ai-in-canada
angle: casl-records-and-list-cleanup
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, casl-consent-workflows.md, quebec-and-french.md, ../risks-and-compliance/canada.md, ../../01-marketing/legal-compliance/canada-casl.md, ../data-and-integrations/export-and-cleanup.md, ../risks-and-compliance/deceased-pet-and-suppression-list.md]
sourcing: mixed
last_updated: 2026-12-24
---

# CASL records and list clean-up

The [consent workflow](casl-consent-workflows.md) sets up the fields and the filter. This file is for the Monday after: you have 500 old clients, no consent dates, and nobody sure who may be texted. General information, not legal advice.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What the government page asks for

Read in December 2026 on the federal page about [getting consent](https://fightspam-combattrelepourriel.ised-isde.canada.ca/site/canada-anti-spam-legislation/en/getting-consent-send-email):

- Consent may be spoken or written. Express consent lasts until withdrawn.
- Implied consent from a business relationship may last up to **2 years**, or **6 months** after an inquiry.
- Be ready to prove consent. Record whether it was express or implied, and when it was given.
- Name the business, and give a mailing address plus a phone number, email or website that stays valid for at least 60 days.
- Honour an opt-out within **10 business days**, at no cost.

The CRTC's [notice on records](https://www.canada.ca/en/radio-television-telecommunications/news/2016/07/enforcement-advisory-notice-for-businesses-and-individuals-on-how-to-keep-records-of-consent.html) (2016, read December 2026) adds what to keep: evidence of each consent, how it was collected, your written policy, and every opt-out with what you did about it. The sender carries the burden of proof. The CRTC's own FAQ and the statute refused automated reading, so check edge cases there yourself.

## Day by day

| Day | Job | Time |
|---|---|---|
| Mon | Export clients: ID, last **paid** visit, last inquiry, any opt-out. Stop scheduled marketing until Thursday | 30 min |
| Tue | Load the sheet from the [workflow file](casl-consent-workflows.md). Run the six test rows | 45 min |
| Wed | Sort into the five groups below | 45 min |
| Thu | Load only the YES groups into the sending tool. Put the box on every form | 60 min |
| Fri | Check again for new opt-outs, then send the consent-upgrade message to the closest expiries. File the evidence folder | 45 min |

Reminders for booked visits keep running all week.

## Five groups, with a filled-in example

500 clients, made-up spread, sorted on 24 December 2026:

| Group | Test | Example count | What you may do |
|---|---|---|---|
| 1. Express on file | You can show the form, date and wording | 60 | Market until they opt out |
| 2. Implied, safe | Last paid visit after 24 March 2025 (more than 90 days left) | 250 | Market; ask for express at next visit |
| 3. Implied, closing | Last paid visit from 1 January to 24 March 2025 | 40 | **Upgrade message now** |
| 4. Expired or no proof | Older, or no date you can show | 130 | No marketing. Ask in person if they come back |
| 5. Opted out | Any STOP, on any channel | 20 | Never, until they give new express consent |

The start date in row 3 leaves the seven-day cushion that the sheet uses. A ticked box you cannot find is not consent you can prove, so that client goes in group 2, 3 or 4 by visit date.

**Do not text group 4 to ask for permission.** The request itself counts as a marketing message ([legal file](../risks-and-compliance/canada.md)).

What is the clean-up worth? Group 3 is 40 people you may soon lose as an audience, unless they pay for another visit first. If 40% agree (assumption), 16 stay reachable. Some would have come back on their own, so treat this as protection, not income. The practical gain is that rebooking messages can go to 350 people (groups 1 to 3) without checking each name by hand, as long as the filter checks expiry and opt-outs at every send.

## Prompt: sort, with code, no judgment

```
Use code. File: clients.csv with client_id, last_paid_visit, last_inquiry,
express_consent_date, express_consent_proof (link or blank), opted_out_on.
Today is [YYYY-MM-DD]. Apply these rules in this order:
5 = opted_out_on is not blank
1 = express_consent_date AND express_consent_proof are both present
expiry = later of last_paid_visit + 24 months, last_inquiry + 6 months
2 = expiry more than 90 days after today
3 = expiry 8 to 90 days after today
4 = everything else, including missing or unreadable dates
Return client_id, group, expiry, rule used. Then counts per group, and every
row with a problem date. Do not fill in missing dates. Do not decide
whether consent is legally valid.
```

No names or phone numbers go in. Match the IDs in your own file.

## The evidence folder

One folder, five things:

1. **Wording register.** Every version of your consent text, with the dates it was live.
2. **Consent log.** One row per express consent (example below).
3. **Screenshots** of the form as a client sees it, box unticked.
4. **Opt-out log.** Date received, channel, tools updated, who did it.
5. **One-page policy.** Who may send, which filter applies, who checks it monthly.

| client_id | Type | Date, time | How | Wording version | Channels | Taken by |
|---|---|---|---|---|---|---|
| 1042 | Express | 2026-12-28 10:14 | Tablet form | EN-v3 | Text, email | Self |
| 1077 | Express | 2026-12-28 15:40 | Spoken at counter | SPOKEN-v1 | Text | Dana |
| 0831 | Express | 2026-12-29 09:02 | Link in upgrade text | FR-v2 | Text | Self |

Keep a consent record for as long as you rely on it, and for some years after the last message (ask a lawyer how long).

## Words for the awkward moments

**Spoken consent at the counter (SPOKEN-v1)**
> "Can [Salon Name] text you when [Biscuit] is due, and about the occasional offer? You can stop any time by replying STOP. Our address and phone number are on the receipt. Is that a yes?"

Write down the yes there and then, or hand over the tablet.

**"How did you get my number?"**
> "You gave it to us at [Biscuit]'s visit on [date]. I can take you off marketing messages right now. Would you still like appointment reminders?"

**Confirming an opt-out**
> "Done. No more offers or rebooking texts from [Salon Name]. We'll only text about visits you book."

Send that once, with nothing added.

**A client in group 4 books again**
A new paid visit restarts the implied clock. Take the chance to ask for express consent at check-in.

## If a complaint arrives

Do not argue or delete anything. Stop marketing to that person, save the messages sent, pull the row from the consent log, and write what happened. If a letter comes from the CRTC or another regulator, speak to a lawyer before you reply.

## How a groomer makes money with this

- Finish the sort in one week, then let the filter run. You stop choosing between silence and risk.
- Put the box on the tablet at check-in. The easiest yes comes from someone standing beside a clean dog.
- Send upgrades from the closest expiry date first.
- Record proof as you go. Rebuilding it later takes longer than the campaign.
