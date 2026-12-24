---
title: monday CRM plugin (monday.com)
domain: skills
type: crm-and-automation
angle: monday--monday-crm-plugin
skill_name: monday-crm (10 skills incl. workspace-builder, automate-crm, run-sequence, data-cleanup)
publisher: monday.com
source_url: https://github.com/mondaycom/mcp/tree/master/plugins/monday-crm
kind: claude-plugin
runs_on: [claude-code, cowork]
requires: [monday CRM account; monday MCP connector (OAuth)]
licence: MIT
cost: free plugin; needs a paid monday CRM subscription
maintenance: "plugin v0.6.4; repo mondaycom/mcp 442 stars, last push 2026-12-24 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "seven of the ten skills"
jobs: [convert-leads, rebook-and-retain]
grooming_fit: 3
applies_to: [salon, multi-location]
revenue_lever: retention
related: [hubspot--mcp-server-and-connector.md, airtable--airtable-plugin.md, anthropic-small-business--crm-autopilot.md, ../lead-handling-and-sales/_overview.md, ../../01-marketing/booking-funnel/new-client-intake.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# monday CRM plugin (monday.com)

## What it is

monday.com's official Claude plugin for monday CRM, listed in the official Claude Code marketplace and published in [mondaycom/mcp](https://github.com/mondaycom/mcp/tree/master/plugins/monday-crm). It bundles ten skills with the hosted monday MCP connector (`mcp.mondaycrm.ai/mcp`). Everything a skill produces is written back into monday as a board, dashboard, doc or update. The README and three skills (`workspace-builder`, `automate-crm`, `run-sequence`) were read; the other seven are described from the README table.

## What it does

| Skill | Job |
|---|---|
| `workspace-builder` | Builds CRM boards, columns and stages from a plain description of the business |
| `automate-crm` | Creates, lists and switches board automations ("when status changes, notify…") |
| `run-sequence` | Lists, creates, activates email sequences; enrolls contacts; reports open and reply rates |
| `data-cleanup` | Board health check and bulk fixes |
| `log-activity`, `meeting-to-deal` | Log calls and notes; turn meeting transcripts into deal updates |
| `daily-briefing`, `forecast`, `activity-insights`, `win-loss-review` | Sales management reporting |

## Trigger conditions

Each skill lists trigger phrases: "set up my CRM", "when a deal is won notify me", "create a drip sequence", "clean my CRM", "morning briefing". `automate-crm` and `run-sequence` each say when to use the other instead.

## Inputs and outputs

- **In:** a description of the business (the `workspace-builder` example argument is a window-coverings company selling to consumers with about 50 leads a month); a rule in plain words; a sequence name and contacts.
- **Out:** real boards and columns, a setup doc, live automations, enrolled contacts, analytics tables.

## Tools and connectors required

The monday MCP connector; every skill starts with a connector check and stops with an install prompt if it fails. No offline fallback.

## Method it encodes

- **`workspace-builder`:** discover, propose, confirm, build, optionally seed 5–10 example rows marked as Claude-created, then hand off to `automate-crm`. It searches for an existing CRM board first to avoid duplicates.
- **`automate-crm`:** when the request is vague, offer the three most common patterns. It publishes usage counts by account to justify the default (status change then move item to a group). It states the engine's limits honestly: one trigger per automation, no date arithmetic ("7 days from today" is not possible), legacy automations are read-only.
- **`run-sequence`:** new sequences start inactive; deactivating does not stop people already enrolled; steps cannot be edited through the connector, only in the monday UI; and personalization placeholders must not be added because one was sent literally in a live test.

## Quality and depth

Deep and candid. Skills run 950 to 4,100 words, with explicit allowed-tool lists and documented connector gotchas. The candour about limits is the most useful part. All of it is sales-pipeline shaped.

## Maintenance, licence and cost

MIT, vendor-maintained, pushed the day of observation. The plugin is free; monday CRM is a paid per-seat product (check current pricing).

## Fit for a grooming business

Only for a groomer who already runs on monday.com, or a multi-location operator who wants a shared board for enquiries, staff tasks and membership sales. Two limits matter. The lack of date arithmetic means "nudge me 6 weeks after last groom" cannot be built as a relative rule; it needs a pre-computed "next due" date column filled by an import or a formula. And sequences are email with no documented merge fields through this connector, so a pet's name cannot be inserted that way. `workspace-builder` is the one skill that helps a non-technical owner immediately: it will build a sensible board from "mobile grooming, consumers, 40 new enquiries a month".

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

1. Have `workspace-builder` create an Enquiries board (New, Quoted, Booked, Lost) and a Clients board with a "next due" date.
2. Use `automate-crm` for "when next due arrives, notify me" and "when status becomes Booked, move to Clients".
3. Work the notification list daily by phone, or by text only where the client gave a written opt-in to marketing texts. Skip STOP replies, open complaints and pets that have died.

The gain is fewer lost enquiries. If 40 enquiries a month convert at 50% and better follow-up lifts that to 60%, that is 4 more first appointments a month (illustrative arithmetic; see [lead conversion](../../05-lead-conversion/_taxonomy.md)).

Example prompt: "Build me a CRM for a two-van mobile grooming business: an enquiries board and a clients board with pet name, breed, last groom, next due date, text consent and do not contact. Then add an automation that notifies me when next due arrives. Do not message clients."
