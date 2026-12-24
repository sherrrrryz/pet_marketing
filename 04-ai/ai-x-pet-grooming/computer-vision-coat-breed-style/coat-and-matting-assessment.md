---
title: Coat condition and matting assessment from photos, with and without AI
domain: ai
type: computer-vision-coat-breed-style
angle: coat-and-matting-assessment
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [_overview.md, what-is-real-vs-hype.md, playbook.md, prompts-and-templates.md, ../ai-dynamic-pricing-and-quoting/_overview.md, ../pet-health-and-skin-detection/_overview.md, ../../../05-lead-conversion/pet-industry-specifics/photo-based-quoting/_overview.md, ../../../02-pet-grooming/pricing/surcharges-and-fees.md, ../../../02-pet-grooming/insurance-liability/waivers-what-they-do-and-dont.md, ../../../02-pet-grooming/capacity-scheduling/_overview.md, ../../../02-pet-grooming/breed-coat-knowledge/matting-science-and-dematting-policy.md, ../../../02-pet-grooming/client-policies-forms/matted-pet-release.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Coat condition and matting assessment from photos

The money problem this solves: a dog booked as a 90-minute, $85 groom arrives pelted, takes 2.5 hours, and the owner disputes the matting fee because nobody warned them. A photo read before the appointment fixes two things: the time block and the price expectation. AI can help read the photo. It cannot replace the comb.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What a photo can and cannot tell you

| Visible in a good photo | Not visible in any photo |
|---|---|
| Coat length (roughly, against the dog's body) | Mats at the skin under a brushed top layer |
| Coat type: curly, wavy, straight, double, wire | Mat tightness (can a comb get under it?) |
| Obvious clumping, cording, felted patches on the outside | Armpits, groin, behind ears, under collar or harness unless photographed |
| Staining, debris, burrs, visible parting or lack of it | Skin condition under the coat, hot spots, fleas |
| Overgrown face, feet and sanitary area | Temperament on the table, which drives time as much as coat |
| Shave lines from a recent clip | Wet-coat behaviour (how the coat tightens after a bath) |

The right-hand column is why no tool, human or AI, should issue a final price from a picture. For the lead-conversion side of photo quoting (scripts, disclaimers, reply times), see [photo-based-quoting](../../../05-lead-conversion/pet-industry-specifics/photo-based-quoting/_overview.md). This file covers the assessment itself.

## The four photos that make assessment possible

Ask for these, in this order. One photo gets you perhaps half the information of four (unsourced estimate).

1. **Side-on, standing, whole dog**, taken at the dog's height in daylight.
2. **Face, straight on.**
3. **Behind one ear, with the owner's fingers parting the hair to the skin.** This is the single most useful matting photo.
4. **Armpit or inner back leg, parted to the skin.**

Owner-friendly wording for the request is in [prompts-and-templates.md](prompts-and-templates.md). Some groomers already ask for a side-profile shot on intake forms ([guide by Sagnik Bhattacharya](https://sagnikbhattacharya.com/blog/dog-groomers-ai-pet-details-booking)); the parted-to-skin shots are the upgrade.

## A coat condition scale to use for every dog

Software and AI only help if every person in the shop uses the same labels. Use this five-step scale (a common-sense shop scale, not an industry standard; adjust to your own fee table).

| Score | Name | What you see / feel | Time effect | Price effect |
|---|---|---|---|---|
| 0 | Maintained | Comb passes to skin everywhere | None | Base price |
| 1 | Tangled | Small knots in friction spots, comb catches | +10-15 min | Base, or small brush-out fee |
| 2 | Moderate matting | Mats in several areas, comb will not pass, skin still reachable | +20-40 min | De-matting fee, or a shorter cut than requested once the owner has said yes in writing |
| 3 | Heavy matting | Large connected mats, style choice is gone | +30-60 min | Matted shave-down fee, signed release |
| 4 | Pelted | Coat comes off in one sheet | +45-90 min, slow and careful | Top fee tier, release, condition photos before and after |

At any score, clip short or charge extra only after the owner's clear yes. Vet first, no clipping, if a mat circles a leg, tail, ear or neck, or there are open sores, swelling, a bad smell or maggots.

Time add-ons are unsourced estimates from typical shop practice; time your own. Published fee examples vary widely: one US price guide puts de-matting at around $100 for a heavily matted dog ([Bark.com guide](https://www.bark.com/en/us/pet-grooming/dog-grooming-price-guide-us)). Set your own fee table in [surcharges-and-fees](../../../02-pet-grooming/pricing/surcharges-and-fees.md).

From a photo you can usually separate scores 0-1 from 3-4. The middle (1 versus 2, 2 versus 3) is where photos mislead, which is why the pre-quote is a range.

## Where AI fits: second reader, not judge

**What exists.** No purpose-built, validated matting detector for salons turned up in searches (Dec 2026). The closest off-the-shelf item is Nyckel's pretrained "dog coat condition" classifier, which sorts an image into one of 10 categories and names salon intake as a use case ([Nyckel](https://edge.nyckel.com/pretrained-classifiers/dog-coat-condition/)). It publishes no matting accuracy that I could find, and it is a developer tool with an API, not an app a groomer installs. Nyckel's paid plans are reported at $50 to $149 a month by different directories ([Nyckel pricing page](https://www.nyckel.com/pricing); figures conflict, unverified, check vendor site). Not worth it for a single shop.

**What works in practice.** A general chatbot with photo upload (ChatGPT, Gemini, Claude) will describe what is visible and map it to your scale if you give it the scale. Used that way it does three jobs:

- **Triage at volume.** A front desk handling 30 new-client photos a week can have the model pre-sort into "looks maintained", "possible matting, ask for parted photo" and "likely shave-down conversation".
- **A consistent written note.** The model writes the same kind of note every time, which a hurried receptionist does not.
- **A prompt for the missing photo.** The model is good at saying "I cannot see the skin behind the ears; ask for a parted photo."

**What it gets wrong.**

- It over-calls matting on doodles and poodles because fluffy curly coats look clumped, and models lean on what is typical rather than what is shown ([arXiv 2603.27982](https://arxiv.org/html/2603.27982v1)).
- It under-calls on dogs brushed on top only. So does a human looking at the same photo.
- Black, very white, wet or backlit dogs lose all texture in a phone photo.
- It will sometimes describe things that are not in the picture. Ask it to quote only what it can see and to say "cannot tell" (prompt in [prompts-and-templates.md](prompts-and-templates.md)).

I found no published study measuring any AI model's accuracy at grading matting from owner photos. Anyone quoting a percentage is guessing or selling.

## The workflow

1. **Photo arrives** with the booking request (form, text or DM).
2. **AI first pass** (optional, 20 seconds): paste the photos and the scale; get a provisional score, confidence, and what is missing.
3. **Human confirms** in under a minute. A groomer, not only the front desk, reviews anything scored 2 or higher.
4. **Pre-quote as a range** and state the rule: "Final price is confirmed at check-in when we comb the coat."
5. **Book the time block for the upper end** when the score is 2+.
6. **Check-in comb test** with the owner watching: behind ears, armpits, collar line, tail base. Take the "before" condition photos now (see [before-after-automation.md](before-after-automation.md)).
7. **Record the table score** next to the photo score. This is your accuracy log.

## Worked example: 3-groomer salon

Assumptions: $35,000 a month, about 460 grooms at a $76 average ticket, 12% of dogs arrive at score 2 or higher (unsourced estimate; doodle-heavy shops run higher).

- 460 x 12% = 55 matted dogs a month.
- Today the shop collects a matting fee on half of them, averaging $20, because the rest were not warned and the groomer avoids the argument: 27 x $20 = $540.
- With photo pre-screening, the owner is told the range before booking. Collection rises to 85% and the average fee to $25 because the fee table is applied consistently: 47 x $25 = $1,175.
- Added fee revenue: about **$635 a month, $7,600 a year**. If your groomers take 50% of fees, the shop keeps about half, $3,800.
- Scheduling gain: if correct time blocks prevent two overrun days a month that each push one dog to another day or into unpaid overtime, that is another 2 x $76 = $152 a month of revenue protected, about $65 kept.

The AI part of this is small. The photo requirement and the pre-warning do most of the work. AI saves the front desk roughly 1-2 minutes per new-client photo set and makes the notes consistent.

## Protecting yourself

- **Do not let AI wording reach the client unedited.** "Severe neglect" is a judgment a model may produce and a client will screenshot.
- **Coat only, never health.** Tell the model not to comment on skin or health, and never treat its silence as "skin looks fine". If the photo or your hands show anything on the skin, tell the owner what you saw and to show their vet, without naming a condition. Scope rules are in [pet-health-and-skin-detection](../pet-health-and-skin-detection/_overview.md).
- **A matted-pet release still needs a signature.** Typical templates authorize removing mats in the safest way, including shaving ([example form](https://form.jotform.com/240656698555068)). A release does not excuse negligence, and how far it holds varies by state; see [waivers](../../../02-pet-grooming/insurance-liability/waivers-what-they-do-and-dont.md).
- **Keep the photos** with the appointment record, dated, for as long as your insurer advises.

The hands-on standard is in [matting science and dematting policy](../../../02-pet-grooming/breed-coat-knowledge/matting-science-and-dematting-policy.md); get the [matted pet release](../../../02-pet-grooming/client-policies-forms/matted-pet-release.md) signed before clippers start.

## How a groomer makes money with this

- **Add the four-photo request to new-client booking today.** Make photos 3 and 4 (parted to skin) required for curly, wavy and long coats.
- **Adopt the 0-4 scale and print it at the front desk and each table.** Tie each score to a fee and a time add-on.
- **Quote ranges, and book the long block for score 2+.** The fee you pre-announced is a fee you collect.
- **Use a chatbot as the second reader only if photo volume justifies it** (roughly 15+ new-dog photo sets a week). Below that, a groomer's 30-second look is faster.
- **Log photo score versus table score for 30 days.** If photos under-call more than one dog in five, tighten the photo request before blaming the tool.
- **Sell the fix, not only the fee.** Every score 2+ dog gets an offer at pickup: a 4-week maintenance bath-and-brush schedule or a shorter low-maintenance trim, booked before they leave. See [add-ons-upsells](../../../02-pet-grooming/add-ons-upsells/_overview.md).
