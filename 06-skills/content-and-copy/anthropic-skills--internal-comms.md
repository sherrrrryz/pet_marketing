---
title: internal-comms (anthropics/skills)
domain: skills
type: content-and-copy
angle: anthropic-skills--internal-comms
skill_name: internal-comms
publisher: Anthropic
source_url: https://github.com/anthropics/skills/tree/main/skills/internal-comms
kind: claude-skill
runs_on: [claude-ai, claude-code, claude-api]
requires: [none (Slack / email / Drive connectors optional)]
licence: Apache-2.0
cost: free (example skills are available on paid Claude plans)
maintenance: "repo 211k stars, last push 2026-12-22 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of reading its four reference files"
jobs: []
grooming_fit: 2
applies_to: [multi-location]
revenue_lever: other
related: [anthropic-skills--doc-coauthoring.md, comparison.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# internal-comms (anthropics/skills)

## What it is

An example skill in Anthropic's public skills repository ([anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/internal-comms)) for writing communications that stay inside a company: team status updates, company newsletters, FAQ round-ups, leadership and incident reports. The repository's README describes these skills as demonstrations, and says behaviour inside Claude products may differ.

## What it does

Routes a request to one of four instruction files and writes the communication in that file's format: a Progress / Plans / Problems ("3P") team update, a company-wide newsletter, a set of frequently asked questions with answers, or a general fallback.

## Trigger conditions

Any request for an internal communication: status report, leadership update, 3P update, newsletter, FAQ, incident report, project update.

## Inputs and outputs

Input is the request plus whatever source material exists. Where chat, email, calendar or document tools are connected, the newsletter and FAQ files tell the agent to mine them for the most-reacted-to messages, company-wide emails and widely shared documents; without them it asks the user what to cover and only polishes. Output is short, bulleted text sized for chat or email (the newsletter guide suggests roughly 20 to 25 bullets, each one or two sentences).

## Tools and connectors required

None required. Slack, email, calendar and Drive are named as helpful.

## Method it encodes

- Pick the format first, then load only that file.
- **Newsletter**: write as "we", link heavily to sources, group by area, prioritise company-wide impact and leadership announcements, and leave team-level detail to the 3P updates.
- **FAQ**: find the questions many people are asking, answer in one or two sentences, base answers on official communications, say when something is uncertain, and flag questions that need an executive answer.
- **General**: ask audience, purpose, tone and format; put the most important information first; active voice.
- If the request matches none of the formats, ask instead of guessing.

## Quality and depth

Shallow. The top-level file is a router of about twenty lines; the four example files are short prompts written for a company the newsletter guide itself sizes at over a thousand people. No evals or scripts. It is a good illustration of the "router plus per-format file" skill pattern and little more.

## Maintenance, licence and cost

Apache-2.0 (licence file in the skill folder). The repository is very active, but this skill is a stable example and rarely changes.

## Fit for a grooming business

Low. A solo or home-based groomer has no internal audience. A salon with staff or a multi-location operator could use the pattern, not the content: a weekly team note (what changed in pricing, which add-on to offer this week, policy reminders, shout-outs) and a staff FAQ ("what do I say when a client disputes the matting fee?"). The enterprise assumptions (Slack reactions, executive announcements) are baggage. It is recorded here because it is the official Anthropic example for this kind of writing and because the starting list for this category named it.

The larger value is as a template for a groomer-specific skill: replace the four files with "price-increase letter", "policy notice", "service-page copy" and "team note" and the router design carries over unchanged.

## How a groomer makes money with this

- Indirectly: a consistent weekly team note is how an upsell script or a new deposit policy reaches every groomer and receptionist. Staff who know this week's add-on offer it.
- A staff FAQ on fees and policies keeps answers consistent across locations, which reduces refunds given away at the desk.

Example prompt: "Using internal-comms, write this week's team note for my two salons as a 3P update. Progress: we rebooked 41 of 60 clients at checkout. Plans: offer the de-shed add-on to every double-coated dog. Problems: three no-shows on Saturday; remind everyone the deposit applies to all new clients."
