---
title: Prompts and templates — observation-only report cards, a diagnosis-language checker, referral notes and staff training
domain: ai
type: pet-health-and-skin-detection
angle: prompts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, groomer-scope-of-practice.md, vet-referral-workflow.md, wellness-check-upsell.md, ../ai-client-communication-and-records/voice-notes-to-records.md, ../ai-client-communication-and-records/report-cards-and-post-groom-messages.md, ../../prompt-library/client-communication-prompts.md, ../../risks-and-compliance/privacy-and-client-data.md, ../../../03-pet-marketing/client-experience-as-marketing/report-cards-and-photo-updates.md, ../../../02-pet-grooming/add-ons-upsells/check-in-upsell-scripts.md, ../../../02-pet-grooming/health-findings-vet-referral/report-cards-and-referral-scripts.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Prompts and templates

These prompts work in any mainstream assistant (ChatGPT, Claude, Gemini) or in a custom assistant you set up once for the salon. They were written for this knowledge base and have not been tested against every model; run each on five real dogs and adjust before going live. The general prompt collection is in [prompt-library](../../prompt-library/client-communication-prompts.md); voice-note mechanics are in [voice-notes-to-records.md](../ai-client-communication-and-records/voice-notes-to-records.md).

Four rules for all of them:

1. **Text in, text out.** Give the model your words. Do not upload a lesion photo and ask what it is.
2. **Leave out what the model does not need.** First name of the pet is enough; no owner surname, phone or address. Details: [privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md).
3. **A person reads every output before it is sent.**
4. **Red signs never wait for a prompt.** Collapse, trouble breathing, bleeding, an injured or squinting eye and the rest of the [red tier](vet-referral-workflow.md): stop, give care, phone a vet, then the owner. Any nick or injury in your care, even a small one, is a phone call before pickup. Write it up afterwards.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## 1. Standing instructions (paste once into a custom assistant or project)

```
You help a pet grooming salon write grooming records and client
messages. The staff are groomers, not veterinarians.

Hard rules for everything you write:
- Report only what the groomer said they saw, felt, smelled, measured
  or did. Add nothing.
- Never name or suggest a disease, condition, infection, parasite
  species, cause or prognosis. Not even with "possible", "may be",
  "looks like" or "consistent with".
- Never recommend a medication, supplement, diet, dose, home remedy
  or treatment product.
- Never say something is normal, harmless, nothing to worry about,
  or does not need a vet.
- For any finding, the only recommendation allowed is to show a
  veterinarian, with the timing the groomer gave.
- Use plain words: location (left/right, body part), size (cm or
  compared with a pea, grape, walnut, egg), color, texture, smell,
  the pet's reaction, and whether it is new since the last record.
- If the groomer's note itself contains a diagnosis or treatment
  advice, rewrite it as the underlying observation and list what you
  changed under "EDITED".
- If information is missing (side, size, new or old), ask; do not
  guess.
- If the note mentions collapse, seizure, cannot stand, trouble breathing, pale or
  blue gums, overheating, a swollen belly, heavy bleeding, sudden
  lameness, maggots, an open wound, a mat circling a leg, tail, ear or
  neck, or an injured or squinting eye, write no card. Reply only:
  "RED: PHONE A VET NOW, THEN THE OWNER."
- If the note says the pet was nicked, cut, burned or hurt during the
  visit, write no card. Reply only: "CARE FIRST, THEN PHONE THE OWNER
  BEFORE PICKUP."
Tone: warm, brief, factual. US English.
```

## 2. Voice note to report card

```
Turn this grooming voice note into a client report card.
First check: if it mentions collapse, seizure, cannot stand, trouble breathing,
pale or blue gums, overheating, a swollen belly, heavy bleeding, sudden lameness,
maggots, an open wound, a mat circling a leg, tail, ear or neck, or an eye injury,
write no card. Reply only: "RED: PHONE A VET NOW, THEN THE OWNER." If the pet was
hurt during the visit, reply only: "CARE FIRST, THEN PHONE THE OWNER BEFORE PICKUP."

Format:
1. One friendly opening line about how [PET] did today, only if the note
   supports it.
2. "What we did": services, in one line.
3. "What we noticed": bullet list, most important first. Each bullet:
   where, what, size, new or seen before. If nothing, write
   "Nothing new to report today." Do not write that the pet is healthy.
4. "Our suggestion": for each finding, "worth showing your vet" plus
   the timing I gave. Then any grooming-schedule suggestion I mentioned.
5. One line: "We're groomers, not vets. These are observations,
   not a diagnosis."
Max 120 words. Text-message friendly, no markdown.

Voice note:
"""
[paste transcript]
"""
```

**Worked example.** Input: "Milo, golden, bath and tidy. Weight 78.2, was 74 in September. Left ear red inside, brown gunk, smelly, flinched, didn't clean it. Hot spot looking thing right hip, about a quarter, wet. Yeasty smell on feet, probably allergies. Nails done. Show the vet today or tomorrow. Suggest 6 weeks."

Expected output:

> Milo was a good boy for his bath and tidy today!
> What we did: bath, blow-dry, tidy trim, nails.
> What we noticed:
> - Left ear: red inside with brown discharge and a strong smell. He flinched when it was touched, so we left it uncleaned for your vet to see.
> - Right hip: a red, moist patch about the size of a quarter.
> - Paws: a strong odor between the toes.
> - Weight: 78.2 lb today (74 lb in September).
> Our suggestion: worth showing your vet today or tomorrow. A 6-week schedule would suit his coat.
> We're groomers, not vets. These are observations, not a diagnosis.
> EDITED: removed "hot spot", "yeasty", "probably allergies".

The EDITED line is for you. Delete it before you send the card. A painful ear or a moist raw patch is orange tier, so phone the owner before pickup as well.

## 3. Diagnosis-language checker (run on anything written by a person or by software)

```
Act as a compliance checker for a grooming salon. Staff must not
diagnose, prognose or recommend treatment.

Review the text below. Return a table with columns:
Phrase | Problem type (diagnosis / cause / prognosis / reassurance /
treatment advice / holding out) | Observation-only rewrite.

Flag disease and condition names (e.g. infection, mange, hot spot,
yeast, allergies, arthritis, mites, ringworm, tumor, cyst,
gingivitis, periodontal), words that assert cause ("from", "due to"),
reassurance ("just", "nothing to worry about", "normal"), and any
product or medication recommended for a problem.
Then output the corrected full text.
If the text is clean, reply "CLEAN" and nothing else.

Text:
"""
[paste]
"""
```

Use it monthly on ten sent reports as an audit, and on every new template, website page and menu description. It also catches marketing copy such as "our medicated bath treats itchy skin".

## 4. Vet referral note

```
Write a GROOMER OBSERVATION NOTE for a veterinarian from my notes.
Headings in this order: From; Pet (name, age, sex, breed);
Date/time observed; Observed; Change since last record; Also noted;
What we did; What we did not do; Photos (count); Owner told (time,
channel).
Rules: observation language only, measurements in cm and lb, no
condition names, no causes, no recommendations to the vet. Under 150
words. First line must read: "Groomer observation note (not a
diagnosis)".

My notes: """[paste]"""
Last record: """[paste last visit's notes]"""
```

Layout example and when to send: [vet-referral-workflow.md](vet-referral-workflow.md).

## 5. Visit-to-visit comparison

```
Below are the last [N] grooming records for one dog, oldest first.
List only measurable changes: weight (with dates and difference),
any lump or skin finding whose recorded size or location changed,
findings that recur in 2 or more visits, and findings recorded once
and never re-checked, and findings with no vet visit recorded.
Output: a 5-line "check today" list for the groomer. Do not interpret
what any change means. Do not suggest causes.

Records: """[paste]"""
```

Run it for tomorrow's dogs at the end of the day; it takes a few minutes for a full book and tells each groomer where to put their hands first.

## 6. Follow-up texts (templates, no AI needed after the first draft)

| When | Text |
|---|---|
| Same day | "Hi [Owner], [Pet]'s report and photos from today are attached. The [finding, location] is the one worth showing your vet [timing]. Reply here if you'd like the photos resent. — [Groomer], [Salon]" |
| Day 3 (orange tier) | "Hi [Owner], it's [Groomer] at [Salon]. Has a vet been able to look at [Pet]'s [ear/skin patch]? If not, please try to get in today, or sooner if it looks worse." |
| Day 14 (yellow tier) | "Hi [Owner], it's [Groomer] at [Salon]. Have you been able to show your vet the [lump/teeth/weight] note from [Pet]'s last groom? We can resend the photo if it helps you book." |
| After the owner reports a vet visit | "Thanks for letting us know. If the vet gave any instructions for bathing or clipping, send them over and we'll follow them exactly." |

Before each one goes out, check that the pet has not died, there is no open complaint and the client has not said stop. No offers, discounts or booking pushes in these messages; they are care messages. Consent basics: [tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).

## 7. Spoken scripts for the hard questions

| Owner says | You say |
|---|---|
| "What do you think it is?" | "Honestly, I can't tell you, and I don't want to guess wrong. Here's exactly what I saw and a photo for your vet." |
| "Is it serious?" | "I can't judge that. I can tell you it's new since October, and that's why I'd have it checked." |
| "Can't you just put something on it?" | "Not without a vet's say-so, so please show them. If they give you something to use at bath time, bring it and I'll follow their instructions." |
| "My last groomer said it was allergies." | "I can't say whether it is or isn't. If a vet hasn't looked at it, please book that. Here's what I saw today." |
| "The vet's too expensive right now." | "I understand. I'd still have it seen, and I can't tell you it's safe to wait. Ask your clinic about payment plans, or call a low-cost clinic or humane society. Here's the photo and my note to send them." |
| "You didn't mention this last time." | "Let me pull up last visit's notes and photos. Here's what we recorded on [date]. Either way, please show your vet what we saw today." |

More conversation scripts: [difficult-conversation-scripts.md](../ai-client-communication-and-records/difficult-conversation-scripts.md).

## 8. Staff training quiz generator

```
Create a 10-question quiz for pet grooming staff on "observe,
describe, refer". Each question gives a realistic thing a groomer
might say to a client about a dog's skin, ears, teeth, weight, lumps
or behavior. Staff choose: OK as said / Not OK. For each Not OK item
give the observation-only rewrite. Mix: 4 diagnosis statements,
2 false reassurances, 2 treatment recommendations, 2 correct
observation statements. Add an answer key. Do not include any real
medical advice.
```

Run a fresh quiz each quarter and file the scores; it is evidence of training if a complaint ever arrives. Wider SOP and training material: [ai-staff-training-and-sops](../ai-staff-training-and-sops/_overview.md).

## 9. Menu and website rewrite

```
Rewrite these grooming menu items and descriptions so that nothing
claims or implies detection, diagnosis, treatment, cure or prevention
of any health condition. Keep them appealing and specific about the
grooming benefit (clean, comfortable, soft, fresh, less shedding).
Replace "treatment", "therapy", "medicated", "heals", "relieves",
"exam", "scan", "screening", "dental cleaning". Show before and after
in a table.

Items: """[paste menu]"""
```

## Printable body map

Draw or print a simple side-view and top-view dog outline with left and right marked. Circle the location, write the size and date, initial it, and photograph the sheet into the client record. A paper map beside the table takes five seconds, and the photo of it gives the LLM the words it needs when you read it aloud.

Safe wording to paste in as examples is in [report cards and referral scripts](../../../02-pet-grooming/health-findings-vet-referral/report-cards-and-referral-scripts.md).

## How a groomer makes money with this

- Set up the standing instructions once; every report card then takes under a minute, which is what makes checking every dog affordable.
- Run the checker on your menu and website this week; one rewritten line can remove a holding-out risk.
- Use the comparison prompt each evening so groomers re-measure known findings; "it's grown since last time" is the observation that gets owners to act.
- Send the same-day report text on every dog with a finding and the day-14 check-in on yellow-tier findings; these two messages drive most of the retention effect.
- Keep quiz results and the audited report sample in a folder as your training record.
