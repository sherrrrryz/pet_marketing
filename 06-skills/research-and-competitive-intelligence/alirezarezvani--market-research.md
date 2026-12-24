---
title: market-research (alirezarezvani/claude-skills, research-ops)
domain: skills
type: research-and-competitive-intelligence
angle: alirezarezvani--market-research
skill_name: market-research
publisher: Alireza Rezvani (alirezarezvani/claude-skills)
source_url: https://github.com/alirezarezvani/claude-skills/tree/main/research-ops/skills/market-research
kind: skill-pack
runs_on: [claude-code, codex, cursor, gemini-cli, opencode, antigravity]
requires: [Python 3 (standard library only) to run the bundled scripts]
licence: MIT
cost: free
maintenance: "31.6k stars, last push 2026-12-05; skill metadata version 2.9.0 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its four reference files or six scripts"
jobs: [report-results]
grooming_fit: 3
applies_to: [salon, mobile, multi-location]
revenue_lever: capacity
related: [anthropic--deep-research.md, cluster--alirezarezvani-competitive-teardown-and-competitive-intel.md, google--maps-experience-agent-tools-mcp.md, comparison.md, ../../03-pet-marketing/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# market-research (alirezarezvani/claude-skills, research-ops)

## What it is

A skill in the `research-ops` folder of Alireza Rezvani's large multi-domain skill collection ([source](https://github.com/alirezarezvani/claude-skills/tree/main/research-ops/skills/market-research)). A 10 KB `SKILL.md`, three reference files (market sizing, survey methodology, segmentation and competitive intelligence), a brief template, and six Python scripts. I read the `SKILL.md`; I did not open or run the scripts.

## What it does

Three calculations with guardrails: market size (TAM, SAM, SOM) computed top-down and bottom-up side by side; survey sample size with per-segment minimums; and scoring of candidate customer segments. It assembles the results into an evidence pack where every number carries its method, assumptions and confidence.

## Trigger conditions

Market sizing, survey sample sizes or segment scoring. It explicitly excludes measuring live campaigns, planning paid media, positioning and pricing, each of which it routes to other skills in the same collection.

## Inputs and outputs

Inputs are JSON files the user (or agent) prepares: market figures and assumptions, survey parameters (population, confidence, margin of error, expected proportion), and segment scores. An onboarding script stores four defaults (market profile, confidence, margin of error, sizing method). Outputs are human-readable or JSON results plus a filled research brief.

## Tools and connectors required

Python 3 only; the file says the scripts use the standard library. No web connector: the skill does not gather data. An optional bridge to the collection's autoresearch agent iterates the market model until the two sizing methods agree.

## Method it encodes

- **Never one number.** The sizer reports both methods, their divergence, and flags a failed triangulation. The stated anti-patterns include a single TAM with no method and false precision.
- **Power each segment, not just the total.** The sample-size planner applies a finite-population correction and a floor per reported segment, and defaults to the conservative 50% proportion.
- **A segment must be substantial and reachable.** Scoring uses five classic criteria with a gate that drops slices that are too small or cannot be reached.
- **Honest limits.** The file states that the tools cannot validate inputs and do not collect evidence, and that competitive intelligence must follow a professional ethics code (no misrepresentation, no protected information).
- **Profiles** are b2b-saas, consumer, enterprise, marketplace, hardware and services.

## Quality and depth

Medium depth, high rigor, narrow scope. It is the only skill in this category that does arithmetic with code instead of asking the model to estimate. Despite the "competitive-intelligence" tag, competitive content sits only in a reference file.

## Maintenance, licence and cost

MIT, free. The collection is large and actively pushed.

## Fit for a grooming business

Two of the three tools matter to a groomer.

**Local market sizing** is the method behind choosing a location or a mobile route. A bottom-up model for a trade area: households, times share owning a dog, times share using a professional groomer, times visits per year, times average ticket; then a top-down cross-check from published pet-industry spending figures scaled to local population. Every one of those inputs has to come from elsewhere (census data, industry surveys, a places connector for competitor counts), and the skill will show how far apart the two answers land, which is the honest picture. The `services` or `consumer` profile is the nearest fit; what the profiles change is not described in the main file.

**Survey sample size** corrects a common small-business mistake. With a finite population of a few hundred active clients, the finite-population correction lowers the required sample, and the per-segment floor warns against slicing forty replies into "doodle owners versus everyone else".

Segment scoring is usable but heavy for a single salon. A home-based solo groomer does not need this skill.

## How a groomer makes money with this

- Before installing, have someone technical read the instructions and all six scripts (not opened here), and keep to that version.
- Before a second location or a new mobile zone, size two candidate areas both ways; go ahead only if well under an equal share of the low estimate still covers rent, wages and payroll tax, supplies, insurance and loan payments, with cash set aside for the slow first months. Check zoning with the city before signing.
- Before a client survey on a price increase or a membership, compute the number of replies needed so you do not act on noise.
- Record assumptions in the brief so next year's check uses the same method.

Example prompt: *"Use market-research. Build market.json for a 4-mile radius around [address]: I'll give households and median income; you ask me for each remaining assumption and label its source. Run the sizer with both methods on the services profile, show the divergence, then tell me how many survey replies I need from 420 active clients at 90% confidence and ±8%."*
