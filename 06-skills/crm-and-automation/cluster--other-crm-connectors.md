---
title: Other CRM connectors — Pipedrive, Zoho, Keap, Salesforce, Carta
domain: skills
type: crm-and-automation
angle: cluster--other-crm-connectors
skill_name: Pipedrive MCP server; Zoho MCP; (Keap: none official); salesforce-development; carta-crm
publisher: Pipedrive; Zoho; Salesforce; Carta
source_url: https://www.pipedrive.com/en/features/mcp-server
kind: mcp-server
runs_on: [claude-ai, chatgpt, cursor, any-mcp-client]
requires: [an account with the CRM vendor; OAuth]
licence: proprietary
cost: included with the CRM subscription (Pipedrive: token limits per plan)
maintenance: "vendor pages read 2026-12-24"
verification: read-readme
jobs: [convert-leads]
grooming_fit: 2
applies_to: [multi-location]
revenue_lever: other
related: [hubspot--mcp-server-and-connector.md, monday--monday-crm-plugin.md, highlevel--highlevel-mcp-server.md, anthropic-small-business--crm-autopilot.md, ../lead-handling-and-sales/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Other CRM connectors — Pipedrive, Zoho, Keap, Salesforce, Carta

## What it is

A record of the remaining general CRM connectors that were checked, so nobody re-researches them. None is a good first tool for a groomer. They matter only if the business already runs on one.

| Product | Status found | Evidence |
|---|---|---|
| **Pipedrive** | Official MCP server and Claude/ChatGPT connectors. OAuth sign-in. Reads deals, contacts, organizations, leads, pipeline and activity; writes deals, contacts, activities, leads, follow-ups and stage moves. Available on all plans; usage governed by token limits with extra tokens purchasable. Vendor also ships prebuilt "Skills" for daily priorities, deal triage and forecasting (not read). | [Pipedrive feature page](https://www.pipedrive.com/en/features/mcp-server) |
| **Zoho** | "Zoho MCP" is a product for configuring your own MCP servers over Zoho apps. The page names CRM, Mail, Calendar, Desk, Projects, WorkDrive, Books, Bigin and others. Zoho Bookings and Zoho Campaigns are not named on the page. OAuth; agents act within the user's permissions. No price stated. Anthropic's small-business plugin also wires Zoho CRM, Books, Desk and Projects endpoints. | [zoho.com/mcp](https://www.zoho.com/mcp/) |
| **Keap** | No official MCP server found; a Keap community forum thread and several third-party servers appeared in search results (not opened). | search results only |
| **Salesforce** | `salesforce-development` in the official Claude Code marketplace is a developer plugin (metadata, Apex, deploy). Not a CRM-user tool. | marketplace.json entry |
| **Carta CRM** | `carta-crm` in the official marketplace manages investor and fundraising records. Irrelevant. | marketplace.json entry |
| **Catalyst by Zoho** | `catalyst-by-zoho` in the official marketplace is for Zoho's serverless developer platform, not Zoho CRM. Irrelevant. | marketplace.json entry |

## What it does

Pipedrive and Zoho connectors let an agent search, create and update CRM records in plain language. Both follow the pattern seen with HubSpot: the agent can do only what the signed-in user can.

## Trigger conditions

No skill text was read for any of these.

## Inputs and outputs

Plain requests in; records, lists and confirmations out.

## Tools and connectors required

The vendor account. Pipedrive's page does not print the server URL; it refers to its MCP documentation and to the connector directories in Claude and ChatGPT.

## Method it encodes

None read. Pipedrive's page describes turning meeting notes into CRM records and generating follow-up tasks, which is the same "stop doing data entry" job that Anthropic's [crm-autopilot](anthropic-small-business--crm-autopilot.md) covers across CRMs.

## Quality and depth

Listing-level knowledge only. Enough to say they exist and what they are for.

## Maintenance, licence and cost

Vendor-maintained. Pipedrive's token limits mean heavy agent use can add cost. Zoho states no licence cost for MCP on the page read.

## Fit for a grooming business

Pipedrive and Salesforce are sales-pipeline tools built for businesses that chase deals; a groomer's revenue comes from repeat appointments, so the model is wrong. Zoho is plausible for a multi-location operator already using Zoho One for books, mail and CRM, and its Bigin small-business CRM is on the supported list; the retention value would come from syncing last-groom dates in, as described for HubSpot. Keap is sometimes sold to local service businesses for email and text automation, but with no official connector the route is Zapier or a third party. Franchise groups selling franchises or corporate accounts (B2B) are the one grooming case where a pipeline CRM fits.

## How a groomer makes money with this

1. If you are not already on one of these, skip them; use a sheet, Airtable or your grooming software.
2. If you are, connect it read-only and ask the two retention questions every week: who is past cycle with no booking, and which new enquiries have had no reply.
3. Multi-location owners selling corporate or breeder accounts can use the pipeline as designed.

The honest value here is avoiding a wrong purchase: a pipeline CRM subscription that duplicates the client list in grooming software costs money and adds work without adding appointments.

Example prompt: "Connect to my Zoho CRM read-only. Which contacts have a 'last groom date' more than 10 weeks ago and no open activity? Give me names and phone numbers only."
