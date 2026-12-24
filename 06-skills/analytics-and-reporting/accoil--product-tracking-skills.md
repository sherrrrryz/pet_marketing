---
title: product-tracking-skills (Accoil) — seven-skill cluster
domain: skills
type: analytics-and-reporting
angle: accoil--product-tracking-skills
skill_name: product-tracking-model-product, -audit-current-tracking, -design-tracking-plan, -generate-implementation-guide, -implement-tracking, -instrument-new-feature, -business-case
publisher: Accoil
source_url: https://github.com/accoil/product-tracking-skills
kind: claude-plugin
runs_on: [claude-code, codex, cursor]
requires: [a software codebase to scan; an analytics destination SDK]
licence: MIT
cost: free
maintenance: "installed v1.2.3 (changelog entry 2026-10-09); 47 stars, last push 2026-10-20 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "all but the README, changelog and the openings of two skills"
jobs: []
grooming_fit: 1
applies_to: []
revenue_lever: other
related: [comparison.md, coreyhaines31--analytics.md, cluster--product-analytics-plugins.md, cluster--anthropic-data-sql-and-context.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# product-tracking-skills (Accoil): seven-skill cluster

## What it is

A plugin from Accoil, a B2B product-analytics vendor, installed on this machine at v1.2.3 ([repository](https://github.com/accoil/product-tracking-skills)). Seven skills, a "tracking watchdog" sub-agent, and a large reference library: about 14,000 words of skill text plus dozens of reference files covering 25 analytics destinations. It ships with both a Claude Code and an OpenAI plugin manifest. The README, changelog and the opening sections of two skills (`model-product`, `design-tracking-plan`) were read; the rest was seen as a file listing.

## What it does

Makes a software product "data-ready". In sequence: build a model of the product by scanning its code and interviewing the user; audit what tracking calls already exist; design a target tracking plan and the difference from the current state; generate an implementation guide for the chosen analytics SDK; write the instrumentation code; and keep the plan updated as features ship. A seventh skill writes the business case for doing all this.

The README is explicit about what it does not do: define KPIs, build dashboards or reports, interpret data, or replace an analytics tool.

## Trigger conditions

Phrases such as "audit tracking", "design tracking plan", "implement tracking", "model this product", or starting telemetry work on a new codebase. The watchdog agent is meant to run after code changes that add or alter features.

## Inputs and outputs

Input: a codebase and answers to questions about the product. Output: files in a `.telemetry/` folder (a product description, a current-state audit, a tracking plan in YAML, a delta) and generated tracking code.

## Tools and connectors required

File and shell access to a code repository. An analytics destination to send events to. No data connectors.

## Method it encodes

- A strict pipeline where each phase consumes the previous phase's file.
- Opinionated minimalism: track semantic events about users, accounts, features and lifecycle, not page views and generic clicks.
- Naming rules (dot notation for events, snake case for properties).
- A two-entity B2B model (users inside accounts) with group hierarchies.
- A catalogue of 19 common instrumentation mistakes and anti-patterns such as personal data in event properties.
- Category templates for B2B SaaS, AI tools, developer tools, form builders, security, collaboration and analytics products.
- Recent changelog entries show security hardening of example code (no API keys or personal data in debug logs) and vendor-neutral destination suggestions.

## Quality and depth

High for its niche: structured, heavily referenced, versioned, with a changelog and contribution guide. The last push was about two months before observation.

## Maintenance, licence and cost

MIT, free. Published by a vendor whose own product is one of the supported destinations, though the changelog records a deliberate move to neutrality.

## Fit for a grooming business

Effectively none, and the low score is deliberate. Every assumption fails for a groomer: there is no codebase to scan, no SDK to call, no accounts-with-users model, and the grooming software that holds the business's events is a closed third-party product. The category templates contain nothing resembling a local service business. A groomer who needs a "tracking plan" needs three UTM-tagged links and one intake question, which [coreyhaines31--analytics.md](coreyhaines31--analytics.md) and [coreyhaines31--attribution.md](coreyhaines31--attribution.md) cover.

It is catalogued for two reasons. It is installed on this machine, so its seven skills and its watchdog agent appear in the skill list and could be triggered by a loosely worded request about "tracking"; an agent serving a groomer should not reach for it. And it is relevant to a different reader of this knowledge base: a team building booking or growth software for groomers would use exactly this to instrument their own product so they can see which features drive rebooking.

The one transferable idea is its starting interview: describe what the business does, who the entities are and how value flows before deciding what to measure. The grooming version of that interview is sketched in [cluster--anthropic-data-sql-and-context.md](cluster--anthropic-data-sql-and-context.md).

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version. Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

- A groomer does not. Skip it and spend the hour on the monthly KPI workbook described in [anthropic--xlsx.md](anthropic--xlsx.md).
- A grooming-software builder does: instrument "appointment rebooked at checkout", "deposit taken", "reminder sent" and "review requested" as first-class events so the product can show owners their own retention numbers.
- If an agent suggests "designing a tracking plan" for a salon, redirect it to the small plan in the example below.

Example prompt (the redirect, for a groomer):

> Do not use the product-tracking skills; I have no codebase. Instead give me the smallest measurement plan for a grooming salon: which three links to tag with UTMs, the one intake question to add, and the five columns I need in my monthly appointment export.
