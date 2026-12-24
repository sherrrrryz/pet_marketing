---
title: AI foundations for grooming business owners - overview
domain: ai
type: foundations
angle: overview
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [ai-in-plain-english.md, model-families-and-assistants.md, prompting-basics.md, context-and-memory.md, limits-and-hallucination.md, privacy-basics.md, playbook.md, by-business-type.md, revenue-impact.md, glossary.md, ../tools-landscape/_overview.md, ../prompt-library/_overview.md, ../adoption-roadmap/_overview.md, ../risks-and-compliance/compliance-checklist.md, ../../02-pet-grooming/unit-economics/fundamentals-and-key-ratios.md, ../../03-pet-marketing/rebooking-and-retention/_overview.md, ../../01-marketing/lapsed-customer-reactivation/_overview.md, ../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# AI foundations: overview

> **Safety first, on every script, price and time below.** A hurt or unwell pet: vet now, no slot, no waiting for a callback. A mat circling a leg, tail, ear or neck, or sores, swelling, a bad smell or maggots: vet first, no clipping. Before you give a time, ask a new pet's owner about bites, health, age and vaccines; ask a regular, "Any change in health, or any bite, since last time?" A bite that broke skin: refer to a vet clinic that grooms. A serious health problem: the vet's OK first. No clear answer: no time yet. Voicemails, automatic texts, forms, booking pages and AI tools must say or ask this themselves. More: [rules for every page](../../BEFORE-YOU-ACT.md).

## What this type is

The ground floor of the AI domain. It explains, for an owner with no technical background, what today's AI is (chat assistants, agents, voice AI, vision), which assistant to use and what it costs, how to ask it for things, how to make it know your business, where it gets things wrong, and what is safe to share with it. Every other type in `04-ai/` assumes this material.

It is written as of 24 Dec 2026. Model names and plan prices move monthly; the principles (give it your facts, check what it gives back, keep judgement about dogs and money human) do not.

## Why it matters for grooming revenue

Foundations do not make money by themselves. They decide whether everything built on top does.

- **A fact sheet and a few saved prompts** turn a generic chatbot into something that drafts rebooking texts, review replies and price-increase notices in your voice with your real prices. Those three documents drive retention and pricing, the two biggest levers a full or nearly full groomer has.
- **Knowing the limits** prevents the losses: invented prices honored at the counter, policies stated wrongly and then unenforceable, health advice that should have come from a vet.
- **Knowing the vocabulary** stops an owner paying $100-$300 a month for a tool that repeats what a $20 assistant does.

Survey context: about two-thirds to three-quarters of US small businesses report using AI in some form, yet in one large survey only 14% had built it into core operations ([Goldman Sachs, 2026](https://www.goldmansachs.com/pressroom/press-releases/2026/small-businesses-embrace-ai-but-need-training-and-support-to-fully-harness-it); [Gusto, 2026](https://gusto.com/resources/gusto-insights/smb-ai-use-2026)). The gap between trying it and running the shop with it is what this folder closes. The worked estimate in [revenue-impact.md](revenue-impact.md) puts disciplined foundations-level use at roughly 0-6% of revenue (unsourced estimate), with zero being the result when the habits lapse.

## Map of this folder

Read in this order if you are new. Most revenue-relevant first after the two orientation files.

| File | What it covers |
|---|---|
| [ai-in-plain-english.md](ai-in-plain-english.md) | The five kinds of AI a groomer meets, how a chat assistant actually works, what agents, voice and vision can and cannot do, mapped to grooming jobs |
| [playbook.md](playbook.md) | Seven-day plan from zero to five working habits: review replies, fact sheet, rebooking texts, pickup notes, weekly numbers. Includes a mobile-groomer dollar example |
| [prompting-basics.md](prompting-basics.md) | The GROOM brief framework, five habits, ten copy-paste starter prompts, a bad-answer diagnosis table |
| [context-and-memory.md](context-and-memory.md) | Projects, skills (which replace custom GPTs and Gems) and memory as of Dec 2026; the business fact sheet template; building and testing a "shop brain" in 45 minutes |
| [model-families-and-assistants.md](model-families-and-assistants.md) | ChatGPT, Claude, Gemini, Copilot and others: tiers, dated prices, free vs paid, which to choose, three shop budgets |
| [limits-and-hallucination.md](limits-and-hallucination.md) | How often AI is wrong, the eight failure modes in a grooming business with costs, the trust ladder, a 3-minute verification routine, a staff rule sheet |
| [privacy-basics.md](privacy-basics.md) | Training opt-out settings, the traffic-light rule for what to paste, a 10-minute setup checklist, five questions for AI vendors |
| [by-business-type.md](by-business-type.md) | Bottleneck, minimum stack, first three uses and dollar example for home-based, mobile, salon and multi-location |
| [revenue-impact.md](revenue-impact.md) | Small-business AI survey benchmarks, the four revenue channels, worked gains by shop type, habit and money metrics, a monthly ROI formula |
| [glossary.md](glossary.md) | About 70 terms in plain language with grooming examples, plus the question each vendor buzzword should trigger |

Standard angles merged rather than written separately: `fundamentals` is [ai-in-plain-english.md](ai-in-plain-english.md); `tools-and-vendors` is [model-families-and-assistants.md](model-families-and-assistants.md); `prompts-and-templates` is [prompting-basics.md](prompting-basics.md); `mistakes-and-failure-modes` is [limits-and-hallucination.md](limits-and-hallucination.md); `numbers-and-benchmarks` and `metrics` are in [revenue-impact.md](revenue-impact.md).

## The 3 highest-payoff actions

1. **Write the one-page business fact sheet and put it in a project** ([context-and-memory.md](context-and-memory.md)). Forty-five minutes, once. It is also the configuration file for every AI receptionist, chat widget and booking-software AI feature you later buy.
2. **Each week, send an AI-drafted rebooking text to clients who have just passed 8 weeks and agreed to marketing texts, leaving out anyone who has since opted out, lost the pet or has an open complaint** ([playbook.md](playbook.md), day 3). Email or call the others. In the worked example a solo mobile groomer books 5 of 46 at $110 = $550 in sales (about $470 kept) in the first week from 30 minutes of work (illustrative assumption, not a benchmark).
3. **Adopt the read-before-send rule and the no-diagnosis, no-invented-price rules** ([limits-and-hallucination.md](limits-and-hallucination.md)). It costs seconds per message and removes the failure modes that cost real money and trust.

A fourth for anyone fully booked: use prompt 3 in [prompting-basics.md](prompting-basics.md) to write the price-increase notice you have been putting off, and send it 30 to 60 days ahead.

## What this folder deliberately does not cover

| Topic | Where it lives |
|---|---|
| Vendor-by-vendor tools and prices beyond the general assistants | [../tools-landscape/_overview.md](../tools-landscape/_overview.md) |
| The full prompt collection | [../prompt-library/_overview.md](../prompt-library/_overview.md) |
| AI phone and voice agents | [../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md](../ai-x-pet-grooming/ai-receptionist-and-phone/_overview.md) |
| Text, chat and DM lead capture | [../ai-x-marketing/ai-lead-capture-chat-and-dm/_overview.md](../ai-x-marketing/ai-lead-capture-chat-and-dm/_overview.md) |
| AI features inside grooming software | [../ai-x-pet-grooming/grooming-software-ai-features/_overview.md](../ai-x-pet-grooming/grooming-software-ai-features/_overview.md) |
| Copy-paste automations | [../no-code-workflows/setup-and-tools.md](../no-code-workflows/setup-and-tools.md) |
| Law: texting, recording, disclosure, privacy, copyright | [../risks-and-compliance/compliance-checklist.md](../risks-and-compliance/compliance-checklist.md) |
| ROI models for paid tools | [../cost-and-roi/_overview.md](../cost-and-roi/_overview.md) |
| Staged rollout after week one | [../adoption-roadmap/_overview.md](../adoption-roadmap/_overview.md) |
| Build or buy | [../build-vs-buy/_overview.md](../build-vs-buy/_overview.md) |
| Connecting AI to booking data | [../data-and-integrations/_overview.md](../data-and-integrations/_overview.md) |
| Where this is heading | [../trends-and-outlook/_overview.md](../trends-and-outlook/_overview.md) |

## Neighbouring types in other domains

- Grooming numbers the AI work is meant to move: [../../02-pet-grooming/unit-economics/fundamentals-and-key-ratios.md](../../02-pet-grooming/unit-economics/fundamentals-and-key-ratios.md), [../../02-pet-grooming/capacity-scheduling/_overview.md](../../02-pet-grooming/capacity-scheduling/_overview.md), [../../02-pet-grooming/no-shows-deposits/_overview.md](../../02-pet-grooming/no-shows-deposits/_overview.md).
- What to say, before asking AI to say it: [../../03-pet-marketing/rebooking-and-retention/_overview.md](../../03-pet-marketing/rebooking-and-retention/_overview.md), [../../01-marketing/lapsed-customer-reactivation/_overview.md](../../01-marketing/lapsed-customer-reactivation/_overview.md), [../../01-marketing/reviews-reputation/_overview.md](../../01-marketing/reviews-reputation/_overview.md).
- Scripts to load into a fact sheet or project: [../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/_overview.md](../../05-lead-conversion/pet-industry-specifics/grooming-scripts-and-templates/_overview.md).
- Packaged agent skills that build on these basics: [../../06-skills/strategy-and-planning/anthropic-small-business--marketing-monday.md](../../06-skills/strategy-and-planning/anthropic-small-business--marketing-monday.md).

## Caveats on this folder

- Search results for vendor pricing pages and model names conflicted during research; affected claims are marked `(unverified - check vendor site)` in [model-families-and-assistants.md](model-families-and-assistants.md), [context-and-memory.md](context-and-memory.md) and [privacy-basics.md](privacy-basics.md).
- No grooming-specific study of AI's revenue effect was found. Dollar figures are worked examples with stated assumptions.
- Nothing here is legal advice.

## How a groomer makes money with this

1. **This week:** follow [playbook.md](playbook.md). Day 1 (review replies) and day 3 (rebooking texts) produce visible results for $0.
2. **This month:** keep the five habits and track the six numbers in [revenue-impact.md](revenue-impact.md). For a 3-groomer salon doing about $35,000 a month, the worked estimate is about $800 a month kept after groomer pay, supplies and card fees, from retained visits, a price increase that sticks and avoided misquotes, on $60-$90 of subscriptions (unsourced estimate).
3. **Before buying any AI tool:** read [glossary.md](glossary.md)'s vendor-question table and name your bottleneck using [by-business-type.md](by-business-type.md). Buy for the bottleneck only.
4. **Always:** AI drafts, a person approves; prices and policies come from the fact sheet; health questions go to a vet.
