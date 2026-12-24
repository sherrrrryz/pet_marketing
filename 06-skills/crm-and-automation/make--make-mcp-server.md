---
title: Make MCP server (Make)
domain: skills
type: crm-and-automation
angle: make--make-mcp-server
skill_name: Make MCP server
publisher: Make
source_url: https://developers.make.com/mcp-server/make-mcp-server
kind: mcp-server
runs_on: [claude-ai, claude-code, chatgpt, any-mcp-client]
requires: [Make account; scenarios built in Make; OAuth or MCP token]
licence: proprietary
cost: scenario-run tools on all Make plans; management tools need a paid Make plan
maintenance: "vendor-hosted; docs read 2026-12-24"
verification: read-readme
jobs: [rebook-and-retain, fill-the-book]
grooming_fit: 3
applies_to: [salon, mobile, multi-location]
revenue_lever: retention
related: [zapier--zapier-mcp-plugin.md, czlonkowski--n8n-mcp-and-n8n-skills.md, cluster--meta-connectors.md, cluster--sheet-to-sms-reminder-templates.md, ../../01-marketing/email-sms-marketing/core-automated-flows.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Make MCP server (Make)

## What it is

Make's official, cloud-hosted MCP server ([developer docs](https://developers.make.com/mcp-server/make-mcp-server)), connection URL `https://mcp.make.com/v2`. It lets an MCP client such as Claude or ChatGPT run the owner's Make scenarios as tools and, on paid plans, manage the Make account. It is a connector with no bundled marketing method; Make's docs mention optional "Make Skills" instruction files, which were not read.

## What it does

- **Scenario-run tools:** every scenario that is active or set to on-demand becomes a tool the agent can call, with the scenario's declared inputs and outputs.
- **Management tools (paid plans):** view and modify scenarios, connections, webhooks, data stores, teams and organizations.

The scopes chosen at connection time decide which tools the client receives; "MCP toolboxes" restrict which scenarios are exposed.

## Trigger conditions

No skill text, so no trigger rules. The agent uses a scenario tool when its description matches the request, which is why Make's docs tell users to write detailed scenario descriptions.

## Inputs and outputs

- **In:** whatever inputs the scenario defines (for example a date, a client ID).
- **Out:** the scenario's outputs, or an execution ID if the run outlasts the timeout.

## Tools and connectors required

A Make account and at least one scenario. OAuth sign-in, or a token-based URL. Timeouts matter: scenario-run tools return within 25 seconds over OAuth; a slower scenario keeps running (up to 40 minutes) and the client must fetch the result later using the execution ID.

## Method it encodes

None about marketing. The design opinion is architectural: the owner (or a freelancer) builds deterministic scenarios in Make's visual editor, and the agent only chooses when to run them and with what inputs. That is a safer split than letting an agent improvise multi-step writes, because the risky logic is fixed and testable.

## Quality and depth

Documentation is clear on plans, scopes and timeouts. There is no guidance for small businesses and no templates in the server itself.

## Maintenance, licence and cost

Vendor-hosted and current. Make bills by operations (credits) per scenario run; the free plan has a small monthly allowance (check current limits). An older self-hosted `integromat/make-mcp-server` repo is referenced in directories as legacy; the repo path returned 404 through the GitHub API on 2026-12-24.

## Fit for a grooming business

Make is the usual cheaper alternative to Zapier for multi-step flows with branching, and many small-business automation freelancers build in it. For a groomer the realistic setup is: someone builds three or four scenarios once ("send reminder texts for date X", "text waitlist for slot Y", "send birthday message batch", "append export to client sheet"), and the owner then triggers or supervises them from Claude in plain language. Building scenarios is not a non-technical task; running them through the connector is. As with Zapier, it depends on whether the grooming software has a Make app, a webhook or only an export.

## How a groomer makes money with this

1. Pay a freelancer once, or spend a weekend, to build the reminder, waitlist and win-back scenarios against your sheet and texting provider. The waitlist and win-back ones must check a written text-consent column, skip STOP replies, open complaints and pets that have died, add an opt-out line, and return a preview before anything is sent.
2. Set each to on-demand with a clear description and expose only those through a toolbox.
3. From Claude: "Preview the waitlist scenario for Thursday 2 pm, small dogs only. Send after I approve the list and text."
4. Keep the daily reminder on Make's own schedule so it does not depend on you opening Claude.

The value is the same recovered slots and rebookings as any automation here; Make simply tends to cost less per run than Zapier at volume (unsourced estimate; compare current pricing).

Example prompt: "List my Make scenarios and say which ones send messages. Then run only the preview of 'Win-back batch' for opted-in clients whose last visit was 10 to 14 weeks ago. Show me the recipients and the text. Do not send or queue anything until I say yes."
