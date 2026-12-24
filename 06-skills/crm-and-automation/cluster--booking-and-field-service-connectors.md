---
title: Booking and field-service connectors — Square (Bookings), Jobber, Cal.com, Acuity, Housecall Pro
domain: skills
type: crm-and-automation
angle: cluster--booking-and-field-service-connectors
skill_name: Square MCP server; Jobber Connector for Claude; cal-mcp; (Acuity, Housecall Pro: no official server found)
publisher: Square (Block); Jobber; Cal.com; third parties
source_url: https://developer.squareup.com/docs/mcp
kind: mcp-server
runs_on: [claude-ai, claude-code, chatgpt, any-mcp-client]
requires: [an account with the booking vendor; OAuth or API key depending on server]
licence: mixed (see table)
cost: free to connect; vendor subscription required
maintenance: "see table; all observed 2026-12-24"
verification: read-readme
jobs: [rebook-and-retain, fill-the-book, convert-leads]
grooming_fit: 3
applies_to: [salon, mobile, home-based]
revenue_lever: capacity
related: [calendly--calendly-mcp.md, zapier--home-services-appointment-reminders.md, highlevel--highlevel-mcp-server.md, ../ops-and-bookkeeping/_overview.md, ../pet-specific/_overview.md, ../../01-marketing/booking-funnel/tools-and-vendors.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Booking and field-service connectors — Square (Bookings), Jobber, Cal.com, Acuity, Housecall Pro

## What it is

A cluster of connectors for general booking and field-service software that some groomers use in place of grooming-specific software. Each was checked on the vendor's own page or repository. Calendly has its own file ([calendly--calendly-mcp.md](calendly--calendly-mcp.md)). Grooming software itself (MoeGo, Gingr, DaySmart and others) is owned by the [pet-specific category](../pet-specific/_overview.md). Square as a payments connector is owned by [ops-and-bookkeeping](../ops-and-bookkeeping/_overview.md); only its booking side is covered here.

| Product | Official server? | Where | Auth | Can it write bookings? | Evidence |
|---|---|---|---|---|---|
| Square (Square Appointments) | Yes, beta | `https://mcp.squareup.com/mcp`; local via npx | OAuth (remote) | The service catalog includes `bookings`, `customers`, `loyalty`, `giftcards`; generic API-request tool, so in principle yes | [Square docs](https://developer.squareup.com/docs/mcp), [repo README](https://github.com/square/square-mcp-server) |
| Jobber | Yes | Jobber App Marketplace → Claude connector | OAuth; owner or admin only; Core plan or higher | No. Reads clients, jobs, visits, schedule, quotes, invoices. Writes clients, properties, requests and draft quotes only | [Jobber Academy, 2026-11-25](https://www.getjobber.com/academy/jobber-mcp-ai-assistants/) |
| Cal.com | Yes, early | `npx @calcom/cal-mcp` | API key in an environment variable | Yes: create, reschedule, cancel bookings | [calcom/cal-mcp](https://github.com/calcom/cal-mcp): 35 stars, last push 2025-05-22, no licence file |
| Acuity (Squarespace Scheduling) | None found | Third-party only (Zapier, Activepieces, Composio, others) | varies | via third parties | search results only, not opened |
| Housecall Pro | None found | Third-party only (Zapier, Activepieces, Composio, community servers) | varies | via third parties | search results only, not opened |

## What it does

- **Square MCP** exposes three tools: one to discover the methods of a service, one to get a method's parameters, and one to make the API request. It is a thin generic wrapper over the whole Square API, not a set of booking verbs.
- **Jobber's connector** is deliberately read-mostly. Jobber's article says it cannot change the schedule, create or edit jobs or invoices, send anything to customers or take payments.
- **cal-mcp** ships nine default tools around bookings and event types, with a flag to expose every Cal.com endpoint.

## Trigger conditions

No skill text in any of them; tools are called when the request concerns that system.

## Inputs and outputs

Plain-language requests in; lists of appointments, customers and availability out. Square returns raw API responses that the agent must interpret.

## Tools and connectors required

An active account with the vendor. Square's remote server reaches production data only; testing against a sandbox requires the local server. Square's local server has a read-only switch (`DISALLOW_WRITES`). cal-mcp requires Node.js and editing a JSON config, which is not a non-technical task.

## Method it encodes

None as text. Two vendor positions are worth copying into any grooming agent: Jobber's rule that the assistant drafts and the human sends, and Square's advice to test prompts in a sandbox and review proposed changes before confirming.

## Quality and depth

Square: complete coverage, low guidance; an agent needs to know the Bookings API to use it well. Jobber: narrow, safe, clearly documented. Cal.com: functional but stale (no push since May 2025). Acuity and Housecall Pro: nothing official, so quality depends on the third party chosen.

## Maintenance, licence and cost

Square: vendor-hosted beta. Jobber: free to connect, available in trial. Cal.com: open repository with no stated licence. All require the underlying subscription.

## Fit for a grooming business

- **Square Appointments** is used by some solo and small-salon groomers because it combines booking, card-on-file and payments (model knowledge, not measured). This is the most valuable connector in the cluster for them: customers plus bookings plus payments in one place means "who is past cycle and what did they spend" is answerable without an export. Expect to guide the agent, and start read-only.
- **Jobber** fits some mobile groomers. Read access is enough for reminder lists and past-cycle lists; sending still happens elsewhere (or through [Zapier's home-services skill](zapier--home-services-appointment-reminders.md)).
- **Acuity** is used by some home-based groomers (model knowledge); with no official server the practical routes are Zapier, Activepieces or a CSV export.
- **Cal.com** is rare among groomers and needs technical setup.

## How a groomer makes money with this

1. On Square: connect with read scopes, ask for customers whose last completed booking is older than their usual gap, ranked by 12-month spend.
2. Remove anyone without consent for the channel you will use, anyone who opted out, open complaints and pets that have died. Then give the list to a win-back skill such as [reactivate](anthropic-small-business--reactivate.md).
3. Ask weekly for next week's unfilled hours and message waitlist clients who agreed to such texts, with an opt-out line.
4. On Jobber: pull tomorrow's visits each evening and send reminders from your texting app.

The gain is the same rebooking and gap-filling revenue described elsewhere, with less manual exporting.

Example prompt: "Using Square, list customers with at least three past bookings whose last one was more than 10 weeks ago and who have nothing upcoming. Include total paid in the last year. Do not change anything."
