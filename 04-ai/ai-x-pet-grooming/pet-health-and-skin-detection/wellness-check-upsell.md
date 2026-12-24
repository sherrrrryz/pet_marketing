---
title: The grooming wellness check — packaging, pricing and selling a documented nose-to-tail check without diagnosing
domain: ai
type: pet-health-and-skin-detection
angle: wellness-check-upsell
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: upsell
related: [_overview.md, groomer-scope-of-practice.md, prompts-and-templates.md, revenue-impact-and-metrics.md, ../ai-client-communication-and-records/report-cards-and-post-groom-messages.md, ../../../02-pet-grooming/add-ons-upsells/add-on-catalog-with-margins.md, ../../../02-pet-grooming/add-ons-upsells/check-in-upsell-scripts.md, ../../../03-pet-marketing/add-ons-and-upsells/check-out-scripts.md, ../../../03-pet-marketing/client-experience-as-marketing/report-cards-and-photo-updates.md, ../../../02-pet-grooming/health-findings-vet-referral/common-findings-checklist.md]
sourcing: mixed
last_updated: 2026-12-24
---

# The grooming wellness check

A wellness check is the groomer's version of what you already do with your hands: a fixed sequence of looking and feeling, written down, photographed, and handed to the owner. It is not a health exam and must not be sold as one. "Wellness check" is our file name only: Petco added a disclaimer to its "7-Point Pet Care Check" after vets complained ([details](../../../02-pet-grooming/health-findings-vet-referral/scope-of-practice.md)). Scope rules are in [groomer-scope-of-practice.md](groomer-scope-of-practice.md); this file is about turning the habit into money.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Why it sells

- Vets estimate that 59% of dogs are overweight or obese ([APOP 2022](https://www.petobesityprevention.org/2022)), while in an owner survey only 39% of dog owners considered their own pet overweight ([APOP 2021 survey](https://www.petobesityprevention.org/articlesandnews/2022/8/31/1lvn0o85r9w6em21pgjchshqce57pg)). Owners do not see slow change.
- Cornell's canine health center cites studies putting some degree of periodontal disease in 80-90% of dogs over age three ([Cornell Riney Canine Health Center](https://www.vet.cornell.edu/departments/riney-canine-health-center/canine-health-information/periodontal-disease)).
- Skin allergies were the most common dog insurance claim at Nationwide for the 15th year running ([Nationwide](https://news.nationwide.com/chronic-conditions-dominate-this-years-list-of-most-common-and-expensive-pet-health-problems/)).
- A vendor-sponsored survey of more than 240 vets found the average vet sees about 13 canine skin lumps a week ([AAHA Trends](https://www.aaha.org/trends-magazine/publications/survey-reveals-that-the-majority-of-canine-lumps-go-undiagnosed-in-us-veterinary-clinics/)). Lumps are common, and someone has to notice them first.

So on any given day, most dogs on your table have something worth writing down. The product is the writing down.

## Name it carefully

| Use | Avoid | Why |
|---|---|---|
| "Nose-to-tail grooming check" | "Health exam", "wellness check", "wellness exam" | Clinic words; owners may skip the vet because you "checked" |
| "Coat and skin condition notes" | "Skin analysis", "dermatology check" | Implies detection of disease |
| "Photo report card" | "AI health scan", "screening" | Holding out as able to detect |
| "Teeth brushing and a look at what we can see" | "Dental check", "dental cleaning" | Dentistry is veterinary practice in every act reviewed |
| "We'll tell you what we noticed" | "We'll catch problems early" | A promise to catch things is a promise you can be sued on |

Put one line under the menu item: "We are groomers, not veterinarians. We report what we see; we do not diagnose. Please see your vet for any concern."

## The 3-minute check (do it during the pre-bath brush-out and the dry)

Collapse, trouble breathing, bleeding, an injured or squinting eye or any other [red-tier sign](vet-referral-workflow.md) ends the check: stop, phone a vet, then the owner.

| # | Area | Look and feel for | Record as |
|---|---|---|---|
| 1 | Weight | Scale reading (salon) or girth tape (mobile) | Number and date; change since last visit |
| 2 | Coat | Thinning, bald patches, dullness, matting location, dandruff | Location + size |
| 3 | Skin | Redness, moist patches, scabs, bumps, odor, black specks | Location + size + color; photo |
| 4 | Lumps | Anything new under the skin, every visit, same hand path | Location on body map + size compared with a pea, grape or egg; photo with a coin for scale |
| 5 | Ears | Color inside, discharge, smell, head-shy reaction | Left/right; do not clean a visibly abnormal ear; leave it for the vet |
| 6 | Eyes | Discharge color, redness, cloudiness, squinting | Left/right |
| 7 | Mouth | Visible buildup, gum color at the margin, broken tooth, strong odor | Front/back, left/right. No probing |
| 8 | Paws and nails | Overgrown or split nails, cracked pads, redness between toes, licking stains | Which paw |
| 9 | Rear | Scooting reported, swelling beside the anus, matting, rice-like specks | Description only |
| 10 | Movement and mood | Reluctance to stand, lift a leg, jump; new sensitivity to touch; unusual panting | "New since last visit" or "same as before" |

Speak the findings into your phone as you go ("left ear red, brown discharge, pulled away; new pea-sized lump right shoulder"). An LLM turns that into the report card in seconds; the prompt and the diagnosis-language checker are in [prompts-and-templates.md](prompts-and-templates.md). That is the entire AI component, and it is the part that makes a 3-minute check not become a 10-minute writing job.

## Three ways to charge for it

Assumption for the examples: a 3-groomer salon doing about $35,000 a month at an average ticket near $80, so roughly 440 grooms a month.

| Model | What the client gets | Price | Fits | Monthly effect at 440 grooms |
|---|---|---|---|---|
| **A. Included, used as a differentiator** | 10-point check and a texted photo report with every full groom | $0 line item; fold $3 into your next price increase | Everyone; the default | $3 x 440 = $1,320 a month of price increase with a visible reason behind it (about half kept on commission) |
| **B. Paid upgrade** | Everything in A plus weight trend chart, body-map with photos, a PDF the owner can email to the vet, teeth brushing | $12-$15 | Salons with front-desk staff to offer it | 20% attach x 440 x $12 = $1,056 a month of revenue (about $450 kept on commission) |
| **C. Membership perk** | B included for members on a recurring plan | Part of the membership fee | Shops already running memberships | Shows up as lower churn, not as a line item |

Prices for B are an unsourced estimate anchored to what chains charge for comparable small add-ons: about $12 for teeth brushing or ear cleaning ([Petco](https://www.petco.com/shop/en/petcostore/c/dog-ear-cleaning); [CareCredit price guide](https://www.carecredit.com/well-u/pet-care/dog-grooming-cost/)).

Honest view: Model A is the right choice for most small shops. A paid "check" invites the question "so if I don't pay, you won't tell me about a lump?" The answer must always be that urgent findings are reported to everyone, free. Only the *documentation package* is the upgrade.

### Time cost check

Three minutes per dog at a groomer cost of $30 per productive hour (unsourced estimate) is $1.50. With voice notes and an LLM writing the card, the report adds under a minute. At $12, model B leaves over 80% for an owner who does it herself, but only about $4 once a groomer takes 50% commission and the check time is paid. Under model A the $1.50 costs $12 a client over eight visits, so in a commission salon that keeps about $275 of a client's $640 a year it pays if it keeps about 1 client in 23 from lapsing (see [revenue-impact-and-metrics.md](revenue-impact-and-metrics.md)).

## What the check lets you sell next (legally)

The check itself earns little. The observation gives a truthful reason to offer something you are allowed to do.

| Observation | Legal offer | Wording |
|---|---|---|
| Visible buildup, gums not red or sore | Teeth brushing add-on; retail toothbrush kit | "Brushing freshens the breath. It won't remove what's already built up, so ask your vet about that" |
| Red or bleeding gums, loose or broken tooth | Nothing. Refer | "I didn't brush today because the gums look red. Please show your vet" |
| Waxy but normal-looking ears | Ear cleaning add-on | "Routine cleaning, same as we'd do for any drop-eared dog" |
| Red, smelly, painful ear | Nothing. Refer | "I'm leaving that ear alone so your vet sees it as it is" |
| Dry, flaky coat, skin looks normal | Conditioning or oatmeal bath upgrade | "A moisturizing bath for a softer coat. It isn't a treatment, so mention the flaking to your vet" |
| Heavy undercoat, packed fur | De-shed package, shorter rebook interval | "A 6-week schedule would keep this from packing down again" |
| Overgrown nails affecting stance | Nail grind add-on; nail-only visits between grooms | "Every 3-4 weeks until the quick recedes" |
| Matting hiding the skin | Shorter interval or a shorter style | "I couldn't see the skin under the mats until they were off. More frequent visits fix that" |
| Vet-diagnosed skin condition with a prescribed shampoo | Vet-directed bath at a surcharge | "Bring the shampoo and the vet's contact time; we follow their instructions" |
| Weight change | Nothing to sell. Report the number | "46 lb today, 41 in June. Please let your vet know" |

Never offer a product or bath as a *treatment* for something you found. The attach scripts for ordinary add-ons live in [check-in-upsell-scripts.md](../../../02-pet-grooming/add-ons-upsells/check-in-upsell-scripts.md) and [check-out-scripts.md](../../../03-pet-marketing/add-ons-and-upsells/check-out-scripts.md).

## Pickup script (30 seconds)

"Bella did great. Three things from her check today. One: her weight is 23.4, same as last time. Two: there's a new lump on her right shoulder, about the size of a pea. I can't tell you what it is, so I'd show your vet; the photo is in the report I just texted, with today's date. Three: her nails are getting long between visits, so I'd suggest a nail trim at week three. Want me to put that in when we book her next groom?"

Finding, referral, legal offer, rebook, in that order.

## Rollout in one week

1. Day 1: pick the name and the disclaimer line; print the 10-point list for each station.
2. Day 2: set up the voice-note-to-report prompt; test on five dogs.
3. Day 3: buy a floor scale if you lack one (about $100-$200, unsourced estimate) and a soft measuring tape.
4. Day 4: train the say/do-not-say table.
5. Day 5: go live on every full groom under model A.
6. Week 4: count findings, referrals and add-ons attached; decide whether model B is worth offering.

Base the check on the [common findings checklist](../../../02-pet-grooming/health-findings-vet-referral/common-findings-checklist.md).

## How a groomer makes money with this

- Include the check and photo report in every full groom, and, after 30 to 60 days' notice, raise the groom price $3 with the report as the visible reason.
- Offer the paid documentation upgrade only if you have a front desk to sell it; target a 15-20% attach rate.
- Use each observation to offer the matching legal add-on and a shorter rebook interval; aim to lift teeth-brushing and nail-grind attach by 5 points.
- Weigh every dog every visit. It takes 20 seconds, and owners rarely notice slow change themselves.
- Text the report before the owner arrives so the pickup conversation is about rebooking, not about explaining.
