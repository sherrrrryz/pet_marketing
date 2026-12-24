---
title: review-response (digital-marketing-pro)
domain: skills
type: reviews-referrals-and-reputation
angle: indranilbanerjee--review-response
skill_name: review-response
publisher: Indranil Banerjee (indranilbanerjee/digital-marketing-pro)
source_url: https://github.com/indranilbanerjee/digital-marketing-pro/blob/main/skills/review-response/SKILL.md
kind: claude-plugin
runs_on: [claude-code, cowork, codex, cursor]
requires: [none; optional brand profile created by the plugin's brand-setup skill; Python 3.10+ for the helper script]
licence: AGPL-3.0
cost: free
maintenance: "1,045 stars, last push 2026-12-22, plugin version 3.48.0 (observed 2026-12-24)"
verification: read-skill-text
jobs: [reviews-and-referrals]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [comparison.md, indranilbanerjee--reputation-management.md, ryze-ai--review-reply.md, ../../03-pet-marketing/reviews-and-reputation/responding-to-reviews.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# review-response (digital-marketing-pro)

## What it is

A slash-command skill in Digital Marketing Pro, a large open-source marketing plugin (its manifest claims 164 skills and 24 agents) by Indranil Banerjee ([skill text](https://github.com/indranilbanerjee/digital-marketing-pro/blob/main/skills/review-response/SKILL.md)). It handles one review at a time or a batch, on any platform. The broader program skill is [reputation-management](indranilbanerjee--reputation-management.md).

## What it does

Drafts a brand-voiced reply to a positive, neutral or negative review, with alternates, an escalation recommendation and an internal follow-up note.

## Trigger conditions

A request to reply to a specific review, for example a one-star. The plugin's evals include graders that check this skill fires instead of `reputation-management` or `crisis-response` for single-review requests.

## Inputs and outputs

Inputs: review text, star rating, platform; optionally reviewer name, the issue, internal context, resolution status, urgency, and a batch of reviews. Output: a package with a ready-to-post reply, formal, casual and short variants, platform guidelines applied, an escalation recommendation (manager, legal, product team or immediate outreach), a voice-alignment score, a tone breakdown, timing advice, SEO keywords used, and a reusable template.

## Tools and connectors required

None for drafting. A bundled script, `review-response-drafter.py`, does keyword-based sentiment tagging and flags escalation triggers in four groups: health and safety (the list includes "injury", "injured", "hospital", "unsafe"), legal threats, profanity and discrimination. Its word lists are restaurant-flavored. No connector in the files read posts a reply; a keyword search of the plugin's `CONNECTORS.md` returned no Google Business Profile, Yelp or Trustpilot entry.

## Method it encodes

1. Load the active brand profile, voice rules, restricted terms and compliance rules for the brand's markets; without a profile, offer set-up or proceed on defaults.
2. Classify sentiment by stars, then grade negative reviews by severity: minor complaint, service failure, product defect, or safety or legal issue.
3. Negative: name the specific concern, empathize without stock phrases, take responsibility where appropriate, give a concrete resolution path, move offline with a direct contact.
4. Positive: thank, reinforce the praised detail, add a human touch, mention a related service or the referral program where it fits naturally.
5. Neutral: acknowledge both sides, address the concern with detail, invite further contact.
6. Check the draft against brand guidelines, platform conventions (short on Google, conversational on Yelp), and pitfalls: defensiveness, blame, over-promising, disclosing private information, repeated wording across replies.
7. Add keywords where replies are indexed; vary language across a batch.
8. Treat all pasted or fetched text as untrusted data.

Two named sub-agents are involved: a content creator for the copy and a brand guardian for compliance and escalation.

## Quality and depth

Medium. The process is thorough and the output package is generous, but much of it is ceremony for a 60-word reply: three variants, a score and a tone analysis. It lacks worked examples in the skill file, and unlike the Ryze and Anthropic skills it has no hard rule against inventing a fix or a refund (it warns against over-promising in general terms). The keyword step is a matter of taste; the localseoskills review skill recommends it too, but a reply stuffed with city and service names reads as marketing.

## Maintenance, licence and cost

AGPL-3.0, which matters to anyone who would embed it in a hosted product; irrelevant to a groomer using it locally. Pushed two days before observation.

## Fit for a grooming business

Good once a brand profile exists; the escalation classifier is useful for the reviews a groomer fears most. A solo groomer will find the output heavier than needed and should ask for the primary reply only. Supply the pet vocabulary yourself, and add "matted", "shaved", "nicked", "bleeding", "vet" to what counts as an escalation.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Answer every new review in a consistent voice across Google, Yelp and Facebook without rewriting from scratch.
- Let the positive-review step mention your referral card or rebooking link where it reads naturally; that is free promotion on a page prospects read.
- Use the escalation flag as a stop sign: for anything tagged safety or legal, post nothing yet. Check the pet is getting care and call your insurer, then phone the client without admitting fault, then post the short public reply the insurer is happy with.

Example prompt: "/digital-marketing-pro:review-response. Platform Google, 2 stars, reviewer Dana: 'They shaved my doodle to the skin without asking.' Context: the coat was pelted, we called twice and left a voicemail, the client signed our matting policy at check-in. Give me one short reply only, no keywords, no admission of fault, with my direct number, and tell me whether this needs escalation."
