---
title: Breed, coat type and size identification from photos
domain: ai
type: computer-vision-coat-breed-style
angle: breed-and-size-identification
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: pricing
related: [_overview.md, what-is-real-vs-hype.md, coat-and-matting-assessment.md, playbook.md, ../ai-dynamic-pricing-and-quoting/instant-quote-tools.md, ../../../02-pet-grooming/pricing/breed-size-coat-price-matrix.md, ../../../05-lead-conversion/pet-industry-specifics/breed-and-species-specific-leads/_overview.md, ../../../05-lead-conversion/pet-industry-specifics/grooming-intake-before-quoting/required-fields.md, ../../../03-pet-marketing/positioning-and-niches/_overview.md, ../../../02-pet-grooming/breed-coat-knowledge/time-and-difficulty-by-breed.md, ../../../02-pet-grooming/breed-coat-knowledge/doodles-and-poodle-mixes.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Breed, coat type and size identification from photos

Groomers price and schedule by three things: size, coat type and condition. Breed is a shortcut to the first two. Owners often get breed wrong ("mini" goldendoodle that weighs 55 lb), leave it blank, or write "mix". A photo plus a free phone feature closes most of that gap. This file says how far to trust it.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What you actually need to know

You do not need the dog's ancestry. You need to place it in a price and time bucket.

| Needed for the quote | Best source | Can a photo-reading tool help? |
|---|---|---|
| Weight / size band | Owner-stated weight, confirmed on your scale | Weakly. No validated photo-to-weight tool for dogs was found |
| Coat type (curly, double, wire, silky, smooth, combination) | Photo + groomer's eye | Yes, this is the most reliable use |
| Likely breed or mix | Owner statement | Yes for common purebreds, unreliable for mixes |
| Coat length now | Photo | Yes, roughly |
| Style options that suit the coat | Groomer | A chatbot can list them once coat type is known |

## The free tools and how to use them

**Apple Visual Look Up (iPhone).** Open a dog photo in Photos, swipe up, and the breed guess appears under the info panel. It works on iPhones with an A12 chip or newer. A Tom's Guide reviewer found it right "almost all of the time" on family dogs, with misses at odd angles; a separate podcast test found mixed results on mixed breeds because it usually returns only one primary breed ([Tom's Guide](https://www.tomsguide.com/how-to/how-to-identify-a-dogs-breed-on-iphone)).

**Google Lens (Android, or the Google app on iPhone).** Breed lookup has been in Lens since 2018; coverage at launch already noted that it did well on purebreds and was hit-or-miss on mixes ([Fortune](https://fortune.com/2018/04/13/google-lens-app-dog-cat-breeds/)).

**A general chatbot with photo upload.** The advantage over Lens is that you can ask for the output you need: coat type, likely size band, grooming implications, and a confidence statement. Prompt in [prompts-and-templates.md](prompts-and-templates.md).

**Breed scanner apps.** Many exist. App-store listings claim figures such as 98% accuracy, or 92% tested on 167 breeds; these are developer claims with no test method given (examples of the category: [Dog Scanner](https://apps.apple.com/gb/app/dog-scanner/id1447489158), [Dog Breed Scanner](https://apps.apple.com/us/app/-/id1437724864); I could not match each figure to a specific listing from search results). User reviews on the same listings describe different results from different photos of the same dog. They add nothing over the free phone features.

## How much to trust a visual breed guess

Not much for mixes, and this applies to people as well as software.

- In a small 2009 study of adopted dogs of unknown parentage, DNA showed the agency's stated breed among the predominant breeds in only 4 of 16 dogs, 25% ([Voith et al., summarized by Purdue](https://caninewelfare.centers.purdue.edu/resource/comparison-of-adoption-agency-breed-identification-and-dna-breed-identification-of-dogs)).
- In a University of Florida study of 120 shelter dogs judged by 16 staff including four vets, staff identified pit-bull-type heritage correctly 33% to 75% of the time depending on the person ([UF Health](https://ufhealth.org/news/2016/dna-studies-reveal-shelter-workers-often-mislabel-dogs-pit-bulls)).
- A 2018 study at a US shelter found the primary breed label matched the most prevalent DNA breed 57% of the time ([PLOS ONE via PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC6107223)).

I found no independent study measuring phone apps or chatbots against DNA on mixed-breed dogs. The safe assumption is that software is at best as good as an experienced person looking at the same photo, and a photo cannot show ancestry.

Practical consequence: **the mix does not matter, the coat does.** A "labradoodle" can have a flat shedding coat, a fleece coat or a tight wool coat. Three different grooms, three different prices. Price what is on the dog.

## A coat-first intake method

1. **Owner states** breed or mix, weight, age and date of last professional groom on the form.
2. **Photo arrives** (side-on, whole dog; see the four-photo set in [coat-and-matting-assessment.md](coat-and-matting-assessment.md)).
3. **Run the photo through Visual Look Up or a chatbot** when the owner's entry is blank, "mix", or does not match the picture.
4. **Assign three tags** in the pet record:
   - Size band: your own bands, for example XS under 12 lb, S 12-25, M 26-45, L 46-70, XL 71+.
   - Coat type: smooth / short double / long double / silky drop / curly-wool / wavy-fleece / wire / combination.
   - Flag: "breed uncertain" when the tool and the owner disagree.
5. **Price from your matrix** by size band and coat type, not by breed name. The matrix itself lives in [breed-size-coat-price-matrix](../../../02-pet-grooming/pricing/breed-size-coat-price-matrix.md).
6. **Confirm at check-in**: weigh the dog, feel the coat, correct the tags. Tags, once corrected, never need AI again.

## Where the guess goes wrong, and what it costs

| Situation | Typical tool error | Cost if you trust it |
|---|---|---|
| Doodle of any kind | Returns "Poodle" or "Goldendoodle" with no coat-type detail | Coat type mis-binned; 30+ minutes mis-scheduled |
| Puppy | Returns an adult breed from puppy looks; puppy coat changes at 6-12 months | Wrong long-term price expectation |
| Recently shaved dog | Guesses a short-coated breed | Under-quote for the full-coat groom next time |
| Giant versus standard look-alikes (Bernese / Bernedoodle, Samoyed / American Eskimo, Newfoundland mixes) | No sense of scale without a reference object | Size band off by one or two; $20-$50 under-quote |
| Black or dark dogs, poor light | Low-confidence or generic guess | None if you treat it as "cannot tell" |
| Rare breeds | Nearest common breed | Usually harmless for pricing |

To give the tool a sense of scale, ask for the side-on photo with the owner standing next to the dog or the dog next to a door. It helps a human more than it helps the software.

## Restricted-breed and behaviour assumptions: do not use AI for this

Some salons, landlords and insurers treat certain breeds differently. Given the studies above, a visual guess, human or AI, is weak evidence of breed. Do not decline, surcharge or muzzle a dog because an app said "pit bull" or "chow mix". Base handling decisions on the individual dog's behaviour and history, and base any breed-based policy on what the owner states in writing. If your insurance policy has breed language, ask your agent how it expects breed to be determined; see [insurance-liability](../../../02-pet-grooming/insurance-liability/_overview.md).

## Worked example: solo mobile groomer

Assumptions: $110 average groom, 6 dogs a day, 5 days a week, about 8 new dogs a month (unsourced estimate).

- Without photos, 2 of 8 new dogs a month are mis-sized or mis-coated on booking (unsourced estimate): a "medium doodle" that is a 70 lb wool-coated standard.
- Each mis-booking overruns by about 40 minutes. In a van with a fixed route, two overruns a month typically cost one bumped or shortened stop: about $110 lost, plus fuel and a rescheduling call.
- A mis-sized dog quoted at $110 that should have been $145 either loses $35 or starts the relationship with a price surprise.
- With a required photo and a 30-second coat-and-size check, assume both errors drop by three quarters: 0.75 x $110 + 0.75 x 2 x $35 = roughly **$135 a month, about $1,600 a year** of revenue, for a mobile solo. The bigger win is not arguing in a driveway.

## Using breed and coat data for marketing

Once every pet record has a size band and coat type, you can segment: all curly and wavy coats get the 4-6 week maintenance offer; double coats get the spring and fall de-shed campaign; drop coats get the face-and-feet tidy between full grooms. Text these offers only to clients who agreed to marketing texts and have not opted out, 10am-7pm Monday to Saturday, no legal holidays, with your business name and a STOP line. That is worth more than the quote accuracy. Methods are in [ai-personalization-and-segmentation](../../ai-x-marketing/ai-personalization-and-segmentation/_overview.md) and [ai-upsell-and-add-on-recommendations](../../ai-x-pet-marketing/ai-upsell-and-add-on-recommendations/_overview.md).

What a correct ID is worth in minutes is in [time and difficulty by breed](../../../02-pet-grooming/breed-coat-knowledge/time-and-difficulty-by-breed.md); mixed coats are covered in [doodles and poodle mixes](../../../02-pet-grooming/breed-coat-knowledge/doodles-and-poodle-mixes.md).

## How a groomer makes money with this

- **Price by size band and coat type, and let breed be a note.** This removes most of the damage a wrong breed guess can do.
- **Use the free tool already on your phone** for blank or doubtful breed entries. Do not pay for a breed scanner app.
- **Ask for weight on the form and weigh at first check-in.** No photo tool gives you weight.
- **Tag every pet record once** with size band, coat type and coat condition score, then use the tags to send coat-specific rebooking offers to opted-in clients.
- **Never act on an AI breed label for restrictions, surcharges or handling.** The research says even trained people get mixes wrong much of the time.
- **For doodles, ask the one question a photo cannot answer:** "When a comb goes through the coat at home, does it reach the skin?" Then book the time block from the answer and the parted-coat photo.
