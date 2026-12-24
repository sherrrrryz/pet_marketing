---
title: Calendly MCP server (Calendly)
domain: skills
type: crm-and-automation
angle: calendly--calendly-mcp
skill_name: Calendly MCP server
publisher: Calendly
source_url: https://developer.calendly.com/calendly-mcp-server
kind: mcp-server
runs_on: [claude-ai, claude-code, chatgpt, any-mcp-client]
requires: [Calendly account; OAuth with dynamic client registration]
licence: proprietary
cost: no price stated for the server; some tools need Calendly Teams plan or the Notetaker add-on
maintenance: "vendor-hosted; 55 tools listed on the supported-tools page (read 2026-12-24)"
verification: read-readme
jobs: [convert-leads, rebook-and-retain, fill-the-book]
grooming_fit: 3
applies_to: [home-based, mobile, salon]
revenue_lever: capacity
related: [cluster--booking-and-field-service-connectors.md, anthropic--google-workspace-skill-and-connectors.md, zapier--zapier-mcp-plugin.md, ../pet-specific/_overview.md, ../../01-marketing/booking-funnel/online-booking-ux.md, ../../02-pet-grooming/no-shows-deposits/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Calendly MCP server (Calendly)

## What it is

Calendly's official hosted MCP server at `https://mcp.calendly.com` ([developer docs](https://developer.calendly.com/calendly-mcp-server), [tool list](https://developer.calendly.com/supported-tools)). It maps Calendly's public API to tools an AI client can call. It is a connector: it can read and change real bookings. Self-hosting is not supported.

## What it does

The supported-tools page lists 55 tools, 20 of them writes:

- **Scheduling (26):** list and create event types; list open slots; list, read and cancel scheduled events; book a meeting for an invitee; create single-use booking links; read and replace availability schedules; list busy times; mark and clear no-shows; read routing forms and submissions (Teams plan or higher).
- **Contacts (15):** search, create, update and permanently delete contacts; custom fields; static contact lists; notes with reminders.
- **Organization (8)** and **Notetaker (3):** membership, invitations, meeting recaps and transcripts.
- **Skills (2):** tools that list and load Calendly-published skills from the server. Their content was not read.

## Trigger conditions

No local skill file. The agent calls tools when a request concerns Calendly bookings, availability or contacts.

## Inputs and outputs

- **In:** plain requests ("who is booked tomorrow", "cancel the 3 pm", "make a one-time link for a 90-minute slot").
- **Out:** event and invitee lists, open slots, booking links, confirmations.

## Tools and connectors required

A Calendly account and a client that supports OAuth 2.1 with PKCE and dynamic client registration. The docs warn that clients which ask for a pasted client ID and secret will not work, and that personal access tokens are not accepted. Only two scopes exist: scheduling read and scheduling write.

## Method it encodes

None as text. The design choices worth noting: read and write are separate scopes, so an owner can grant read-only; booking on someone's behalf and cancelling are both possible, so an agent with write scope can change a client's appointment; contact deletion is permanent.

## Quality and depth

Broad and current. The no-show tools, contact lists and notes with reminders are a light CRM in themselves. There are no deposits or payments tools in the list, and nothing about recurring appointments.

## Maintenance, licence and cost

Vendor-hosted. The developer pages give no price for MCP access and no launch date; a community announcement dated March 2026 was seen in search results only. Plan gates are noted per tool.

## Fit for a grooming business

Calendly is not grooming software: no pet profiles, no groomer-by-breed time rules, no card-on-file through this connector. It is used by some home-based and mobile solo groomers as a cheap booking page, often for new-client consultations or a first "puppy intro". For them this connector is useful. Reading tomorrow's invitees gives the reminder list; `list_event_type_available_times` shows open slots for a fill-the-book message; single-use links let the owner offer one specific slot to one waitlisted client without opening the whole calendar; the no-show tools give a simple record for a deposit policy. Setup is easy on Claude (add the URL as a custom connector and sign in). The main risk is letting an agent cancel or book without review; grant read scope first.

## How a groomer makes money with this

1. Each morning ask for tomorrow's bookings and anyone who has not confirmed.
2. When a slot opens, create a single-use link for that slot and text it to the top waitlist client who agreed in writing to opening texts.
3. Mark no-shows as they happen; monthly, list repeat no-shows and check each one yourself, then tell them future bookings need a deposit and get their agreement to the policy before charging (see [no-shows and deposits](../../02-pet-grooming/no-shows-deposits/_overview.md)).
4. Keep a "past cycle" contact list. Each Monday, send a rebooking link to anyone newly added who has a recorded written opt-in, with an opt-out line. Do not repeat it weekly to the same client, and remove STOP replies, open complaints and pets that have died.

A single-use link sent within minutes of a cancellation is the cheapest way to refill a slot worth $70–$100 (illustrative figures).

Example prompt: "Show my Calendly bookings for tomorrow with phone numbers. Then make a one-time booking link for my 'Full groom, small dog' event type so I can offer Friday's cancelled slot to one person."
