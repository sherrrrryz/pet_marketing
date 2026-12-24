---
title: HighLevel (GoHighLevel) MCP server
domain: skills
type: crm-and-automation
angle: highlevel--highlevel-mcp-server
skill_name: HighLevel MCP Server (LeadConnector)
publisher: HighLevel
source_url: https://marketplace.gohighlevel.com/docs/other/mcp
kind: mcp-server
runs_on: [claude-ai, cowork, claude-code, chatgpt, codex, cursor, any-mcp-client]
requires: [HighLevel sub-account login; a sending phone number for SMS]
licence: proprietary
cost: "no plan requirement stated in the docs; HighLevel subscription needed (third-party sources give $97 to $497/month), plus message fees"
maintenance: "vendor-hosted; docs list 717 actions across 38 feature areas (read 2026-12-24)"
verification: read-readme
jobs: [rebook-and-retain, fill-the-book, convert-leads, reviews-and-referrals]
grooming_fit: 4
applies_to: [salon, mobile, multi-location]
revenue_lever: retention
related: [hubspot--mcp-server-and-connector.md, cluster--other-crm-connectors.md, cluster--booking-and-field-service-connectors.md, ../lead-handling-and-sales/_overview.md, ../email-and-sms/_overview.md, ../../01-marketing/lapsed-customer-reactivation/database-reactivation-campaign.md]
sourcing: mixed
last_updated: 2026-12-24
---

# HighLevel (GoHighLevel) MCP server

## What it is

HighLevel's official hosted MCP server, documented at [marketplace.gohighlevel.com/docs/other/mcp](https://marketplace.gohighlevel.com/docs/other/mcp). HighLevel is the white-label CRM and marketing platform that many local-business marketing agencies resell, so a groomer may be using it under an agency's brand name. The Claude endpoint is `https://services.leadconnectorhq.com/mcp/anthropic/v2`; ChatGPT, Codex, Cursor and others have their own paths or official apps. Many community "GoHighLevel MCP" projects exist and are not this server.

## What it does

The docs describe four tools that front 717 actions in 38 feature areas: list the locations (sub-accounts), search operations, describe an operation, and execute it. Execution can preview a request without sending it. Feature areas named include:

| Area | Actions |
|---|---|
| Calendars and appointments (availability, booking) | 59 |
| Contacts | 32 |
| Conversations (SMS and messages) | 20 |
| Email marketing | 18 |
| Opportunities | 16 |
| Workflows (build, publish, inspect run history) | 11 |
| Social Planner | 51 |
| Ad Manager | 96 |

Payments, courses, projects, client portal and settings are also covered. So it can read, book and change appointments and send texts and emails. **Google reviews are not among the 38 areas**, so review replies through this server are not documented.

## Trigger conditions

No skill text. The agent searches operations when a request concerns the HighLevel account.

## Inputs and outputs

- **In:** plain requests naming a sub-account.
- **Out:** records, previews of proposed requests, and executed changes.

## Tools and connectors required

The docs say users sign in with their HighLevel login, pick sub-accounts and approve permissions; no API key or token is needed for the client endpoints. Available actions depend on the user's permissions and what the sub-account has enabled. SMS needs a sending number. New permissions require reconnecting.

## Method it encodes

None as marketing text. The stated operating rules are the useful part: an agent can preview a change on request, but previews do not guarantee success, and approval before each action is left to the AI client; changes cannot be undone through the assistant; **sending messages and publishing workflows take effect immediately**; new workflows save as drafts.

## Quality and depth

Very broad. It is the only connector in this category that covers contacts, calendar, two-way SMS, email and workflow automation in one account, which is the whole retention loop. The search-describe-execute design means the agent must find the right operation each time, so results depend on the model and on clear instructions. No small-business guidance is bundled.

## Maintenance, licence and cost

Vendor-hosted. The page states no plan or price requirement. One third-party guide says MCP needs the Unlimited plan; HighLevel's own docs do not, so ask before paying to upgrade. Buying a phone number through the assistant can add charges. HighLevel is sold by subscription, often marked up by an agency (check what your agency plan includes).

## Fit for a grooming business

Strong for the minority of groomers already on HighLevel, usually because an agency set up their missed-call text-back, review requests and reactivation campaigns. For them, this connector lets the owner ask questions and make changes without waiting on the agency: who has not booked in 10 weeks, what the win-back workflow is doing, how many texts went out. It is not a reason to adopt HighLevel: it is not grooming software, has no pet records, and running two calendars causes double bookings unless one is the master. The immediate-send behaviour is the main hazard for a non-technical owner; use previews and insist on a recipient count before any execute. SMS campaigns also need consent and registration ([TCPA](../../01-marketing/legal-compliance/tcpa-sms-and-calls.md)).

## How a groomer makes money with this

Start with read-only access where it is offered, and keep approval on for every change, send or post.

1. Ask for contacts tagged as clients with no appointment in the last 10 weeks and none upcoming. Keep only those with a recorded written opt-in to marketing texts; leave out anyone who replied STOP, has an open complaint or whose pet has died.
2. Have the agent draft a reactivation workflow and leave it as a draft; review the message (with an opt-out line), send hours and audience size.
3. Publish it yourself; check execution history after a week.
4. Ask monthly which workflows fired and how many bookings followed.

A reactivation text to 400 opted-in lapsed contacts with a 5% booking rate is 20 grooms, about $1,500 in sales at $75, before groomer pay and message fees (illustrative arithmetic; see [database reactivation](../../01-marketing/lapsed-customer-reactivation/database-reactivation-campaign.md) for sourced response ranges).

Example prompt: "In my HighLevel sub-account, how many contacts tagged 'client' have had no appointment in 70 days and have none booked? Count only those with a recorded written opt-in to marketing texts, and leave out STOP replies, open complaints and pets that have died. Preview, but do not execute, a draft workflow that texts them one rebooking message with an opt-out line."
