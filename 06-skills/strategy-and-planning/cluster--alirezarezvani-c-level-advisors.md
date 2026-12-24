---
title: C-level advisor skills — CMO, CFO, CEO (alirezarezvani/claude-skills)
domain: skills
type: strategy-and-planning
angle: cluster--alirezarezvani-c-level-advisors
skill_name: cmo-advisor; cfo-advisor; ceo-advisor
publisher: Alireza Rezvani (alirezarezvani)
source_url: https://github.com/alirezarezvani/claude-skills/tree/main/c-level-advisor/skills
kind: skill-pack
runs_on: [claude-code, codex, cursor, gemini-cli]
requires: [Python 3 for the bundled scripts; no connectors]
licence: MIT
cost: free
maintenance: "31.6k stars, last push 2026-12-05; skill metadata dated 2026-03-05 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "the text after line 70 of each skill, reference files and scripts"
jobs: [report-results]
grooming_fit: 2
applies_to: [multi-location]
revenue_lever: other
related: [comparison.md, coreyhaines31--marketing-plan.md, coreyhaines31--marketing-council.md, cluster--alirezarezvani-pricing-skills.md, ../../01-marketing/customer-lifetime-value-unit-economics/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# C-level advisor skills — CMO, CFO, CEO (alirezarezvani/claude-skills)

## What it is

Three of the executive-role skills in Alireza Rezvani's large MIT-licensed collection, read at [github.com/alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/main/c-level-advisor/skills) (first 70 lines and outline of each). The `c-level-advisor` folder lists more than twenty advisor skills (COO, CRO, CPO, CHRO, founder coach, scenario war room and others) and a separate `c-level-agents` folder with board-style review skills; only these three were opened.

## What it does

- **cmo-advisor**: positioning, choice of growth model, budget split across channels and marketing team design.
- **cfo-advisor**: runway and burn, unit economics, fundraising and dilution.
- **ceo-advisor**: strategy cycle, capital allocation, board and investor management, culture.

## Trigger conditions

CMO: the user asks how to grow, which go-to-market fits or where to spend. CFO: how long cash lasts, whether burn is too high, or any cash, recurring-revenue or acquisition-cost numbers. CEO: the user speaks as a founder about a company-level decision.

## Inputs and outputs

Each asks diagnostic questions first, then gives advice in an executive register and can produce named artifacts (the outline lists an "Output Artifacts" section in each). Each also points to Python scripts: a marketing budget modeller and growth simulator; burn-rate, unit-economics and fundraising models; a strategy analyser and financial scenario model.

## Tools and connectors required

A Python runtime for the scripts; nothing else. Without one the skills still work as question-and-framework guides.

## Method it encodes

CMO: four questions only marketing can own (who are we for, why do they choose us, how do they find us, is it working); budget built backward from a revenue target through conversion rates to spend per channel; quarterly channel audit on cost, payback and trend, scaling what improves and cutting what worsens; ask for acquisition cost by channel, never blended. CFO: per-cohort rather than blended unit economics, pre-agreed decision triggers, a metrics table with targets such as lifetime value at least three times acquisition cost. CEO: an order for capital (keep the lights on, protect the core, grow the core, fund new bets) and stage-based planning horizons. Each names a reasoning technique and how it hands off to the other roles.

## Quality and depth

Roughly 1,050–1,200 words each, with three reference files and two or three scripts apiece. Tidy and consistent, more a checklist of what a competent executive asks than deep method. Everything is venture-backed software: recurring revenue, product-led versus sales-led growth, marketing-qualified leads, Series A, burn multiple, board decks.

## Maintenance, licence and cost

MIT, free. The repo is large and active; these three files carry a March 2026 metadata date.

## Fit for a grooming business

Low. A groomer has no board, no burn multiple and no pipeline. Three habits are worth lifting: channel-level acquisition cost instead of a blended guess, budget set backward from a new-client target, and deciding in advance what number triggers a cut. A multi-location owner planning a third site, or weighing a loan for a van, might get value from the CFO skill's scenario discipline if they translate terms themselves. For everyone else `one-page-marketing` and Anthropic's `marketing-monday` cover the same ground in owner language.

## How a groomer makes money with this

The scripts were not read. Before installing, have someone who reads code check the instructions and scripts, and keep that exact version, or use the prompt below without them.

- Compute cost per new client separately for Google, Meta, mailers and referrals; move next month's money to the cheapest.
- Set a tripwire: if a channel's cost per new client exceeds a third of first-year client value (gross profit, after groomer pay, not sales) for two months, pause it.
- For a chain, model best, base and worst cases before signing a second lease.

Example prompt: "Act as my CMO but for a two-location dog grooming business, no SaaS terms. I spent $400 on Google Ads (9 new clients), $250 on Facebook (3), $120 on postcards (4) last month. Average first-year gross profit per client is $210. Where should next month's $800 go, and what result would make you cut a channel?"
