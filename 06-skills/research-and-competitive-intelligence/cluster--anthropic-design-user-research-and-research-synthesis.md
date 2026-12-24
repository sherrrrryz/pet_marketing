---
title: user-research and research-synthesis (Anthropic design plugin)
domain: skills
type: research-and-competitive-intelligence
angle: cluster--anthropic-design-user-research-and-research-synthesis
skill_name: user-research; research-synthesis
publisher: Anthropic (knowledge-work-plugins, `design` plugin)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/design/skills
kind: claude-skill
runs_on: [claude-code, cowork, claude-ai]
requires: [none; optional user-feedback, analytics and knowledge-base connectors]
licence: Apache-2.0
cost: free
maintenance: "installed v1.2.0; repo 38.6k stars, last push 2026-12-18 (observed 2026-12-24)"
verification: read-skill-text
jobs: [rebook-and-retain, reviews-and-referrals]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [anthropic-product-management--synthesize-research.md, coreyhaines31--customer-research.md, typeform--mcp.md, comparison.md, ../../03-pet-marketing/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# user-research and research-synthesis (Anthropic design plugin)

## What it is

Two small companion skills in Anthropic's `design` plugin, installed here at v1.2.0 ([source](https://github.com/anthropics/knowledge-work-plugins/tree/main/design/skills)). `user-research` (1.8 KB) is a reference card for planning studies; `research-synthesis` (3 KB) is a slash command with an output template. They are filed together because the second explicitly defers to the first for method.

## What it does

`user-research` helps plan a study and write an interview guide or survey. `research-synthesis` turns transcripts, survey results, support tickets, NPS or CSAT responses and app-store reviews into themes, insights, segments and prioritized recommendations.

## Trigger conditions

`user-research`: phrases such as research plan, interview guide, usability test, survey design, research questions. `research-synthesis`: when the user has raw research data that needs distilling, or runs `/research-synthesis`.

## Inputs and outputs

`user-research` outputs a research plan (objectives, methods, timeline, participants), an interview guide, a synthesis report or a highlight reel of quotes. `research-synthesis` accepts pasted text or CSV and returns a fixed template: executive summary, themes with prevalence ("X of Y participants") and quotes, an insights-to-opportunities table scored for impact and effort, a segments table, ranked recommendations, further questions and methodology notes.

## Tools and connectors required

None. Optional connectors (user feedback, analytics, knowledge base) add supporting data; without them the user pastes.

## Method it encodes

`user-research` is a compact table of six methods with typical sample sizes and durations — interviews and usability tests at 5–8 people, surveys at 100 or more, card sorts, diary studies, A/B tests — plus a five-stage, roughly 50-minute interview structure (warm-up, context, deep dive, reaction, wrap-up) and four analysis lenses: affinity mapping, impact/effort, journey mapping, jobs to be done. It names the lenses and does not explain them.

`research-synthesis` contributes three working rules: include raw quotes, keep observations apart from interpretations, and count ("7 of 10", never "most").

## Quality and depth

Shallow. Together they are under 5 KB with no reference files. The value is a clean, consistent output shape. For method, the product-management plugin's [synthesize-research](anthropic-product-management--synthesize-research.md) is several times deeper and covers the same ground; the two synthesis skills are near-duplicates in purpose, differing in length and template.

## Maintenance, licence and cost

Apache-2.0, Anthropic-maintained, free.

## Fit for a grooming business

`user-research` is the only installed skill that helps *plan* asking clients anything, and its sample-size table is a useful reality check: a solo groomer with 250 active clients will not get 100 survey responses easily, so five to eight short conversations at pickup are the realistic method. The interview structure needs shrinking from 50 minutes to five. Usability testing applies directly to one thing a groomer owns: the online booking flow (watch five clients try to book on their phone). Card sorting and diary studies do not apply. The skill gives no survey question bank, no guidance on incentives, and nothing about distributing a survey by text; see [coreyhaines31--customer-research.md](coreyhaines31--customer-research.md) for those and [typeform--mcp.md](typeform--mcp.md) for building the form.

## How a groomer makes money with this

- Ask five recent switchers three questions at pickup (what made you look, what nearly put you off booking, what would you tell a friend) and synthesize; the answers are ad and GBP copy in the client's own words.
- Run a five-person booking-flow test; every step where someone hesitates is lost first appointments.
- Use the impact/effort table to pick one cheap fix a month.

Example prompt: *"Use user-research to write a 5-minute pickup interview guide for clients who joined in the last 60 days, focused on how they chose us and what nearly stopped them. Then I'll paste the notes and you run /research-synthesis with counts and quotes."*
