---
title: Prompts and templates for AI-assisted CRM work — flows, list cleaning, segments, reviews
domain: ai
type: ai-crm-and-marketing-automation
angle: prompts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, lifecycle-flows.md, playbook.md, email-ai-features.md, sms-ai-features.md, ../../prompt-library/_overview.md, ../generative-copywriting/_overview.md, ../ai-personalization-and-segmentation/_overview.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../../03-pet-marketing/reminders-email-sms-winback/rebook-nudge-templates.md, ../../../01-marketing/email-sms-marketing/scripts-and-templates.md, ../../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Prompts and templates

Copy-paste prompts for the CRM jobs in this folder. They work in any capable chat assistant. The wider collection is in [prompt-library](../../prompt-library/_overview.md); message wording by scenario is in [rebook-nudge-templates](../../../03-pet-marketing/reminders-email-sms-winback/rebook-nudge-templates.md). Nothing here is sourced from the web; these are working templates to adapt.

**Privacy first.** Before pasting a client list into any AI tool: remove payment details, street addresses, emails and phone numbers, keep only the columns the task needs, and use an account whose terms say your data is not used for training. See [privacy-and-client-data](../../risks-and-compliance/privacy-and-client-data.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## 0. The fact sheet (paste at the top of every session)

```
BUSINESS FACT SHEET
Name: Suds & Tails Grooming (3 groomers, salon, Columbus OH)
Messages are signed by: Maya (owner)
Services and price ranges: bath & tidy $45-$75; full groom $65-$120 by size/coat;
  de-shed add-on $20; teeth brushing $10; nail grind $15
Intervals: doodles/poodles/shih tzu 4-6 wks; double coats (husky, golden) 8-10 wks
  with de-shed; short coats 8-12 wks
Hours: Tue-Sat 8am-5pm. Booking link: [link]. Phone/text: [number]
Policies: $20 deposit new clients; 24h cancellation; matting may require a short
  clip, quoted at drop-off and done only after the owner says yes; rabies vaccine required
Safety: hurt or ill pet = "please call your vet now", no slot. Mat circling a leg, tail, ear or
  neck, or sores, swelling, bad smell or maggots = vet first, no slot. Regulars: ask "any
  change in health, or any bite, since last time?" before confirming. New pets: ask bites,
  health, age and vaccines before any time
Never say: exact price for a dog we have not seen; anything medical; "guarantee"
Voice sample: "Hey Dana! Biscuit did great today. He's due again around the 14th,
  want me to hold a Thursday morning for you?"
```

Fill in your own. Update it the day a price changes.

## 1. Build a flow from a spec

```
You are helping a pet grooming business write an automated message flow.
Use only facts from the FACT SHEET above. If a fact is missing, write [NEED: ...]
instead of inventing it.

FLOW SPEC
Goal: get first-time clients to book a second groom
Trigger: first groom marked complete
Exit: client has a future appointment, opts out, complains, or the pet was hurt or has died
Steps: text at +3 hours; text at +2 days; email at +10 days
Merge fields available: {first_name} {pet_name} {next_due_date} {booking_link}

Write each message. Rules:
- Texts: max 150 characters including merge fields at typical length (240 if it invites a booking), no emoji,
  business name in the first sentence, one ask, prefer "reply YES" over a link.
  Any text or email that invites a booking asks "Any health change or bite since?" and says
  we confirm after the reply. Such a text ends with "Reply STOP to opt out" (count it).
- Email: subject under 45 characters, body under 120 words, one link, then my postal
  address and an unsubscribe link.
- Match the voice sample. At most one pet pun in the whole flow.
- No discounts unless the fact sheet lists one.
After the messages, list: (a) character count per text, (b) every assumption you
made, (c) any message that could be read as marketing and needs opt-in + STOP line.
```

Swap the spec for any flow in [lifecycle-flows.md](lifecycle-flows.md).

## 2. Critique and tighten a draft

```
Act as a skeptical grooming client who gets too many texts. Read the messages
below. For each one tell me: would you reply, ignore, or opt out, and why, in one
line. Then rewrite the weakest two so that they are shorter and more specific.
Do not add offers. Keep all facts unchanged. Never cut the business name, the STOP
line, any question about health or bites, any "call your vet" line, the postal address, the unsubscribe link, prices or terms.
[paste messages]
```

## 3. Clean a client export

```
Attached is a CSV of grooming clients with columns: client_id, first_name,
pet_name, breed, last_groom_date, next_appt_date, total_visits,
sms_marketing_optin.
Today is [date]. Do not change any data; produce a report only.
1. Rows that look like duplicates (same first name, pet name and breed), listed by
   client_id. I will confirm each one.
2. Pets with a blank or ambiguous breed.
3. Counts: active (last groom within 90 days), lapsed 91-180, lapsed 181-365,
   dormant 365+, each split by sms_marketing_optin yes/no.
4. Anything odd I should look at.
Show your counting method so I can check it.
```

Check contact details in the spreadsheet, not in the AI tool. If mobiles are in column D, `=COUNTIF(D:D,D2)>1` flags a shared number and `=LEN(D2)<>10` flags one that is not 10 digits (strip dashes first). For emails in column C, `=ISERROR(FIND("@",C2))` flags a missing @. When you merge duplicates, keep the opt-out if any copy has one, and treat blank consent as no.

Check a sample of ten rows by hand. Models miscount long files; if the tool can run code on the file, ask it to, and ask for the code.

## 4. Assign coat-cycle intervals

```
For each breed in this list, assign a coat group and a typical grooming interval
in weeks using these groups only:
A curly/continuously growing (4-6), B long/silky (4-6), C double coat (8-10),
D short/smooth (8-12), E wire (6-8), F unknown/mixed (ask owner),
G hairless (4-6, plus weekly baths at home).
Return a table: breed | group | interval_weeks | confidence (high/med/low).
Mark doodle mixes as A. Mark anything you are unsure of as F.
[paste distinct breed list]
```

Import the interval back into your software as a custom field if it supports one. Intervals by coat are discussed in [rebooking-cadence-by-coat-type](../../ai-x-pet-marketing/ai-rebooking-and-winback/rebooking-cadence-by-coat-type.md).

## 5. Build segments in plain language, then as rules

```
I use [software name]. Its filters include: last appointment date, next appointment
date, breed, total visits, total spend, tags, SMS opt-in.
Turn each of these plain-English segments into exact filter rules I can click:
1. Due now: no future appointment and last groom was more than (interval - 10 days) ago
2. First-timers who have not rebooked after 14 days
3. Lapsed 90-180 days
4. Top 50 clients by 12-month spend
5. Double-coated dogs with no de-shed in the last 6 months
For every segment also exclude: opted out, pet has died, open complaint,
do-not-rebook. For texts, include only SMS opt-in = yes (blank counts as no).
If my software cannot express a rule, say so and give the closest workaround
(for example a tag I apply monthly from an export).
```

## 6. Monthly newsletter

Leave out anyone who has unsubscribed. In Canada, email only people who have consented; a purchase in the last two years generally counts.

```
Using the FACT SHEET, write this month's email to clients.
Three facts for this month:
1. [openings or booking deadline]
2. [seasonal coat/skin tip, practical, no medical claims]
3. [shop news]
Structure: the most time-sensitive fact first in two plain sentences; then the tip
in under 70 words; then the news in under 40; one line above the button, "Any health change or
bite since last time? Reply and tell us first"; one booking button; then my postal
address and the unsubscribe link.
Total under 180 words. Give 5 subject lines under 45 characters, plain not clever,
and a 60-character preview line that states fact 1.
```

## 7. Subject-line and first-line test

```
Here are two subject lines and two opening lines for the same email.
Predict which pairing gets more clicks from busy dog owners and explain in two
sentences. Then write one alternative that states the concrete offer or deadline
in the first six words.
[paste two subject lines and two opening lines]
```

An AI prediction is a tie-breaker, not evidence. On a list under 1,000, a split test rarely reaches a clear result; send the plainest version.

## 8. Lead triage rule instead of lead scoring

```
I get about [n] new inquiries a month. First list any inquiry that mentions an
injury, illness or other health sign as CALL NOW, with no drafted reply: I will phone
and send them to a vet first. For each of the others, classify:
HOT (answer today): gives breed, size, and a time frame within 2 weeks, inside service area
WARM: missing one of those, or only asks the price
COLD: outside area, or breed/size we do not take
For each, draft the next reply under 300 characters that asks only for the missing
information, plus any of these not yet given: bites, health problems, age, vaccines.
Offer no slot: I read the answers first, then offer a time myself.
[paste inquiries with names removed]
```

## 9. Monthly flow review

```
Here are last month's results per flow: sent, replies, bookings within 14 days,
opt-outs, plus the current message text.
1. Rank flows by bookings per 100 sends.
2. Flag any flow with opt-outs above 0.5% of sends.
3. For the weakest flow, propose ONE change (timing, first line, or ask) and say
   what result next month would show it worked.
4. List any message whose content is now out of date given this fact sheet.
Do not recommend new tools.
[paste results table, message texts and fact sheet; no client names]
```

## 10. Vendor quote check

```
I run a [type] grooming business with [n] groomers, about $[x] monthly revenue,
average ticket $[y], about [z] new inquiries a month.
A vendor quoted: [paste quote: platform fee, AI add-on, usage, contract length].
Calculate total 12-month cost including likely usage. Calculate how many extra
grooms a month I need to break even at my contribution margin of [43% commission
salon, 85-87% van, 93-94% home: replace with yours]. List the five
questions I should get answered in writing before signing.
```

## 11. Instructions for an AI reply agent (starter)

```
You are the text assistant for Suds & Tails Grooming. Your first message in every
conversation says "I'm the AI assistant for Suds & Tails; reply PERSON for Maya."
Use only the FACT SHEET.
Do: answer hours, location, services, price ranges; collect breed, weight, last
groom date, preferred days; for existing clients, first ask "any change in health, or
any bite, since last time?" If yes, offer no time and get Maya. If no, offer available
slots from the calendar tool and confirm bookings. New client or new pet: ask about bites, health, age
and vaccines, then say Maya will read the answers and reply with times; do not book.
If they say stop, quit, end, revoke, opt out, cancel (messages, not an
appointment), unsubscribe, or anything similar, confirm once and send nothing more.
Do not: quote exact prices for matted or unseen dogs; give medical or behavioral
advice; discuss other clients; argue.
If they describe trouble breathing, collapse, a seizure, pale or blue gums, a swollen
belly, overheating, bleeding, an eye injury, sudden lameness, not being able to stand, or
a pet that is ill, say "Please call your vet or an emergency vet now" and alert Maya at
once. Do not book. If they are cancelling an ill pet's visit, add "no charge" and no dates.
If they mention a mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or
maggots, say "Please have a vet see this first", offer no time, and alert Maya.
Hand off to a human and say "I'm getting Maya for you" when: the person is upset,
mentions injury, illness, skin or health, a pet that has died, biting, sedation, a complaint, a refund, or you are unsure twice
in a row.
Keep replies under 300 characters. One question at a time.
```

Full agent design is in [knowledge-base-and-prompts](../ai-lead-capture-chat-and-dm/knowledge-base-and-prompts.md).

## Message skeletons to adapt

First-visit +2d, Rebook and Last-minute opening invite a booking: send them only to clients who agreed to marketing texts and have not opted out, 10am-7pm Monday to Saturday, no legal holidays. Hold every message, including the +3h thank-you, if there was an injury or a complaint, or the pet has died. When someone replies YES, ask "any change in health, or any bite, since last time?" before you confirm.

| Flow | Text skeleton |
|---|---|
| First-visit +3h | `Thanks for bringing {pet} to Suds & Tails today, {first}! Any questions about the groom, just reply here. - Maya` |
| First-visit +2d | `Hi {first}, Maya at Suds & Tails. {pet} is due for the next groom on {date}. Want 10am? Any health change or bite since? Tell us with your YES or a better day, then we'll confirm. Reply STOP to opt out` |
| Rebook | `Hi {first}, it's Suds & Tails. {pet} is due for a groom. I have {slot}. Any health change or bite since? Tell us with your YES or a better day, then we'll confirm. Reply STOP to opt out` |
| Last-minute opening | `Suds & Tails: we had a cancellation tomorrow at 2pm. Want it for {pet}? Reply with any change in health, or any bite, since last time. First reply that's clear to book gets it. If unwell, call your vet instead. Reply STOP to opt out` |
| Pre-visit | `Suds & Tails: see you and {pet} {day} at {time}. 214 Oak St, park in back. Please bring rabies proof. Any change in health, or any bite, since last time? Tell us. Reply C to confirm.` |

## How a groomer makes money with this

- **Write the fact sheet once (45 minutes).** Every later draft takes minutes and stops inventing prices.
- **Run prompt 3 and 5 on your export this week.** The "due now" and "first-timers not rebooked" segments are the two lists with money in them. For a 650-client salon, expect roughly 100-150 due-now and 15-25 unrebooked first-timers at any moment (unsourced estimate); at a 20% booking rate that is 23-35 grooms, $1,800-$2,700 of revenue at $78. Expect only a third to a half to be visits you would not have had anyway.
- **Use prompt 9 monthly.** One change a month compounds; ten changes at once tells you nothing.
- **Use prompt 10 before any contract.** It takes five minutes and shows how many extra grooms the contract needs before you sign.
- **Send the last-minute-opening text** to opted-in clients, inside the hours above, when a cancellation lands inside 48 hours. One filled slot a week is about $4,000 a year of revenue at $78, about $1,750 after groomer pay and other per-dog costs.
