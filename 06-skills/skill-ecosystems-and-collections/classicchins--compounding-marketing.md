---
title: compounding-marketing npm package (classicchins)
domain: skills
type: skill-ecosystems-and-collections
angle: classicchins--compounding-marketing
skill_name: compounding-marketing (v1.6.0)
publisher: classicchins
source_url: https://www.npmjs.com/package/compounding-marketing
kind: skill-pack
runs_on: [claude-code, cowork, cursor, codex, chatgpt, zed, any-agents-md-client]
requires: [Node.js for the wizard; optional MCP servers chosen during setup]
licence: MIT
cost: free
maintenance: "npm v1.6.0, last publish 2026-05-12, 309 downloads in the 30 days to 2026-12-22; GitHub repo 11 stars, last push 2026-06-05"
verification: read-readme
jobs: [fill-the-book, raise-prices-and-upsell]
grooming_fit: 2
applies_to: [salon, multi-location]
revenue_lever: acquisition
related: [coreyhaines31--marketingskills.md, comparison.md, ../strategy-and-planning/]
sourcing: web-researched
last_updated: 2026-12-24
---

# compounding-marketing (classicchins)

## What it is

A marketing plugin distributed as an npm package: [compounding-marketing](https://www.npmjs.com/package/compounding-marketing), source at `classicchins/compounding-marketing`. Only the package metadata and README (from the npm registry API) were read; no skill file was opened.

## What it does

The README states 61 skills and 16 workflow commands, and says in so many words that it is for B2B SaaS. Its stated audience is technical founders, solo marketers, marketing managers and growth engineers.

## Trigger conditions

Workflow commands with a `cm-` prefix (`/cm-setup`, `/cm-compound`, `cm-context` are named in the README) plus ordinary skill triggering.

## Inputs and outputs

Input: a context built by `cm-context`. Output: marketing documents, and over time a `.agents/learnings/` directory of what worked.

## Tools and connectors required

Two install routes. In Claude Code: `/plugin marketplace add classicchins/compounding-marketing` then `/plugin install compounding-marketing`, which the README says writes nothing to the project until `/cm-setup` is run. Elsewhere: `npx compounding-marketing`, a four-step wizard (tool, scope, optional MCP servers, install) with per-tool flags for Cursor, Codex, Zed and ChatGPT.

## Method it encodes

From the README:

- **Clarity before copy.** A fixed order: context, then positioning, then messaging framework, and only then copywriting. Named frameworks include April Dunford's positioning, the Value Proposition Canvas, Jobs-to-be-Done, and PAS and AIDA for copy.
- **Compounding loop.** After each project a `/cm-compound` workflow records what worked, what did not and what surprised, so later work starts from a growing, business-specific learnings library. This is the idea in the package name and the one feature no other pack here has as a first-class step (coreyhaines31 has a "learnings" section inside its context file).
- **Install safety contract.** The README's phrase is "No silent overwrites, no postinstall hooks, full rollback". Every install writes a manifest; `--dry-run` previews; `--uninstall` restores backups. Among the packs compared, this is the most careful installer description.

## Quality and depth

Unknown at skill level, since no skill text was read. The README claims all 61 skills follow one structure enforced by a built-in validator. Traction is minimal: 11 GitHub stars, about 300 npm downloads a month, and no release since May 2026.

## Maintenance, licence and cost

MIT, free. Seven published versions between March and May 2026, then quiet. Treat as lightly maintained.

## Fit for a grooming business

Low as an install: it is self-described B2B SaaS tooling with little traction, and a groomer has no use for positioning canvases aimed at software buyers. Two ideas are worth taking into a grooming agent regardless of which pack is used:

1. The learnings loop. A salon's marketing is repetitive and seasonal; recording that "the $10-off weekday text filled 9 slots, the Facebook boost filled 1" makes next season's decision obvious.
2. The installer contract. Any pack that writes into a user's files should offer dry-run and uninstall.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Keep a `learnings.md` next to your business-context file. After every promotion add three lines: what you sent, to how many, how many bookings.
2. Ask your assistant to read that file before proposing the next offer, so it stops suggesting what already failed.
3. Skip installing this package; use the idea inside the Anthropic `small-business` plugin or the coreyhaines31 context file.

Example prompt: "Read my learnings file and propose next month's slow-day offer, using only tactics that produced at least five bookings before."
