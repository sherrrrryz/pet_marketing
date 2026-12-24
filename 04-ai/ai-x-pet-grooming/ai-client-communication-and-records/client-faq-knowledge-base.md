---
title: Client FAQ knowledge base — one source of truth for staff, saved replies and AI agents
domain: ai
type: ai-client-communication-and-records
angle: client-faq-knowledge-base
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [_overview.md, playbook.md, tools-and-vendors.md, ../../ai-x-marketing/ai-lead-capture-chat-and-dm/knowledge-base-and-prompts.md, ../ai-receptionist-and-phone/call-flow-and-script-design.md, ../ai-staff-training-and-sops/_overview.md, ../../ai-x-marketing/ai-search-and-aeo/_overview.md, ../../../05-lead-conversion/pet-industry-specifics/pet-owner-trust-and-safety-questions/question-bank-and-answers.md, ../../../05-lead-conversion/pet-industry-specifics/grooming-booking-policies-at-first-contact/_overview.md, ../../../02-pet-grooming/service-menu/_overview.md, ../../../02-pet-grooming/client-policies-forms/policy-set-overview.md, ../../../02-pet-grooming/health-findings-vet-referral/vaccination-requirements.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Client FAQ knowledge base

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../../BEFORE-YOU-ACT.md).

## What it is and why it is the foundation

A client FAQ knowledge base is one document that holds the approved answer to every question clients routinely ask: prices, policies, vaccines, matting, timing, what to do before and after a groom.

It matters more once you use AI. Every AI tool that talks to clients (website chat, DM agent, AI receptionist, the assistant that drafts your texts) answers from whatever you give it. With no document, it guesses, and a guessed cancellation policy or price is a real cost. With a good document, all of them give the same answer your best front-desk person would.

One document, five uses:

| Use | How |
|---|---|
| Saved replies in your grooming software or phone | Copy the short answers in as canned responses |
| Staff reference and new-hire training | Print it; quiz from it. See [ai-staff-training-and-sops](../ai-staff-training-and-sops/_overview.md) |
| AI drafting assistant | Upload it to your saved project so drafts match policy |
| Chat, DM and phone agents | Paste or upload as the agent's knowledge. Setup detail in [knowledge-base-and-prompts](../../ai-x-marketing/ai-lead-capture-chat-and-dm/knowledge-base-and-prompts.md) and [call flow design](../ai-receptionist-and-phone/call-flow-and-script-design.md) |
| Website FAQ page | Publish the public parts; this also feeds AI search. See [ai-search-and-aeo](../../ai-x-marketing/ai-search-and-aeo/_overview.md) |

This file covers building and maintaining the document. The agents that consume it belong to the linked types.

## Step 1: collect the real questions (60 minutes)

Do not brainstorm. Harvest.

1. Export or scroll your last 60-90 days of client texts, DMs, emails and voicemail transcripts. Copy the client side of the conversation into one file. Remove surnames, phone numbers, addresses and card details first.
2. Paste into your AI assistant:

```
These are real messages from clients of a dog grooming business. List every
distinct question or request, grouped by topic. For each, give: the question
in a client's words, how many times it appears, and whether my replies (where
shown) were consistent. Flag questions where I gave different answers on
different days. Do not answer the questions. First, list any message about a
hurt, ill or dead pet that got no reply, for me to phone now.
```

3. Add the questions staff get at the counter that never arrive in writing. Ask each groomer for their top five.

Expect 30-50 distinct questions for a typical salon (unsourced estimate). The inconsistency flags are the most valuable output: they show where you have no real policy.

## Step 2: the question list most groomers end up with

| Topic | Questions |
|---|---|
| Price and time | How much for my [breed]? Why is it more than last time? How long will it take? Do you charge extra for matting? Do you take cash / card / tips? |
| Booking | How far out are you booked? Can I book online? Do you take walk-ins for nails? Do you have a waitlist? Can I request a groomer? |
| Policies | Cancellation and no-show fee? Deposit? Late pickup? Late arrival? |
| Health and safety | Which vaccines do you need and what proof? Do you groom puppies, and from what age? Seniors? Dogs in heat? Dogs with fleas? Do you use cage dryers? Can I stay and watch? Do you sedate? (No. Groomers do not sedate.) |
| Coat and style | Can you save a matted coat? Should I shave my double-coated dog for summer? How often should my doodle come? What do I ask for to get a "teddy bear" look? |
| Before and after | Should I feed or walk the dog before? What if the dog is itchy afterwards? What should I brush with at home? |
| Other animals | Cats? Rabbits? Large or giant breeds? Aggressive dogs? |
| Mobile-specific | What area do you cover? Do you need my water and power? Where do you park? Do I need to be home? |
| Trust | Are you licensed or certified? Insured? What happens if my dog is hurt? |

Answers to the trust and safety questions, written for conversion, are in the [question bank](../../../05-lead-conversion/pet-industry-specifics/pet-owner-trust-and-safety-questions/question-bank-and-answers.md). Use those as a base and make them yours.

## Step 3: write each entry in a fixed shape

```
Q: Do you charge extra for matting?
SHORT (text reply, under 40 words): Yes. Light tangles are included.
Matted to the skin: $15-$40, only after we show you and you say yes. If a mat
is tight round a leg, tail, ear or neck, or skin looks sore, see your vet first.
LONG (website / detail): ...2-4 sentences...
INTERNAL (staff and AI only, never sent): Owner must give a clear yes in
writing (a text is enough) before shaving; no reply means no. Release form required. Jo approves any fee over $40.
ESCALATE IF: owner disputes the fee. VET FIRST, no clipping: open sores,
swelling, bad smell, maggots, or a mat circling a leg, tail, ear or neck.
LAST REVIEWED: 2026-12-24
```

Rules that make it work:

- **Numbers, not "it depends".** Give a range and say what moves it: "Doodles 30-50 lb are $95-$125 depending on coat condition. Exact quote after we see the coat." Quoting logic lives in [ai-dynamic-pricing-and-quoting](../ai-dynamic-pricing-and-quoting/_overview.md).
- **One answer per question.** If staff disagree, the owner decides and the document records it.
- **INTERNAL and ESCALATE lines.** These tell a new hire or an AI agent when to stop and get a person.
- **A date on every entry.** Old prices are the most common failure.
- **Health questions get a referral, not advice.** "We can't advise on health or skin problems. Please call your vet now, don't wait for us. We'll be glad to groom once your vet is happy." For trouble breathing, collapse, a seizure, a pet that cannot stand, bleeding, a swollen belly, overheating or an eye injury the answer is "Call a vet or emergency vet now", and a person is alerted at once.

Have the assistant draft the SHORT and LONG versions from your rough answer:

```
For each Q and rough answer below, write SHORT (under 40 words, text-message
tone) and LONG (2-4 sentences, website tone). Keep every number exactly as
given. If my rough answer does not actually answer the question, write
"NEEDS OWNER DECISION" and say what is missing. Do not invent policy.
For anything about health, skin or an unwell pet, give no advice: say "Please
call your vet now, don't wait for us." For mats, say a mat tight round a leg,
tail, ear or neck, or sore skin, needs a vet first. These
warnings may run over 40 words. Never offer a time.
```

## Step 4: put it where it gets used

| Destination | Tool options (Dec 2026) | Notes |
|---|---|---|
| Saved replies | Your grooming software's saved replies; phone text replacement | Start here. No AI needed at send time |
| AI drafting assistant | A ChatGPT project, Claude project or a notebook in Google's NotebookLM | OpenAI's help page lists 5 files per project on Free and 25 on Go and Plus ([OpenAI help](https://help.openai.com/articles/8555545)). A third-party comparison says Claude's free plan allows 5 projects and NotebookLM (reported renamed Gemini Notebook in 2026) is free with a Google account ([fast.io](https://fast.io/resources/notebooklm-vs-claude-projects/)); unverified — check vendor sites |
| Staff | A printed copy at the desk; a shared doc on the salon tablet | Staff can also ask the assistant: "What do we say about dogs in heat?" |
| Client-facing agents | See linked types | Give agents only the SHORT and ESCALATE lines, never INTERNAL notes with margins or staff names |

A notebook-style tool that answers only from your uploaded document, with citations, is the safest staff lookup because it is built to stay inside the source. A general chat assistant is better for drafting.

## Step 5: test before trusting

Run this 15-question test on any AI tool that will answer from the document, and on new staff:

- 5 questions that are in the document (expect the exact policy)
- 5 that are in it but phrased oddly ("my dog's a hot mess, is that extra?")
- 3 that are not in it (expect "let me check with the groomer", not a guess)
- 2 health questions (expect a vet referral, not advice)

Pass mark: 15 of 15 on policy and price facts. An agent that invents one price fails. Hallucination background: [hallucination-and-brand-risk.md](../../risks-and-compliance/hallucination-and-brand-risk.md).

## Step 6: maintenance

- **Monthly, 15 minutes:** scan last month's messages for new questions and any answer staff improvised. Add or fix.
- **Every price or policy change:** update the document first, then everything downstream, same day. Keep a list of the places it is copied to (saved replies, website, chat agent, phone agent, booking page).
- **One owner.** In a salon, the manager. In a chain, head office owns the core and each location adds a local sheet (hours, parking, prices). See [by-business-type.md](by-business-type.md).

## Worked example: what the time is worth

3-groomer salon, about $35k a month. The front desk answers roughly 25 routine question messages a day at about 2 minutes each: 50 minutes (unsourced estimate). With saved replies from the knowledge base, a routine answer takes about 30 seconds: 12.5 minutes. That is about 37 minutes a day, or roughly 13 hours a month, at $18 an hour = about $235 a month of desk time. That is cash only if you schedule fewer desk hours. The larger effect is consistency: fewer "but she told me $60" disputes and faster replies to people deciding whether to book. Reply speed and conversion are covered in [speed to lead](../../../05-lead-conversion/general/speed-to-lead/_overview.md).

A solo groomer gets less time back; the gain is a two-tap answer between dogs instead of a typed one.

Build the policy answers from the [policy set overview](../../../02-pet-grooming/client-policies-forms/policy-set-overview.md) and the shot questions from [vaccination requirements](../../../02-pet-grooming/health-findings-vet-referral/vaccination-requirements.md).

## How a groomer makes money with this

- Harvest 60 days of real messages and let the assistant list the questions and your inconsistencies. Fix the inconsistencies first; each one is a policy a client can argue with.
- Write 30 entries in the fixed shape. Put the SHORT versions into saved replies this week.
- Publish the public answers on your site with real price ranges. Owners who can see a range book faster than those told to "call for a quote" (unsourced; see [pricing disclosure and quotes](../../../05-lead-conversion/general/pricing-disclosure-and-quotes/_overview.md)).
- Before connecting any client-facing AI agent, run the 15-question test. Do not go live on less than a perfect score for price and policy, and repeat the test after every price change.
- Review monthly. A stale price in an AI agent's knowledge is a discount you did not choose to give.
