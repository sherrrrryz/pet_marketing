---
title: Brand governance when every location has an AI writing tool
domain: ai
type: ai-multi-location-and-franchise-ops
angle: brand-governance
applies_to: [multi-location]
revenue_lever: retention
related: [_overview.md, prompts-and-templates.md, local-pages-at-scale.md, mistakes-and-failure-modes.md, ../../ai-x-marketing/generative-copywriting/_overview.md, ../../ai-x-marketing/ai-review-management/_overview.md, ../../risks-and-compliance/tcpa-and-ai-calls-texts.md, ../../risks-and-compliance/ftc-reviews-and-endorsements.md, ../../risks-and-compliance/hallucination-and-brand-risk.md, ../../../01-marketing/positioning-branding/_overview.md, ../../../03-pet-marketing/reviews-and-reputation/_overview.md, ../../../02-pet-grooming/pricing/_overview.md, ../../../01-marketing/franchise-multi-location-marketing/brand-vs-local-split.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Brand governance when every location has an AI writing tool

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## The problem in one paragraph

Before 2023, off-brand local marketing was limited by effort: a manager had to write it. Now a manager can produce a week of posts, a price-increase text and twelve review replies in ten minutes, in whatever voice the tool defaults to, with whatever claims it invents. Brand governance for a chain used to mean a logo folder and a font rule. It now means controlling what the AI is told before it writes, and deciding which outputs need a second pair of eyes.

Why it is a revenue topic and not a design one: three kinds of AI-written content cost money directly. A wrong price or policy ("free nail trim with every groom") has to be honored or argued about at the desk. A health claim ("our de-shed treatment cures allergies") invites complaints. A texting campaign sent without proper consent can draw a statutory-damages claim.

## The three layers

### Layer 1: a brand kit written as AI instructions

A PDF brand book is written for designers. Write a second, shorter version for language models: one plain-text file, 600-1,000 words, that every manager loads as custom instructions, a Project or a skill (setup detail: [../../ai-x-marketing/generative-copywriting/_overview.md](../../ai-x-marketing/generative-copywriting/_overview.md)). Contents:

| Section | What to put in it |
|---|---|
| Who we are | Two sentences. Number of locations, what we are known for |
| Voice | 5 adjectives, 3 "we say / we don't say" pairs, reading level, emoji rule |
| Always true | Chain-wide policies in exact wording: deposit, late fee, vaccination, matting, cancellation |
| Never say | Medical or cure claims; "guarantee"; competitor names; breed stereotypes; discounts not on the approved list |
| Prices | "Never state a price. Say 'from $X' only if X is in the attached price sheet for this location" |
| Local variables | Location name, neighborhood, manager first name, groomer first names, hours. Filled per shop |
| Review replies | Length cap, sign-off, the rule for 1-2 star reviews (see Layer 2). Never mention a pet, service or visit the reviewer did not mention |
| Output rule | "If a fact is not in this file or the attachment, write [CHECK] instead of guessing" |

The last line matters most. A model told to mark gaps will produce drafts a manager can fix; a model left to fill gaps will produce confident fiction.

Version the file (v3, 2026-12) and keep one owner. When the deposit policy changes, the file changes the same day.

### Layer 2: locked, templated, free

Sort every kind of customer-facing content into one of three bins:

| Bin | Rule | Examples |
|---|---|---|
| **Locked** | Written once centrally. Locations cannot edit, AI or not | Price list, policies, waivers, legal footer, SMS opt-in wording, membership terms, incident and injury messages |
| **Templated** | Central template with local slots. AI may fill slots and vary wording inside the brand file | Location page, GBP description, monthly promo post, reminder texts (no offers in them), win-back texts (opted-in clients only, STOP line locked), hiring ads |
| **Free** | Local staff write, with the brand file loaded. Spot-checked after the fact | Daily social posts, before/after captions (owner's written yes on file), replies to 4-5 star reviews, community event posts |

Approval tiers that follow from the bins:

- Free: no approval. Central samples 5 items per location per month.
- Templated: approved once per template; local fills are not reviewed unless a slot contains a price or offer.
- Anything with a price, discount, health statement or a reply to a 1-2 star review: one named person approves before it goes out. Target turnaround under 4 business hours or managers will route around it.

Negative review replies get special handling because they are public, permanent and often about an injury or a specific employee. The AI may draft; a human who has checked what happened sends. Scenario prompts live in [../../ai-x-marketing/ai-review-management/_overview.md](../../ai-x-marketing/ai-review-management/_overview.md). Never have AI write or seed reviews; the FTC's rule on fake reviews is summarized in [../../risks-and-compliance/ftc-reviews-and-endorsements.md](../../risks-and-compliance/ftc-reviews-and-endorsements.md).

### Layer 3: checking after the fact

Reading every post from ten shops is not realistic. Sampling with AI is:

1. Monthly, export or copy the last 30 days of each location's GBP posts, social captions and review replies.
2. Run the brand-check prompt in [prompts-and-templates.md](prompts-and-templates.md): it compares each item against the brand file and returns only violations, ranked: price or policy errors first, claims second, tone last.
3. Verify the top items yourself. Send each manager at most three corrections. More than three and none are read.

Also check images. AI-generated dog photos passed off as your work are a trust problem; before/after photos must be real dogs you groomed. See [../../ai-x-pet-marketing/ai-pet-photo-and-video-content/_overview.md](../../ai-x-pet-marketing/ai-pet-photo-and-video-content/_overview.md).

## A one-page AI use policy for managers and franchisees

Copy and adapt:

> **Five Paws AI use policy, v1 (Dec 2026)**
> 1. Use AI tools for drafts. You are responsible for everything you publish or send.
> 2. Load the Five Paws brand file before writing anything customer-facing.
> 3. Never paste client names, phone numbers, addresses, payment details or pet medical notes into an AI tool that is not on the approved list.
> 4. Never publish a price, discount or policy that is not on the current sheet.
> 5. Never use AI to write, edit or request specific wording for customer reviews.
> 6. Replies to 1-2 star reviews, and any message about an injury, go to [name] before sending. If a pet is hurt or unwell now, do not wait for approval: tell the owner to call a vet at once, then tell [name].
> 7. Do not add contacts to text or email campaigns yourself. Marketing texts go out only from [platform], to clients who opted in.
> 8. Before/after photos are real, and posted only when the client has given written permission. AI images are allowed for illustrations and must not show a groom we did not do.
> 9. If an AI tool gave a client wrong information, tell [name] the same day and we will honor or correct it.
> 10. Approved tools: [list]. Ask before adding one.

Approved-tool lists matter for privacy: consumer chat tools on free plans may use inputs for training unless switched off. Detail: [../../risks-and-compliance/privacy-and-client-data.md](../../risks-and-compliance/privacy-and-client-data.md).

## Franchise-specific issues

**Control versus liability.** A franchisor wants consistency, but the more it directs franchisees' customer messaging, the more it can be treated as responsible for it. Under the TCPA, franchisor liability for a franchisee's texts turns on agency. In Thomas v. Taco Bell, the Ninth Circuit held the franchisor was not vicariously liable for a franchisee association's text campaign, while accepting that liability could rest on apparent authority or ratification on other facts ([Faegre Drinker summary](https://www.faegredrinker.com/en/insights/publications/2014/9/ninth-circuit-weighs-in-on-when-franchisors-may-be-liable-for-franchisees-unlawful-text-messaging-ca)). Another court dismissed a claim against Jiffy Lube where the franchisor showed it neither sent nor directed the messages ([National Law Review](https://natlawreview.com/article/tcpa-quick-hitter-court-dismisses-tcpa-complaint-against-jiffy-lube-finding-it-lacks)). These rulings predate AI texting tools; I found no 2025-2026 decision on AI-generated franchise messaging. Practical reading (mine, not legal advice): a franchisor that supplies templates is in a different position from one that picks the list, the timing and the content of each send. If the franchisor runs central campaigns, it should own consent records and opt-outs centrally too. Ask franchise counsel. Texting rules: [../../risks-and-compliance/tcpa-and-ai-calls-texts.md](../../risks-and-compliance/tcpa-and-ai-calls-texts.md).

**What goes in the operations manual.** Add an AI section: approved tools, the brand file, the locked/templated/free bins, data rules, who approves what. Franchise agreements usually let the franchisor update the manual; confirm with counsel that the change is within that right.

**Technology fees.** Franchisees already pay for the stack. As one data point, a summary of Scenthound's 2026 franchise disclosure document lists an ongoing technology fee of $675 a month from point-of-sale activation ([1851 Franchise](https://1851franchise.com/scenthound-franchise-costs-fees-profit-and-data-2730438)). A franchisor adding AI tools on top should show franchisees the unit-level payback, not just the feature list; use the model in [revenue-impact.md](revenue-impact.md).

**Local pricing.** Franchisees generally set their own prices; antitrust law limits what a franchisor can require (model knowledge; ask counsel). So "prices" in a franchise brand file is a per-location attachment owned by the franchisee, not a central list.

## What governance costs and returns

For the 5-salon chain: setup is about 6 hours for the brand file and policy, plus 2 hours a month for sampling. No software cost beyond the assistants managers already use.

The return is avoided cost, which is hard to prove. One way to size it: if each location honors one AI-invented freebie or wrong quote a month at $15, that is 5 x 12 x $15 = $900 a year. Trivial. The real exposure is the rare event: a single TCPA claim or a viral screenshot of a tone-deaf AI reply to a review about an injured dog. Statutory exposure numbers are in [../../risks-and-compliance/cost-of-getting-it-wrong.md](../../risks-and-compliance/cost-of-getting-it-wrong.md). Treat governance as cheap insurance plus time saved re-editing, not as a growth lever.

The marketing rules this enforces are in [brand versus local split](../../../01-marketing/franchise-multi-location-marketing/brand-vs-local-split.md).

## How a groomer makes money with this

1. Write the brand file this week. Start from the table above; it takes about two hours with an AI assistant interviewing you.
2. Sort your content into locked, templated and free. Lock prices, policies and SMS opt-in wording.
3. Name one approver for prices, offers and 1-2 star replies, with a 4-hour turnaround.
4. Hand every manager the one-page policy and the brand file in the same meeting, and watch each of them load it.
5. Run the monthly brand check. Correct three things per location, no more.
6. Franchisors: add the AI section to the operations manual and take the texting question to counsel before any central campaign tool goes live.
