---
title: brand-voice (arnabbagxd/Brand-building-skills)
domain: skills
type: content-and-copy
angle: arnabbagxd--brand-voice
skill_name: brand-voice
publisher: arnabbagxd
source_url: https://github.com/arnabbagxd/Brand-building-skills/tree/main/skills/brand-voice
kind: skill-pack
runs_on: [claude-code, codex, cursor, any-agent-skills-client]
requires: [none]
licence: MIT
cost: free
maintenance: "1.0k stars, last push 2026-11-06, skill v1.0.0 (observed 2026-12-24)"
verification: read-skill-text
jobs: [fill-the-book]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [anthropic-marketing--brand-review.md, tribe-ai--brand-voice.md, blader--humanizer.md, comparison.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# brand-voice (arnabbagxd/Brand-building-skills)

## What it is

A single-file skill in [arnabbagxd/Brand-building-skills](https://github.com/arnabbagxd/Brand-building-skills), a pack covering brand strategy, naming, identity, voice and messaging. The rest of the pack (identity, guidelines, naming, positioning) belongs to the design-and-brand and strategy categories; this skill is filed here because it produces the written voice guide that every copy skill in this folder asks for.

## What it does

Defines how a brand writes: tone, vocabulary, style rules and channel adaptations, delivered as a guide any writer or agent can apply.

## Trigger conditions

"Brand voice", "tone of voice", "how should we write", "our copy doesn't sound right", onboarding a copywriter, or having a brand strategy and wanting to turn it into writing rules.

## Inputs and outputs

Reads `.agents/brand-context.md` if the pack's context skill has created it. Otherwise asks seven things: name and category, personality as a person, audience and how they talk, positioning, four tone sliders (formal to casual, serious to playful, expert to accessible, corporate to human), brands whose voice the owner admires, and what the brand must never sound like. Output is an eight-part guide:

1. Voice overview paragraph and a one-sentence voice essence.
2. Tone dimensions, each with a position, what it means in practice and an example sentence.
3. Five or six voice qualities with a do and a don't.
4. Vocabulary: 10 to 15 words to use, 10 to 15 to avoid, and brand-specific terms such as what customers are called.
5. Style rules: sentence length, punctuation, capitalisation, numbers, contractions, humour.
6. Channel adaptations table (homepage, social, email, support, interface text).
7. Four or five before and after rewrites with a one-line reason each.
8. Things the brand never says, such as hollow hype, over-apology, corporate language and false urgency.

## Tools and connectors required

None.

## Method it encodes

The method is the template. Its opinions are few and sound: voice stays consistent while tone adapts by channel; every quality needs a counter-example so it cannot be misread; vocabulary lists are concrete; the guide must include rewrites, not just adjectives. It asks for admired brands and anti-examples, which gets better answers from a non-writer than "describe your voice". It does not analyse existing writing samples and has no enforcement or review step.

## Quality and depth

Shallow to medium (5 KB, no reference files or evals). It is essentially a well-chosen output specification. That is enough for the job: the model fills the template competently, and the before and after section forces specificity. Compared with [anthropic-marketing--brand-review.md](anthropic-marketing--brand-review.md), which contains a similar framework plus the review process, this is the lighter, creation-only option. Compared with [tribe-ai--brand-voice.md](tribe-ai--brand-voice.md), it needs no connectors and no source documents.

## Maintenance, licence and cost

MIT, free, last pushed November 2026. Version 1.0.0, so little revision history.

## Fit for a grooming business

Good. A small salon needs a one-page voice guide, not a brand book, and this produces one from seven answers. The sliders and "never sound like" question suit an owner who knows what they dislike (scolding policy notices, cutesy pet puns, corporate filler) better than what they want. The "what we call customers" item is a real decision for a groomer: pet parents, owners, clients, families; pups, dogs, fur babies. The channel table should be re-labelled for a salon: website, Google Business Profile, text messages, review replies, policy notices, in-salon signage.

What the owner should add by hand, since the skill will not ask: two or three real messages they have sent, to anchor the guide in how they already write, and tone rules for the hard moments specific to the trade (matting, a nick or injury report, an aggressive-dog refusal, a no-show fee, a price increase, the death of a client's pet).

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- A written voice lets staff and AI tools write as the owner, which protects the personal relationship that keeps clients rebooking.
- Paste the finished guide at the top of every later request, or save it where other skills look for it, so service pages, policies and letters match.
- Decide once how firm the salon sounds about money and policies; consistent firmness reduces negotiation at the desk.

Example prompt: "Create a brand voice guide for my home-based grooming studio. Personality: the calm neighbour who happens to know everything about coats. Never sound like: a corporate chain, a scold, or a pun machine. Sliders: casual, mostly serious, accessible, very human. Add tone rules for matting conversations, price increases and no-show fees, and five before/after rewrites of my current policy page (pasted)."
