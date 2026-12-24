---
title: HubSpot MCP server, Claude connector and the hubspot / import-contacts skills (HubSpot)
domain: skills
type: crm-and-automation
angle: hubspot--mcp-server-and-connector
skill_name: HubSpot MCP server (mcp.hubspot.com); plugin skills hubspot, import-contacts
publisher: HubSpot
source_url: https://developers.hubspot.com/mcp
kind: mcp-server
runs_on: [claude-ai, cowork, claude-code, chatgpt, gemini-cli, any-mcp-client]
requires: [HubSpot account (free CRM works); OAuth sign-in]
licence: proprietary (server); Apache-2.0 (plugin repo)
cost: free with any HubSpot seat; API usage counts against plan capacity
maintenance: "vendor-hosted; plugin repo HubSpot/hubspot-mcp-plugins 5 stars, last push 2026-10-12, hubspot-sales v2.3.0 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of whether every skill and reference file in the package was read"
jobs: [rebook-and-retain, convert-leads, report-results]
grooming_fit: 3
applies_to: [salon, multi-location]
revenue_lever: retention
related: [anthropic-small-business--crm-autopilot.md, monday--monday-crm-plugin.md, cluster--other-crm-connectors.md, ../lead-handling-and-sales/_overview.md, ../email-and-sms/_overview.md, ../../01-marketing/email-sms-marketing/tools-and-vendors.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# HubSpot MCP server, Claude connector and the hubspot / import-contacts skills (HubSpot)

## What it is

HubSpot's official hosted MCP server at `mcp.hubspot.com`, the same server that sits behind HubSpot's built-in connectors for Claude, ChatGPT, Gemini and Copilot ([developer page](https://developers.hubspot.com/mcp)). HubSpot also publishes Claude plugins in [HubSpot/hubspot-mcp-plugins](https://github.com/HubSpot/hubspot-mcp-plugins); the `hubspot-sales` plugin (in the official Claude Code marketplace) bundles the connector with nine skills. Two of those are filed here because they are CRM plumbing: `hubspot` (router and quick lookups) and `import-contacts`. The selling skills (call-prep, daily-brief, follow-up, log-call, pipeline-pulse) belong to [lead-handling-and-sales](../lead-handling-and-sales/_overview.md).

## What it does

**Connector.** Reads and writes CRM records including custom objects, activities (calls, emails, meetings, notes, tasks), pipelines, custom properties, segments, campaigns, marketing email drafts and site pages. Read-only: inbox conversations, email and content analytics, users and teams. The developer page mentions marketing email *drafts* only; sending marketing email and enrolling contacts in workflows are not listed.

**`hubspot` skill.** Answers lookups and counts directly ("who have I not contacted in X days", open tasks, pipeline value), makes quick field updates, gives short best-practice answers, and routes to the specialist skills.

**`import-contacts` skill.** Brings contacts in from a CSV, a pasted list, or a connected mailbox: maps columns to HubSpot properties, drops the owner's own colleagues, checks duplicates by email in batches of 50, flags rows with missing or malformed emails, shows a selection table, and imports only what the owner ticks.

## Trigger conditions

The `hubspot` skill claims every HubSpot request as the entry point. `import-contacts` fires on any wish to bulk-add people: upload a CSV, import my list, add contacts from my email, migrate contacts.

## Inputs and outputs

- **In:** natural-language requests; a CSV or pasted list for import.
- **Out:** compact tables (capped at 10 rows), one-line stats, record links, confirmations of what changed; for import, an interactive table then a result summary.

## Tools and connectors required

A HubSpot account and OAuth. The skills first test the connection and stop with a "connect HubSpot" prompt if it fails. There is no paste-your-data fallback in these two skills.

## Method it encodes

- Agents can only see and do what the signed-in user can; writes wait for approval and are logged; properties marked sensitive are never exposed (per HubSpot's page).
- Contact before company; a deal only when there is a real commercial conversation; email is the duplicate key.
- Build record links from the account's own domain, never a hardcoded one.
- After an answer, offer one obvious next step, not a menu.

## Quality and depth

The two skills are about 1,100 and 1,550 words: tidy tool-call tables, little judgment. The server is mature (HubSpot says it has been in production for over a year) and broad. Weakness for this audience: everything is contact-company-deal, a B2B shape.

## Maintenance, licence and cost

Server is vendor-hosted and included with every HubSpot seat at no extra cost; heavy agent use counts toward the plan's API capacity. Plugin repo is Apache-2.0 with low public activity (5 stars) but vendor-owned. HubSpot's free CRM is enough to connect; marketing email volume and automation need paid Marketing Hub tiers (check current pricing).

## Fit for a grooming business

HubSpot is a reasonable second system for a groomer who wants proper email marketing and segments on top of grooming software, mainly multi-location operators with a marketing person. It is the wrong first tool for a solo groomer: there is no appointment or pet object out of the box, and it duplicates the client list held in the grooming system. If used, add custom contact properties (pet name, breed, last groom date, cycle weeks, location) and refresh them by importing the grooming software's export on a schedule; `import-contacts` handles the mapping and duplicate check, and the last-groom date then drives segments.

## How a groomer makes money with this

Start with read-only access where it is offered, and keep approval on for every change, send or post.

1. Export only the fields you need (name, email, email consent, do not contact, pet name, last appointment) from grooming software weekly; import with `import-contacts`.
2. Ask the connector for a segment: last groom more than cycle plus two weeks ago, no future booking, agreed to marketing email (Canada requires consent), not unsubscribed, no open complaint, pet still living.
3. Have it create a marketing email draft for that segment; review and send from HubSpot.
4. Track rebookings against the segment the following month.

This is worth the overhead only when the list is large (a few thousand clients across locations), where a 2–3 point lift in rebooking rate is real money (unsourced estimate; see [retention benchmarks](../../01-marketing/retention-loyalty-memberships/benchmarks.md)).

Example prompt: "Import this client export into HubSpot, matching on email, and update the 'last groom date' property. Then tell me how many contacts with email consent, and not marked do not contact, are more than 10 weeks since their last groom."
