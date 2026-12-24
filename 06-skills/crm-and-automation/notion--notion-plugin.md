---
title: Notion plugin and MCP server (Notion)
domain: skills
type: crm-and-automation
angle: notion--notion-plugin
skill_name: Notion plugin (skills incl. notion-database-designer, knowledge-capture, plan-marketing-campaigns)
publisher: Notion Labs
source_url: https://github.com/makenotion/claude-code-notion-plugin
kind: claude-plugin
runs_on: [claude-code, cowork, claude-ai, any-mcp-client]
requires: [Notion account; Notion MCP server (mcp.notion.com/mcp)]
licence: MIT
cost: free plugin; Notion free or paid plan
maintenance: "plugin v0.1.1; repo 531 stars, last push 2026-12-17 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "every skill except notion-database-designer"
jobs: [report-results]
grooming_fit: 2
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [airtable--airtable-plugin.md, cluster--anthropic-productivity-memory-and-tasks.md, anthropic-small-business--crm-autopilot.md, ../ops-and-bookkeeping/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Notion plugin and MCP server (Notion)

## What it is

Notion's official Claude Code plugin ([makenotion/claude-code-notion-plugin](https://github.com/makenotion/claude-code-notion-plugin)), listed in the official marketplace. It packages the hosted Notion MCP server with about a dozen skills and several slash commands. Only the manifest, file list and the `notion-database-designer` skill were read; the others are noted by name.

## What it does

- **Connector:** search the workspace; create and update pages; create and query databases; comments.
- **`notion-database-designer`:** turns scattered notes or a described workflow into a tracker database with sensible fields and views, or improves an existing one.
- **Other skills by name:** `knowledge-capture`, `meeting-prep`, `plan-and-track-work`, `plan-marketing-campaigns`, `set-up-my-project`, `weekly-project-digest`, `create-my-team-handbook`, `research-documentation`, plus engineering and student-oriented ones.
- **Commands:** create a page, a task or a database row; query a database; find and search.

## Trigger conditions

`notion-database-designer` loads when the owner wants to set up or improve a tracker (requests getting lost, a content calendar, a team board). It says ordinary record updates are not its job.

## Inputs and outputs

- **In:** existing notes, a linked database, or a description of what keeps getting lost.
- **Out:** a database with properties and views, existing items carried over as records with their details, and a link plus a short note on where to start.

## Tools and connectors required

The Notion MCP server. Nothing is built without it.

## Method it encodes

From `notion-database-designer` (about 1,400 words plus a migration reference):

- Start from the outcome: what gets lost, what people need to act on. Infer fields; do not make the owner specify a schema.
- Inspect what exists and reuse it instead of creating a duplicate tracker; say so if discovery was incomplete.
- Decide what one record is before anything else.
- Do not force a proposal-and-approval round when the owner already asked for a concrete, non-destructive build.
- When moving notes into records, check for matches first, leave unknown owners and dates empty, and keep the source notes.
- Verify that the owner's original questions can be answered from the new tracker.

## Quality and depth

Well written and restrained. It is a general tracker designer with no CRM, retention or messaging knowledge. The plugin as a whole leans toward teams, engineering and knowledge work.

## Maintenance, licence and cost

MIT, vendor-maintained, pushed a week before observation. Notion has a free plan; check current limits.

## Fit for a grooming business

Marginal as a CRM. Anthropic's own `crm-autopilot` reference notes that Notion is better for notes and worse for anything numeric, and a grooming client list is mostly dates and counts. Notion suits the salon handbook, SOPs, a content calendar and a staff task board, which sit in [ops-and-bookkeeping](../ops-and-bookkeeping/_overview.md) and social categories. It is filed here because the taxonomy assigns Notion to this category and because some solo groomers already keep everything in it. If the client list is already in Notion, `notion-database-designer` will tidy it; otherwise choose a Google Sheet or Airtable for client data.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Use it for the things Notion is good at: a referral-partner tracker (vets, daycares, trainers, last contact, cards dropped), a waitlist page staff can edit from a phone, and the price-increase plan.
2. Ask the agent weekly which partners have not been contacted in 60 days.

Referral partners are a real acquisition channel for groomers, and a tracker stops the relationship going cold (see [referral programs](../../03-pet-marketing/referral-programs/_overview.md)).

Example prompt: "My referral partners are scattered across this Notion page. Turn them into a tracker with business type, contact, last visit and next step, and show me who I have not spoken to in two months."
