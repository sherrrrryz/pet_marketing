---
title: MCP servers and Claude connectors (Model Context Protocol)
domain: skills
type: skill-ecosystems-and-collections
angle: mcp--servers-and-connectors
skill_name: MCP servers / connectors
publisher: Model Context Protocol project; Anthropic (Connectors directory)
source_url: https://claude.com/docs/connectors/getting-started
kind: format
runs_on: [claude-ai, claude-desktop, cowork, claude-code, chatgpt, codex, cursor, any-mcp-client]
requires: [an account with the connected service; sometimes a paid plan there]
licence: protocol is open; each server has its own licence
cost: protocol free; the service behind a connector bills separately
maintenance: "docs read 2026-12-24; modelcontextprotocol/registry 7.6k stars, last push 2026-12-23"
verification: read-readme
jobs: [report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [anthropic--claude-plugins-and-marketplaces.md, cluster--official-directories.md, anthropic--small-business-plugin.md, comparison.md, ../crm-and-automation/, ../../04-ai/risks-and-compliance/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# MCP servers and Claude connectors

## What it is

The Model Context Protocol is the plumbing that lets an assistant read from and act in an outside app. Anthropic's consumer name for an MCP server is a **connector**; the how-to is at [claude.com/docs/connectors/getting-started](https://claude.com/docs/connectors/getting-started). Individual vendor servers are catalogued in the other categories (ads, email, CRM, bookkeeping); this file covers the format.

## What it does

A skill says how to do a job; a connector supplies the data and the hands. "Find clients overdue for a groom" needs the skill's method plus a connector to wherever appointments live.

## Trigger conditions

Connectors do not trigger. Once connected and switched on in a conversation, their tools are available and the model or a skill calls them.

## Inputs and outputs

A remote connector is a URL plus a browser sign-in. A local server is a program on the machine (in the desktop app, an `.mcpb` file). In a plugin, connectors are declared in `.mcp.json`; Anthropic's `small-business` plugin declares 35, including Square, Stripe, PayPal, QuickBooks, Xero, Mailchimp, HubSpot, Gmail, Google Calendar, Canva, Wix, Shopify and Zapier (read from the repo's `.mcp.json`).

## Tools and connectors required

For a groomer the click path is: Customize > Connectors > find the service > Connect > sign in to that service. A service not listed can be added by server URL as a Custom connector.

## Method it encodes

The directory's own trust labels, from [Connector verification](https://claude.com/docs/connectors/verification):

- **Verified:** Anthropic tested the tools for quality and compatibility against its directory policy. The page says this is not a security audit and the developer can change tools after review.
- **Community:** screened before listing, not reviewed in depth.
- **Custom:** added by the user, not reviewed.

Once connected, a Community connector has the same access as any other. The decision that matters is therefore which account you sign in with and what that account can do.

## Quality and depth

Coverage for the tools a groomer actually uses is uneven. Payments, accounting, email marketing, calendars and design are covered by vendor-run servers. Grooming-specific booking software is the gap to check in `../pet-specific/`. The generic bridge is Zapier's connector (its plugin entry in the cached official marketplace describes access to 8,000+ apps).

Registries beyond Claude's directory: the official MCP Registry ([repo](https://github.com/modelcontextprotocol/registry)) describes itself as an app store for MCP servers; its README dates a preview launch to 2025-09-08 and an API freeze at v0.1 to 2025-10-24, with general availability still to come. PulseMCP listed 21,378 servers when read. Neither page described security vetting.

## Maintenance, licence and cost

Protocol and registry are actively developed. Costs sit with the connected service.

## Fit for a grooming business

High, because revenue jobs need the salon's own data: who is overdue, who no-showed, which add-ons sell. Risks specific to a small shop: a connector signed in as the owner can read every client record and, if it has write tools, send or change things. Prefer read-only use first, and plugins whose skills pause for approval before any send or payment.

## How a groomer makes money with this

1. Use the Verified label as a minimum bar. Before you sign in, review what each connector may read and write, choose read-only where offered, and keep approval on.
2. Then connect, in this order: calendar, payments (Square or Stripe), email or SMS tool, accounting. Those four answer "who is due this week and what is it worth?". Contact only clients who opted in.
3. If your booking software has no connector, export a client CSV weekly with only the columns the task needs: no addresses, card details or vet records.

Example prompt: "Using my Square connector, list clients whose last visit was 8 to 12 weeks ago and total what they spent in the last year."
