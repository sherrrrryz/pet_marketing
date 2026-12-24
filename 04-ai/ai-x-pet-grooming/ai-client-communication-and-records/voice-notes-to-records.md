---
title: Voice notes to grooming records — dictate at the table, file a structured note
domain: ai
type: ai-client-communication-and-records
angle: voice-notes-to-records
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, fundamentals.md, report-cards-and-post-groom-messages.md, tools-and-vendors.md, ../grooming-software-ai-features/vendor-by-vendor-feature-matrix.md, ../ai-booking-and-scheduling/appointment-duration-estimation.md, ../../risks-and-compliance/call-recording-consent.md, ../../../02-pet-grooming/safety-animal-handling/incident-response-protocol.md, ../../../02-pet-grooming/insurance-liability/claims-scenarios.md, ../../../05-lead-conversion/pet-industry-specifics/solo-groomer-hands-busy-problem/_overview.md, ../../../02-pet-grooming/health-findings-vet-referral/common-findings-checklist.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Voice notes to grooming records

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The problem this solves

Hands are wet, the next dog is waiting, and the note gets written at 6 pm from memory or not at all. Speaking is three to four times faster than thumb-typing (unsourced estimate), and an AI assistant can sort rambling speech into fields.

No grooming platform checked in Dec 2026 ships voice-to-groom-note at the table; see the [feature matrix](../grooming-software-ai-features/vendor-by-vendor-feature-matrix.md). Veterinary practices have dedicated AI scribes, and their vendors claim 6-8 minutes saved per appointment ([VetScribe CEO on a podcast](https://www.buzzsprout.com/2258679/episodes/17096035-ai-skribing-reclaiming-time-in-veterinary-practice)) or about 70 minutes per doctor per day ([Scribenote case study](https://scribenote.com/blog/how-scribenote-helped-a-300-clinic-vet-group-save-75000-hours)). Those are vendor numbers for a much longer record than a groom note. Expect 2-4 minutes saved per dog, not 7 (unsourced estimate).

## The seven-field groom note

| Field | What goes in | Example |
|---|---|---|
| 1. Style | Blade or guard by body area, head, ears, tail, feet | "5F body, 3/4 in. legs scissored, teddy head, tail full" |
| 2. Coat condition on arrival | Clean / tangled / matted and where; scale 0-3 | "Matting 2/3: behind ears, armpits, collar line" |
| 3. Skin and body observations | What was seen, where, no diagnosis | "Redness right armpit, approx. coin size. Lump left flank, pea size, owner aware" |
| 4. Behavior and handling | What stressed the dog, what worked | "Pulls back feet for nails. Calm with happy hoodie for dryer" |
| 5. Services and add-ons done | Including anything declined | "Dremel, ear clean, blueberry facial. Teeth declined" |
| 6. Time and price | Actual minutes, any extra charge and why | "2 h 20 (booked 1 h 45). +$20 dematting, owner agreed by text" |
| 7. Next time | Interval, changes, things to quote | "5 weeks. Book 2 h. Offer de-shed" |

Field 6 is the one most notes skip and the one that fixes scheduling: three notes showing 2 h 20 for a dog booked at 1 h 45 tell you to change the slot length or the price. See [appointment duration estimation](../ai-booking-and-scheduling/appointment-duration-estimation.md).

## Three setups, cheapest first

**A. Phone keyboard microphone into the notes field (free).** Open the pet's note in your grooming app, tap the microphone on the keyboard, speak. No AI cleanup. Works if you speak in the field order above. Good enough for many solo groomers.

**B. Voice into an AI assistant, paste the result ($0-$20/month).** Open the ChatGPT, Claude or Gemini app, use its voice input, speak freely, and let the saved prompt below structure it. Copy the note into the pet record and the draft message into your texting screen. This is the recommended setup.

**C. Record now, process later.** Use the phone's voice memo app per dog ("Murphy, Tuesday"). At lunch or closing, upload or transcribe the memos in one batch. A cut, injury or unwell pet never waits for the batch: vet if needed, then phone the owner, now. Best for a busy salon floor where stopping to look at a screen is not realistic.

A dedicated dictation app (about $8-$15 a month; prices in [tools-and-vendors.md](tools-and-vendors.md)) is mainly a desktop tool. It helps a front-desk person; it adds little at the table.

## Making dictation work in a loud salon

Speech recognition degrades with noise, and the type of noise matters. One research paper found the Whisper model robust to many background sounds but saw error rates rise by more than half with machine-like noise such as washing machines ([Gong et al., Interspeech 2023](https://sls.csail.mit.edu/archives/root/publications/2023/YuanGong_Interspeech2023.pdf)). A high-velocity dryer is that kind of noise.

- Dictate with dryers off, or step to the doorway between dogs. Never leave a pet alone on the table, in the tub or under a dryer to do it. Thirty seconds between dogs.
- Hold the phone 4-6 inches from your mouth, or use a single earbud with a microphone.
- Say the pet's name and breed first. If the transcript is filed against the wrong dog, everything after it is wrong.
- Say blade numbers as "number five F", "guard three quarter inch". Then check them: a 5 heard as a 7 halves the coat length at the next groom.
- Give the assistant your vocabulary once (see prompt): happy hoodie, sanitary, teddy head, pelted, CC, dremel, 10 blade, 7F, comb attachments by letter.
- Mobile vans: carry the dog back first, then dictate in the quiet van. Never switch off the generator or air conditioning with a pet inside.

## The prompt (save it as a project or custom instruction)

```
You turn a dog groomer's spoken notes into a record. I will paste or dictate
rough notes for one pet.

Rules:
- If I mention a cut, injury, collapse or unwell pet, first write "CALL NOW:
  vet if needed, then the owner".
- Use ONLY what I said. If a field was not mentioned, write "not noted".
  Never guess a blade length, a service, or a behavior.
- Blade and guard numbers: repeat them exactly. If a number is unclear or
  unusual (e.g. a 10 blade on a full body with no matting mentioned), add
  "CHECK:" and the reason.
- Skin, ears, eyes, teeth, lumps: describe what was seen and where. Never
  name a condition or a cause. No "infection", "allergy", "tumor".
- Vocabulary: happy hoodie, sanitary trim, teddy head, pelted, dremel,
  de-shed, CC = conditioning. Blades 3F 4F 5F 7F 10 15 30. Guards by inch.

Output exactly:
PET: name, breed
STYLE:
COAT ON ARRIVAL: (0 none / 1 light tangles / 2 matted areas / 3 pelted) + where
OBSERVATIONS:
BEHAVIOR:
SERVICES DONE / DECLINED:
TIME AND PRICE:
NEXT TIME:
FLAGS: anything the owner must be told today, or "none"
```

Follow it with the message prompt in [report-cards-and-post-groom-messages.md](report-cards-and-post-groom-messages.md) if you want the owner text in the same step.

## Incident notes are different

When a dog is nicked, bitten, overheated, escapes or bites someone, the note is no longer a convenience. Care for the animal and call a vet first, then tell the owner. If a person is bitten, wash the wound with soap and running water for at least 15 minutes, see a doctor the same day, and ask the health authority about reporting before the dog goes home. Write the note the same day, in facts, and do not let an AI smooth it.

Dictate these and have the assistant only arrange them, with the instruction "do not add, soften or interpret":

1. Date, time, client ID, staff initials (add names in your own system, not in the AI tool)
2. What happened, in order, in plain words
3. Where on the body, size, photo taken (yes/no)
4. What was done immediately (pressure, styptic, vet called)
5. When and how the owner was told, and what they said
6. Vet visit: where and when. Call your insurer before you promise to pay

These cover most of what Colorado requires in a licensed groomer's incident file, which also asks for breed, age and the owner's contact details, plus written notice to the state within 72 hours of a death or escape ([8 CCR 1202-15 part 19](https://www.law.cornell.edu/regulations/colorado/8-CCR-1202-15-pt-19)), and an insurer will want much the same. Process in [incident response protocol](../../../02-pet-grooming/safety-animal-handling/incident-response-protocol.md); claims in [claims scenarios](../../../02-pet-grooming/insurance-liability/claims-scenarios.md).

Keep the original voice memo or raw transcript with the cleaned note. If the cleaned version is ever questioned, the raw one shows nothing was added.

## Recording conversations with owners

Dictating your own observations needs no consent. Recording the drop-off conversation with the owner does in states that require all parties to agree (California, Florida, Illinois, Washington and others; list from model knowledge, confirm in the linked file). Do not record owners without telling them. Two lines only here; the state list is in [call-recording-consent.md](../../risks-and-compliance/call-recording-consent.md).

A simpler habit: after the owner leaves, dictate "Owner asked for: short but fluffy, face round, keep the ears long. Agreed shorter if matted. Agreed +$20 dematting." Text it to the owner and wait for a written yes before you clip short or charge extra; no reply is not a yes. A trade column traces length disputes to owners not knowing what an inch of coat looks like ([Groomer to Groomer](https://digital.groomertogroomer.com/issue/june-2023/common-client-miscommunications/)).

## Worked example: time and money

Assumptions: solo mobile groomer, 6 dogs a day, $110 a groom, 5 days a week. Today she types notes and texts in the van, about 4 minutes a dog (unsourced estimate).

| | Typing | Dictate + prompt |
|---|---|---|
| Minutes per dog | 4 | 1.25 |
| Minutes per day | 24 | 7.5 |
| Saved per week | | about 82 minutes |

Eighty-two minutes a week does not automatically become revenue. It becomes one extra groom a week only if the route has room and the demand exists: 1 x $110 x 48 weeks = $5,280 a year of revenue, about $4,500 after fuel, wear, supplies and card fees. More realistically it becomes notes that actually get written and a day that ends 15 minutes earlier. Count the money only if you add the slot.

Dictate against the [common findings checklist](../../../02-pet-grooming/health-findings-vet-referral/common-findings-checklist.md) so nothing is skipped.

## How a groomer makes money with this

- Start tomorrow with setup A or B on every dog. Speak in the seven-field order.
- Record actual minutes in every note for four weeks, then re-time or re-price any breed-and-size combination that runs over by 15 minutes or more. At $80 an hour of table time, a dog that runs 20 minutes over every 6 weeks uses about $230 a year of table time (cash only if you could have filled it).
- Dictate what the owner asked for right after drop-off. It is your record if the owner later disputes the length.
- Write incident notes the same day, facts only, and keep the raw memo.
- Use the "NEXT TIME" field to set the rebook interval in the report card. That is where the note turns into a booking.
