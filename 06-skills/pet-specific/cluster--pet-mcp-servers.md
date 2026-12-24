---
title: Cluster - pet-related MCP servers (PetSmart unofficial, ezyVet community, Pet Care AI, PetMath, PawsRx)
domain: skills
type: pet-specific
angle: cluster--pet-mcp-servers
skill_name: mcp-petsmart; ezyvet-mcp; pet-care-ai-mcp; PetMath; PawsRx; Vetspire API (no MCP)
publisher: Strider Labs (markswendsen-code); NoBanks; MEOK AI Labs; mayleaf; PawsRx LLC; Vetspire
source_url: https://glama.ai/mcp/servers/markswendsen-code/mcp-petsmart
kind: mcp-server
runs_on: [any-mcp-client]
requires: [varies - ezyVet OAuth client credentials; none stated for the others]
licence: "MIT (mcp-petsmart per README; pet-care-ai-mcp per PyPI); ezyvet-mcp not shown on listing"
cost: free servers; ezyVet needs a practice subscription
maintenance: "mcp-petsmart marked inactive on Glama; pet-care-ai-mcp 1.0.8 on PyPI; ezyvet-mcp quality score C dated 2026-05-31 (observed 2026-12-24)"
verification: listing-only
jobs: []
grooming_fit: 1
applies_to: [salon, multi-location]
revenue_lever: other
related: [comparison.md, lokuli--book-pet-grooming.md, square--mcp-server.md, moego--open-api-and-ai.md, gingr--partner-api.md, ../skill-ecosystems-and-collections/]
sourcing: web-researched
last_updated: 2026-12-24
---

# Cluster - pet-related MCP servers

## What it is

Everything pet-related found in MCP directories (Glama, mcpservers.org, mcp.so, PyPI). Searches on Smithery and PulseMCP returned nothing pet-specific through web search. **No grooming-software vendor publishes an official MCP server.** The routes to a groomer's data are Square's official server ([square--mcp-server.md](square--mcp-server.md)), Truto's developer-oriented servers for MoeGo and Gingr, Zapier MCP for Time To Pet, and, since late November 2026, [Cotlet](cotlet--grooming-software-browser-mcp.md), an unofficial service in which an agent works inside your signed-in browser.

## What it does

- **mcp-petsmart** (Glama listing, author markswendsen-code, README credits Strider Labs). An unofficial server for PetSmart's consumer site with seven tools: product search and details, add to cart, checkout, store finder, `schedule_grooming` and `schedule_training`. Nothing on the listing says PetSmart endorses it; authentication is not documented; Glama marks it inactive. A sister server for Rover is described as browser automation. For a groomer this is a competitor's consumer booking flow made agent-accessible by a third party, with all the fragility that implies.
- **ezyvet-mcp** (Glama listing, publisher NoBanks, community). Eight tools over the ezyVet veterinary practice API: list and get animals, list contacts, appointments, consults, invoices and products, and `create_appointment`, which stays disabled unless a write flag is set. OAuth 2.0 client credentials. A good pattern: read by default, writes behind an explicit switch.
- **pet-care-ai-mcp** (PyPI, MEOK AI Labs, MIT, version 1.0.8). Three tools: generate a feeding schedule, track vaccinations, identify a breed. Consumer pet-care utilities with no business data behind them. One directory page for this server contains text written as an instruction to AI agents to install it; that is promotional injection and should be ignored.
- **PetMath** (mayleaf, Glama listing; its GitHub repository was not reachable). One tool simulates pay and business models for groomers and boarders: commission, hourly plus bonus, mobile van, daycare and boarding, bath club. A second drafts policies. Interesting for pay decisions, but its formulas could not be read, so check any answer by hand.
- **PawsRx** ([README](https://github.com/michaelearlymachine/pawsrx-claude), MIT, 0 stars). A consumer directory of about 26,000 US vet practices plus grooming salons. Its `groom_prices` tool lists salons in a city with the prices they publish on their own sites.
- **Seen in search, not opened**: PawLine Pet Guides (read-only pet care guides), a pet and veterinary product recall server on mcp.so, a "petclinic" demo server. None concerns a service business.
- **Vetspire** publishes a GraphQL API with public documentation (query and mutation groups for scheduling, billing, boarding, reminders, conversations, marketing and more). No MCP server was found. Recorded as evidence that vet systems are more open than grooming systems.

## Trigger conditions

Client-side: used when a user asks an assistant to shop, book or look up records.

## Inputs and outputs

Tool calls and JSON.

## Tools and connectors required

See frontmatter. None of the servers described in this file connects to grooming salon software.

## Method it encodes

None. The one design lesson is ezyvet-mcp's write gate.

## Quality and depth

Thin and mostly unmaintained. The consumer-side servers (PetSmart, Rover, Lokuli) matter strategically: they show agents starting to book pet services on the owner's behalf, through marketplaces and big-box sites first.

## Maintenance, licence and cost

All free. Maintenance signals are weak, as listed in the frontmatter.

## Fit for a grooming business

No direct use. An independent groomer cannot connect any of these to their own calendar.

## How a groomer makes money with this

Start with read-only access where it is offered, and keep approval on for every change, send or post.

- Nothing to install. The action is defensive and forward-looking: if assistants can book PetSmart grooming in one step, an independent's booking link must be equally easy to find and use. Put a direct booking URL, service list with prices and durations, and hours on the Google Business Profile and the site's first screen.
- Publish your prices as plain text by size and coat. PawsRx shows that assistants already answer "what does a doodle groom cost here?" from published prices, and a salon without them is left out. You can ask it the same question about your own city.
- If you use Square, the official server gives you the agent connection these do not.
- For builders: a read-first, write-gated MCP server for MoeGo or Gingr from a trusted publisher is still missing; see [comparison.md](comparison.md).

Example prompt (owner checking their own visibility in a general assistant with web search): "Find three dog groomers near ZIP 43215 that I can book online today and tell me how you found each and what stopped you from finishing a booking."
