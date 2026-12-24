---
title: MoeGo - Open API, webhooks and built-in AI (no official MCP server)
domain: skills
type: pet-specific
angle: moego--open-api-and-ai
skill_name: MoeGo Open API (openapi.moego.pet)
publisher: MoeGo
source_url: https://moegolibrary.github.io/moegoapis
kind: saas-agent
runs_on: [any HTTP client; third-party MCP through Truto (beta); no official MCP server or agent skill]
requires: [MoeGo subscription, API key issued through a MoeGo Customer Success Manager]
licence: proprietary service; the public API repo states no licence
cost: needs paid MoeGo subscription; API access terms not published
maintenance: "public repo MoeGolibrary/moegoapis, 17 stars, last push 2026-12-11; changelog runs from 1.2.0 (2026-03-20) to unreleased items dated 2026-08-28 (observed 2026-12-24)"
verification: read-readme
jobs: [convert-leads, fill-the-book, rebook-and-retain, reviews-and-referrals, report-results]
grooming_fit: 4
applies_to: [salon, mobile, multi-location]
revenue_lever: retention
related: [comparison.md, andymclucas--moego-monday-sync.md, cluster--ai-receptionists-for-pet-businesses.md, gingr--partner-api.md, ../../04-ai/no-code-workflows/grooming-software-integration-access.md, ../../02-pet-grooming/capacity-scheduling/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# MoeGo - Open API, webhooks and built-in AI (no official MCP server)

## What it is

MoeGo is grooming-first pet business software. For an agent builder it is the most important system to connect to, and it has the richest documented API of the grooming-native vendors: MoeGo publishes REST API definitions and documentation through its `MoeGolibrary` GitHub organization, served at [moegolibrary.github.io/moegoapis](https://moegolibrary.github.io/moegoapis), with the API itself at `openapi.moego.pet`. It has **no official MCP server and no agent skill**. One third party, [Truto](https://truto.one/integrations/detail/moego/), lists a beta MoeGo integration with 98 read and write tools and an MCP server; it is aimed at developers and still needs MoeGo credentials.

## What it does

The documentation lists these resource groups: authentication and API key; customer, pet and lead; appointment, block (non-bookable time) and online booking; order and payment; retail products and suppliers; membership and package; settings for services, customers, lodging and pets; webhooks and events (for example appointment created, order updated); agreement, review and report. Read against the endpoint files, access is uneven:

- **Read and write:** appointments (create, reschedule, cancel, change status, check availability, notes), blocked time, customers, pets, leads, discounts and webhooks.
- **Read only:** orders, payments, MoeGo's own reviews (no reply), grooming reports, business reports, staff, memberships, packages, vans, and abandoned bookings with the client's preferences.
- **No free-form messaging.** There is no endpoint to text or email a client. Creating, rescheduling or cancelling with `sendAutoMessage: true` does trigger the salon's own automatic appointment message, so a write can reach a customer.

## Trigger conditions

Not applicable (not a skill). An agent would call it on a schedule or react to webhooks.

## Inputs and outputs

JSON over HTTPS, versioned paths (`/v1/...`). Company and business IDs are obfuscated and must be used in that form. Errors return code, message and details.

## Tools and connectors required

An API key, Base64-encoded in the Authorization header. **Keys are not self-service.** The docs tell users to request one through their dedicated Customer Success Manager. Plan eligibility and rate limits are not stated; an integration vendor says access is for higher tiers. For a solo groomer on an entry plan, access is therefore uncertain until MoeGo says yes.

## Method it encodes

None; it is plumbing. Engineering quality signals are good: OpenAPI 3.0 files generated from Protocol Buffer definitions, semantic versioning, a changelog, a Postman collection, an example export script, HMAC-signed webhooks with retries and a delivery log.

## Built-in AI features (vendor's own pages)

- **Smart Schedule**: MoeGo's `llms.txt` describes it as filling scheduling gaps, matching staff skills to pets, preventing double booking and syncing calendars; MoeGo markets it as AI-driven, and it includes route-aware scheduling for mobile groomers.
- **MoeGo Calling**: per MoeGo's help centre, a closed beta for select Ultimate-plan customers that recognises existing clients on inbound calls, sends after-hours calls to voicemail, and offers "AI-powered transcription and auto-recording". It does **not** describe AI answering or booking by voice.
- No AI receptionist, AI reply drafting or assistant was found on MoeGo's own pages as of 2026-12-24. Third parties fill that gap (see [cluster--ai-receptionists-for-pet-businesses.md](cluster--ai-receptionists-for-pet-businesses.md)).

## Third-party surfaces seen and not verified

A "MoeGo MCP server" page on vinkius.com appeared in search (described as 10 tools using an API key from MoeGo settings) but returned 404 when opened, so it is not catalogued. [Cotlet](cotlet--grooming-software-browser-mcp.md) (November 2026) works inside your signed-in MoeGo screen instead of the API; read its risks first. AgentZap states it connects to a customer's live MoeGo to read availability and write appointments, without saying how.

## Quality and depth

Strong documentation, gated access, no message sending. A working salon in this research reconciles MoeGo through weekly spreadsheet exports instead ([andymclucas--moego-monday-sync.md](andymclucas--moego-monday-sync.md)), which suggests the API is not in easy reach of small accounts.

## Maintenance, licence and cost

Proprietary; needs a MoeGo subscription. Third-party listings put plans at roughly $49 to $159 a month; check MoeGo's pricing page.

## Fit for a grooming business

If a salon is on MoeGo and can get a key, almost every revenue job becomes automatable: lapsed-client lists, gap-filling offers, review requests after checkout, membership renewal, with the texts sent from a separate SMS tool. Without a key the fallback is exports plus MoeGo's own automations.

## How a groomer makes money with this

- Ask your MoeGo account manager for API access and what plan it requires; the answer decides your whole automation path.
- First automation: weekly list of clients past their coat-type interval with no future booking, each with a drafted text offering two open slots. Include only clients with a recorded written opt-in to marketing texts; leave out anyone who replied STOP, has an open complaint, or whose pet has died. Add an opt-out line, and have a person check the list and send.
- Second: on the order-completed webhook, queue a review request for a person to release, in the same words for every opted-in client. Hold it while an injury or complaint is open.

Example prompt (agent with a MoeGo key): "List clients whose last completed appointment was more than 8 weeks ago and who have no future appointment, with pet name, breed and last service. Draft a text for each offering the two nearest open slots with their usual groomer, with an opt-out line. Include only clients with a recorded written opt-in to marketing texts; leave out anyone who replied STOP, has an open complaint, or whose pet has died. Do not send or change anything."
