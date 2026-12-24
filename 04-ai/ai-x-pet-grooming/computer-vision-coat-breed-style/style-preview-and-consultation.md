---
title: AI style previews and the grooming consultation
domain: ai
type: computer-vision-coat-breed-style
angle: style-preview-and-consultation
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: upsell
related: [_overview.md, what-is-real-vs-hype.md, tools-and-vendors.md, prompts-and-templates.md, mistakes-and-failure-modes.md, ../ai-client-communication-and-records/_overview.md, ../../ai-x-pet-marketing/ai-pet-photo-and-video-content/ai-enhancement-vs-authenticity.md, ../../risks-and-compliance/ftc-reviews-and-endorsements.md, ../../../03-pet-marketing/client-experience-as-marketing/first-visit-playbook.md, ../../../02-pet-grooming/service-menu/_overview.md, ../../../02-pet-grooming/customer-types-expectations/_overview.md, ../../../02-pet-grooming/customer-service-experience/managing-expectations-on-haircuts.md, ../../../02-pet-grooming/breed-coat-knowledge/doodles-and-poodle-mixes.md]
sourcing: mixed
last_updated: 2026-12-24
---

# AI style previews and the grooming consultation

The most expensive sentence in grooming is "that is not what I asked for." It produces free re-dos, refunds, one-star reviews and lost clients. Most of these disputes are vocabulary problems: the owner said "teddy bear" or "puppy cut" and meant something different from what the groomer heard. In one widely reported case a Missouri owner asked a new groomer for a "teddy cut" that her usual groomer did one way, and got a Newfoundland shaved only on the hind end ([Fox News](https://www.foxnews.com/lifestyle/dog-owner-laughing-groomer-pup-pantless-haircut.print)). Owner guides make the same point: the label does not specify ears, legs, face or body length ([Doodle Doods](https://doodledoods.com/how-to-tell-doodle-groomer-what-you-want-done)).

A picture of the owner's own dog in the proposed cut is a better shared reference than a word. In 2026 that picture can be generated in under a minute. It is a conversation aid and nothing more.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What exists (Dec 2026)

| Option | What it does | Cost | Notes |
|---|---|---|---|
| LoveGroom | Owner uploads a dog or cat photo, picks a haircut direction, gets a visual reference plus a "grooming brief" by body area (face, body, ears, feet, tail) to take to a groomer | Paid plans implied; no price found (unverified, check vendor site) | The listing itself states the limits of AI and that the groomer decides what is safe and achievable ([SaaSHub listing](https://www.saashub.com/lovegroom)) |
| PawGroom.AI | Upload a dog photo, preview 200+ styles, colors and accessories | No price found (unverified) | Developer claim from the maker's own post ([Hashnode](https://hashnode.com/posts/how-were-using-ai-to-reinvent-dog-grooming-with-pawgroomai/68e6e1969e9a2cb41557e5ba)); I found no independent review |
| "Pet Fresh Fade" on vo3ai.com | Turns a pet photo into a freshly-groomed-looking image | Unknown | Single promotional page, no reviews found ([vo3ai](https://www.vo3ai.com/tools/pet-fresh-fade)). Treat as a novelty |
| Image editing in a general assistant (Gemini, ChatGPT) | Upload the dog's photo and ask for an edit: "same dog, body clipped to about half an inch, round face, ears left long" | Free tiers exist; Google AI Pro is listed at $19.99 a month with higher image generation and editing limits ([Google Labs pricing](https://labs.google/fx/tools/video-fx/pricing)); ChatGPT Plus is about $20 a month ([TechRadar](https://techradar.com/ai-platforms-assistants/gemini/google-just-undercut-openai-with-a-usd4-99-gemini-plan-heres-whats-included)) | Most flexible; you control the wording. This is what most small shops should use |
| Your own photo library | Real photos of real dogs you groomed, sorted by coat type and style | Free | Still the most honest reference. AI previews supplement it |

None of these is built into a grooming booking platform as far as I could find. All of the above are aimed at pet owners or general users, not at salons.

## What the preview gets wrong

An image model draws a plausible groomed dog. It does not know what this coat can do.

- **It ignores coat condition.** It will happily show a fluffy one-inch teddy bear on a dog whose coat is pelted and must come off at a #10.
- **It ignores coat type.** A flat, sparse doodle coat cannot hold the round, dense head the image shows. A double coat will be drawn clipped short as if that were a normal style.
- **It changes the dog.** Faces get rounder, eyes bigger, colour more even. Owners then expect a prettier dog, not only a different haircut.
- **It invents length.** Hair cannot be added. A preview with longer ears or a fuller tail than the dog has today is a promise you cannot keep.
- **It varies run to run.** The same request can produce three different cuts. Generate two or three and pick the closest to what you would actually do.

## The consultation flow with a preview

Use it for new clients with long, curly or mixed coats, for style changes, and for any owner who uses a vague label. Skip it for regular maintenance grooms.

1. **Assess first.** Comb test, coat score (0-4 scale in [coat-and-matting-assessment.md](coat-and-matting-assessment.md)). If the score is 3 or 4, do not show a fluffy preview at all. Go straight to the shave-down conversation.
2. **Decide what is achievable** before generating anything: body length, head shape, ears, legs, feet, tail.
3. **Ask if you may use an AI tool on the dog's photo, then generate from your own description**, not the owner's wish. Example: "Edit this photo. Same dog, same pose and background. Body and legs clipped to about half an inch. Round face about one inch, clean around the eyes. Ears trimmed to the leather length. Tail left natural. Do not change the dog's colour, size, eyes or expression." More prompts in [prompts-and-templates.md](prompts-and-templates.md).
4. **Show two options at most**, side by side with a real photo from your library of a similar coat in that cut.
5. **Say the disclaimer out loud:** "This is a computer sketch to make sure we mean the same thing. Real hair will not match it exactly, and if I find mats under the surface I will ask you before going any shorter."
6. **Write the brief by body area** in the pet record: body length (blade or guard), head, ears, legs, feet, tail, sanitary. The written brief is the agreement. The picture is not.
7. **Get a yes** in writing or by text: "Confirming: half-inch body, round face, long ears, natural tail. Reply YES." Only a YES counts. If you later need to go shorter, ask again and wait for the answer.
8. **After the groom, send the real after photo** next to the before. Now the client's reference for next time is a real photo of their dog in your cut.

Step 8 matters most. After one visit you never need the AI preview for that client again; you have the real thing on file.

## Scripts

**Vague label.** "When you say teddy bear, different groomers mean different things. Let me show you two versions on a photo of Milo so we pick the one you have in mind."

**Unachievable request.** "I can show you that look, but his coat is matted to the skin in these areas, so today the kind option is a short reset. Here is what the short version looks like, and here is where we can get to in about 10-12 weeks if he comes in every 4 weeks for a bath and brush. Shall I go ahead with the short version?" (Clip only after a clear yes. Vet first if a mat circles a leg, tail, ear or neck, or there are sores, swelling, a bad smell or maggots.)

**Owner arrives with their own AI image.** "Thank you, that helps. Two things in this picture I cannot do with her coat: the ears are longer than hers are now, and her coat is wavier than this, so the head will be softer and less round. Here is what I can do."

**Reference photo is of another breed or a puppy.** "That is a puppy coat. Adult coat on this mix sits flatter. The closest version on her is this."

## Where the money is

**1. Fewer re-dos and refunds.** Assumptions for a 3-groomer salon at about 460 grooms a month and $76 average ticket: 1.5% of grooms end in a style complaint that costs a free fix or partial refund (unsourced estimate), about 7 a month. Each costs roughly 30 minutes of table time plus a $20 goodwill credit, call it $55. That is $385 a month. If briefs-by-body-area plus a preview for new long-coat clients cut that by half, the shop keeps about **$190 a month, $2,300 a year**, and avoids the handful of bad reviews that cost more than the refunds.

**2. Selling the maintenance schedule.** The "today's reset versus where we can get to" pair of images is a strong visual for pre-booking. If 55 matted dogs a month see that conversation and an extra 10% of them (5 or 6 dogs) move from a 10-week to a 5-week cycle, each adds about 5 visits a year at $76: 5.5 x 5 x $76 = about **$2,090 a year of added revenue per month of cohort**, about $900 kept, if you have the slots. It builds for two or three months only: after that the same matted dogs come round again, so do not multiply it by 12 (unsourced estimate of conversion; measure your own).

**3. Upsell of a style upgrade.** Showing a hand-scissored finish next to a clipper finish gives owners a reason to pay a scissoring add-on. Price and attach-rate guidance is in [add-ons-upsells](../../../02-pet-grooming/add-ons-upsells/_overview.md).

A paid consult ("style consult, $15, credited to the groom") is possible for large style changes. Most shops will do better giving the two minutes away and keeping the client.

## Using previews in marketing: be careful

An AI-edited picture of a dog in a cut you did not perform is not your work. Posting it as a result misrepresents your service. Federal rules on deceptive testimonials and endorsements are summarized in [ftc-reviews-and-endorsements](../../risks-and-compliance/ftc-reviews-and-endorsements.md). Instagram also announced in early December 2026 that realistic AI-generated images need a label or lose recommendation reach ([TechCrunch](https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/)). Simple rule: before / after posts are always real photos with nothing changed on the dog (crop, light and background only); previews are labelled "AI sketch" and used only inside a consult or an obviously playful post. More on that line in [ai-enhancement-vs-authenticity](../../ai-x-pet-marketing/ai-pet-photo-and-video-content/ai-enhancement-vs-authenticity.md).

Client photos are the client's property and may include people. Ask before uploading to a third-party tool if your intake form does not already cover it; see [privacy-and-client-data](../../risks-and-compliance/privacy-and-client-data.md).

Pair any preview with [managing expectations on haircuts](../../../02-pet-grooming/customer-service-experience/managing-expectations-on-haircuts.md), and with [doodles and poodle mixes](../../../02-pet-grooming/breed-coat-knowledge/doodles-and-poodle-mixes.md), where the gap between picture and coat is widest.

## How a groomer makes money with this

- **Replace style labels with a brief by body area** on every new long-coat client. This alone prevents most disputes, with or without AI.
- **Use the free image-edit feature of a general assistant** for previews. Do not pay for a dedicated pet preview app until one is inside your booking software.
- **Assess before you preview**, and never show a look the coat cannot do today.
- **Pair "today" with "in 12 weeks if you come every 4"** to pre-book the maintenance schedule at the first visit.
- **Send the real after photo and save it as the client's reference.** Next visit, the instruction is "same as last time", confirmed by a picture.
- **Keep AI previews out of your results feed.** Real photos sell; mislabelled AI images cost trust and reach.
