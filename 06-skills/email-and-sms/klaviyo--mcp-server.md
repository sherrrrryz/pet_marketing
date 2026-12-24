---
title: Klaviyo MCP server (Klaviyo, official)
domain: skills
type: email-and-sms
angle: klaviyo--mcp-server
skill_name: Klaviyo MCP server
publisher: Klaviyo
source_url: https://developers.klaviyo.com/en/docs/klaviyo_mcp_server
kind: mcp-server
runs_on: [claude-ai, cowork, claude-code, chatgpt, cursor, codex, any-mcp-client]
requires: [Klaviyo account with Owner/Admin/Manager or Integrations permission, OAuth sign-in (remote) or private API key (local)]
licence: proprietary
cost: needs a Klaviyo account; Claude connectors need a paid Claude plan per Klaviyo's docs
maintenance: "official; per-user OAuth sign-in introduced 2026-12-17 per the connect page (observed 2026-12-24)"
verification: read-readme
jobs: [fill-the-book, rebook-and-retain, report-results]
grooming_fit: 3
applies_to: [salon, multi-location]
revenue_lever: retention
related: [comparison.md, thatrebeccarae--klaviyo-analyst.md, anthropic-marketing--email-sequence.md, mailchimp--mcp-server.md, ../../01-marketing/email-sms-marketing/_overview.md, ../../01-marketing/email-sms-marketing/segmentation.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Klaviyo MCP server (Klaviyo, official)

## What it is

Klaviyo's own Model Context Protocol server, documented on [developers.klaviyo.com](https://developers.klaviyo.com/en/docs/klaviyo_mcp_server). It is the email-marketing server pre-wired into Anthropic's `marketing` plugin on this machine (`.mcp.json` entry `klaviyo` → `https://mcp.klaviyo.com/mcp`). There is a hosted remote server (recommended) and a local one (`uvx klaviyo-mcp-server@latest` with a private API key). It is a connector, not a skill: it gives an agent hands, and no opinions about what to send.

## What it does

Lets an agent read and change a Klaviyo account: campaigns, flows, profiles, lists and segments, templates, images, reporting and more. Klaviyo's "available tools" page lists over 300 tools in about 30 categories.

## Trigger conditions

No trigger of its own. The agent uses it when a loaded skill or the user's request needs Klaviyo data or actions. In this session the server appears as `plugin:marketing:klaviyo` and is not yet authorized.

## Inputs and outputs

Input: an authenticated connection. Each person signs in with their own Klaviyo login and the agent acts with that person's access. Output: JSON tool results the agent turns into reports, drafts or changes in the account.

## Tools and connectors required

Remote: streamable HTTP at `https://mcp.klaviyo.com/mcp`, OAuth, no API key in the config. First connection for a company needs an Admin to approve the app. Supported clients named by Klaviyo: Claude (listed or custom connector), ChatGPT, Cursor, VS Code, Claude Code, Codex CLI. Query parameters shape the tool surface on custom connections: `read-only`, `core-tools-only` (about 30 tools), `disable-tools-with-user-generated-content`, `toolsets`, `beta`. The listed Claude connector does not accept these parameters.

## Method it encodes

None in the marketing sense; what matters is what it can and cannot do, as documented on 2026-12-24:

- **Can send.** Campaign tools include create, clone, add message, add A/B variation, set audience, and `send_campaign`, plus schedule, reschedule and cancel. Scheduling tools require user confirmation.
- **Flows.** Can create a flow, change a flow's status, update an action and delete a flow; adding an action to a flow is a beta tool. So building a whole multi-step automation through the server is only partly supported.
- **Consent.** Has subscribe and unsubscribe tools that work per channel and list, plus bulk suppress and unsuppress.
- **Templates.** Can create HTML and drag-and-drop email templates. No SMS template tool is listed.
- **SMS.** The tools page does not say whether campaign tools cover SMS campaigns; a text-messaging category covers configuration, senders and sender registrations. Treat SMS campaign creation through the server as unverified.
- **Safety levers.** Read-only mode disables every write tool; another switch hides tools that return customer-written content, which is where prompt injection would arrive.

## Quality and depth

The most capable ESP connector verified in this category: broad, first-party, with send and schedule tools and sensible guard rails. The size of the tool list is itself a cost (Klaviyo notes free Claude Desktop users may hit context limits with everything enabled). It carries no compliance logic of its own beyond what the Klaviyo platform enforces.

## Maintenance, licence and cost

First-party and actively changed (the sign-in model changed a week before observation; connections made earlier had to be re-authorized). Proprietary service. Klaviyo plan pricing was not checked in this session.

## Fit for a grooming business

Capable, but Klaviyo is an e-commerce platform. A groomer's source of truth is the booking system, and Klaviyo only helps if appointment data flows into it (last visit date, next appointment, service, pet name). Salons with an online store, or multi-location groups with a marketer, are the realistic users. For them this is the one connector here where an agent can take a sequence from draft to scheduled send without leaving the chat. Pair it with a drafting skill; alone, it will happily send a badly targeted blast.

## How a groomer makes money with this

- Start in read-only mode until the data looks right.
- Ask the agent for clients whose last-visit property is more than eight weeks old and who are subscribed to marketing email, leaving out open complaints and pets that have died. Create a segment, draft the win-back campaign, check the list, then schedule it, confirming at the schedule step.
- Pull a monthly report of which flows produced bookings.

Example prompt: "Using Klaviyo in read-only mode, show how many profiles have last_groom_date more than 56 days ago and are subscribed to email. Then draft (do not send) a campaign to that segment with the win-back copy below, leaving out open complaints and pets that have died."
