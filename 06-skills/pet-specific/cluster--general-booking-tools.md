---
title: Cluster - general booking tools groomers use (Fresha, Booksy, Acuity, GlossGenius) - API, MCP and AI status
domain: skills
type: pet-specific
angle: cluster--general-booking-tools
skill_name: Fresha AI Concierge; Booksy partner API; Acuity Scheduling API; GlossGenius
publisher: Fresha; Booksy; Acuity Scheduling (Squarespace); GlossGenius
source_url: https://www.fresha.com/blog/fresha-ai-concierge-launch
kind: saas-agent
runs_on: [each vendor's own product; Acuity via any HTTP client]
requires: [subscription to the product]
licence: proprietary
cost: needs paid subscription to each product
maintenance: "vendor pages read 2026-12-24; Fresha AI Concierge announced 2026-05-18"
verification: read-readme
jobs: [convert-leads, rebook-and-retain]
grooming_fit: 3
applies_to: [salon, mobile, home-based]
revenue_lever: acquisition
related: [comparison.md, square--mcp-server.md, vagaro--api-and-vera.md, cluster--salon-barber-spa-skills.md, ../crm-and-automation/, ../lead-handling-and-sales/]
sourcing: web-researched
last_updated: 2026-12-24
---

# Cluster - general booking tools groomers use

Square and Vagaro have their own files ([square--mcp-server.md](square--mcp-server.md), [vagaro--api-and-vera.md](vagaro--api-and-vera.md)). This file covers the other four general tools named in the brief. None is built for pets, so none collects breed, size, coat or vaccination at booking unless the groomer adds custom fields. [Cotlet](cotlet--grooming-software-browser-mcp.md) names all four in its unofficial browser-based catalog; those repositories were not opened.

## What it is

Four appointment platforms from the beauty and general-services world that solo and small groomers adopt because they are cheap and familiar.

## What it does

**Fresha.** Built-in AI: **AI Concierge**, announced on Fresha's blog on 18 May 2026. Fresha describes it as an assistant built into the business's Fresha profile that answers phone calls and messages, books, reschedules and cancels, answers general questions, can require upfront payment, syncs with the calendar and client records, gives the owner a dashboard to listen to calls and read conversations, and can run all day or at set hours, with SMS and in-app chat through Fresha Connect. It launches in English-speaking markets first. Price is not in the announcement; a third-party article cites $99.95 per location per month (unverified). The article does not mention pets, although "pet grooming" appears as a business type in Fresha's navigation. API: no public developer API was found; third-party API trackers report only a read-only data connector for BI tools and a partner-only program (secondary sources).

**Booksy.** Third-party catalogs describe a partner-facing "Booksy Public API" (businesses, schedules, services, customers, appointments, reviews, an appointment webhook) gated behind partner approval, with docs that return an authorization error to outsiders. I did not confirm this on Booksy's own site. No official MCP server. A community consumer-side CLI skill, `pp-booksy`, exists and is aimed at booking haircuts in Poland. No Booksy AI receptionist was found.

**Acuity Scheduling.** A real, documented developer API at [developers.acuityscheduling.com](https://developers.acuityscheduling.com/): the site's navigation shows a scheduling API (create appointments, browse availability), OAuth2, webhooks, embed and dynamic-link customisation, and versions 1.0 and 1.1. The site also carries a note for AI agents pointing to an `llms.txt` index, so its docs are agent-readable. No official MCP server was found, and no built-in AI receptionist. Plan requirements for API use were not checked (the page was read by a keyword scan, not in full).

**GlossGenius.** A scan of the homepage found no mention of an API, Zapier or developer access, and no AI receptionist product; the site runs a third-party AI support chat for its own customer service. Treat it as closed.

## Trigger conditions

Fresha's concierge triggers on inbound calls and messages. Acuity webhooks fire on appointment events.

## Inputs and outputs

Vendor-internal for Fresha and GlossGenius; JSON for Acuity.

## Tools and connectors required

Acuity: API credentials or OAuth2. Fresha: eligibility for AI Concierge in your market. Others: none available.

## Method it encodes

None published.

## Quality and depth

Ranked by usefulness to a groomer's agent: Acuity (open API, webhooks, no AI), Fresha (strong built-in voice and text AI, closed to outside agents), Booksy (gated), GlossGenius (closed). The pattern across beauty platforms in 2026 is to ship a proprietary AI receptionist and keep the API closed or gated.

## Maintenance, licence and cost

All proprietary.

## Fit for a grooming business

A home-based or solo groomer on Acuity can connect an agent through the API or through Zapier-type tools and gets the most freedom. A groomer on Fresha can turn on AI Concierge where eligible and get call answering without building anything, but must add pet intake questions to the service set-up and review the call log, since nothing in the announcement indicates pet-specific handling. Booksy and GlossGenius users are limited to built-in reminders and manual exports.

## How a groomer makes money with this

Before sharing an export, delete card details, addresses and anything the job does not need, and use a client number instead of names and phones where you can.

- Fresha: before turning on AI Concierge for after-hours calls, check your local rules on telling callers about recording and AI, and set it to send ill, hurt or badly matted pets to a person or a vet instead of booking. Require a deposit on first-time bookings only if the client sees and accepts the policy first. Listen to the first 20 calls for wrong slot lengths.
- Acuity: add required intake fields (breed, weight, last groom, matting) to every new-client appointment type; use the new-appointment webhook to trigger a confirmation text with prep instructions and the cancellation policy. See `../../02-pet-grooming/no-shows-deposits/_overview.md`.
- Any of the four: export clients quarterly for win-back, with the opt-in and opt-out records. Message only clients with a recorded written opt-in; leave out STOP replies, open complaints and pets that have died.

Example prompt (Acuity): "Using the Acuity API, list appointments in the next 7 days whose intake form says matting is yes or weight is over 70 lb and whose slot is under 120 minutes. I need to call these clients to rebook a longer slot."
