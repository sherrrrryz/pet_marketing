---
title: Airtable plugin and MCP server (Airtable)
domain: skills
type: crm-and-automation
angle: airtable--airtable-plugin
skill_name: airtable (8 skills incl. airtable-overview, sales-ops, marketing-ops, airtable-filters)
publisher: Airtable
source_url: https://github.com/Airtable/skills
kind: claude-plugin
runs_on: [claude-code, codex, cursor, gemini-cli, any-mcp-client]
requires: [Airtable account; official Airtable MCP server (mcp.airtable.com/mcp)]
licence: MIT
cost: free plugin; Airtable free tier or paid plan
maintenance: "plugin v0.1.0; repo 57 stars, last push 2026-07-21 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "most skills in the plugin; only the overview and two openings were read"
jobs: [rebook-and-retain, report-results]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [notion--notion-plugin.md, monday--monday-crm-plugin.md, anthropic-small-business--crm-autopilot.md, cluster--sheet-to-sms-reminder-templates.md, ../../01-marketing/email-sms-marketing/segmentation.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Airtable plugin and MCP server (Airtable)

## What it is

Airtable's official plugin, listed in the official Claude Code marketplace and published at [Airtable/skills](https://github.com/Airtable/skills). It bundles the hosted Airtable MCP server with eight skills, and also installs on Codex and Cursor or as standalone skills through the `skills` CLI. The README, `airtable-overview` and the opening sections of `sales-ops` and `marketing-ops` were read; the other skills were seen by name and size only.

## What it does

- **Connector:** create bases and tables, define fields, read and write records, share interfaces.
- **`airtable-overview`** (about 340 words): the data model in plain terms: bases, tables, typed fields, records, views, automations, interfaces.
- **`sales-ops`** (about 4,400 words): scaffolds pipeline and CRM workflows; defaults to augmenting an existing CRM, also supports Airtable as the CRM.
- **`marketing-ops`** (about 4,400 words): request intake, campaign and content calendars, budgets, events.
- **Helpers:** `airtable-filters`, `airtable-cli`, `agent-activity-log`, `show-airtable-link`, and a `product-ops` skill that is not relevant here.

## Trigger conditions

`sales-ops` when the owner wants to track deals, accounts or a pipeline. `marketing-ops` for a content calendar, campaign tracker or budget. `airtable-overview` whenever the agent needs context on how Airtable structures data.

## Inputs and outputs

- **In:** answers to three scoping questions; optionally existing spreadsheets.
- **Out:** a base with tables, fields, linked records and views; records created or updated; a link to the base.

## Tools and connectors required

The Airtable MCP server (`mcp.airtable.com/mcp`). Without it the skills can still propose a schema in text, but nothing is built.

## Method it encodes

- **Ask scope before building.** Both ops skills open with three questions: team size, which sub-workflow comes first, and what kind of customers. `sales-ops` says most Airtable sales users are not tech-SaaS teams and names real estate, mortgage, nonprofit and other vertical CRMs.
- **Size the schema to the team.** A solo operator gets a three-table base, not an enterprise deal desk.
- **Usually keep the existing system of record** and use Airtable for what spills into spreadsheets.
- **Shared visual surfaces** (grid, kanban, calendar) are the point: humans and agents look at the same data.

## Quality and depth

The two ops skills are long and thoughtful about fitting structure to context, with personas and branching. They are still written for teams with roles like RevOps and deal desk. `sales-ops` explicitly leaves post-sale and customer-success work to a future skill, so retention is out of its scope. The repo was last pushed in July 2026, five months before observation, and the plugin is at v0.1.0.

## Maintenance, licence and cost

MIT, vendor-owned, low recent activity. Airtable has a free tier with record and automation-run limits; check current plan limits before relying on automations.

## Fit for a grooming business

Airtable is the strongest "step up from a spreadsheet" for a groomer whose grooming software will not export into anything smarter. Its advantages over a Google Sheet are linked records (one client, several pets, many visits), formula fields (next due date = last groom + cycle weeks), filtered views ("overdue, no booking", "birthday next month", "waitlist for Saturdays") and built-in automations that can run when a record enters a view. None of the bundled skills knows that shape; the owner or agent has to describe it. Treat `sales-ops` as a schema-design assistant and tell it plainly: consumers, repeat service, one row per pet.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version. Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

1. Ask for a base with Clients, Pets, Visits and Waitlist tables, a next-due formula, fields for written text consent, email consent and "do not contact" (STOP replies, open complaints, pets that have died), and three views that hide anyone marked do not contact: Overdue, Birthdays next 30 days, Waitlist by day.
2. Load the grooming software export into Visits weekly.
3. Work the Overdue view each Monday, texting only those with written consent to marketing texts and including an opt-out line; use the Waitlist view the moment a cancellation comes in.
4. If comfortable, add an Airtable automation that emails you the Overdue view every Monday.

Filling one cancelled $80 slot a week from the waitlist is about $4,000 a year in sales, before groomer pay and supplies (illustrative arithmetic; see [waitlist and gap filling](../../01-marketing/booking-funnel/waitlist-and-gap-filling.md)).

Example prompt: "Design an Airtable base for a grooming salon: clients, pets, visits and a waitlist. I am a solo owner, customers are consumers, and the first thing I need is a view of pets overdue for their next groom. Include text consent, email consent and do-not-contact fields, and hide do-not-contact clients from every outreach view."
