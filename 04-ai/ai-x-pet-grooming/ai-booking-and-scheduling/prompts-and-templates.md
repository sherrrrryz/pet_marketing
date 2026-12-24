---
title: Prompts and templates for booking and scheduling
domain: ai
type: ai-booking-and-scheduling
angle: prompts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, smart-online-booking.md, appointment-duration-estimation.md, waitlist-and-gap-filling.md, groomer-dog-matching.md, overbooking-and-buffers.md, capacity-math.md, ../../prompt-library/operations-prompts.md, ../../foundations/prompting-basics.md, ../../foundations/context-and-memory.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../../02-pet-grooming/capacity-scheduling/scripts-and-templates.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Prompts and templates

Copy-paste material for the booking and scheduling jobs in this folder. The analytical prompts that need a data file live beside their explanation; this file indexes them and adds the setup, writing and messaging prompts.

**Before using any prompt with real data:** remove client names, phone numbers, emails and addresses from exports; keep a pet or client ID. Ask the assistant to "use code and show counts" whenever numbers are involved, and spot-check. See [privacy and client data](../../risks-and-compliance/privacy-and-client-data.md).

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Index of analysis prompts (in their home files)

| Job | File |
|---|---|
| Build a duration table from history | [appointment-duration-estimation.md](appointment-duration-estimation.md) |
| Estimate one new dog's time | [appointment-duration-estimation.md](appointment-duration-estimation.md) |
| Rank standby clients for a gap | [waitlist-and-gap-filling.md](waitlist-and-gap-filling.md) |
| Daily assignment check; groomer-fit analysis | [groomer-dog-matching.md](groomer-dog-matching.md) |
| Size buffers; test overbooking | [overbooking-and-buffers.md](overbooking-and-buffers.md) |
| Capacity model and revenue per minute | [capacity-math.md](capacity-math.md) |

## 1. Set up a scheduling project once

Create a project in ChatGPT or Claude, or a skill in Gemini, and paste this as the instructions, then attach your duration table, skills matrix, price list and policies. Every later prompt gets shorter and more accurate.

```
You are the scheduling analyst for [SALON NAME], a [SALON / MOBILE /
HOME-BASED] dog grooming business in [CITY, STATE] with [N] groomers
and [N] bathers. Hours: [HOURS].
Attached: duration table, staff skills matrix, price list, booking
policies.
Rules for every answer:
- Use the attached tables; never invent a duration or price. If a case
  is not covered, say so and ask.
- When I give you data, calculate with code and show row counts.
- Hard limits: [WEIGHT CAP] lb online; cats only with [NAMES];
  reactive dogs only with [NAMES] and only when two staff are present.
- Plan days at [88]% of bookable minutes. Bookable minutes per
  groomer: [420].
- Be brief. Lead with the recommendation, then the reasons.
- A pet that is hurt or ill, or has a mat circling a leg, tail, ear or neck,
  sores, swelling, a bad smell or maggots: say VET FIRST and give no slot.
- New pets: no time until bites, health, age, vaccines and mats are
  answered. Regulars: ask about any health change or bite first.
- You suggest; a person decides. Never tell me something has been
  booked or sent.
```

## 2. Split a flat service menu into variants

```
My current service menu is below with prices. I groom mostly
[BREEDS / MIX]. Propose a booking-page menu of 8-12 service variants
split by size (S <20 lb, M 20-50, L 50-80, XL 80+) and coat class
(smooth, double, drop, curly, wire). For each: a clear name an owner
understands, 3-4 example breeds for the description, a placeholder
duration I will replace with my own data, a "starting at" price, and
which variants should be new-client-only request bookings. Also list
add-ons that should carry extra minutes. Keep names under 40
characters.
[PASTE MENU]
```

## 3. Write the intake questions

```
Write new-client online booking questions for a dog grooming
[SALON/VAN]. I need to learn: breed, weight, date of last professional
groom, coat condition, age and health issues, behavior with grooming
(including any bite history), and rabies vaccine expiry with upload.
Constraints: 8 questions maximum; multiple choice wherever possible;
friendly, non-judgmental wording (owners of matted dogs should not
feel shamed); 6th-grade reading level; each with a one-line "why we
ask". Above the questions, put: "If your pet is hurt or unwell, please call
your vet now, don't wait for us." In the coat question, ask about mats round
a leg, tail, ear or neck, sores, swelling, bad smell or maggots; any yes
means vet first, no time. Add a short photo request. Then give me the internal rule for
how each answer changes the booking (service variant, minutes, staff,
or call-before-confirm). A named person reads every new-client answer
before a time is confirmed.
```

## 4. Triage today's new-client requests

```
Below are today's new-client booking requests with their intake
answers. Using the duration table and rules in this project, for each
one give: recommended service variant, minutes, groomer, one of
[CONFIRM / CONFIRM WITH NOTE / CALL FIRST / DECLINE POLITELY], and a
one-line reason. Call first when: last groom over [12] weeks on a
coated breed, owner says matted or not sure, any bite history, any
health issue at any age, a puppy or senior, vaccines missing, expired
or not stated, any question left blank, or weight within 10 lb of our
cap. Mark VET FIRST, no booking, and list at the top, if the pet is hurt or ill
now, has a new lump or limp or is not eating, a mat circles a leg, tail, ear or
neck, or there are open sores, swelling, a bad smell or maggots. These
are suggestions: I read the answers and decide.
[PASTE REQUESTS, WITHOUT NAMES, PHONES, EMAILS OR ADDRESSES]
```

## 5. Booking-page policy text

```
Write the booking policy summary for my online booking page in under
120 words. Include: [DEPOSIT / CARD ON FILE] for new clients,
[24/48]-hour cancellation window and fee of [AMOUNT, at most 50% of the service;
first miss waived; never charged if the pet is ill or has died], late arrival
rule ([15] minutes), vaccine requirement, matting policy (extra time
and fee of $[X] per 15 minutes, or a comfort shave-down, either one only after the owner's written yes;
a mat round a leg, tail, ear or neck, or sore skin, sees a vet first),
pickup window and the "ready" text, and how to join the standby list.
Tone: warm, firm, plain. Then a 2-sentence version for the
confirmation text.
```

Policy wording, fees and deposits are covered in [deposit and policy automation](../no-show-prediction-and-prevention/deposit-and-policy-automation.md); check state rules on cancellation fees and card-on-file consent. Not legal advice.

## 6. Messages

Send texts only to clients who have agreed to receive them and include an opt-out; rules are in [TCPA and AI calls/texts](../../risks-and-compliance/tcpa-and-ai-calls-texts.md). The first three messages below offer a slot, so treat them as marketing: written marketing consent, no opt-out since, and 10 am to 7 pm Monday to Saturday, never on a legal holiday. When a client says yes, ask "any change in health, or any bite, since last time?" before you confirm.

**Standby invitation (at checkout or by text)**
```
[SALON]: want [PET] in sooner next time? Join our standby list and
we'll text you when a spot opens. Reply STANDBY to join and agree to
marketing texts from us - no obligation. Reply STOP to opt out.
```

**Gap offer, wave one**
```
Hi [OWNER], it's [SALON]. A spot just opened for [PET] [DAY] at [TIME]
with [GROOMER]. Want it? Reply with any change in health, or any bite, since last time. First reply that's clear to book gets it. If unwell, call your vet instead.
Reply STOP to opt out.
```

**Gap filled (to those who replied late)**
```
Thanks [OWNER], it's [SALON] - that spot was just taken. You're still on the list
for the next one. Want [PET]'s regular slot on [DATE]
meanwhile? Any change in health, or any bite, since last time? We'll confirm
once you reply. If unwell, call your vet instead. Reply STOP to opt out.
```

**New-client request received**
```
Thanks [OWNER]! We've got [PET]'s request for a [SERVICE]. We review
new pups personally and will confirm your time within [1 hour / by
end of day]. If you can, reply with a side-on photo of [PET]'s coat
today - it helps us book the right amount of time. If [PET] is hurt or
unwell, please call your vet now.
```

**Longer appointment needed (after reviewing intake)**
```
Hi [OWNER], thanks for the details on [PET]. Because it's been
[N] weeks since the last groom, we'd allow extra time so nobody is
rushed: [DAY] [TIME], about [DURATION]. Any bites, health problems, or mats
round a leg, tail, ear or neck you haven't told us about? We'll confirm once
you reply. If [PET] is hurt or unwell, please call your vet now. Estimated price $[LOW]-$[HIGH]
depending on coat condition; we'll confirm the price at drop-off before we start.
```

**Ready-for-pickup window**
```
[PET] is on the table for finishing touches and will be ready between
[TIME] and [TIME]. We'll text again the moment [HE/SHE]'s done.
```

**Size/weight over online limit**
```
[PET] sounds wonderful! Dogs over [WEIGHT] lb need a quick chat so we
can book the right groomer and time. Call or text us at [PHONE] and
we'll talk it through. If [PET] is hurt or unwell, please call your vet now,
don't wait for us.
```

## 7. Thursday soft-day review

```
Attached: next week's schedule (groomer, start, booked minutes,
service) and a list of clients overdue for rebooking (pet ID, size,
coat, usual minutes, usual groomer, days since last groom, usual
ticket, standby tag, marketing-text consent yes/no). I have already
removed opted-out clients, open complaints and pets that have died or moved. Bookable minutes per groomer per day: [420].
1. Show utilization per groomer per day; flag anything under 80%.
2. For each flagged day, list the gaps (start, minutes).
3. Match overdue clients to gaps: must fit the minutes and the
   groomer's skills. Rank by days overdue then ticket.
4. For matches with consent = yes, draft one text that asks "Any
   health change or bite since last time?" and offers that
   specific time at full price. Say nothing is booked until we've read
   the reply, and to call their vet instead if the pet is unwell. No discounts. Include [SALON] and
   "Reply STOP to opt out". List the consent = no matches for a call.
```

Read every draft, check again for a STOP, then send it yourself, 10 am to 7 pm Monday to Saturday, never on a legal holiday.

## 8. Monthly schedule health report

```
Attached: last month's appointments with booked minutes, actual
minutes where logged, groomer, service variant, price, status
(completed / cancelled / no-show), booking source and created time.
Report, with code:
- Dogs per groomer per day; utilization; revenue per paid hour
  (paid hours: [LIST])
- Share of days ending >20 min late, by groomer
- Cancellation gaps: count, minutes, share refilled, revenue recovered
- Online share of bookings; share created outside [OPEN HOURS]
- Booked vs actual minutes by service variant: which variants need
  their duration changed by 10+ minutes
- Revenue per booked minute by service variant and by groomer
Then give me the three changes most likely to add revenue next month,
each with an estimated dollar effect and the assumption behind it.
```

## Prompt habits that keep results honest

- Say "use code" and "show counts".
- Give thresholds in brackets and change them rather than letting the model choose.
- Ask for assumptions and for anything that looks wrong in the data.
- Ask for suggestions, never actions.
- Re-run the same prompt monthly so results are comparable.

## How a groomer makes money with this

- **Set up the project once** (prompt 1) and reuse it; five minutes a day of schedule review becomes realistic.
- **Use prompts 2 and 3 this week** to rebuild the menu and intake form — the two changes that stop wrong-length bookings.
- **Run prompt 4 daily** if you take more than a few new clients a week; each matted dog caught before it lands in a 60-minute slot saves an hour and a late afternoon.
- **Run prompt 7 every Thursday** to sell next week's soft spots at full price.
- **Run prompt 8 monthly** and act on its top three changes; that is your continuous-improvement loop.
