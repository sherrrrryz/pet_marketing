---
title: reverse-engineer-marketing (coreyhaines31/marketingskills)
domain: skills
type: research-and-competitive-intelligence
angle: coreyhaines31--reverse-engineer-marketing
skill_name: reverse-engineer-marketing
publisher: Corey Haines (coreyhaines31/marketingskills)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/reverse-engineer-marketing
kind: skill-pack
runs_on: [claude-code, codex, cursor, gemini-cli, any agent that reads SKILL.md and can run Node scripts]
requires: [Node.js for the bundled script; optional paid SEO, ad and social data sources; the user's own Search Console / analytics for the gap step]
licence: MIT
cost: free skill; quick mode can stay at $0, full teardown uses paid calls under a default $5 cap
maintenance: "68.2k stars, last push 2026-12-22; skill metadata version 1.2.2 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its 42 reference files"
jobs: [get-found, fill-the-book, run-ads, reviews-and-referrals]
grooming_fit: 3
applies_to: [salon, mobile, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--competitor-profiling.md, cluster--digital-marketing-pro-competitor-skills.md, comparison.md, ../../03-pet-marketing/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# reverse-engineer-marketing (coreyhaines31/marketingskills)

## What it is

The largest research skill in the coreyhaines31 pack ([source](https://github.com/coreyhaines31/marketingskills/tree/main/skills/reverse-engineer-marketing)): a 29 KB `SKILL.md`, about a dozen method reference files, 31 industry packs, a Node script (`teardown.mjs`), evals and a test file. I read the main file and the local-services industry pack; I did not execute the script.

## What it does

Reconstructs how another company grew, in date order: a monthly traffic curve, a dated log of its marketing moves, a comparison with the user's own numbers, and a ranked list of plays, each routed to the skill that would carry it out. The skill draws the line itself: profiling describes what a company is today, a teardown explains how it got there.

## Trigger conditions

When the user asks how a company grew, what to copy, or what a competitor did and when. Six modes: Teardown (default), Content, Quick, Funnel Hack, Landscape (three to five rivals) and Watch (monthly diff).

## Inputs and outputs

Needs the target domain, mode, time window (default 24 months), the user's own company and connected data, paid tools and a budget cap, and country. Writes to `teardowns/<target>/`: a playbook, CSVs for traffic, moves, URLs, reviews and team statements, screenshots, and method notes listing sources, blocked pages, cost and every inferred claim.

## Tools and connectors required

The bundled script supplies free collectors (sitemap page families, Wayback history of pricing pages and homepage headlines, first-seen dates of tracking pixels, DNS and subdomain records, ad-library links, review volume by month). Keyword, traffic, ad and social pulls need paid sources. Without them only the free collectors and manual checks run.

## Method it encodes

- **Evidence labels on every finding:** Observed (linked), Inferred (named basis), Not found. Estimates carry source and date. Arithmetic comes from code.
- **Timing is a lead, not a verdict:** moves within six weeks are credited as a cluster, and confounders are named.
- **Nine stages:** build the spine, read the funnel (acquisition, activation, revenue, referral, retention, hiring), go inside as a real customer with per-action approval, team statements, hidden signals, content patterns, what moved the curve, your gap (same-vendor estimates compared like with like), plays.
- **Refusals:** no made-up identities, no working around blocks, no lists of a target's customers or staff, no passing the budget cap, pause between stages.
- **Local-services pack:** recognizes phone-led businesses; lists signals such as Local Services Ads, Business Profile review velocity and reply rate (via the official Places API or manual reads), call-tracking numbers, city-page rollouts, location count over time, lead-marketplace presence, membership offers and booking tools. It forbids fake quote requests to small businesses and summarizes limits on copying (GBP naming rules, the FTC review rule, texting consent).
- **Output ends with** what will not transfer, plays to skip, and the one play to start this week.

## Quality and depth

Very deep; the most elaborate skill in this category and the only one with an executable toolkit and a local-services pack. Complexity is the cost: it assumes a terminal, Node and willingness to manage paid data calls.

## Maintenance, licence and cost

MIT, actively maintained. Running cost depends on the mode.

## Fit for a grooming business

Mixed. The method assumes the target has a traffic curve worth reading; a neighbouring single-location salon usually does not (unsourced estimate). It fits when the target is a chain or fast-growing regional brand — the national franchises and venture-backed mobile operators listed for competitor teardowns in [03-pet-marketing](../../03-pet-marketing/_taxonomy.md) — and when the user is a multi-location operator or an ambitious single salon. The local-services pack is written around home trades (plumbing, HVAC, roofing), so financing, storm surges and contractor licences do not apply, while review velocity, membership plans, booking tools, city pages and Local Services Ads do. Quick or Landscape mode is the realistic entry point; a home-based solo groomer should skip it.

## How a groomer makes money with this

- Before installing, have someone technical read the instructions and the bundled script, and keep to that version.
- Run Quick mode on the regional chain taking your clients: when did it add memberships, online booking, city pages, review campaigns? Copy the one move you lack.
- Use the Wayback pricing history to see how often and by how much a chain raised prices, as cover for your own increase.
- Use Watch mode monthly on two rivals; "no new moves" is the normal and cheap answer.

Example prompt: *"Run reverse-engineer-marketing in Quick mode on [regional grooming chain domain], US, last 24 months, $0 budget. Load the local-services pack and ignore home-trade signals. I run two salons in [city]; tell me the dated moves around memberships, pricing, booking and reviews, what won't transfer to me, and the one play to start this week."*
