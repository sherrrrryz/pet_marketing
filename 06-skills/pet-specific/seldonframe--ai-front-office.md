---
title: SeldonFrame - open-source "AI front office" for local businesses (MCP server and Claude Code plugin)
domain: skills
type: pet-specific
angle: seldonframe--ai-front-office
skill_name: seldonframe (MCP package @seldonframe/mcp; Claude Code plugin seldonframe@seldonframe)
publisher: SeldonFrame
source_url: https://github.com/seldonframe/seldonframe
kind: mcp-server
runs_on: [claude-code, any-mcp-client]
requires: [SeldonFrame hosted workspace or self-host; model API keys on Builder and Agency plans]
licence: AGPL-3.0
cost: first workspace can be built before paying; hosted and agency plans priced on the vendor site (not read)
maintenance: "83 stars, last push 2026-10-09 (observed 2026-12-24)"
verification: read-readme
jobs: [get-found, convert-leads]
grooming_fit: 3
applies_to: [salon, mobile, home-based]
revenue_lever: acquisition
related: [comparison.md, cluster--other-local-service-vertical-skills.md, cluster--ai-receptionists-for-pet-businesses.md, ../cro-and-landing-pages/, ../lead-handling-and-sales/, ../../01-marketing/booking-funnel/_overview.md, ../../05-lead-conversion/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# SeldonFrame - open-source "AI front office" for local businesses

## What it is

An open-source platform, positioned as an agent-native alternative to GoHighLevel, aimed at agencies that serve local businesses. It ships as an MCP server (`claude mcp add seldonframe -- npx -y @seldonframe/mcp`) and as a Claude Code plugin. It is the nearest substitute found for the *shape* of a groomer growth agent: one command produces a branded website, booking flow, intake form, CRM and chat agent for a local service business. It is not pet-specific; its live demos are an HVAC company, two medical spas and a weight-loss clinic. A GitHub code search shows its CRM block skills (about, call-to-action, intake, booking) use dog grooming among their example businesses.

## What it does

Given a client's existing URL, a coding agent creates a workspace with a generated website, a booking page backed by a real calendar, an intake or quote form, a CRM and an AI chat agent that books against that calendar. The README also describes running evals, publishing, and operating many client workspaces from one agency view.

## Trigger conditions

A request such as building an AI front office for a named local business. The buyer in mind is an agency or freelancer, not the business owner.

## Inputs and outputs

Input: the business URL and details. Output: a hosted workspace (site, booking, intake, CRM, agent).

## Tools and connectors required

The MCP server, plus either SeldonFrame's hosted "Managed" option, which uses their keys, or bring-your-own-key plans. Self-hosting is possible under AGPL-3.0, which obliges anyone offering a modified version as a service to publish their changes.

## Method it encodes

An opinion about what a local service business needs first: a site that states the offer, a booking or quote path that works on a phone, an intake form that qualifies the request, a CRM record for every enquiry, and an agent that answers and books from the real calendar. That is the acquisition and conversion half of a growth agent. Retention (rebooking cadence, win-back), reviews and reporting are not described in the part of the README read.

## Quality and depth

A real, running product with public demos, which is more than most entries in this category. Modest adoption (83 stars) and no push in the last ten weeks. I read the first 60 lines of a 354-line README and did not read the individual block skills, pricing or docs. Its calendar is its own: it does not connect to MoeGo, Gingr or Square, so for a salon with existing software it creates a second booking system.

## Maintenance, licence and cost

AGPL-3.0. Pricing not read.

## Fit for a grooming business

Good for a new or home-based groomer with no website and no booking system, set up by someone technical. Poor for an established salon, where a parallel calendar causes double bookings. No pet fields (breed, coat, vaccination) are mentioned, so intake has to be customised. The larger value is as a reference architecture: it shows the site, booking, intake, CRM and agent bundle that a grooming-specific product would start from, then add pet intake, coat-based slot lengths and rebooking.

## How a groomer makes money with this

- New business: first check that grooming is legal at your address and that you are insured. Then have a freelancer read SeldonFrame's code, scripts and permissions, install one fixed version, and set up the site, intake form and booking page. Every week without online booking loses after-hours enquiries.
- Existing salon: use only the intake-form and chat-agent ideas, pointing "book now" at your real booking link.
- Add to the intake form the five questions that prevent bad bookings: breed, weight, last groom date, matting, behaviour concerns. Ask first if the pet is ill or hurt, and send those to a vet. See `../../05-lead-conversion/pet-industry-specifics/grooming-intake-before-quoting/`.

Example prompt (for whoever sets it up): "Build a front office for a mobile dog groomer serving three ZIP codes. Intake must first ask if the pet is ill, hurt or in pain and, if so, tell the owner to call a vet instead of booking. Then ask breed, weight, age, last groom date, matting and behaviour. Do not let the agent confirm a first-time full groom; it should collect details and promise a callback within one hour."
