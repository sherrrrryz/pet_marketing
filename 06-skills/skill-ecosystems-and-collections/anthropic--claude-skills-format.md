---
title: Claude Skills / SKILL.md format (Anthropic)
domain: skills
type: skill-ecosystems-and-collections
angle: anthropic--claude-skills-format
skill_name: Claude Skills (SKILL.md folders)
publisher: Anthropic
source_url: https://claude.com/docs/skills/overview
kind: format
runs_on: [claude-ai, claude-desktop, cowork, claude-code, claude-api]
requires: [code execution and file creation turned on in Claude settings]
licence: format is open (Agent Skills spec, Apache-2.0 repo); each skill carries its own licence
cost: free format; skills work on Free, Pro, Max, Ultra, Team and Enterprise plans per the docs
maintenance: "docs read 2026-12-24; anthropics/skills 211k stars, last push 2026-12-22"
verification: read-readme
jobs: []
grooming_fit: 5
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [agentskills--open-standard-and-npx-skills.md, anthropic--claude-plugins-and-marketplaces.md, anthropic--skill-creator.md, comparison.md, ../../04-ai/risks-and-compliance/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Claude Skills / SKILL.md format (Anthropic)

## What it is

A skill is a folder with one required file, `SKILL.md`, plus optional `scripts/`, `references/` and `assets/`. Anthropic introduced the format and documents the consumer side at [claude.com/docs/skills/overview](https://claude.com/docs/skills/overview); the neutral spec lives at [agentskills.io/specification](https://agentskills.io/specification). It is the base unit every pack in this folder is made of.

## What it does

It lets a non-programmer hand Claude a repeatable procedure ("how we answer a one-star review", "how we price a matted doodle") once, instead of re-typing it in every chat. A plugin is a bundle of skills plus connectors; a pack is a repo of skills.

## Trigger conditions

Claude sees only each skill's name and description at the start of a conversation. When a request matches a description it reads that skill's full instructions; extra files are opened only if the instructions point to them. The description is therefore the trigger, which is why well-built skills list the phrases an owner would actually say.

## Inputs and outputs

Input: a folder (or `.skill` / ZIP upload) whose `SKILL.md` starts with YAML frontmatter. The spec requires `name` (max 64 characters, lowercase and hyphens, matching the folder) and `description` (max 1,024 characters); `license`, `compatibility`, `metadata` and the experimental `allowed-tools` are optional. Output: whatever the instructions tell Claude to produce.

## Tools and connectors required

None for the format itself. In claude.ai and the desktop app skills run in Claude's code sandbox, so "Code execution and file creation" must be on (Settings > Capabilities); on Team and Enterprise an Owner must enable it. A skill that needs live data additionally needs a connector (see [mcp--servers-and-connectors.md](mcp--servers-and-connectors.md)).

## Method it encodes

Progressive disclosure in three levels, per the spec: metadata of roughly 100 tokens always loaded; the `SKILL.md` body loaded on activation (recommended under 5,000 tokens and under 500 lines); resources loaded on demand. File references should stay one level deep. The practical consequences for anyone assembling a groomer agent:

- Fifty installed skills cost only fifty descriptions of context until one fires, so breadth is cheap but vague descriptions cause mis-fires.
- Long domain knowledge (breed coat tables, state sales-tax rules on grooming) belongs in `references/`, not the body.
- Deterministic work (rebooking-interval math, CSV clean-up) belongs in `scripts/`.

## Quality and depth

The format is deliberately minimal; quality is entirely per skill. The spec ships a validator (`skills-ref validate`) that checks frontmatter and naming only, not whether the method is any good.

## Maintenance, licence and cost

Maintained by Anthropic (docs) and the agentskills organisation (spec repo `agentskills/agentskills`, Apache-2.0, 28.4k stars, last push 2026-11-04, checked via `gh api`). Free.

## Fit for a grooming business

This is the most groomer-friendly format in the folder: install is a click in claude.ai (Customize > Skills > Add, or upload a ZIP), no terminal. Limits: skills that others share or that you upload are not reviewed by Anthropic, and the docs warn that the main risks are prompt injection and data exfiltration, with the advice to "Only install skills from trusted sources". A skill is instructions, not data: it does not know your client list until you paste an export or attach a connector.

## How a groomer makes money with this

1. Turn your three most repeated written tasks into skills first: review replies, rebooking texts, price-increase notices. Each saves minutes daily and keeps tone consistent across staff.
2. Keep one `business-context` reference file (services, prices, breeds you refuse, service area, voice) and point every skill at it, the pattern the best packs use.
3. Before turning on anything you did not write, have someone read its `SKILL.md`, reference files and scripts, and keep that exact version.

Example prompt: "Use my review-reply skill on these four Google reviews and keep each answer under 60 words."
