---
title: Cluster - pet-care software with a real but partial agent surface (ProPet, PetExec, Time To Pet, DaySmart Pet)
domain: skills
type: pet-specific
angle: cluster--pet-software-with-partial-surface
skill_name: ProPet Open API; PetExec API; Time To Pet Zapier app and webhooks; DaySmart AI
publisher: ProPet Software; PetExec (Gingr family); Time To Pet and DaySmart Pet (DaySmart)
source_url: https://www.propetware.com/open-api/
kind: saas-agent
runs_on: [any HTTP client, zapier, any-mcp-client via Zapier MCP]
requires: [subscription to the product; API key or Zapier account]
licence: proprietary
cost: needs paid subscription to each product
maintenance: "vendor pages read 2026-12-24"
verification: read-readme
jobs: [rebook-and-retain, convert-leads, report-results]
grooming_fit: 3
applies_to: [salon, mobile, multi-location]
revenue_lever: retention
related: [comparison.md, gingr--partner-api.md, moego--open-api-and-ai.md, cluster--grooming-software-no-agent-surface.md, ../crm-and-automation/, ../../04-ai/no-code-workflows/grooming-software-integration-access.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Cluster - pet-care software with a real but partial agent surface

Four products where something connectable exists, but less than MoeGo or Gingr offer. None has an official MCP server or agent skill. One section per vendor.

## What it is

- **ProPet** - kennel, daycare, grooming and training software. Has a self-service **Open API in beta**.
- **PetExec** - daycare, boarding and grooming software, now "part of the Gingr family" per its own site. Has a long-standing API.
- **Time To Pet** - pet-sitting and dog-walking software owned by DaySmart. Has a Zapier app (triggers only) and webhooks.
- **DaySmart Pet** (formerly 123Pet) - grooming shop and mobile van software. No API found; parent company has a "DaySmart AI" suite.

## What it does

**ProPet Open API** ([vendor page](https://www.propetware.com/open-api/)). Customers and pets can be read, created and updated; notes and vaccinations have full create-read-update-delete; reservations are **read-only**; also daily bookings, preventives (read), kennels, products and pricing, account settings and staff (read). Signed webhooks with 24-hour retries cover customers, pets, reservations (including cancellations and change requests), check-in and check-out, notes and vaccinations. Stated limits: reservations cannot be created or changed through the API yet, no file upload, no employee scheduling. Keys are created by the account owner under Administration, Integrations, Open API, with 17 selectable permissions and up to five active keys. Public docs at `api.propetware.com/docs`. The page says access is included with every account at no extra charge. The homepage also lists integrations with QuickBooks, Mailchimp, Square and Zapier.

**PetExec API** ([vendor page](https://www.petexec.net/features/api-for-developers)). The vendor describes "a robust and fully capable API with documentation" and links an interactive reference. Third-party catalogs describe about 14 service areas (boarding, daycare, grooming, calendar, pets, owners, vaccinations, reports, scheduled services) with OAuth2 password-grant tokens; those details were not confirmed on the vendor's pages. The same vendor page announces the Togetherwork / Gingr acquisition. A third-party claim that PetExec no longer takes new customers was not confirmed. Building new work on PetExec is a short-horizon bet.

**Time To Pet** ([Zapier listing](https://zapier.com/apps/time-to-pet/integrations)). Zapier shows five events, all triggers: new client created, new prospect created, new staff created, client created or updated, staff created or updated. No write actions. Connection is OAuth. Because Zapier exposes its apps through Zapier MCP, an MCP client can receive these five events; the listing noted a promotional free period with a cap of 250 tool calls per account per day. Time To Pet's help content also describes outbound webhooks configured under Integrations. No appointment or invoice events are in the Zapier app.

**DaySmart Pet** ([DaySmart AI page](https://www.daysmart.com/daysmart-ai/)). The parent's AI page lists Business Advisor (plain-language answers about the business with suggested next steps), an AI website builder, review-writing assistance for clients, an AI description generator for services, a mixed AI-and-human support channel, and "Daisy" SOAP notes for the Vet product. The page ties only Daisy to a named product and does not say which features reach DaySmart Pet. No public API or MCP for DaySmart Pet was found. A 2026 Capterra reviewer wished the Pet product had AI phone support and automated booking, which suggests it did not at that time (secondary source).

## Trigger conditions

Not skills. ProPet and Time To Pet can push events (webhooks); PetExec is polled.

## Inputs and outputs

JSON APIs and webhook payloads.

## Tools and connectors required

ProPet: API key (self-issued). PetExec: API application credentials inside the account. Time To Pet: Zapier account. DaySmart Pet: nothing to connect to.

## Method it encodes

None. ProPet's permission-scoped keys are the best-designed access control among the pet-native vendors: an owner can give an agent read-only customers and nothing else.

## Quality and depth

ProPet: clear, honest about limits, beta. PetExec: real but ageing, future tied to Gingr. Time To Pet: prospect and client triggers only, enough for lead follow-up and welcome sequences and nothing else. DaySmart Pet: closed.

## Maintenance, licence and cost

All proprietary and bundled with subscriptions.

## Fit for a grooming business

ProPet suits kennels that groom; its read-only reservations mean an agent can analyse and message but not book. Time To Pet is for walkers and sitters, relevant to groomers only as a model of "new prospect" automation. DaySmart Pet users must rely on built-in reminders and exports.

## How a groomer makes money with this

- ProPet: use the check-out webhook to draft a report card and review request for a person to approve, so nothing cheerful goes out after an injury or complaint. Ask every opted-in client for a review, not only happy ones. Use the vaccination endpoint to chase expiring records before peak weeks.
- Time To Pet-style prospect trigger, on any system that has one: reply to every new prospect within five minutes with a quote request form. See `../../05-lead-conversion/_taxonomy.md`.
- DaySmart Pet: export the client list monthly, delete contact, card and vet details, and run the lapsed-client analysis in a general assistant.

Example prompt: "From this ProPet reservations export for the last 12 months, list clients with a groom more than 8 weeks ago and nothing upcoming, and draft a text for each with the dog's name and an opt-out line. Include only clients with a recorded written opt-in to marketing texts; leave out anyone who replied STOP, has an open complaint, or whose pet has died. Do not send."
