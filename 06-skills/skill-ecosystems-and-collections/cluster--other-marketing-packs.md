---
title: Other marketing packs with traction (Ryze, NotFair, Wondel.ai)
domain: skills
type: skill-ecosystems-and-collections
angle: cluster--other-marketing-packs
skill_name: marketing-engineering-skills; notfair-plugin; wondelai/skills
publisher: Ryze AI (Ryze-AI-Adgent); NoWork Studio (nowork-studio); Wondel.ai (wondelai)
source_url: https://github.com/nowork-studio/notfair-plugin
kind: skill-pack
runs_on: [claude-code, claude-ai, codex, cursor, gemini-cli, any-agent-skills-client]
requires: [Ryze MCP connector or pasted exports (Ryze); NotFair MCP account for live data (NotFair); none (Wondel.ai)]
licence: MIT (NotFair, Wondel.ai); Ryze README says MIT but GitHub detects no licence file
cost: free skills; vendor data services behind two of them
maintenance: "Ryze 10.2k stars, last push 2026-12-23; NotFair 4.4k stars, last push 2026-12-14; Wondel.ai 3.8k stars, last push 2026-12-24 (gh api, 2026-12-24)"
verification: read-skill-text-partial
unread: "most individual skills in the pack; this entry judges the pack as a whole"
jobs: [get-found, run-ads, raise-prices-and-upsell, reviews-and-referrals, report-results]
grooming_fit: 3
applies_to: [salon, mobile, multi-location]
revenue_lever: acquisition
related: [garrettjsmith--localseoskills.md, dgtldept--claude-marketing.md, agricidaniel--claude-seo-and-claude-ads.md, comparison.md, ../paid-ads/, ../seo-and-local-seo/, ../strategy-and-planning/]
sourcing: web-researched
last_updated: 2026-12-24
---

# Other marketing packs with traction

## What it is

Three packs not named in the brief that surfaced in a GitHub search sorted by stars on 2026-12-24 and were opened. They illustrate three different designs: vendor-led analytics skills, vendor-led operating skills with a hosted MCP, and book-framework skills.

| Pack | Skills (tree) | Design | Shared context | Local relevance |
|---|---|---|---|---|
| [Ryze-AI-Adgent/marketing-engineering-skills](https://github.com/Ryze-AI-Adgent/marketing-engineering-skills) | 54 | Read-only analysis of ad and SEO exports with written thresholds | none; each skill has an input contract | low: paid-media analysis |
| [nowork-studio/notfair-plugin](https://github.com/nowork-studio/notfair-plugin) | 46 | Skills that operate live accounts through one vendor MCP | `paid-ads-setup` captures business, economics, tracking and budget | high: `google-business-profile`, `local-seo`, `gohighlevel` |
| [wondelai/skills](https://github.com/wondelai/skills) | 67 unique (202 `SKILL.md` including plugin mirrors) | One skill per business book or framework, plus guided "journeys" | none | medium: offers, one-page marketing plan, influence |

## What it does

- **Ryze:** paid-ads audits for Google, Meta, LinkedIn, TikTok, Microsoft and Reddit, plus `wasted-spend-finder`, `search-term-mining`, `budget-scenario-planner`, `geo-performance-analysis`, `day-hour-performance-breakdown`, `utm-tracking-generator`, `landing-page-audit`, AI-visibility audits.
- **NotFair:** SEO and GEO, cross-channel paid media, Google and Meta ads, analytics, WordPress, GoHighLevel, and live Google Business Profile operation.
- **Wondel.ai:** skills such as `hundred-million-offers`, `one-page-marketing`, StoryBrand messaging, `influence-psychology`, `contagious`, `jobs-to-be-done`, `cro-methodology`, and journeys like `grow-business` and `improve-retention`.

## Trigger conditions

All three write descriptions that name the neighbouring skill to use instead. NotFair's `local-seo` lists plain owner phrasings about not appearing on Google Maps and hands live listing edits to `google-business-profile`. Wondel.ai's offer skill triggers on objections like "it's too expensive".

## Inputs and outputs

Ryze: named platform exports in, fixed tables and verdicts out. NotFair: connected accounts in, audits and approved changes out. Wondel.ai: a business description in, a framework-structured answer with a score out.

## Tools and connectors required

Ryze's README lists a free Ryze MCP connector for live data and says skills also run on pasted exports. NotFair's `.mcp.json` points at one hosted server (`notfair.co`), and its `google-business-profile` skill file is a nine-line wrapper that points to a canonical `google-business-profile/WORKFLOW.md` in the repo (7.4 KB: safety, establish the live location, read before changing, execute approved changes). The method is inspectable, but the tools it calls exist only with the vendor account. Wondel.ai needs nothing.

## Method it encodes

- **Ryze's skill standard** is the most transferable idea here: each skill states when not to use it, an exact input contract (which export, which columns), a reconcile-first step that stops if inputs disagree by more than 2%, thresholds written in the file, and a fixed output with a closed set of verdicts. `wasted-spend-finder` is 3.9 KB in four sections.
- **NotFair** separates read-only review from mutation and keeps paid-media changes explicit; its `skills/` files are thin wrappers around per-area workflow files kept elsewhere in the repo.
- **Wondel.ai** encodes a book's framework faithfully and adds a scoring rubric. `hundred-million-offers` (20 KB) covers the value equation, offer construction, market selection and value-based pricing.

## Quality and depth

Ryze: short, strict, numerical. NotFair: broad but dependent on a vendor. Wondel.ai: deep on ideas, with no data or tools. Both vendor packs are lead generation for a paid product, which is not a defect but should be known.

## Maintenance, licence and cost

All pushed in December 2026. Ryze has no licence file detected by GitHub despite the README's MIT statement, so reuse rights are unclear until that is fixed.

## Fit for a grooming business

- NotFair is one of the few found that claims to operate a Google Business Profile live (hours, services, posts, review replies) from a skill. Worth a trial for a salon, with the caveat that it depends on one vendor's hosted server and that pricing was not found in the README sections read.
- Wondel.ai's offer and one-page-plan skills suit a groomer designing packages and guarantees; they are business-book advice, so sanity-check against local price sensitivity.
- Ryze only matters once ad spend is meaningful.

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

Before installing any of these, have someone technical read its instructions and any scripts, and install that exact version. If you try NotFair on your live Google profile, approve every change yourself.

1. Use `hundred-million-offers` to build a new-client package (first groom plus nail grind plus rebooking credit). Check that it still leaves a profit after groomer pay, and never guarantee a result on a matted, ill or nervous pet.
2. If you spend over a few hundred dollars a month on ads, run a wasted-spend analysis quarterly.
3. Copy the Ryze input-contract pattern into any grooming skill that reads a booking export.

Example prompt: "Use the offers framework to design a first-visit package for anxious small dogs that I can sell at $95 instead of my $70 basic groom."
