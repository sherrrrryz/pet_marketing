---
title: Tone of voice for messages to pet parents
domain: ai
type: personalized-pet-owner-messaging
angle: tone-for-pet-parents
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [_overview.md, prompts-and-templates.md, mistakes-and-failure-modes.md, breed-specific-content.md, ../pet-owner-trust-and-ai-acceptance/_overview.md, ../../ai-x-marketing/generative-copywriting/_overview.md, ../../risks-and-compliance/ai-disclosure-laws-by-state.md, ../../risks-and-compliance/hallucination-and-brand-risk.md, ../../../03-pet-marketing/price-increases-and-communication/, ../../../05-lead-conversion/pet-industry-specifics/pet-owner-trust-and-safety-questions/_overview.md, ../../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/_overview.md, ../../../03-pet-marketing/pet-owner-psychology-and-humanization/humanization-and-pet-parent-identity.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Tone of voice for messages to pet parents

AI makes it cheap to write a thousand messages. It also makes it easy to send a thousand messages that sound like a chatbot who loves exclamation marks. Pet owners hand you a family member; the voice has to sound like the person who holds the clippers. This file sets the rules a model needs so its drafts sound like your shop.

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## Who is reading

- In a July 2026 survey of 1,250 US dog and cat owners, 83.6% called their pet a family member and 55.8% said the pet is like a child to them ([Stacker](https://stacker.com/stories/pets/survey-more-80-pet-parents-consider-their-pets-be-family)).
- Pew's 2023 work is a useful check on the wording: 97% of US pet owners say the pet is part of the family, but only 51% say it is as much a family member as a human ([Pew Research](https://pewresearch.org/short-reads/2023/07/07/about-half-us-of-pet-owners-say-their-pets-are-as-much-a-part-of-their-family-as-a-human-member/)).

Read those together: nearly every client is warm about their pet, and about half go all the way to "fur baby". The other half includes the retired farmer with a working Aussie who will wince at "pawsome". The default voice has to work for both, with the cute level turned up only where the client has shown they like it.

## The five voice rules

1. **Write as a named person.** "It's Marisol at Wag & Co" outperforms "Wag & Co Grooming" because the client knows Marisol's hands (unsourced estimate; test it). Sign the usual groomer where possible.
2. **The pet is the subject, by name.** "Bella's coat" not "your pet's coat" or "your dog". Use the name once or twice, not in every sentence.
3. **One observation, one ask.** Show you know the animal with a single specific detail, then ask for one thing.
4. **Plain words, short sentences.** A text is two to four sentences. No marketing phrases: "exclusive offer", "don't miss out", "treat your furry friend".
5. **Warm, not gushing.** One exclamation mark at most. Zero or one emoji, and only if the shop already uses them.

## Three registers

The samples show tone only. As sent, a rebooking text also needs the shop name and "Reply STOP to opt out".

Pick a default and let staff set a per-client override (a simple field: tone = playful, warm, plain).

| Register | Who it suits | Sample: rebook nudge for a 7-week doodle |
|---|---|---|
| **Playful** | Clients who dress the dog, sign texts from the dog, use emoji with you | "Bella's curls are plotting something behind her ears. Week 7 is when they start to felt. Marisol has Thursday 10:30 with her name on it. Shall I book it? Any health change or bite since last time?" |
| **Warm** (default) | Most clients | "Hi Dana, it's Marisol. Bella's at week 7, which is when her coat starts to tangle behind the ears. I have Thursday 10:30 or Saturday 9. Want one? Any health change or bite since last time?" |
| **Plain** | Working-dog owners, older clients, anyone who replies in two words | "Hi Dana, Marisol at Wag & Co. Bella is due for her groom. Thursday 10:30 or Saturday 9:00? Any health change or bite since last time?" |

How to detect the register: read the client's own texts. Emoji and pet-voice replies mean playful; "ok thx" means plain. A language model can sort the last five inbound texts per client into the three registers in one pass (prompt in [prompts-and-templates.md](prompts-and-templates.md)); review the "playful" list by eye since that is the risky one to get wrong.

## Word list

| Use | Avoid | Why |
|---|---|---|
| the pet's name; "pup", "dog", "cat" | "your pet", "your animal", "your fur baby" (unless the client says it) | Generic, or presumptuous |
| "pet parent" in public marketing; the owner's first name in messages | "owner" in warm copy; "mom/dad" unless the client uses it | "Mom" misfires with grandparents, men who are not "dad", and people who dislike it |
| "spa day", "groom", "tidy", "freshen up" | "service appointment", "procedure" | Clinical |
| "we noticed", "worth showing your vet" | "diagnosed", "infection", "prevents", "treats" | Not your call to make |
| "tangles", "the coat is starting to felt" | "matted because it wasn't brushed" | Blame loses clients |
| "comfort trim", "short and comfortable" | "we had to shave her" | Same act, different feeling |
| "senior", "distinguished", "at her own pace" | "old", "elderly", "while she still can" | Owners of old dogs are already counting |
| "on us", "a little something for" | "FREE!!!", "limited time", "act now" | Sounds like a blast |
| a real time and day | "soon", "at your convenience" | Specific is easier to answer |

## Sensitive situations

| Situation | Rule | Example |
|---|---|---|
| **A pet has died** | Stop all automated messages the same day. One handwritten card or a personal text from the groomer, no offer, no "when you get a new pup". Never use AI to write it without the groomer editing it | "Dana, we just heard about Bella. Six years of Thursday mornings with her. She was a joy on my table. Thinking of you. Marisol" |
| **Multi-pet household after a loss** | Suppress the deceased pet, keep the other, and do not mention the sibling's absence in campaigns | |
| **Matting / shave-down** | No shame, explain the coat, offer a plan | "Bella's coat had tightened right to the skin, so we took her short to keep her comfortable. If her skin looks red or sore, please call your vet and let us know. It will take a couple of months or more to grow back. A 5-week cycle makes it much easier to keep the fluff next time" |
| **Health observation** | One-to-one, same day, factual, from the groomer. Never in a campaign. Bleeding, an injured or squinting eye, trouble breathing, collapse, a seizure, pale or blue gums, a swollen belly, overheating or sudden lameness: no text, phone the owner and a vet at once | "While drying Max I noticed a small lump on his left hip. It may be nothing, but worth showing your vet" |
| **Aggressive or anxious pet** | Describe the plan, not the fault | "Max finds the dryer stressful, so we towel and air-dry him. It adds 20 minutes" |
| **Price increase** | Plain register, early notice, no apology spiral | See [price-increases-and-communication](../../../03-pet-marketing/price-increases-and-communication/) |
| **Late or lapsed client** | No guilt | "We miss Bella" not "It's been 14 weeks" as an accusation |
| **Senior pet birthday** | Celebrate, skip the number past about 13 | "Another year of being the best boy" |

Chewy is the reference case for the first row. Its practice of sending flowers, cards and even painted portraits to customers whose pets have died became widely known in 2022 after one customer's post drew more than 600,000 likes ([Fortune](https://fortune.com/2022/06/17/chewy-dog-personal-gifts-viral-tweet-pet-paintings/)). A groomer who knew the animal personally can do this more credibly than a retailer, for the cost of a card and a stamp. It is not a tactic to automate.

## Do you say it was written by AI?

The research points one way. In an Adobe Express survey of 1,007 US consumers, 46% said they would be more likely to unsubscribe from a brand email that was clearly AI-written, and about 18% said they already had ([Adobe](https://www.adobe.com/express/learn/blog/ai-marketing-emails)). A 2026 YouGov figure cited by MarTech found 32% would trust a brand less on learning its content was AI-generated against 15% more ([MarTech](https://martech.org/consumers-like-ai-content-until-they-know-its-ai/)). These are vendor or vendor-cited surveys.

Practical position for a groomer:

- A template that a human approved and that merges real facts about the pet is your message. The groomer whose name is on it should have read the template and be willing to stand behind it.
- Never fake a personal moment. Do not have a model write "I was thinking about Bella today" for 400 clients.
- A live AI agent that converses with clients is a different matter: several states have chatbot-disclosure rules, and clients should know when they are talking to a bot. See [ai-disclosure-laws-by-state.md](../../risks-and-compliance/ai-disclosure-laws-by-state.md) and [pet-owner-trust-and-ai-acceptance](../pet-owner-trust-and-ai-acceptance/_overview.md).

## Spotting and fixing AI-sounding drafts

| Tell | Example | Fix |
|---|---|---|
| Greeting-card opener | "We hope this message finds you and Bella well!" | Delete; start with the point |
| Pun stack | "Pawsitively fur-tastic news!" | One pun per month, maximum |
| Three adjectives | "soft, shiny and healthy coat" | One concrete result: "no tangles behind the ears" |
| Vague benefit | "keep Bella looking and feeling her best" | Name the thing: "before the armpits mat" |
| Fake urgency | "Spots are filling fast!" | A true fact: "Marisol has two openings next week" |
| Over-personalization | Name, breed, age, last service and neighbourhood in one text | One detail |
| Long | 600 characters | Cut to under 300 for a text |

A fast test: read the draft aloud at the front desk. If the groomer would not say it to the client's face at pickup, rewrite it.

## The voice card

Give the model a short, fixed description of your voice with every request. Fill this in once (full prompt in [prompts-and-templates.md](prompts-and-templates.md)):

```
VOICE CARD - [Shop name]
We sound like: [groomer first names], small local shop, [city]. Friendly neighbour who knows your dog.
Default register: warm. Sentences under 15 words. Texts under 300 characters.
Always: pet's name, one specific detail, one clear ask with a real day/time, the shop name,
  "Any health change or bite since last time?" in any text that offers a visit,
  sign with the groomer's first name. Marketing texts also end "Reply STOP to opt out"; never cut it.
Never: "furry friend", "fur baby", "pawsome", "treat your pet", "exclusive", "limited time",
  more than one "!", more than one emoji, health claims, blame for matting, guilt for being late.
Three messages we actually sent and liked (client names removed):
1. [paste]
2. [paste]
3. [paste]
```

The three real examples do more than any adjective list. Pull them from texts the groomer wrote by hand and got warm replies to.

Why this tone works is explained in [humanization and pet parent identity](../../../03-pet-marketing/pet-owner-psychology-and-humanization/humanization-and-pet-parent-identity.md).

## How a groomer makes money with this

- Write the voice card today using three real messages that clients answered warmly, and paste it into every AI request.
- Set a tone field per client (playful, warm, plain); default to warm.
- Sign messages with the usual groomer's first name and give a real day and time. Specific asks get more replies than open ones.
- Rewrite the matting and "overdue" messages first. Those two decide whether a client stays after an awkward visit.
- Put the deceased-pet rule in staff training: status changed the same day, one card from the groomer, nothing automated.
- Review one week of outgoing messages a month against the "tells" table and retire any template that sounds like a blast.
