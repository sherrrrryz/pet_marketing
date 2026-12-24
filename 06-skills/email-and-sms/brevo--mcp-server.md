---
title: Brevo MCP server (Brevo, official)
domain: skills
type: email-and-sms
angle: brevo--mcp-server
skill_name: Brevo MCP server
publisher: Brevo
source_url: https://developers.brevo.com/docs/mcp-protocol
kind: mcp-server
runs_on: [claude-ai, claude-code, chatgpt, cursor, codex, vscode, any-mcp-client]
requires: [Brevo account, OAuth sign-in or an MCP API key sent as a bearer token]
licence: proprietary
cost: needs a Brevo account; plan requirements not stated on the page read
maintenance: "official; hosted at mcp.brevo.com (observed 2026-12-24)"
verification: read-readme
jobs: [fill-the-book, rebook-and-retain, report-results]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [comparison.md, indranilbanerjee--send-sms.md, eztexting--mcp-server.md, mailchimp--mcp-server.md, ../../01-marketing/email-sms-marketing/sms-strategy.md, ../../01-marketing/legal-compliance/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Brevo MCP server (Brevo, official)

## What it is

Brevo's first-party MCP server, documented at [developers.brevo.com/docs/mcp-protocol](https://developers.brevo.com/docs/mcp-protocol). Brevo (formerly Sendinblue) is an email, SMS, WhatsApp and light-CRM platform popular with small businesses, so this is one of the few official connectors that covers **both email and text** in one place. It is a connector with no marketing opinions.

## What it does

Exposes Brevo's account to an agent through one combined endpoint or 27 narrower ones: contacts, lists, segments, attributes, import and export, email campaign management, campaign analytics, templates, transactional templates, SMS campaigns, WhatsApp campaigns and management, deals, companies, tasks, pipelines, notes, senders, domains, IPs, webhooks and more.

## Trigger conditions

None of its own. Named as an alternative `~~email marketing` server by Anthropic's marketing plugin, and one of the two messaging platforms the `send-sms` command in digital-marketing-pro expects.

## Inputs and outputs

Authenticated connection in, tool results out. Two ways to authenticate: OAuth sign-in through a marketplace or custom connector (Claude, ChatGPT), or a dedicated MCP key generated in the account's API-keys page and sent as a bearer token.

## Tools and connectors required

Main endpoint `https://mcp.brevo.com/v1/brevo/mcp`; individual modules at `https://mcp.brevo.com/v1/brevo_<module>/mcp`, which lets a cautious user connect only, say, contacts and campaign analytics. Clients named: Claude, ChatGPT, Claude Code, Codex CLI, Cursor, Claude Desktop, VS Code, Cline.

## Method it encodes

None. The facts that matter, as read on 2026-12-24:

- **SMS and WhatsApp.** The module descriptions say the SMS-campaign and WhatsApp-campaign servers can create and send campaigns.
- **Email.** The email module is described as creating and managing campaigns; the page does not explicitly say "send".
- **Transactional SMS** (the kind used for a single appointment reminder) is not mentioned in the module list.
- **Marketplace connector versus direct connection.** The docs say marketplace connectors cover common use cases, not the whole API; full access needs the direct connection.
- **The MCP key grants full read and write access** to the account. There is no read-only switch described on this page, so narrowing by module is the main safety lever.
- **Unresolved conflict.** A web search summary of Brevo's marketing pages reported that the Claude connector creates drafts and never sends, schedules or deletes. Those pages returned only their titles when fetched, so that statement could not be verified here. Until checked in a live account, assume: directory connector may be draft-only; direct MCP-key connection can send SMS campaigns.

## Quality and depth

Broad first-party coverage, and the per-module endpoints are a good design for least privilege. Documentation is thinner than Klaviyo's or Mailchimp's on exactly which actions are gated, and there is no stated confirmation step on writes, so the gate must come from the agent host or from a skill such as the send commands in digital-marketing-pro.

## Maintenance, licence and cost

First-party hosted service. Beta status and plan requirements not stated on the page read. Brevo pricing was not checked.

## Fit for a grooming business

Reasonable. Combined email plus SMS in one contact database makes it a plausible single tool for a salon that has outgrown its booking software's built-in messaging, and it is the only verified official connector here, besides EZ Texting, through which an agent could plausibly send a text campaign. Caveats for US groomers: number registration and consent capture still have to be set up in Brevo, and nothing in the connector checks consent or quiet hours. Use it under a skill that does.

## How a groomer makes money with this

Connect the fewest modules you need, and keep approval on for every change, send or post.

- Connect only the contacts and analytics modules first and ask which past campaigns led to clicks on the booking link.
- When ready, connect the SMS-campaign module and draft a last-minute-openings text for clients with a recorded written opt-in to marketing texts, minus anyone who replied STOP, has an open complaint or whose pet has died. Have the agent show the recipient count and message, and send only after your yes, in daytime hours.
- Keep email newsletters and texts in one contact record so a client who rebooks is excluded from both.

Example prompt: "Using Brevo: how many contacts are in the 'SMS promos opted in' list, leaving out anyone who replied STOP, has an open complaint or whose pet has died? Draft an SMS campaign to them: 'Wag & Wash: 3 openings Saturday. Book: [link] Reply STOP to opt out.' Show me the count and character length and wait for my yes."
