---
title: review-management (garrettjsmith / localseoskills)
domain: skills
type: reviews-referrals-and-reputation
angle: garrettjsmith--review-management
skill_name: review-management
publisher: Garrett Smith (garrettjsmith/localseoskills)
source_url: https://github.com/garrettjsmith/localseoskills/blob/main/skills/review-management/SKILL.md
kind: skill-pack
runs_on: [claude-code, cursor, codex, any agent that reads SKILL.md]
requires: [optional LocalSEOData MCP (credit-priced) for live review data; otherwise pasted numbers]
licence: MIT
cost: free skill; LocalSEOData calls cost credits (e.g. reputation_audit 30 credits per the pack's tool skill)
maintenance: "168 stars, last push 2026-12-21, skill version 1.2.1 (observed 2026-12-24)"
verification: read-skill-text
jobs: [reviews-and-referrals, get-found]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [comparison.md, boringmarketer--reviews.md, cluster--google-business-profile-mcp-servers.md, ../_taxonomy.md, ../../01-marketing/reviews-reputation/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# review-management (localseoskills)

## What it is

The review skill in `garrettjsmith/localseoskills`, a 40-skill local SEO pack written by a local-search practitioner ([skill text](https://github.com/garrettjsmith/localseoskills/blob/main/skills/review-management/SKILL.md)). The pack's `.mcp.json` wires one remote server, LocalSEOData. The rest of the pack is filed under `seo-and-local-seo/`.

## What it does

Builds a review strategy for a local business: generation plan, response templates, fake-review handling, monitoring cadence and 90-day targets, framed mainly as a local-ranking lever.

## Trigger conditions

Requests to get more reviews, answer reviews, handle negative or fake reviews, or manage reputation; phrases such as "star rating" or "get more Google reviews". Profile optimization is routed to the pack's `gbp-optimization` skill.

## Inputs and outputs

Asks for current review count, monthly velocity, top map-pack competitors' counts, who owns responses, and the main customer channel. Produces a review strategy document: landscape versus competitors, generation tactics, customizable response templates, monitoring responsibilities, 90-day targets.

## Tools and connectors required

Defaults to the LocalSEOData MCP server for data: `google_reviews`, `review_velocity`, `multi_platform_reviews` and `reputation_audit`, all read-only and priced in credits. Without it the skill works from numbers the owner supplies. **Nothing in the skill posts a reply or sends a request.** The sibling `gbp-api-automation` skill describes Google's API landscape for replying at scale, and the sibling `whitespark-tool` skill notes that Whitespark has no MCP server.

## Method it encodes

- Recency and steady velocity are treated as more important than total count; the skill states that rankings fall when new reviews stop. These are the author's practitioner claims, presented without links in the skill.
- Ask framework: pick the moment, ask in person first, follow up by text before email, give a direct Google review link, no incentives.
- Channel priority: Google, then the industry's own platform, then Facebook; do not ask on Yelp.
- Monthly cadence targets by business size (4 to 8 for a solo operator, 10 to 20 for a mid-size shop).
- A "what not to do" list: no buying, no gating, no in-office kiosks, no incentives, no staff reviews, no bursts.
- Response frameworks for positive and negative reviews, with timing targets (negative within 4 to 12 hours) and advice to work a keyword or location into replies.
- Fake reviews: flag, report with evidence, reply professionally, dilute with genuine reviews.
- A long section on non-US rules (health-practitioner testimonial bans in New Zealand, Australia, Ontario) and industry platform tables for healthcare, legal, home services, restaurants, automotive, real estate and finance.

## Quality and depth

Medium to deep: 14 KB, opinionated, with evals elsewhere in the repo. Strong on regulated professions abroad. Weak spots: **no pet or personal-care vertical in its industry tables**; ranking claims are unsourced; no FTC reference in this skill. One compliance inconsistency in the pack: this skill says not to gate, but the sibling `whitespark-tool` skill's best-practice list says not to send requests to known unhappy customers, which is selecting by expected sentiment.

## Maintenance, licence and cost

MIT, actively pushed (three days before observation). The skill is free; live data through LocalSEOData is paid per credit.

## Fit for a grooming business

Good. The ask framework and cadence targets work for a salon or mobile groomer as written. A groomer has to ignore the healthcare, legal and overseas sections and add their own platform list (Google first, then Yelp, Nextdoor and Facebook; see [platform rules](../../03-pet-marketing/reviews-and-reputation/platform-rules-google-yelp-nextdoor-facebook.md)). Treat "add keywords to replies" as optional; a reply that reads like SEO copy costs trust.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Set a 90-day target from the cadence table: a solo groomer aiming for 4 to 8 new Google reviews a month. Text the request only to clients who agreed to texts, with an opt-out line; ask the rest in person.
- Use the negative-review framework for a late-pickup or price complaint, then write replies to injury or shave-down disputes yourself, after checking the facts and calling your insurer if a pet was hurt.
- If you pay for LocalSEOData, run `review_velocity` quarterly against the two nearest competitors instead of counting by hand.

Example prompt: "Using review-management: I am a mobile groomer with 62 Google reviews, about 2 new ones a month. The two vans that outrank me have 140 and 210. Build me a 90-day review plan with an in-person ask when I hand the dog back at the door, a same-day text for clients who agreed to texts, with an opt-out line, and reply templates for praise, a pricing complaint and a matting shave-down complaint. No incentives and no filtering of who gets asked."
