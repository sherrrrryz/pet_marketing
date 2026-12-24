---
title: Ferris - Pet Grooming Business Manager AI Skill (KissMySkills)
domain: skills
type: pet-specific
angle: kissmyskills--ferris-pet-grooming-business-manager
skill_name: ferris-pet-grooming-business-operations-manager
publisher: KissMySkills ("Made by KREAL", Wroclaw, EU)
source_url: https://kissmyskills.com/products/ferris-pet-grooming-business-operations-manager-claude-skill
kind: claude-skill
runs_on: [claude-ai, claude-code, chatgpt, gemini-cli, cursor, codex]
requires: [none]
licence: not stated
cost: "$9 single file, or $27 for a three-file set (listing, 2026-12-24); all-in-one $6.99/month or $49/year"
maintenance: "unknown - listing shows no date, version, rating or sales count"
verification: listing-only
jobs: [raise-prices-and-upsell, fill-the-book]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: capacity
related: [comparison.md, cluster--boilerplate-and-consumer-pet-skills.md, agensi--pet-service-provider-comms-kit.md, ../../02-pet-grooming/capacity-scheduling/_overview.md, ../../02-pet-grooming/retail-and-product-sales/, ../../02-pet-grooming/staffing-compensation/]
sourcing: web-researched
last_updated: 2026-12-24
---

# Ferris - Pet Grooming Business Manager AI Skill (KissMySkills)

## What it is

A paid, single-file skill sold on [kissmyskills.com](https://kissmyskills.com/products/ferris-pet-grooming-business-operations-manager-claude-skill), a storefront for persona-style skills ("Ferris" is the persona name). The page title calls it "Pet Grooming Business Operations Manager Claude Skill". It is the only skill found anywhere in this research that is sold specifically as a grooming *business operations* skill. I could read only the listing, not the skill file, so everything below is what the listing claims.

## What it does

Per the listing, four things:

- Scheduling logic: time per breed and coat type, plus booking buffers.
- Retail margin tracking for shampoos, tools and add-ons.
- Groomer commission and productivity tracking.
- Safety and handling protocols for anxious or aggressive pets.

It states one explicit boundary: it does not make veterinary medical decisions and refers those to a vet.

## Trigger conditions

Not published. As a persona skill it presumably loads when the user asks about running a grooming salon; the listing gives no description field.

## Inputs and outputs

Not documented. With no connectors, every number (appointment lengths, product cost and price, commission rates, tickets per groomer) has to be typed or pasted in by the owner. Output is chat text.

## Tools and connectors required

None. The listing says it works with Claude, ChatGPT, Claude Code, Gemini, Cursor and Codex, and notes that ChatGPT needs a Business, Enterprise or Edu plan. It does not connect to MoeGo, Gingr, Square or any calendar.

## Method it encodes

The listing previews the opening and a short "how you work" section with three steps: set buffers by breed and coat rather than one flat slot; find out why appointments overrun (coat types, groomers, add-ons) before changing the template; then rebuild the template and write a rebooking script for affected clients. That order is sound. The rest of the file is not public. The listing gives the file length as 35 lines, which caps how much method can be inside: at that size it is a role prompt with a handful of rules, not a set of breed-time tables, margin formulas or commission models. Treat "tracking" as "will reason about figures you paste", since a 35-line prompt with no storage cannot track anything across sessions.

## Quality and depth

Shallow by construction (35 lines, no reference files, no scripts, no evals mentioned). The listing itself is inconsistent about installation: one section says to paste `SKILL.md` into Project Instructions, the FAQ says to upload the file through Claude's Skills settings, and the download is named with a `.skill` extension. No reviews, ratings or sales figures are shown for this product; the page's "1,300+ skills loaded so far" is a site-wide counter.

## Maintenance, licence and cost

- Price observed 2026-12-24: $9 for the file. A web search snippet earlier the same day showed $14.99, so the price moves. A three-file set (Ferris, Fiona, Gunnar) is $27. Bundles: $6.99/month or $49/year for everything on the site.
- 30-day money-back guarantee advertised; checkout through Stripe.
- No software licence stated, no version, no changelog, no author name.

## Fit for a grooming business

The subject is exactly right (time per breed, buffers, retail margin, commission), and those are real profit levers. The depth is not there. A groomer who writes down their own appointment-length table and commission plan and pastes them into a free Claude Project gets the same or better result. It suits a solo or small salon owner who wants a ready-made persona and does not mind paying $9 to skip writing a prompt. It does nothing for acquisition, rebooking, reviews or ads.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Use it (or an equivalent free prompt) to pressure-test the schedule: paste last week's appointments with breed, service and actual minutes, and ask where buffers are too long or too short. Leave client names out, and never shorten a slot so far that an animal is rushed. Recovering one 60-minute slot a day at an $85 average ticket is about $425 a week in sales, before groomer pay (unsourced estimate, illustrative).
- Paste the retail price list with unit costs and ask for items under 40 percent gross margin, then reprice or drop them.
- Do not buy it expecting software integration. For that see [moego--open-api-and-ai.md](moego--open-api-and-ai.md) and [square--mcp-server.md](square--mcp-server.md).

Example prompt: "Here are my 42 appointments from last week with breed, coat condition, service, booked minutes and actual minutes. Build a time-per-breed table I can use for booking, flag which services I am under-booking, and tell me how many extra slots a week the corrected table would free up."
