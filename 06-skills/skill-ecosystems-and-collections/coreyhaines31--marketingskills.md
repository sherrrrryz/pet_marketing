---
title: marketingskills (Corey Haines)
domain: skills
type: skill-ecosystems-and-collections
angle: coreyhaines31--marketingskills
skill_name: marketingskills (plugin name marketing-skills)
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills
kind: skill-pack
runs_on: [claude-code, claude-ai, codex, cursor, perplexity, any-agent-skills-client]
requires: [none; optional API keys for the bundled tool integrations]
licence: MIT
cost: free
maintenance: "68.2k stars, 10.2k forks, last push 2026-12-22 (gh api, 2026-12-24); 7.8M installs shown on skills.sh"
verification: read-skill-text-partial
unread: "most individual skills in the pack; this entry judges the pack as a whole"
jobs: [fill-the-book, raise-prices-and-upsell, reviews-and-referrals, run-ads, get-found, rebook-and-retain, report-results]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [alirezarezvani--claude-skills.md, openclaudia--openclaudia-skills.md, classicchins--compounding-marketing.md, comparison.md, ../strategy-and-planning/, ../content-and-copy/, ../email-and-sms/]
sourcing: web-researched
last_updated: 2026-12-24
---

# marketingskills (Corey Haines)

## What it is

The most-used community marketing pack: [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills). Its individual skills are filed in the other categories; this file treats it as a pack.

## What it does

53 skills in the repo tree on 2026-12-24 (skills.sh shows 73, which appears to include names retired in the v2.0 rename). The README's nine groups: conversion optimization, content and copy, SEO and discovery, paid and distribution, measurement and testing, retention, growth engineering, strategy and monetization, sales and RevOps. Names relevant to a groomer include `sms`, `emails`, `referrals`, `offers`, `pricing`, `ads`, `ad-creative`, `social`, `schema`, `seo-audit`, `ai-seo`, `churn-prevention`, `popups`, `copywriting`, `customer-research`, `marketing-plan`, `marketing-ideas`.

## Trigger conditions

Descriptions follow one pattern: "when the user wants X, or asks Y", followed by pointers to the neighbouring skill for adjacent requests, which reduces mis-fires across 53 skills.

## Inputs and outputs

Input: the shared context file plus the request. Output: markdown plans, copy, audits and checklists.

## Tools and connectors required

None required. The repo also carries a `tools/` directory with a registry, small CLI wrappers under `tools/clis/` (Ahrefs, ActiveCampaign, Buffer, Calendly and others visible) and 153 paths under `tools/integrations/`. Skills degrade to reasoning from what the user provides.

## Method it encodes

- **One foundation file.** The `product-marketing` skill creates `.agents/product-marketing.md`; the README states every other skill checks it first. Its fifteen sections cover product, audience, personas (marked B2B only), pains, competitors, differentiation, objections, switching dynamics, customer language, brand values and voice, proof points, goals, optional paid ads, and learnings. It supports per-client folders for agencies.
- **Skills as chapters.** Each is a compact playbook. `referrals` (about 10 KB, read for this file) walks from program type and product fit to trigger moments, share mechanism, incentive structure, optimization tests and metrics.
- **Cross-references instead of orchestration.** No router or sub-agents; skills hand off by naming each other.
- **Engineering hygiene.** Trigger evals, tool-awareness evals, validation scripts, a hidden-content check and version notes are all in the repo tree.

## Quality and depth

Consistently medium-deep, opinionated in a mainstream growth-marketing way, and the best maintained of the community packs. 614 paths under `references/` folders and 258 eval-related paths in the tree. The weakness for this project is vocabulary: signups, paywalls, onboarding, activation, churn, programmatic SEO. There is no local-SEO, Google Business Profile, review-response or appointment-rebooking skill. One exception to the SaaS-only pattern worth noting: the `sms` skill (opening sections checked) puts US TCPA consent, opt-in disclosure and 10DLC registration first, though its examples are for direct-to-consumer brands and apps.

## Maintenance, licence and cost

MIT, free, pushed two days before review. Widest install surface of any pack here: `npx skills`, Claude Code plugin, Codex plugin, ZIPs for Claude web and Perplexity, SkillKit, clone or submodule.

## Fit for a grooming business

Useful as the method library, not as the agent's skeleton. About a third of the skills transfer with a reframed context file (replace "product" with service menu, "ICP" with pet-owner segments, "churn" with lapsed clients). About a third are irrelevant (`aso`, `paywalls`, `revops`, `cold-email`, `prospecting`, `programmatic-seo`, `free-tools`). A groomer filling in the context file should skip the B2B persona section and add service area, booking link, rebooking intervals and policies.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Have someone read the skills you want first, then install that exact version. Install only: `product-marketing`, `offers`, `pricing`, `referrals`, `sms`, `emails`, `social`, `copywriting`, `ads`.
2. Write the context file once with real client phrases from your reviews.
3. Use `pricing` and `offers` before a price rise; `referrals` to design a give-one-get-one; `sms` for rebooking and win-back texts, sent only to clients with a recorded written opt-in, with an opt-out line.

Example prompt: "Using my product-marketing context, design a referral offer for a mobile groomer with a full Saturday book and empty weekday mornings. No rewards for vets or clinic staff, none tied to a review, and it must still leave a profit after the discount."
