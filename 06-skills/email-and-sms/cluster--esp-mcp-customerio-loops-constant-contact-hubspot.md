---
title: Other official ESP connectors: Customer.io, Loops, Constant Contact, HubSpot marketing email
domain: skills
type: email-and-sms
angle: cluster--esp-mcp-customerio-loops-constant-contact-hubspot
skill_name: Customer.io MCP; Loops MCP; Constant Contact connector; HubSpot remote MCP (marketing-email tools)
publisher: Customer.io; Loops; Constant Contact; HubSpot
source_url: https://docs.customer.io/ai/mcp/get-started/
kind: mcp-server
runs_on: [claude-ai, claude-code, chatgpt, cursor, codex, any-mcp-client]
requires: [an account with the respective vendor, OAuth sign-in]
licence: proprietary
cost: needs a paid or free-tier account with each vendor (pricing not checked)
maintenance: "all four first-party and live on 2026-12-24; no public repos or version numbers found"
verification: read-readme
jobs: [fill-the-book, rebook-and-retain, report-results]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [comparison.md, klaviyo--mcp-server.md, mailchimp--mcp-server.md, brevo--mcp-server.md, activecampaign--activecampaign-plugin.md, ../_taxonomy.md, ../../01-marketing/email-sms-marketing/email-newsletter.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Other official ESP connectors: Customer.io, Loops, Constant Contact, HubSpot marketing email

## What it is

Four first-party connectors that do the same job as the Klaviyo, Mailchimp and Brevo servers: give an agent access to an email platform. They are clustered because each was verified from one vendor page only and none carries marketing method. Sources opened on 2026-12-24:

- Customer.io: [docs.customer.io/ai/mcp/get-started](https://docs.customer.io/ai/mcp/get-started/)
- Loops: [loops.so/docs/mcp-server](https://loops.so/docs/mcp-server)
- Constant Contact: [Claude connector listing](https://claude.com/marketplace/connectors/constant-contact) ("Made by Constant Contact", verified developer)
- HubSpot: [remote MCP server tools](https://developers.hubspot.com/docs/apps/developer-platform/build-apps/remote-mcp-server-tools). HubSpot's CRM connector as a whole is owned by the crm-and-automation category; only its marketing-email tools are noted here. Anthropic's marketing plugin pre-configures it at `https://mcp.hubspot.com/anthropic`.

## What it does

| Connector | Endpoint | Draft email | Send or schedule | SMS | Automations |
|---|---|---|---|---|---|
| Customer.io | `https://mcp.customer.io/mcp` (EU alternative exists) | Yes, with `write` scope | Yes, only with `write:live` scope and an admin switch allowing live edits | Channels not stated | Create and manage; publishing needs `write:live` |
| Loops | `https://mcp.loops.so` | Yes | Transactional email: create, edit, publish and send. Campaign sending not explicitly stated | No | Not stated |
| Constant Contact | `https://mcp.apps.constantcontact.com/public_api/mcp` | Yes (create, rename, update campaign; HTML preview; subject-line score) | Not confirmed; a schedule-readiness check tool exists | Not mentioned | None listed |
| HubSpot | not given on the page read | Yes (`manage_marketing_email`: create, update, clone drafts, A/B variants, preview) | Not stated; no send tool described | No SMS tools listed | No workflow tools listed |

## Trigger conditions

None; each is called when a skill or user request needs that platform. Anthropic's marketing plugin names Customer.io as an alternative email server and HubSpot as the included marketing-automation server.

## Inputs and outputs

OAuth sign-in for all four. Customer.io requires an account admin to enable MCP first; each teammate then connects with their own login and role. Results are API data.

## Tools and connectors required

- **Customer.io**: nine generic tools (prime, schema discovery, read, write, delete, two "skills" tools that serve task instructions, auth status, feedback) instead of hundreds of specific ones. Five scopes granted separately: `read` (always), `read:sensitive`, `write`, `write:live`, `configure`.
- **Loops**: four tools (`search`, `describe`, `execute`, `teams`); the client must support OAuth with client-ID metadata documents.
- **Constant Contact**: fourteen tools covering campaigns, lists, bulk contact import, physical address and sender addresses.
- **HubSpot**: marketing-email management and analytics tools plus campaign objects and attribution reports.

## Method it encodes

None of the four encodes marketing method. Design choices worth noting:

- Customer.io has the most granular safety model: by default the agent cannot touch live data or read sensitive attributes, drafts are separate from live sends, and deletes have no dry run so the client asks first. It also serves its own task instructions through the server, a hybrid of connector and skill.
- Constant Contact exposes physical-address tools, a reminder that a postal address is a required footer element for US marketing email.
- HubSpot stops at drafts on the page read; a human sends from the HubSpot UI.
- Loops is aimed at software companies; its strength is transactional mail.

## Quality and depth

All are thin wrappers by design. Documentation quality: Customer.io best, Loops clear but brief, Constant Contact only a directory listing (tool names without descriptions), HubSpot clear on tools but silent on sending.

## Maintenance, licence and cost

First-party hosted services. Customer.io's page did not state beta status (a search snippet of an older page called it beta). No licence terms or prices were read.

## Fit for a grooming business

- **Constant Contact (4)**: a mainstream small-business email tool; a groomer already on it can have an agent draft the newsletter, score the subject line and import a contact list. Sending stays manual until proven otherwise.
- **HubSpot (3)**: fits a multi-location group using the free or starter CRM; draft-only for marketing email.
- **Customer.io (2)** and **Loops (1)**: built for software products with event streams; not groomer tools.

None was confirmed to cover texting.

## How a groomer makes money with this

Start with read-only access where it is offered, and keep approval on for every change, send or post.

Import and email only clients who agreed to marketing email (Canada requires consent). Leave out anyone who unsubscribed, has an open complaint or whose pet has died, and check that your mailing address and unsubscribe link show in the preview.

- On Constant Contact or HubSpot: let the agent do the slow part (segment, draft, preview, subject score) and spend two minutes reviewing and pressing send, so the monthly email actually goes out every month.
- Use the analytics tools to see which email produced clicks to the booking page before writing the next one.

Example prompt: "With Constant Contact connected, create a draft campaign called 'January openings' from the copy below, show me the HTML preview and the subject-line score, and check whether it is ready to schedule. Don't schedule it."
