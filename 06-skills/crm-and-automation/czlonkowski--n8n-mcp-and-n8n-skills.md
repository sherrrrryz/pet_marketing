---
title: n8n-mcp and n8n-skills (czlonkowski)
domain: skills
type: crm-and-automation
angle: czlonkowski--n8n-mcp-and-n8n-skills
skill_name: n8n-mcp (MCP server) and n8n-skills (14 skills incl. n8n-workflow-patterns)
publisher: Romuald Czlonkowski (czlonkowski)
source_url: https://github.com/czlonkowski/n8n-mcp
kind: mcp-server
runs_on: [claude-code, claude-ai, chatgpt, cursor, codex, any-mcp-client]
requires: [n8n instance (cloud or self-hosted) and its API key for building; none for documentation tools]
licence: MIT
cost: free; hosted option has a free tier of 100 tool calls a day; n8n cloud or hosting costs extra
maintenance: "n8n-mcp 23.5k stars, last push 2026-12-23; n8n-skills 6.8k stars, last push 2026-12-08 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "part of the skills README and every skill except n8n-workflow-patterns"
jobs: [rebook-and-retain, fill-the-book]
grooming_fit: 2
applies_to: [multi-location, salon]
revenue_lever: retention
related: [make--make-mcp-server.md, zapier--zapier-mcp-plugin.md, cluster--sheet-to-sms-reminder-templates.md, cluster--meta-connectors.md, ../skill-ecosystems-and-collections/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# n8n-mcp and n8n-skills (czlonkowski)

## What it is

Two community projects by the same author. [n8n-mcp](https://github.com/czlonkowski/n8n-mcp) is an MCP server that lets an AI assistant build, validate, test and repair workflows in n8n, the open-source automation platform. [n8n-skills](https://github.com/czlonkowski/n8n-skills) is a pack of 14 skills (plus a router and hooks) that teach the agent to use that server correctly. They are the most starred items in this category. The n8n-mcp README, the n8n-skills README (first part) and the `n8n-workflow-patterns` skill were read. The README notes it is separate from n8n's own built-in MCP server and can use that as a second backend.

## What it does

- **n8n-mcp:** 7 documentation and validation tools that work with no n8n connection (search nodes, read node details, validate a node or workflow, search and fetch templates), and 22 management tools that need the n8n API key (create and edit workflows, versions, test runs, executions, credentials, data tables). The README cites 4,213 nodes and 2,352 templates in its database.
- **n8n-skills:** expression syntax, tool usage, workflow patterns, validation, node configuration, JavaScript and Python code nodes, error handling, AI agents, sub-workflows, self-hosting and more.

## Trigger conditions

`n8n-workflow-patterns` says to consult it whenever the user asks to create, build or design an n8n workflow, automate a process or connect services, even without the word "pattern". The MCP-tools skill is marked highest priority.

## Inputs and outputs

- **In:** a description of the automation; an n8n URL and API key for live builds.
- **Out:** a validated workflow in the owner's n8n instance, or workflow JSON to import.

## Tools and connectors required

The documentation tools need nothing. Building needs a running n8n. Install is npx, Docker, or the author's hosted service (OAuth for claude.ai and ChatGPT).

## Method it encodes

From `n8n-workflow-patterns` (about 3,300 words plus five pattern files):

- Six patterns: webhook processing, HTTP API integration, database operations, AI agent, scheduled tasks, batch processing. Pick one first.
- Scheduled tasks follow schedule → fetch → process → deliver → log. That is the shape of a reminder or win-back job.
- Prefer native nodes (Filter, IF, Merge, Remove Duplicates, Date and Time) over custom code; code needs a written justification.
- A checklist: plan, implement, validate each node, validate the whole workflow, test with sample data, handle errors.

From the n8n-mcp README: test changes on a copy first, since edits overwrite whole workflows; keep exports of critical workflows; snapshots exist but a failed snapshot does not block an edit.

## Quality and depth

Deep, technical and well maintained, with evaluations in the repo. It is entirely about building n8n correctly; there is no CRM or retention content.

## Maintenance, licence and cost

Both MIT and active. n8n itself is fair-code and free to self-host; n8n cloud is paid. The author advertises paid build services in the README.

## Fit for a grooming business

Low for an owner, useful for whoever builds for them. n8n is the cheapest way to run high-volume automations (no per-task fee when self-hosted), which matters to a chain sending thousands of reminders a month, and to agencies serving many groomers. It asks for hosting, credentials, API keys and debugging, none of which a solo groomer should take on. The skills make an agent a competent n8n builder, so a technically minded owner or a freelancer can get from "sheet of appointments" to a working reminder and win-back workflow quickly. Marketplace templates for exactly that exist; see [the template cluster](cluster--sheet-to-sms-reminder-templates.md).

## How a groomer makes money with this

1. Have the builder read the server code and skill files before installing, keep that exact version, and use an n8n account that holds nothing else.
2. Decide whether volume justifies it: under a few hundred messages a month, use Zapier or the grooming software's own reminders.
3. If it does, have a builder use these tools to create a scheduled workflow: read tomorrow's appointments, send texts, write back "reminded" to prevent duplicates, email the owner a summary.
4. Add a weekly branch for pets past cycle that drafts for approval, only for clients with a recorded written opt-in, with an opt-out line. Exclude STOP replies, open complaints and pets that have died.

The saving is platform fees at scale, not new revenue: the same reminders and win-backs, at a lower marginal cost.

Example prompt (for a builder): "Using the scheduled-task pattern, build an n8n workflow that reads tomorrow's rows from my appointments sheet at 6 pm, texts each client through Twilio, marks the row as reminded, and emails me a summary. Validate it and test with sample data before activating."
