---
title: Prompts, photo-request scripts and record templates for photo-based assessment
domain: ai
type: computer-vision-coat-breed-style
angle: prompts-and-templates
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [_overview.md, playbook.md, coat-and-matting-assessment.md, style-preview-and-consultation.md, before-after-automation.md, ../../prompt-library/_overview.md, ../ai-client-communication-and-records/_overview.md, ../../../05-lead-conversion/pet-industry-specifics/photo-based-quoting/photo-request-scripts.md, ../../../05-lead-conversion/pet-industry-specifics/grooming-intake-before-quoting/form-templates.md, ../../../02-pet-grooming/pricing/quoting-scripts-and-estimates.md]
sourcing: model-knowledge
last_updated: 2026-12-24
---

# Prompts, photo-request scripts and record templates

Copy-paste material for the workflows in this folder. The prompts work in any general assistant that accepts photos (ChatGPT, Gemini, Claude). They are written from model knowledge and shop practice, not from a tested benchmark; run each on five of your own dogs and adjust. The master prompt collection is in [prompt-library](../../prompt-library/_overview.md); client-facing quote wording is in [photo-request-scripts](../../../05-lead-conversion/pet-industry-specifics/photo-based-quoting/photo-request-scripts.md).

Three rules built into every prompt below:

1. The model describes only what is visible and says "cannot tell" otherwise.
2. The model never gives a price, a diagnosis or a final decision.
3. A person reads the output before anything reaches a client.

Before uploading: crop out people's faces, house numbers and licence plates. Do not paste the client's name or phone number, and turn off model training in the assistant's settings.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## 1. Photo request to the owner

**Text or DM, new client:**

> Hi, it's [your name] at [business name]. Thanks for reaching out about [dog's name]! If [dog's name] is hurt or unwell, please call your vet now, don't wait for us. If not, to give you an accurate price range and book the right amount of time, could you send 4 quick photos in daylight?
> 1. Whole dog from the side, standing
> 2. Face from the front
> 3. Behind one ear, with your fingers parting the hair so I can see the skin
> 4. Armpit or inner back leg, parted the same way
> Also: weight, age, when the last professional groom was, any health problems or bites, and whether vaccines are up to date. We keep the photos in [dog's name]'s record to plan the groom, and never post them without asking.

**Booking form field text:**

> Upload a current side-on photo of your dog standing (required). For curly, wavy or long coats, add a close-up behind the ear with the hair parted to the skin. This lets us quote a range and reserve enough time. Final price is confirmed at check-in.

**When the photo is unusable:**

> Thank you! That one is a little dark for me to see the coat. Could you retake it by a window, from the side, at [dog's name]'s height?

## 2. Setup block: teach the assistant your shop

Paste once at the start of a chat, or save as custom instructions or a project.

```
You are a photo-intake assistant for a dog grooming business. You help staff
read owner-submitted photos. You do not talk to clients.

OUR SIZE BANDS: XS under 12 lb; S 12-25; M 26-45; L 46-70; XL 71+.
OUR COAT TYPES: smooth; short double; long double; silky drop; curly-wool;
wavy-fleece; wire; combination.
OUR COAT CONDITION SCALE:
0 Maintained - comb would pass to skin.
1 Tangled - small knots in friction areas.
2 Moderate matting - mats in several areas, skin still reachable.
3 Heavy matting - large connected mats, style options gone.
4 Pelted - coat would come off in a sheet.

RULES:
- Describe only what is visible in the photos. If something is not visible,
  write "cannot tell from these photos".
- Do not assume matting because of breed. Judge the picture.
- Never state a price, a medical condition, or a breed as fact.
- Do not comment on skin, health, pain or behavior at all. The groomer
  checks those in person. One exception: if a photo may show blood, a wound, sores,
  swelling, maggots, a hurt eye, or a mat circling a leg, tail, ear or neck, write only "PERSON: LOOK AT THIS PHOTO NOW".
- Give a confidence level (low / medium / high) for each item.
- End with the one extra photo or question that would help most.
```

Replace the bands and coat types with your own. If you use this step, say so on the intake form: "We may use AI software to help sort photos. A groomer reviews every one."

## 3. Coat and size intake prompt

```
Photos attached: [list, e.g. side view, face, behind ear parted, armpit parted].
Owner says: breed/mix = [ ], weight = [ ] lb, age = [ ], last pro groom = [ ],
requested style = [ ].

If a photo may show blood, a wound, sores, swelling, maggots, a hurt eye, or a mat circling
a leg, tail, ear or neck, write only "PERSON: LOOK AT THIS PHOTO NOW". Otherwise:

Return a table with these rows: coat type; coat length now (short / medium /
long, and roughly inches if you can tell); provisional condition score 0-4;
areas where clumping or matting is visible; areas not visible; does the
owner's stated breed and weight look consistent with the photos (yes / no /
cannot tell); size band from stated weight.

Then one line: SCHEDULING FLAG = standard / book extra time / groomer must
review before quoting.
Then: the single most useful extra photo or question.
```

How to use the output: paste the table into the pet record's notes, change anything you disagree with, and quote a range from your own price matrix.

## 4. Breed-uncertain prompt

```
The owner did not give a breed (or wrote "mix"). From the attached photo,
list up to three breeds or mixes this dog most resembles, with a confidence
level for each. Then tell me what matters for grooming regardless of breed:
coat type, likely shedding or non-shedding, likely maintenance interval.
Remind me that visual breed guesses for mixed dogs are unreliable.
```

## 5. Photo quality check, batch

```
Attached are today's before/after pairs, named [dogname]_before and
[dogname]_after. For each pair return one table row: dog name; before usable
(Y/N); after usable (Y/N); angles match (Y/N); whole dog in frame (Y/N);
in focus (Y/N); any person, other pet, or mess visible in background
(describe); recommended for social (Y/N) with a five-word reason.
If you are not sure about a person being visible, say "check manually".
```

A person still confirms the consent status and the "no people" check for any photo that will be posted.

## 6. Style preview edit prompts

Generate only after the hands-on assessment. Fill in what you will actually do.

```
Edit this photo. Keep the same dog, same pose, same background, same
lighting. Change only the haircut:
- Body and legs: clipped to about [length].
- Head: [round, about 1 inch / short and clean / natural].
- Ears: [left long / trimmed to leather / shaved].
- Tail: [natural / trimmed / plume].
- Feet: [round / clean poodle feet].
Do not change coat colour, eye size, body shape, or expression. Do not make
any hair longer than it is in the original photo.
```

Variant for the "reset today, goal later" pair:

```
Make two versions of this photo of the same dog. Version A: a short
all-over clip, about a quarter inch, face clean. Version B: the same dog
about 12 weeks later with about one inch of even coat and a round face.
Label them A and B. Keep everything else unchanged.
```

Spoken disclaimer to pair with any preview:

> This is a computer sketch so we are sure we mean the same thing. Real hair will not match it exactly, and if I find mats under the surface I may need to go shorter there. I will ask you first.

## 7. Grooming brief by body area (the written agreement)

Save as a note template in the pet record.

```
STYLE BRIEF - [dog] - [date]
Coat score at check-in (0-4): __   Comb test done with owner: Y / N
Body: ________ (blade/guard)        Legs: ________
Head/face: ________                 Ears: ________
Feet: ________   Tail: ________     Sanitary: ________
Owner approved by: text / signature / verbal    Preview shown: Y / N
If matting is found, ask owner and wait for a yes: explained Y / N
Reference photo saved: Y / N
```

Confirmation text:

> Confirming for [dog] today: [body length], [head], [ears], [tail]. If I find matting under the surface I may need to go shorter in those spots. I will message you and wait for your OK before I do. Reply YES to confirm.

## 8. Report-card note and caption from a before / after pair

Post the caption and photos only after the owner's written yes.

```
Attached: before and after photos of one dog. Facts (use only these, do not
add services or health comments):
- Services: [bath, full haircut, nails, ears]
- Coat found: [e.g. score 2, mats behind ears and armpits, brushed out]
- Behaviour: [e.g. nervous for dryer, great for scissoring]
- Recommendation: [e.g. bath and brush in 4 weeks, full groom in 8]

Write: (1) a warm two-sentence report-card note to the owner, plain words,
no exclamation marks beyond one; (2) an Instagram caption under 40 words
without the owner's name; (3) alt text under 20 words describing both photos.
If the facts or photos suggest a cut, sore or injury, write nothing: tell me to
phone the owner now, vet first if needed.
```

## 9. Matting pre-warning message

Do not send this if a mat circles a leg, tail, ear or neck, or there are open sores, swelling, a bad smell or maggots. Phone and send the owner to a vet first.

> Hi, it's [your name] at [business name]. Thanks for the photos of [dog]. From what I can see, the coat looks tangled to matted behind the ears and under the legs. If any mat goes right around a leg, the tail, an ear or the neck, or you see sores, swelling, maggots or a bad smell, please see your vet first and let me know. If not, the groom would be in the range of $[low]-$[high], which includes a de-matting or short-reset fee if needed. I will comb through with you at drop-off and confirm the exact price before I start. If the mats are tight to the skin, the kindest option is a short clip, and I can show you what that will look like. I won't clip or add a charge until you say yes.

## 10. Accuracy log columns (spreadsheet)

| Date | Dog | Photo score (staff) | Photo score (AI) | Table score | Quoted range | Final price | Minutes booked | Minutes actual | Notes |
|---|---|---|---|---|---|---|---|---|---|

Monthly review prompt:

```
Attached is our photo-intake log as a CSV (dog names and staff initials
only, no client details). Tell me: how often the photo
score matched the table score; how often photos under-called by one or more
points; which coat types and which staff member's reads were off most;
average minutes over or under booking by table score. Show the calculations.
```

Check the arithmetic yourself on a few rows; assistants can make spreadsheet mistakes. Guidance on that risk: [hallucination-and-brand-risk](../../risks-and-compliance/hallucination-and-brand-risk.md).

## How a groomer makes money with this

- **Send script 1 to every new-client inquiry today.** It costs nothing and it is the step every other gain depends on.
- **Save prompt 2 as a custom instruction** so any staff member gets the same structured read in 20 seconds.
- **Use template 7 on every long-coat first visit** and send the confirmation text. One prevented re-do covers a month of an assistant subscription.
- **Send message 9 whenever the photo score is 2 or higher.** A fee that was announced in writing is a fee that gets paid.
- **Fill the log in template 10 for 30 days**, then run the review prompt. Adjust time blocks and fee tiers from your own numbers, not from the estimates in this folder.
