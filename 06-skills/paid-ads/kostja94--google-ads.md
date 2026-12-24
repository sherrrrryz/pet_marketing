---
title: google-ads, meta-ads and paid-ads-strategy (kostja94/marketing-skills)
domain: skills
type: paid-ads
angle: kostja94--google-ads
skill_name: google-ads; meta-ads; paid-ads-strategy (plus 8 other paid-ads skills)
publisher: kostja94
source_url: https://github.com/kostja94/marketing-skills/tree/main/skills/paid-ads
kind: skill-pack
runs_on: [cursor, claude-code, openclaw]
requires: [none; reads a root project context file when present]
licence: MIT
cost: free
maintenance: "1.2k stars, last push 2026-12-12; google-ads v2.0.0, paid-ads-strategy v1.7.0 (observed 2026-12-24)"
verification: read-skill-text
jobs: [run-ads]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--ads.md, cluster--garrettjsmith-local-ppc-and-map-ads.md, comparison.md, ../../01-marketing/paid-search/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# google-ads, meta-ads and paid-ads-strategy (kostja94)

## What it is

The paid-ads group in kostja94's `marketing-skills` pack (160+ skills, positioned for Cursor, Claude Code and OpenClaw) at [github.com/kostja94/marketing-skills](https://github.com/kostja94/marketing-skills/tree/main/skills/paid-ads). The tree holds six platform skills (Google, Meta, LinkedIn, Reddit, TikTok, YouTube), five format skills (app, connected TV, directory listings, display, native) and a strategy skill. I read `google-ads` (8 KB) in full, and the openings of `meta-ads` (7 KB), `paid-ads-strategy` (13 KB) and `directory-listing-ads` (7 KB).

## What it does

- `paid-ads-strategy`: when to use paid ads, channel choice, budget allocation, and a product-market-fit testing mode.
- `google-ads`: account architecture, responsive search ads, negatives, Performance Max controls, bidding, consent and a pre-launch gate.
- `meta-ads`: objectives, Advantage+ set-up, creative variety, Pixel and Conversions API deduplication.
- `directory-listing-ads`: paid placements on software marketplaces such as G2 and Capterra, not local directories.

## Trigger conditions

Platform skills load for audit, set-up and optimization of that platform. The strategy skill loads on a long list of terms from "PPC" to "ad budget". Each skill has a table saying which sibling owns adjacent concerns.

## Inputs and outputs

Inputs: a root project file if present, otherwise facts from the user, with unknowns recorded (target cost per acquisition, sales cycle, monthly conversions, geographies). Output: scope, structure, keyword and negative plan, ad assets, a tracking checklist and review, kill and scale criteria, with observed data kept apart from proposals.

## Tools and connectors required

None. Tracking set-up and landing pages are delegated to two companion repositories by the same author.

## Method it encodes

The Google skill is compact and opinionated. It defines two modes. For small validation budgets: exact and phrase match Search only, and no Performance Max, because it spreads spend across low-intent display and video inventory with no search-term control. Budget is sized from expected cost per click and a target of roughly 100 to 200 high-intent clicks. For scaling: optimize to primary conversions only.

Other rules: separate brand, non-brand, competitor and retargeting; mine search terms weekly; never add "pricing" as a negative; use brand exclusions on Performance Max; flag brand terms over 30% of Performance Max conversions or any placement over 15% of spend; use manual or capped click bidding under 30 conversions a month. A pre-launch gate requires a verified test conversion. It forbids changing live budgets, bids, negatives or conversion settings without authorization.

## Quality and depth

Medium. Dense, clearly scoped, links to Google's help pages. No reference files, scripts or evals in the folders I listed. The strategy skill's small-budget mode ("$47–500") is about founders testing demand for an unbuilt product, not about a running local business.

## Maintenance, licence and cost

MIT, free, pushed 2026-12-12.

## Fit for a grooming business

Mixed. The pack is written for software companies: signup events, CRM pipeline, comparison pages, consent rules for European traffic. But the small-budget rule in `google-ads` is the clearest statement in any generic skill of what a groomer should do: Search only, tight match types, no Performance Max, manual or capped bidding below 30 conversions a month. That matches [paid search for groomers](../../01-marketing/paid-search/_overview.md). The "never negative pricing" rule also transfers, since "dog grooming prices" is a buying query. There is no Local Services Ads, call tracking or Business Profile content; for those use [local-ppc-ads](cluster--garrettjsmith-local-ppc-and-map-ads.md).

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Use the validation mode to size a first test: clicks needed times expected click cost gives the budget.
- Hold off Performance Max until Search is booking steadily.
- Run the pre-launch gate before the first dollar: test conversion seen, negatives applied, landing page matches the ad.

Example prompt: "Using the small-budget mode, plan a first Google Search test for my home-based grooming business. Expected click cost is about $4 and I can spend $400. Exact and phrase match only. Give me the ad groups, keywords, negatives to review, one ad each, and the kill and scale criteria for the first 100 clicks."
