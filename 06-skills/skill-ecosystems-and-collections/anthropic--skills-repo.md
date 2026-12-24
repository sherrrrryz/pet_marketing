---
title: anthropics/skills example and document skills (Anthropic)
domain: skills
type: skill-ecosystems-and-collections
angle: anthropic--skills-repo
skill_name: anthropics/skills (anthropic-agent-skills marketplace)
publisher: Anthropic
source_url: https://github.com/anthropics/skills
kind: skill-pack
runs_on: [claude-ai, claude-desktop, cowork, claude-code, claude-api]
requires: [code execution for the document skills]
licence: per-skill LICENSE.txt; README says many are Apache-2.0 (repo-level licence not detected by GitHub)
cost: free
maintenance: "211k stars, 24.7k forks, last push 2026-12-22 (gh api, 2026-12-24)"
verification: read-readme
jobs: []
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [anthropic--skill-creator.md, anthropic--claude-skills-format.md, cluster--official-directories.md, comparison.md, ../design-and-brand/]
sourcing: web-researched
last_updated: 2026-12-24
---

# anthropics/skills (Anthropic)

## What it is

Anthropic's public repository of reference skills: [github.com/anthropics/skills](https://github.com/anthropics/skills). The README frames them as demonstration and educational examples and points to agentskills.io for the standard itself. It is the most-starred skills repo checked for this folder.

## What it does

Nineteen skills plus a template, grouped by its `marketplace.json` into five plugins:

- `document-skills` (4): `docx`, `pdf`, `pptx`, `xlsx`, the skills behind Claude's file creation.
- `example-skills` (12): `algorithmic-art`, `brand-guidelines`, `canvas-design`, `doc-coauthoring`, `frontend-design`, `internal-comms`, `mcp-builder`, `skill-creator`, `slack-gif-creator`, `theme-factory`, `web-artifacts-builder`, `webapp-testing`.
- `claude-api`, `academy-guide`, `discernment-nudge` (1 each).

Nothing here is a marketing skill. Its value to this project is as raw material and as the reference for how a good skill is built.

## Trigger conditions

Each skill's description; for example the document skills trigger on any mention of the file type.

## Inputs and outputs

Document skills take a request or an existing file and produce a real `.docx`, `.pdf`, `.pptx` or `.xlsx`. `frontend-design` and `web-artifacts-builder` produce web pages. `skill-creator` produces new skills.

## Tools and connectors required

None beyond code execution. The README says these example skills are already available to paid plans in claude.ai, so most users never install them from the repo.

## Method it encodes

As a pack it has no shared context and no workflow between skills; each is self-contained. The lessons are structural, visible in the repo tree: the document skills carry scripts and reference files rather than long instructions; `brand-guidelines` shows how to hold a brand's colors and type as a reusable skill (it encodes Anthropic's own brand, so it is a pattern to copy, not something to use as is); `skill-creator` carries its own evaluation harness.

## Quality and depth

High craft, narrow scope. 586 paths in the tree for 19 skills indicates heavy use of bundled resources. The README's disclaimer is that behavior in Claude products may differ from the repo versions.

## Maintenance, licence and cost

Very active. Licensing is per skill: each folder has a `LICENSE.txt`, the README describes many as Apache-2.0 and describes the four document skills as open source as well; GitHub reports no repo-level licence, so check the file in the skill you reuse.

## Fit for a grooming business

Indirect but real. A groomer already has the document skills in claude.ai and can use them today for a printable price list, a new-client intake form, a vaccination-policy PDF, a membership one-pager or a simple revenue spreadsheet. `frontend-design` can draft a landing page. None knows anything about grooming; the owner supplies all content.

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

1. Price-increase letter and updated menu as a branded PDF: removes the friction that delays increases. A $5 rise across 250 grooms a month is $15,000 a year in sales, before commission, if no client leaves (unsourced estimate, simple arithmetic).
2. A one-page membership or prepaid-package flyer for the counter.
3. An `xlsx` tracker of appointments, add-on attach rate and no-shows from a booking export.
4. For the agent builder: copy the folder layout of `docx` or `skill-creator` when writing grooming skills.

Example prompt: "Make a one-page PDF price list for my mobile grooming van from this table, with a line announcing the new prices take effect March 1."
