---
title: memory-management, task-management, start, update (Anthropic productivity plugin)
domain: skills
type: crm-and-automation
angle: cluster--anthropic-productivity-memory-and-tasks
skill_name: memory-management / task-management / start / update
publisher: Anthropic (knowledge-work-plugins / productivity)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/productivity
kind: claude-plugin
runs_on: [cowork, claude-code]
requires: [none; optional Slack, Notion, Asana, Linear, Atlassian, monday.com, ClickUp, Microsoft 365, Google Calendar, Gmail]
licence: Apache-2.0
cost: free (plugin); needs a paid Claude plan to run Cowork
maintenance: "installed v1.3.1 (read locally 2026-12-24)"
verification: read-skill-text
jobs: []
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [anthropic-small-business--crm-autopilot.md, anthropic--google-workspace-skill-and-connectors.md, notion--notion-plugin.md, ../skill-ecosystems-and-collections/_overview.md, ../../04-ai/_taxonomy.md]
sourcing: mixed
last_updated: 2026-12-24
---

# memory-management, task-management, start, update (Anthropic productivity plugin)

## What it is

The four skills of Anthropic's `productivity` plugin, installed on this machine at v1.3.1 and read in full. Together they give an agent a persistent memory of the owner's world and a shared to-do list, stored as plain files in the working folder. This is the "owner's back office" layer: it earns nothing by itself, but every other skill works better when the agent already knows who "Bella's mom" is.

## What it does

- **memory-management** (not user-invocable; loads in the background): a two-tier memory. `CLAUDE.md` is a hot cache of about 30 people, 30 terms, active projects and preferences. A `memory/` folder holds the full glossary, one file per person, one per project, and company context.
- **task-management**: a single `TASKS.md` with Active, Waiting On, Someday and Done sections, plus a `dashboard.html` board that reads and writes the same file.
- **start**: sets up the files and dashboard, then bootstraps memory by reading the owner's existing task list and asking what each nickname, acronym and codename means.
- **update**: syncs tasks from connected trackers, triages stale items, and fills memory gaps. `--comprehensive` also scans chat, email, calendar and documents for commitments that never became tasks.

## Trigger conditions

`start` on first use. `update` when the owner wants to sync or triage. `task-management` on "what is on my plate", "remind me to", "done with". `memory-management` whenever a request contains shorthand to decode or the owner says "remember this" or "X means Y".

## Inputs and outputs

- **In:** conversation, an existing to-do list, optionally connected chat, email, calendar and tracker.
- **Out:** `CLAUDE.md` (kept to roughly 50–100 lines), `memory/glossary.md`, `memory/people/*.md`, `memory/projects/*.md`, `memory/context/company.md`, `TASKS.md`, and the HTML dashboard.

## Tools and connectors required

None. The plugin's `.mcp.json` pre-wires Slack, Notion, Asana, Linear, Atlassian, monday.com and ClickUp, with empty slots for Google Calendar and Gmail. Without them, `update` skips the sync and still triages and decodes.

## Method it encodes

- **Decode before acting.** Look up every name and term in the hot cache, then the glossary, then the detailed files, then ask the owner and store the answer.
- **Capture nicknames and alternate names**; the skill treats these as the critical data.
- **Promote and demote.** Frequently used entries move into the hot cache; finished projects and stale contacts drop back to deep memory.
- **Task conventions:** bold title, who it is for, due date; "since" dates on waiting items; completed items struck through and dated; Done cleared after about a week.
- **Stale rules:** flag tasks past due, active for 30 days or more, or with no person or project attached.
- **Never auto-add.** Tasks and memories extracted from conversations, email or meetings are offered, grouped by confidence, and written only after the owner agrees.

## Quality and depth

About 3,400 words across the four skills plus a 98 KB dashboard. Clear file formats and worked examples. Every example is corporate (finance leads, pipeline status reports, database migrations), and there is no scheduling: nothing fires at 6 pm unless something else runs the skill.

## Maintenance, licence and cost

Apache-2.0, Anthropic-maintained, v1.3.1 installed. Free.

## Fit for a grooming business

The structure transfers once the vocabulary is swapped. "People" becomes clients and their pets, staff, vendors and referral partners (vets, daycares). "Terms" becomes the shop's shorthand: "the doodle rule", "puppy intro", "VIP list". "Projects" becomes the price increase, the membership launch, the second van. "Preferences" holds the rules an agent must respect: no texts after 7 pm, never discount a first groom, always use the pet's name. It is not a client database: do not put hundreds of clients in `memory/people/`. Keep that in the grooming software or a sheet and use memory for the 30 clients and partners who need special handling. Best for solo and small-salon owners who run the business from their own head.

## How a groomer makes money with this

1. Run `start` and feed it your current to-do list; answer the decode questions once.
2. Add the shop rules as preferences so every drafted message obeys them.
3. Keep growth commitments in `TASKS.md` (ask the vet whether you may leave cards, with no reward to the clinic or its staff, post the price notice) and run `update` weekly so they do not rot.

The return is indirect: fewer dropped follow-ups and less re-explaining. A referral partner you actually called back is the kind of task this keeps alive.

Example prompt: "Start the productivity system. My to-dos are in this note. Learn my shorthand, then remember: never text clients after 7 pm, and 'VIP' means clients on a standing 4-week slot."
