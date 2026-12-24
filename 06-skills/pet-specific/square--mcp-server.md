---
title: Square MCP server (official, beta) - reads and writes bookings and customers for groomers on Square
domain: skills
type: pet-specific
angle: square--mcp-server
skill_name: Square Model Context Protocol Server
publisher: Square (Block)
source_url: https://developer.squareup.com/docs/mcp
kind: mcp-server
runs_on: [claude-ai, claude-desktop, claude-code, chatgpt, cursor, windsurf, goose, any-mcp-client via local server]
requires: [Square seller account; OAuth for the hosted server or an access token for the local server]
licence: Apache-2.0
cost: "free server; reading bookings is expected to work on Square Appointments Free ($0); seller-level booking writes need Appointments Plus ($49/month per location) or Premium ($149); payment fees apply"
maintenance: "official docs state Beta; repo 113 stars, last push 2026-12-16 (observed 2026-12-24)"
verification: read-readme
jobs: [rebook-and-retain, fill-the-book, raise-prices-and-upsell, report-results]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [comparison.md, cluster--general-booking-tools.md, cluster--salon-barber-spa-skills.md, ../ops-and-bookkeeping/, ../crm-and-automation/, ../../04-ai/no-code-workflows/grooming-software-integration-access.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Square MCP server (official, beta)

## What it is

Square's own MCP server, documented at [developer.squareup.com/docs/mcp](https://developer.squareup.com/docs/mcp). It is filed in this category (and should be linked from `ops-and-bookkeeping/` and `crm-and-automation/`) because many solo and small groomers run on Square Appointments, and this is the **only official MCP server** found on any booking system a groomer is likely to use. No grooming-native vendor has one.

## What it does

The docs say it connects AI tools to "the full Square API platform", naming customers, orders and items and "more". That page does not name bookings, but the server's own [source code](https://github.com/square/square-mcp-server) settles it. There are three tools (`get_service_info`, `get_type_info`, `make_api_request`) over about 40 services, and `bookings` and `customers` are both among them.

| Data | Read | Write | OAuth permission | Plan |
|---|---|---|---|---|
| Bookings | list, get, search availability, staff and location booking profiles | create, update, cancel | `APPOINTMENTS_READ` plus `APPOINTMENTS_ALL_READ`; `APPOINTMENTS_WRITE` plus `APPOINTMENTS_ALL_WRITE`; `APPOINTMENTS_BUSINESS_SETTINGS_READ` for profiles | Reads expected on Free; seller-level writes need Plus or Premium |
| Customers | list, get, search, custom fields, groups | create, update, delete, bulk changes, group membership | `CUSTOMERS_READ`, `CUSTOMERS_WRITE` | Not tied to an Appointments plan |

Permissions are in Square's [permissions reference](https://developer.squareup.com/docs/oauth-api/square-permissions), and the paid-plan rule for writes is in the [Bookings API overview](https://developer.squareup.com/docs/bookings-api/what-it-is). That Free covers reads rests on a Square staff reply in the [developer forum](https://developer.squareup.com/forums/t/28057), so test it. The booking list defaults to the next 31 days, so an agent must ask for past dates explicitly. No tool sends a text or email.

## Trigger conditions

Used whenever an agent needs Square data: client list, purchase history, catalog and prices, bookings.

## Inputs and outputs

Natural-language requests in the client; structured Square API results back.

## Tools and connectors required

Two modes. Hosted: `https://mcp.squareup.com/mcp`, run by Block, OAuth sign-in with only the scopes you approve, production data only, and limited to an allowlist of MCP clients (ChatGPT's Square app, Claude.ai, Claude Desktop, Goose, Cursor and Windsurf are listed; other clients must apply). Local: `npx square-mcp-server start` with an access token, with environment switches for sandbox, production and a read-only mode (`DISALLOW_WRITES=true`).

## Method it encodes

None; it is a connector. The docs' own safety advice is the method worth keeping: test prompts in sandbox first, and review proposed changes before confirming.

## Quality and depth

Official, OAuth-scoped, with a read-only switch on the local server: the safest connection in this category. Still beta. Two cautions. The hosted server's live tool and scope list is not published separately, so I am relying on the open code. And in that code, adding or removing a customer from a group is not flagged as a write, so those two calls pass even in read-only mode.

## Maintenance, licence and cost

Maintained by Square under Apache-2.0; feedback through GitHub issues. Free to use. Appointments prices are from [Square's pricing page](https://squareup.com/us/en/appointments/pricing).

## Fit for a grooming business

High for anyone on Square Appointments or Square POS. It gives an agent the client list with visit and spend history, the service catalog and the calendar (reads on any plan as far as Square staff say, changes on a paid plan). Square knows nothing about pets, though: breed, coat, temperament and vaccination live in free-text notes or customer custom fields (which the server can read and write), so breed-based rebooking logic needs the groomer to keep a consistent field. Suits solo, mobile and home-based groomers best; larger salons on MoeGo or Gingr use Square only for payments.

## How a groomer makes money with this

- Start with the local server in read-only mode, or approve read scopes only.
- Lapsed-client list: ask for customers with a completed booking 8 to 16 weeks ago and nothing booked. Text two open slots from your own messaging tool, with an opt-out line, only to those with a recorded written opt-in; leave out STOP replies, open complaints and pets that have died. Reactivating 5 of 50 at $80 is $400 in sales, before groomer pay (unsourced estimate, illustrative).
- Price review: pull the last 90 days of orders by service and see which services fill fastest; raise those first.
- Add-on audit: share of tickets with at least one add-on, by groomer.

Example prompt: "Using Square in read-only mode, pull bookings month by month for the past 16 weeks and for the next 8, then list customers whose last appointment was 8 to 16 weeks ago with no upcoming booking. Include their last service, total spend this year and any note that mentions breed, but no phone, email, address or card details. Sort by spend."
