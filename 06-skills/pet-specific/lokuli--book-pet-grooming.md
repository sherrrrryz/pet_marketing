---
title: book-pet-grooming (Lokuli MCP)
domain: skills
type: pet-specific
angle: lokuli--book-pet-grooming
skill_name: book-pet-grooming
publisher: Lokuli (skill text mirrored in modbender/skill-library-mcp and on skills.sh as skills.volces.com/book-pet-grooming)
source_url: https://github.com/modbender/skill-library-mcp/blob/main/data/book-pet-grooming/SKILL.md
kind: mcp-server
runs_on: [any-mcp-client, claude-ai, chatgpt, cursor, openclaw]
requires: [Lokuli MCP endpoint - no auth for search and booking tools]
licence: "not stated for the skill; mirror repo MIT"
cost: free to the consumer; providers join Lokuli free, paid add-ons from $15/month
maintenance: "Lokuli MCP server card reports version 1.5.0 (observed 2026-12-24); mirror repo 24 stars, pushed 2026-09-28; 1 install on skills.sh"
verification: read-skill-text
jobs: [get-found, convert-leads]
grooming_fit: 2
applies_to: [salon, mobile, home-based]
revenue_lever: acquisition
related: [comparison.md, cluster--pet-mcp-servers.md, ../../04-ai/_taxonomy.md, ../../03-pet-marketing/google-business-profile-local-seo/_overview.md, ../../01-marketing/booking-funnel/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# book-pet-grooming (Lokuli MCP)

## What it is

A consumer-side skill: it lets a pet owner's AI assistant find and book a groomer through [Lokuli](https://lokuli.com), a Los Angeles local-services marketplace that exposes its directory as an MCP server. The skill is one of a family of near-identical `book-<service>` skills (`book-dog-walker`, `book-dog-trainer`, `book-barber` exist in the same mirrors). It matters here because it is the only working example found of a groomer being bookable by an AI agent rather than by a person.

## What it does

Three tool calls: `search` (query "pet-grooming", ZIP code, max results), `check_availability` (provider, service, date) and `create_booking` (provider, service, time slot, customer name, email, phone).

## Trigger conditions

Requests such as "book a pet grooming", "find pet grooming near me".

## Inputs and outputs

Input: a ZIP code, a date, and the customer's contact details. Output: provider list, open slots, a booking confirmation.

## Tools and connectors required

The Lokuli MCP endpoint. The skill text gives an SSE URL; Lokuli's own endpoint now answers at `https://lokuli.com/mcp` as streamable HTTP, version 1.5.0, and states that booking and quote tools need no authentication while its social-posting tools need sign-in. So the skill text is slightly behind the server.

## Method it encodes

None beyond the call sequence: search, check, book. The 66-line file is JSON examples. It contains a typo in its own heading, a sign of template generation. There is no pet intake (breed, size, coat, vaccination, temperament), so a booking made this way arrives without the information a groomer needs to quote or accept the dog.

## Quality and depth

Shallow. The value is the marketplace behind it, and that is narrow: Lokuli's homepage says it lists more than 10,000 US businesses but that online booking is mostly in California, and the categories it names are auto detailing, barbers, beauty, cleaning and wellness. Pet grooming is not named on the homepage, so I could not confirm how many groomers are actually bookable.

## Maintenance, licence and cost

Free to use. For a provider, Lokuli's homepage says joining is free, the first 10 bookings are free, there is no commission, and add-ons (staff calendars from $29/month, AI assistant from $15/month, payments from $15/month) are extra. These are the vendor's claims as of 2026-12-24.

## Fit for a grooming business

A groomer does not install this; a groomer's *customer* does. The relevant question is whether to be listed where agents can book. For a Southern California groomer a free listing is a low-cost experiment. Elsewhere it is a preview of a channel that does not yet deliver volume. The missing intake step is a real risk: an agent-made booking for a matted 90 lb dog in a 60-minute slot costs money.

## How a groomer makes money with this

- In California: claim the free listing, publish only services with fixed duration (bath, nails), and require a confirmation call before the first full groom.
- Everywhere: make your own booking page readable by agents (clear service names, durations, prices, policies) since general assistants will reach you through search before any marketplace does. See `../../03-pet-marketing/google-business-profile-local-seo/_overview.md`.
- Track source on new clients; if one agent-booked client a month becomes a 6-week regular at $85, that is about $740 a year each in sales (unsourced estimate, illustrative).

Example prompt (owner side): "Search Lokuli for pet grooming in ZIP 90640, list the first 20 providers with services and prices, and tell me which of my services are missing or priced out of line."
