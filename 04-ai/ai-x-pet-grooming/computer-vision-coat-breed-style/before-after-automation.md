---
title: Before / after capture, automated with computer vision where it helps
domain: ai
type: computer-vision-coat-breed-style
angle: before-after-automation
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, tools-and-vendors.md, prompts-and-templates.md, playbook.md, ../../ai-x-pet-marketing/ai-pet-photo-and-video-content/before-after-capture-system.md, ../../ai-x-pet-marketing/ai-pet-photo-and-video-content/photo-consent-and-usage.md, ../ai-client-communication-and-records/_overview.md, ../../ai-x-marketing/ai-review-management/_overview.md, ../../../03-pet-marketing/social-media-content/before-after-content.md, ../../../03-pet-marketing/client-experience-as-marketing/report-cards-and-photo-updates.md, ../../../03-pet-marketing/social-media-content/consent-and-photo-releases.md, ../../../03-pet-marketing/pet-photo-and-video-production/before-after-standards.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Before / after capture, automated where it helps

Before / after photos do four jobs: proof of condition on arrival, proof of the result, a reason for the client to reply and rebook, and marketing content. The camera work and posting strategy are covered in [before-after-capture-system](../../ai-x-pet-marketing/ai-pet-photo-and-video-content/before-after-capture-system.md) and [before-after-content](../../../03-pet-marketing/social-media-content/before-after-content.md). This file covers only the computer-vision layer: which steps software can do for you, which it cannot, and the quality-control question.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The pipeline, step by step

| Step | Who does it best in 2026 | AI involvement |
|---|---|---|
| 1. Take the "before" at check-in | Groomer or bather, phone on a fixed mount | None. A person has to press the button |
| 2. Take condition close-ups (mats, skin, nails, injuries) | Groomer | None |
| 3. Take the "after" at the same spot and angle | Groomer | None |
| 4. Attach both to the right pet and appointment | Grooming software | Not AI: you shoot from inside the appointment screen |
| 5. Check the photos are usable (sharp, whole dog, no people) | Chatbot or eyeball | Useful |
| 6. Crop, straighten, clean the background, make the side-by-side | Photo app | Useful |
| 7. Write the report-card note and the caption | Chatbot | Useful |
| 8. Send to the client with a review link, plus a rebook link for opted-in clients only (rules below) | Grooming software | Template, not AI |
| 9. Choose which pairs to post, check consent | Human | AI can shortlist; a person decides |
| 10. File condition photos for the record | Grooming software or dated cloud folder | None |

Six of ten steps involve no AI. The honest summary: computer vision trims a few minutes of editing and writing. The system works because step 1 and step 3 happen on every dog.

## Step 4: let the software do the matching

The step people most want AI for is "figure out which dog this photo is." You do not need it. Take the photos from inside the appointment or report-card screen and they are attached automatically.

- **MoeGo Grooming Report**: a digital report with before / after photos, service details, feedback and pet condition notes, with the next appointment or a rebook prompt ([MoeGo wiki](https://wiki.moego.pet/grooming-report)). A customer example shows before-versus-after pictures with a clickable comparison plus mood and behaviour notes ([MoeGo blog](https://moego.pet/blog/sudsy-pup-paw-spa)).
- **Gingr**: staff add before / after photos to the pet profile or reservation and send them by text or email; photos can be bulk-uploaded and tagged to each pet, and tagging adds the photo to that pet's most recent report card ([Gingr grooming page](https://www.gingrapp.com/groom); [Gingr report cards](https://www.gingrapp.com/blog/engage-customers-with-gingrs-report-cards)).
- Other platforms: check your own. Which plan tier includes report cards was not confirmed for any vendor (unverified, check vendor site). Feature comparisons live in [grooming-software-ai-features](../grooming-software-ai-features/_overview.md).

**Consent for the text.** A rebooking offer turns a report into a marketing message. Text the rebook link only to clients who ticked your marketing-text box and have not opted out since, with your business name and "Reply STOP to opt out", 10am-7pm Monday to Saturday, no legal holidays. For everyone else, send the photos and note without the link and offer the next date at pickup. Leave the link off any report that contains a health finding, and hold the automatic report after an injury or complaint: call instead. **Review link:** some tools show the public link only to clients who rate you high, which Google bars. Test by rating yourself low; if the link disappears, send every client the plain Google link instead. Text rules: [appointment-texts-state-by-state.md](../../risks-and-compliance/appointment-texts-state-by-state.md).

If you have no grooming software: one shared album per day, named by date, with the first photo of each dog being its name tag or kennel card. A chatbot can read the name card and rename the files in a batch, but a consistent habit is cheaper.

Do not try pet face or nose-print recognition for this. The only such product I could confirm is a lost-pet app ([Freethink on Petnow](https://www.freethink.com/consumer-tech/nose-print)), and a black doodle before and after a shave-down does not look like the same dog to anyone.

## Step 5: the usable-photo check

A photo is usable when: the whole dog is in frame, it is sharp, the dog's eyes are visible, the angle matches its pair, there are no people's faces, no other client's dog, and nothing in the background you would not want posted (a messy table, a muzzle, a grooming loop pulled tight).

Two ways to check:

- **Eyeball** at the table before the dog leaves. Five seconds. Retake if it fails. This is the method for most shops.
- **Batch check at day's end** with a chatbot: upload the day's pairs and ask for a pass / fail table against that list (prompt in [prompts-and-templates.md](prompts-and-templates.md)). Worth it at roughly 15+ dogs a day or when several staff shoot.

Know the limits of the AI check. Research in 2026 found counting to be the weakest task for vision-language models ([arXiv 2603.10978](https://arxiv.org/html/2603.10978)), so do not rely on it to confirm "no people in any of these 40 photos". For anything consent-related, a person looks.

## Step 6: editing without faking

| Edit | Fine | Not fine |
|---|---|---|
| Crop, straighten, match the two frames | Yes | |
| Brightness and white balance, applied equally to both photos | Yes | Brightening only the "after" |
| Remove a leash, a stray towel, a cluttered background | Yes, for marketing copies | On the condition record copy |
| Smooth the coat, even out scissor lines, fill a thin patch, change coat colour | | Never. That is a fake result |
| Generate an "after" you did not groom | | Never |

Keep two versions: the **untouched originals** in the pet record (your evidence), and an **edited marketing copy**. Background tools: Photoroom lists Background Remover in its Pro, Max and Ultra tiers with 1,000 exports a month on Pro ([Photoroom pricing](https://www.photoroom.com/pricing)); third-party guides put Pro at roughly $7.50 to $12.99 a month depending on billing, and the figures conflict ([eesel guide](https://www.eesel.ai/blog/photoroom-pricing); unverified, check vendor site). Canva and the phone's built-in editor do the basics.

Disclosure: Instagram announced in early December 2026 that photorealistic AI-generated images need a label or lose recommendation to new audiences, with a lighter treatment for minor edits like crop and brightness ([PetaPixel](https://petapixel.com/2026/12/03/ai-generated-photos-that-look-real-now-require-a-label-on-instagram/)). Meta's help pages and the press coverage do not fully agree on scope, so check the current policy before a campaign. A real photo with a cropped background is on the safe side of that line; a generated dog is not. The authenticity argument in full: [ai-enhancement-vs-authenticity](../../ai-x-pet-marketing/ai-pet-photo-and-video-content/ai-enhancement-vs-authenticity.md).

## Step 7: notes and captions from the photos

Give a chatbot the before / after pair plus your three bullet points and ask for (a) a two-sentence report-card note, (b) an Instagram caption, (c) alt text. Always supply the facts yourself: what was done, coat condition found, any recommendation. The model should not infer services from the picture; it will guess wrong. Templates are in [prompts-and-templates.md](prompts-and-templates.md); the full report-card system is in [ai-client-communication-and-records](../ai-client-communication-and-records/_overview.md).

## Quality control: can AI check the groom?

Short answer: not as a system. I found no product that scores a finished groom for symmetry, even length or missed areas.

You can ask a general chatbot to critique an "after" photo. In practice it gives generic praise, sometimes spots an obvious uneven ear or a missed foot, and sometimes invents a flaw. That makes it unsuitable for judging staff. Two uses that do work:

- **Training prompt for apprentices.** Standard set of five photos per dog (both sides, front, rear, top). The apprentice writes their own critique first, then asks the model for three things to check in person, then the senior groomer gives the real verdict. The value is the five-photo habit and the self-critique. See [ai-staff-training-and-sops](../ai-staff-training-and-sops/_overview.md).
- **Multi-location consistency sampling.** A manager reviews 10 random after photos per location per week against the brand's style sheet. AI can pull the random sample and lay the photos out; the judgment is human. See [ai-multi-location-and-franchise-ops](../ai-multi-location-and-franchise-ops/_overview.md).

The real QC tool is the checklist at the table: nails, pads, sanitary, ears, eyes, symmetry check from front and rear, collar back on. A photo taken after the checklist records that it passed.

## Condition photos as protection

The "before" set is evidence. When a client claims the groomer caused a sore, a nick or hair loss, a dated photo showing it at check-in ends the conversation. Rules:

- Shoot **before the dog is touched**, with the owner present if possible.
- Shoot **anything unusual close up**: mats, redness, lumps, scabs, fleas, overgrown nails, eye discharge, existing clipper irritation.
- **Do not edit** these copies and keep the file's original date.
- **Say what you see, not what it is**: "red area on left armpit under a mat", never a diagnosis. Scope rules: [pet-health-and-skin-detection](../pet-health-and-skin-detection/_overview.md).
- **Tell the owner the same day**, in the report card. Do not wait for the report if the pet is bleeding, squinting or has a hurt eye, struggles to breathe, collapses, has a seizure, cannot stand or is suddenly lame: stop, get it to a vet and call the owner at once.

How photos fit with claims is covered in [claims-scenarios](../../../02-pet-grooming/insurance-liability/claims-scenarios.md).

## Time and money

Assumptions for a 3-groomer salon, about 21 dogs a day:

- Capture: 2 photos x 15 seconds + 30 seconds to send the report = about 1 minute a dog, 21 minutes a day across the team. No AI needed.
- Without any tooling, cropping, pairing and captioning 5 posts a week takes about 60 minutes. With a photo app template and a chatbot for captions it takes about 20. Saving: 40 minutes a week, about 3 hours a month. At a $25 an hour front-desk cost that is $75 a month. Modest.
- The real return is in reviews and rebooking. A MoeGo case-study salon credits the Grooming Report for more than 90% of its 1,300+ reviews ([MoeGo case study](https://a.fsdn.com/con/assets/commercial-casestudies/moego.s/Case-Study-Salon-9095634bb8164d9188832184315b3346.pdf); vendor claim, one salon). If a report with a review link moves a shop from 4 to 12 new reviews a month and a rebook button lifts rebooking by 3 points on 460 grooms, that is about 14 more prebooked visits a month. Count one in three as a visit you would have lost: 4.6 x $76 = $350 a month, about $4,200 a year of revenue and $1,800 kept in a commission salon, plus the reviews (unsourced estimates; measure your own in [revenue-impact.md](revenue-impact.md)).

Automation needs consistent photos: follow the [before-and-after standards](../../../03-pet-marketing/pet-photo-and-video-production/before-after-standards.md).

## How a groomer makes money with this

- **Shoot from inside the appointment screen** so matching is automatic, and send a report card on every dog (call instead after an injury or complaint), with the rebook link for clients who agreed to marketing texts.
- **Mount a phone holder at one photo spot** with a plain backdrop. Same spot, same height, every dog.
- **Keep originals untouched in the record; edit only marketing copies**, and only crop, light and background.
- **Use a chatbot for the caption and alt text, fed with your facts**, to turn a 60-minute weekly posting chore into 20.
- **Take condition close-ups before touching any matted dog.** A dog that arrives unwell or injured is not groomed: the owner takes it to a vet. One avoided $300 vet-bill dispute covers about 12 hours of front-desk time at $25.
- **Do not buy or build AI quality scoring.** Use a table checklist and weekly photo sampling by a senior groomer.
