---
title: Cotlet - unofficial browser-based MCP servers for MoeGo, Gingr, Groomer.io and other salon software
domain: skills
type: pet-specific
angle: cotlet--grooming-software-browser-mcp
skill_name: moego-mcp, gingr-mcp, groomerio-mcp (one server, many app names)
publisher: Cotlet (Take Group sp. z o.o., Poland)
source_url: https://github.com/cotlet-connect/moego-mcp
kind: mcp-server
runs_on: [claude-code, claude-ai, chatgpt, codex, cursor, any-mcp-client]
requires: [your own login to the grooming software, a Cotlet account or API key, Cotlet credits]
licence: Elastic License 2.0 (local wrapper); the service itself is closed
cost: 7-day trial with 500 credits; then credit packs from $29 for 5,000 credits, valid 12 months
maintenance: "MoeGo, Gingr and Groomer.io repos created 2026-11-27, last push 2026-12-08 or 09, 0 stars (observed 2026-12-24)"
verification: read-skill-text
jobs: [rebook-and-retain, fill-the-book, report-results]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: retention
related: [comparison.md, moego--open-api-and-ai.md, gingr--partner-api.md, cluster--grooming-software-no-agent-surface.md, square--mcp-server.md, ../_gaps-and-opportunities.md, ../../04-ai/no-code-workflows/grooming-software-integration-access.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Cotlet: browser-based access to grooming software

## What it is

The first product found that lets an agent work inside grooming-native software that has no open door. It is **not an integration with MoeGo, Gingr or Groomer.io**, and the vendor says it is not affiliated with them. Cotlet rents you a Chrome browser in its cloud. You sign in to your software there, and your agent reads the screen, clicks and types as you.

The account holds about 345 repositories, most following one template. Names that matter to groomers include MoeGo, Gingr, Groomer.io, DaySmart, Pawfinity, PetExec, PetLinx, ProPet, Kennel Connection, Square Appointments, Vagaro, Acuity, Booksy, Fresha and GlossGenius. The skill text and code were read for MoeGo; the Gingr and Groomer.io repositories were opened; the rest were seen by name only.

## What it does

For MoeGo the vendor suggests listing no-shows and late cancellations, clients due with nothing booked, dogs with expired rabies records, commission checks, gaps matched to the waitlist, and long drives between van stops. These are example prompts, not built features: nothing in the text calculates a rebooking interval.

## Trigger conditions

Ask the agent to do something in the named software. The skill has it load a short guide first, then open, read and click one step at a time.

## Inputs and outputs

In: your request and your signed-in session. Out: page text and screenshots turned into lists or drafts, or changes made on screen.

## Tools and connectors required

The hosted server at `cotlet.dev/mcp/v1`, connected by sign-in or key. Connections can be read-only or read-and-write.

## Method it encodes

Very little. The skill is about 25 lines: stop at a login or CAPTCHA, ask before sending, publishing, deleting or paying, close the browser at the end.

## Quality and depth

**Asking first is an instruction, not a lock.** The skill tells the agent to ask, but the terms of service say write steps "do not wait for your confirmation". Only a read-only connection prevents changes. The vendor says payments are refused. Page-reading also breaks when a vendor redesigns a screen, and long client lists need many page reads.

## Maintenance, licence and cost

About four weeks old with no stars or independent reviews found. Rates: 50 credits for each day the browser is enabled, 5 per minute of agent control. One 30-minute session a week is about 200 credits, or $1.16 at the smallest pack's rate (our arithmetic).

## Fit for a grooming business

Useful in principle, risky in practice:

- A new company in Poland holds a live session containing every client's name, phone and address. It says passwords are not saved and profiles are encrypted while the browser sleeps.
- Its terms make you responsible for whether your software's own contract allows automated use, and warn that the software may restrict the account. We could not read MoeGo's, Gingr's or Groomer.io's terms on this point. Ask them in writing.
- An export gives the same rebooking list with none of this exposure.

Gingr users should prefer Gingr's own API key. MoeGo users should first ask about its API.

## How a groomer makes money with this

- The money is in the weekly "due and not booked" list. Get it from an export first; pay for this only if exporting is the step you keep skipping.
- If you test it: use a staff login with the fewest permissions, a read-only connection, one weekly session, and send every message yourself.
- Do not hand it scheduled jobs that book or text clients.

Example prompt: "Read only. In MoeGo, list regular clients with nothing booked whose last visit is longer ago than their usual gap. Show pet, last visit and usual gap in weeks; leave out phone numbers and addresses. Do not click anything that changes a record, and do not send messages."
