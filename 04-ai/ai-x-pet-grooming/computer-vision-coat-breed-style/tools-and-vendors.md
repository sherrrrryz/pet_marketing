---
title: Tools and vendors for photo-based breed, coat and style work (dated Dec 2026)
domain: ai
type: computer-vision-coat-breed-style
angle: tools-and-vendors
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: cost
related: [_overview.md, what-is-real-vs-hype.md, playbook.md, ../grooming-software-ai-features/_overview.md, ../../tools-landscape/_overview.md, ../../build-vs-buy/_overview.md, ../../cost-and-roi/_overview.md, ../../ai-x-marketing/generative-images-and-design/_overview.md, ../../../02-pet-grooming/software-booking-systems/_overview.md, ../../../05-lead-conversion/pet-industry-specifics/photo-based-quoting/tools.md, ../../../06-skills/pet-specific/moego--open-api-and-ai.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Tools and vendors for photo-based breed, coat and style work

Everything here was checked by web search in December 2026. Prices are "as of Dec 2026" and many could not be confirmed from a vendor page; those are marked. This folder only names products that appeared in search results. General vendor and price truth for AI tools lives in [tools-landscape](../../tools-landscape/_overview.md), and grooming platform feature truth in [grooming-software-ai-features](../grooming-software-ai-features/_overview.md).

Bottom line first: **a small groomer needs zero new subscriptions for this topic.** A phone, the grooming software already in use, and one general AI assistant cover every real use.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## 1. Free tools already on the phone

| Tool | Use | Cost | Evidence |
|---|---|---|---|
| Apple Visual Look Up | Breed guess from a photo in the Photos app; iPhone with A12 chip or newer | Free | Reviewer found it reliable on family purebreds, weaker at odd angles and on mixes ([Tom's Guide](https://www.tomsguide.com/how-to/how-to-identify-a-dogs-breed-on-iphone)) |
| Google Lens | Breed guess; available since 2018 | Free | Good on purebreds, hit-or-miss on mixes at launch ([Fortune](https://fortune.com/2018/04/13/google-lens-app-dog-cat-breeds/)); no recent independent accuracy test found |
| Phone photo editor | Crop, straighten, exposure | Free | |

## 2. General AI assistants (the workhorse)

Use for: describing coat type and visible condition against your scale, checking photo quality, writing notes and captions, and editing a photo into a style preview.

| Assistant | Plan and price (as of Dec 2026) | Notes |
|---|---|---|
| ChatGPT | Plus at about $20 a month; a cheaper Go tier at $8 a month ([TechRadar](https://techradar.com/ai-platforms-assistants/gemini/google-just-undercut-openai-with-a-usd4-99-gemini-plan-heres-whats-included)) | Photo upload and image editing availability by tier not confirmed in search results (unverified, check vendor site) |
| Google Gemini | Google AI Pro listed at $19.99 a month ([Google Labs pricing](https://labs.google/fx/tools/video-fx/pricing)); Google AI Plus reported cut from $7.99 to $4.99 ([TechRadar](https://techradar.com/ai-platforms-assistants/gemini/google-just-undercut-openai-with-a-usd4-99-gemini-plan-heres-whats-included)) | Free users can generate images with the standard image model; subscribers get higher image generation and editing limits and the Pro image model ([9to5Google](https://9to5google.com/2026/07/04/gemini-app-free-plus-pro-features/)) |
| Claude | Pricing not captured in this folder's searches; see [tools-landscape](../../tools-landscape/_overview.md) | Reads photos; image generation / editing support not confirmed here (unverified) |

Prices read on the vendors' own pages are in [general-assistants.md](../../tools-landscape/general-assistants.md). One $20 plan, used by the one person who reads the photos, is enough. Do not pass one login around; if several people need it, use a team plan with a seat each. Pick whichever the shop already uses for copywriting.

Known weaknesses that matter here: counting and fine localization are the weakest visual tasks in 2026 research ([arXiv 2603.10978](https://arxiv.org/html/2603.10978)), and models may report what is typical rather than what is shown ([arXiv 2603.27982](https://arxiv.org/html/2603.27982v1)). Always instruct the model to say "cannot tell from this photo."

Privacy: do not upload photos that show the owner's face, home address or licence plate, and do not paste client names or phone numbers with the photo. See [privacy-and-client-data](../../risks-and-compliance/privacy-and-client-data.md).

## 3. Grooming software photo features (not AI, highest payoff)

| Platform | Photo feature | Price | Evidence |
|---|---|---|---|
| MoeGo | Grooming Report with before / after photos, service details, pet condition, next-appointment prompt; online booking can collect a pet image and custom questions | Mobile from $49 a month, salon from $79 ([pricing file](../grooming-software-ai-features/pricing-and-ai-add-on-costs.md)). Which tier includes Grooming Report not confirmed | [MoeGo wiki](https://wiki.moego.pet/grooming-report); [G2 pricing](https://www.g2.com/products/moego/pricing); [MakerStack review](https://makerstack.co/reviews/moego-review/); [booking fields guide](https://sagnikbhattacharya.com/blog/dog-groomers-ai-pet-details-booking) |
| Gingr | Before / after photos on pet profile or reservation, sent by text or email; customizable report cards; bulk photo upload with pet tagging | Not found in searches (unverified) | [Gingr grooming](https://www.gingrapp.com/groom); [Gingr report cards](https://www.gingrapp.com/blog/engage-customers-with-gingrs-report-cards) |
| Pawfinity | A user review mentions adding photos per service | Not found | [Capterra reviews](https://capterra.com/p/142461/Pawfinity/reviews/) (site refused our check); no feature documentation found |
| DaySmart Pet, PetExec, others | Not confirmed in searches | | Ask the vendor: "Can I take before / after photos inside the appointment and send them in a report with a rebook link?" |

None of these advertises AI analysis of the photos (breed, coat, matting) as far as searches showed. The exception is a newer platform: Groomify lists breed suggestion from a photo, paid with AI credits ([details](../grooming-software-ai-features/ai-first-grooming-platforms.md)). It does not claim to judge coat or matting. On MoeGo's own pages the AI items are a waitlisted receptionist and beta call summaries; AI message drafting and AI groom notes were not found ([MoeGo deep dive](../grooming-software-ai-features/moego-deep-dive.md)). If a platform rep says otherwise, ask for a demo on your own photos.

## 4. Dedicated pet style-preview tools (early-stage, optional)

| Tool | Claim | Price | My read |
|---|---|---|---|
| LoveGroom | Haircut preview on the owner's dog or cat photo plus a grooming brief by body area; states that the original upload is not saved | Paid billing implied; no figures found | The most groomer-friendly framing of the three; consumer-facing ([SaaSHub](https://www.saashub.com/lovegroom)) |
| PawGroom.AI | 200+ styles, colors, accessories on an uploaded dog photo | Not found | Developer's own post is the only source ([Hashnode](https://hashnode.com/posts/how-were-using-ai-to-reinvent-dog-grooming-with-pawgroomai/68e6e1969e9a2cb41557e5ba)) |
| Pet Fresh Fade (vo3ai.com) | "Freshly groomed" makeover image | Not found | One promotional page ([vo3ai](https://www.vo3ai.com/tools/pet-fresh-fade)); novelty |

I could not verify company size, support, data handling or longevity for any of them. Small consumer AI apps appear and vanish quickly. Do not build a client-facing process on one. A general assistant's image edit does the same job with wording you control; see [style-preview-and-consultation.md](style-preview-and-consultation.md).

## 5. Photo cleanup tools

| Tool | Use | Price (as of Dec 2026) |
|---|---|---|
| Photoroom | Background removal, batch edits, templates. Pro tier lists 1,000 exports a month | Third-party guides cite Pro at about $7.50 a month billed annually or $12.99 monthly; sources conflict ([Photoroom pricing](https://www.photoroom.com/pricing); [eesel guide](https://www.eesel.ai/blog/photoroom-pricing); unverified, check vendor site) |
| Canva | Side-by-side templates, background remover on paid plans | Not captured in searches (unverified); see [generative-images-and-design](../../ai-x-marketing/generative-images-and-design/_overview.md) |
| CapCut | Publishes guides aimed at pet groomers on AI images for ads ([CapCut](https://www.capcut.com/ideas/ai-image/ai-image-for-pet-grooming)) | Not captured; vendor marketing content |

## 6. Developer building blocks (multi-location or tech-minded only)

| Tool | What it is | Price | Note |
|---|---|---|---|
| Nyckel pretrained "dog coat condition" classifier | Image in, one of 10 coat-condition labels out; can be extended with your own labelled photos | Free tier exists; paid plans reported at $50 or $149 a month by different directories, with a $500 Growth tier ([Nyckel pricing](https://www.nyckel.com/pricing); conflicting, unverified) | [Classifier page](https://edge.nyckel.com/pretrained-classifiers/dog-coat-condition/). No matting accuracy published |
| Nyckel "dog grooming needs" demo | Predicts needed grooming services from an image | Free demo | [Demo page](https://nyckel.com/pretrained-classifiers/dog-grooming-needs). A demo, not a salon product |
| General assistant APIs | Send booking-form photos automatically for a coat-and-size note | Usage-based | Wiring patterns in [no-code-workflows](../../no-code-workflows/_overview.md) |

When to consider building: a chain receiving 300+ new-pet photos a month that wants every photo pre-labelled in the CRM. Even then, start with a general assistant API and a human review queue. Training a custom matting model needs a few thousand of your own photos labelled with the table-confirmed score, which no small business has until it has run the logging habit in [playbook.md](playbook.md) for a year. See [build-vs-buy](../../build-vs-buy/_overview.md).

## 7. Things marketed that you should not buy

| Category | Why not |
|---|---|
| Paid breed-scanner apps | Free phone features do the same; accuracy claims on app listings are developer claims with no method ([example listing](https://apps.apple.com/us/app/-/id1437724864)) |
| "Pet attractiveness / coat rating" apps (for example PetLooks Rating AI) | Consumer novelty; nothing about matting ([AppGoblin listing](https://appgoblin.info/apps/6749748093)) |
| Nose-print / face ID for check-in | Lost-pet product, no salon workflow ([Freethink](https://www.freethink.com/consumer-tech/nose-print)) |
| Anything sold as an AI matting detector with a percentage | No validated product found; see [what-is-real-vs-hype.md](what-is-real-vs-hype.md) |
| Grooming robots | None found for sale |

## Starter stacks by budget

| Budget | Stack | Monthly cost |
|---|---|---|
| $0 | Phone camera + Visual Look Up or Lens + free tier of one assistant + shared photo album + a free form with photo upload | $0 |
| About $20 | Above + one paid assistant plan for higher photo and image-edit limits | About $20 |
| Already paying for grooming software | Turn on photo fields in online booking and the report card; add one assistant plan | $0-$20 extra |
| Multi-location | Platform report cards at every site + assistant API pre-labelling new-pet photos into a review queue | Usage-based; estimate under $50 a month at 500 photo sets (unsourced estimate) |

## How a groomer makes money with this

- **Do not add a vision-specific subscription.** Use what is free or already paid for; the return comes from the photo habit, not the tool.
- **Check your grooming software today** for two settings: a required pet photo on new-client booking, and a report card with before / after photos. Turn both on, with the rebook link only for clients who agreed to marketing texts and the same public review link for every client ([how to check](before-after-automation.md)).
- **Keep one $20 assistant plan** if you process enough photos or want style previews, for the person who reads them.
- **Re-check this list every six months.** The one change worth watching for is a grooming platform adding photo analysis inside the booking flow, because that would remove the copy-paste step.
- **Ask every vendor for a test on 20 of your own dogs** before paying for any "AI vision" feature.
