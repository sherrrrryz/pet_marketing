---
title: Computer vision for coat, breed and style, overview
domain: ai
type: computer-vision-coat-breed-style
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [what-is-real-vs-hype.md, coat-and-matting-assessment.md, before-after-automation.md, playbook.md, ../pet-health-and-skin-detection/_overview.md, ../ai-dynamic-pricing-and-quoting/_overview.md, ../grooming-software-ai-features/_overview.md, ../../ai-x-pet-marketing/ai-pet-photo-and-video-content/_overview.md, ../../../05-lead-conversion/pet-industry-specifics/photo-based-quoting/_overview.md, ../../../02-pet-grooming/pricing/breed-size-coat-price-matrix.md, ../../../03-pet-marketing/social-media-content/before-after-content.md, ../../../02-pet-grooming/breed-coat-knowledge/coat-type-system.md, ../../../02-pet-grooming/breed-coat-knowledge/matting-science-and-dematting-policy.md, ../../../02-pet-grooming/health-findings-vet-referral/scope-of-practice.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Computer vision for coat, breed and style

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What this type is

Computer vision is software that reads a photo or video. In grooming that means five possible jobs: guess the breed and size, judge coat condition and matting, show the owner what a haircut would look like, handle before / after photos, and check the quality of a finished groom.

The honest state of things in December 2026:

- **No purpose-built, validated matting detector, groom-quality scorer or grooming robot is available to a small groomer.** Searches found none.
- **Free phone features and general AI assistants** can give a rough breed, coat-type and visible-condition read from a photo. Useful as a second opinion, never as the price.
- **A few early consumer apps** generate haircut previews on a dog's photo. A general assistant's image edit does the same.
- **The mature, high-payoff piece is not really AI**: before / after photos inside a grooming-software report card, sent with a rebook and review link.

Full evidence is in [what-is-real-vs-hype.md](what-is-real-vs-hype.md).

## Why it matters for grooming revenue

Photos fix four leaks, and AI trims the minutes around them:

1. **Uncollected matting fees.** An owner warned of a price range from a photo pays the fee; a surprised one disputes it.
2. **Blown schedules.** A coat seen in advance gets the right time block. For a mobile van one overrun costs a stop.
3. **"Not what I asked for."** A written brief by body area, sometimes with a preview image, prevents re-dos and bad reviews.
4. **Weak rebooking and few reviews.** A report card with the before / after pair is the best prompt for both.

Modelled net gain (unsourced estimates, see [revenue-impact.md](revenue-impact.md)): about $600 a month kept after groomer commission ($1,280 before it) for a 3-groomer salon doing $35,000 a month, about $460 for a solo mobile van and about $290 for a home-based solo, both before paying yourself. Roughly 5-10% of that depends on AI. Recommended AI spend: $0-$20 a month.

## Files in this folder

| File | What it covers |
|---|---|
| [what-is-real-vs-hype.md](what-is-real-vs-hype.md) | Verdict table for every claimed capability, why articles overstate it, a five-question test and a 20-dog trial for any vendor pitch |
| [coat-and-matting-assessment.md](coat-and-matting-assessment.md) | What a photo can and cannot show, the four-photo set, a 0-4 coat condition scale, AI as second reader, workflow, salon dollar example |
| [breed-and-size-identification.md](breed-and-size-identification.md) | Free tools (Visual Look Up, Lens, assistants), research on how unreliable visual breed ID is, coat-first intake method, why not to use AI for breed restrictions, mobile dollar example |
| [style-preview-and-consultation.md](style-preview-and-consultation.md) | Preview tools that exist, what previews get wrong, an eight-step consult flow, scripts, three revenue paths, rules for marketing use |
| [before-after-automation.md](before-after-automation.md) | Ten-step capture pipeline and which steps AI helps, software that auto-attaches photos, editing versus faking, quality-control reality, condition photos as protection |
| [tools-and-vendors.md](tools-and-vendors.md) | Dated list of tools by category with prices and verification status, what not to buy, starter stacks by budget |
| [prompts-and-templates.md](prompts-and-templates.md) | Photo-request scripts, assistant setup block, intake / breed / quality-check / preview prompts, style brief template, pre-warning message, accuracy log |
| [playbook.md](playbook.md) | 30-day setup in four weekly stages, daily routine, staff rules, day-30 go / no-go checks, variations by business type |
| [mistakes-and-failure-modes.md](mistakes-and-failure-modes.md) | Sixteen mistakes across pricing, trust, safety and spend; how AI photo reads fail; recovery scripts |
| [revenue-impact.md](revenue-impact.md) | Dollar models for salon, mobile and home-based; multi-location notes; fit table by business type; metrics and targets; when it is not worth doing |

Standard angles merged rather than written separately: `fundamentals` is covered by this overview and what-is-real-vs-hype; `by-business-type`, `metrics` and `numbers-and-benchmarks` are inside revenue-impact, because no real industry benchmarks exist for this topic yet.

## The three highest-payoff actions

1. **Require photos at booking and quote a range.** Side-on whole dog, plus a parted-to-skin close-up behind the ear for coated breeds. Tag every pet record with size band, coat type and a 0-4 condition score. Send a pre-warning when the score is 2 or more. Start with [playbook.md](playbook.md), week 1.
2. **Before / after photos on every dog, sent in a report card with a review link, plus a rebook link for clients who agreed to marketing texts.** Shoot from inside the appointment screen so matching is automatic. Keep untouched originals as your condition record. See [before-after-automation.md](before-after-automation.md).
3. **Write a style brief by body area for every new long-coat client**, with an AI preview only after the hands-on assessment and only of what you will actually do. See [style-preview-and-consultation.md](style-preview-and-consultation.md).

And one thing not to do: do not pay for an "AI matting detector", breed scanner or coat-rating app. Run the 20-dog test first.

## Three rules that run through every file

- **Range from the photo, final price at the comb test.** Mats that matter are under what a camera sees.
- **A person stands between any AI output and the client.**
- **Describe, never diagnose; real photos only in results posts.**

## Neighbouring types

Inside `04-ai`:

- [pet-health-and-skin-detection](../pet-health-and-skin-detection/_overview.md): AI that flags skin, ear and dental issues, and the groomer's scope of practice. Anything health-related from a photo belongs there.
- [ai-dynamic-pricing-and-quoting](../ai-dynamic-pricing-and-quoting/_overview.md): turning breed, coat and condition tags into quotes and price changes.
- [grooming-software-ai-features](../grooming-software-ai-features/_overview.md): feature truth for MoeGo, Gingr and other platforms.
- [ai-client-communication-and-records](../ai-client-communication-and-records/_overview.md): report cards, groom notes and pickup messages.
- [ai-pet-photo-and-video-content](../../ai-x-pet-marketing/ai-pet-photo-and-video-content/_overview.md): the marketing side of pet photos, capture system, consent, authenticity.
- [generative-images-and-design](../../ai-x-marketing/generative-images-and-design/_overview.md): image tools in general.
- [ai-staff-training-and-sops](../ai-staff-training-and-sops/_overview.md): using photo sets in apprentice training.
- [tools-landscape](../../tools-landscape/_overview.md), [risks-and-compliance](../../risks-and-compliance/_overview.md), [no-code-workflows](../../no-code-workflows/_overview.md), [prompt-library](../../prompt-library/_overview.md), [trends-and-outlook](../../trends-and-outlook/_overview.md).

Other domains:

- [photo-based-quoting](../../../05-lead-conversion/pet-industry-specifics/photo-based-quoting/_overview.md) and [grooming-intake-before-quoting](../../../05-lead-conversion/pet-industry-specifics/grooming-intake-before-quoting/_overview.md): the lead-conversion side of asking for photos.
- [pricing: breed-size-coat price matrix](../../../02-pet-grooming/pricing/breed-size-coat-price-matrix.md) and [surcharges and fees](../../../02-pet-grooming/pricing/surcharges-and-fees.md).
- [insurance-liability](../../../02-pet-grooming/insurance-liability/_overview.md): waivers and claims where condition photos matter.
- [before-after content](../../../03-pet-marketing/social-media-content/before-after-content.md) and [report cards and photo updates](../../../03-pet-marketing/client-experience-as-marketing/report-cards-and-photo-updates.md).

What a groomer checks by hand is in the [coat type system](../../../02-pet-grooming/breed-coat-knowledge/coat-type-system.md) and [matting science and dematting policy](../../../02-pet-grooming/breed-coat-knowledge/matting-science-and-dematting-policy.md). A photo tool must also stay inside your [scope of practice](../../../02-pet-grooming/health-findings-vet-referral/scope-of-practice.md).

## How a groomer makes money with this

- **This week:** add the photo requirement and range-quote wording to new-client booking; mount a phone at one photo spot; turn on the report card with the same public review link for every client, and a rebook link only for clients who agreed to marketing texts.
- **This month:** adopt the 0-4 coat scale with a fee and time add-on per score; log photo score against table score for 30 days; write style briefs by body area.
- **Spend:** nothing beyond an optional $20 assistant plan. Decline any purpose-built vision tool that cannot pass a test on 20 of your own dogs.
- **Expect:** most of the gain from collected condition fees and report-card rebooking, with AI saving a few minutes per photo set and per post.
- **Re-check in six to twelve months** whether your grooming platform has added photo analysis inside booking; that is the change that would make more of this automatic.
