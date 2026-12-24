---
title: Gingr - REST API (v1.9.5) with self-issued keys; no MCP server, no native AI found
domain: skills
type: pet-specific
angle: gingr--partner-api
skill_name: Gingr API
publisher: Gingr (Togetherwork)
source_url: https://docs.gingr.io/documentation
kind: saas-agent
runs_on: [any HTTP client; no official MCP server]
requires: [Gingr subscription; API key; subdomain header]
licence: proprietary
cost: needs paid Gingr subscription (third-party listings cite about $100-$154/month; unverified)
maintenance: "swagger.json reports version 1.9.5, 170 paths, 208 operations (read 2026-12-24)"
verification: read-readme
jobs: [convert-leads, fill-the-book, rebook-and-retain, report-results]
grooming_fit: 4
applies_to: [salon, multi-location]
revenue_lever: retention
related: [comparison.md, bdunk881--gingr.md, cluster--pet-software-with-partial-surface.md, moego--open-api-and-ai.md, ../../04-ai/no-code-workflows/grooming-software-integration-access.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Gingr - REST API (v1.9.5)

## What it is

Gingr is management software for boarding, daycare, grooming and training facilities. It publishes a machine-readable API specification at `docs.gingr.io/documentation/swagger.json` (page title "Gingr API Documentation - V1"). Of the pet-care vendors checked, it is the one where an owner can most plausibly issue their own key and connect an agent the same day. PetExec, which Gingr's parent acquired, now states on its site that it is "part of the Gingr family", so Gingr is also where PetExec customers are heading.

## What it does

The specification read on 2026-12-24 reports version 1.9.5 with 170 paths and 208 operations: 125 GET, 50 POST, 18 PUT, 15 DELETE. Tag groups: bookings, booking-type rates, parents (owners), pets, invoices, payment and payments, card on file, precheck, group classes, config and upload. It is read-write. Writes include creating, updating, cancelling, accepting, checking in and out and wait-listing bookings; charging and refunding payments; store credit and reward points; and merging or deleting pets and owners. Useful reads include next available specialists, expired immunizations, report cards, and last service duration and price. **There is no endpoint to send a text or email**, so messages must go through Gingr itself or another tool.

## Trigger conditions

Not a skill. Scheduled or event-driven calls by an agent.

## Inputs and outputs

JSON over HTTPS.

## Tools and connectors required

- Auth: an API key in the `X-Api-Key` header plus a mandatory `subdomain` header, JSON:API content type (per the spec).
- Key issue: the spec itself says keys are generated in Gingr under Settings, Integrations, API Keys. Help-centre snippets and third-party guides give a second path (the user's own edit screen, with a "Can Access API" group permission). The key acts with that user's permissions. Gingr's help centre blocks automated reading, so which path is current is unconfirmed; no plan restriction was found.
- Limits: the spec documents rate limiting (HTTP 429) and says to contact support for more. Some endpoints are marked beta or not production ready.
- Zapier: third-party sources mention a Gingr Zapier app; the expected Zapier listing URL returned 404, so this is unverified.

## Method it encodes

None; plumbing.

## Built-in AI features

None found on Gingr's own homepage or partners page as of 2026-12-24 (the homepage describes "Business Analytics", not AI). A third-party blog claims Gingr's roadmap promised natural-language analytics and AI scheduling for 2026 and that Gingr partners with Broadly for AI review tools; neither claim was confirmed on Gingr's site. Treat Gingr as having an API but no shipped agent or AI assistant.

## MCP or agent skill

No official MCP server. Truto, a third-party integration vendor, offers Gingr tools through its own MCP server for developers (not tested). One community skill exists: [bdunk881--gingr.md](bdunk881--gingr.md) (unlicensed, and its auth header differs from the official spec). An unofficial browser-based route, [Cotlet](cotlet--grooming-software-browser-mcp.md), also names Gingr; your own API key is the better choice. Third-party agents that claim Gingr integration include Carly (API key) and FetchDesk (listed by directories); see [cluster--ai-receptionists-for-pet-businesses.md](cluster--ai-receptionists-for-pet-businesses.md).

## Quality and depth

A large, real, read-write API with a published spec is the best raw material in the category. Weaknesses: no webhooks and no messaging in the spec, a help centre that blocks bots, and no changelog found.

## Maintenance, licence and cost

Proprietary; included with a subscription as far as third-party sources indicate. Confirm with Gingr.

## Fit for a grooming business

Strong for facilities that board or run daycare and also groom, and for multi-location operators (one subdomain and key per location per the community skill). Grooming-only salons are less often on Gingr. Because a key can refund payments and delete records, create it on a low-permission user, start read-only and follow the safety rules in [andymclucas--moego-monday-sync.md](andymclucas--moego-monday-sync.md).

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

- Pull every boarding or daycare dog with no grooming booking in 8 weeks and offer an exit bath at next checkout; attach rate is the cheapest grooming revenue a facility has.
- Pull invoices by service monthly and compute revenue per groomer hour; raise prices where the slot is always full. See `../../02-pet-grooming/pricing/_overview.md`.
- Export clients with no future booking for a win-back message. Include only clients with a recorded written opt-in to marketing texts; leave out anyone who replied STOP, has an open complaint, or whose pet has died. Have a person check the list before anything sends; see `../../03-pet-marketing/reminders-email-sms-winback/_overview.md`.

Example prompt (agent with a read-only workflow): "Using the Gingr API with header X-Api-Key, list all pets with a boarding or daycare booking in the next 14 days and no grooming booking in the past 56 days. Output pet, owner, checkout date and a suggested add-on. Read only."
