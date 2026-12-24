---
title: logo-design (kaankiziltug/logo-design-skill)
domain: skills
type: design-and-brand
angle: kaankiziltug--logo-design
skill_name: logo-design
publisher: kaankiziltug
source_url: https://github.com/kaankiziltug/logo-design-skill
kind: claude-skill
runs_on: [claude-code, claude-ai, codex, gemini-cli, any agent that reads SKILL.md with Python 3]
requires: [Python 3; an SVG renderer (cairosvg, rsvg-convert, Inkscape, headless Chrome or macOS Quick Look)]
licence: MIT (the bundled reference logos are third-party trademarks and excluded)
cost: free
maintenance: "9.9k stars, last push 2026-12-07; 7,357 installs shown on skills.sh"
verification: read-skill-text-partial
unread: "no record of reading its 15 reference files or nine scripts"
jobs: [get-found]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [arnabbagxd--brand-identity.md, cluster--design-custom-gpts.md, cluster--image-generation-mcp-servers.md, comparison.md, ../../03-pet-marketing/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# logo-design (kaankiziltug/logo-design-skill)

## What it is

A single-purpose community skill for designing logos as hand-built SVG, from brief to production files ([repo](https://github.com/kaankiziltug/logo-design-skill)). It ships as a Claude plugin and as a plain skill folder with a 17.6 KB SKILL.md, reference documents, dependency-free Python scripts and a library of 1,432 real logos for study.

## What it does

Five modes: design a new logo, critique an existing one, redesign, build an identity system (guidelines, sub-brands, patterns), or export assets (favicon, app icon, one-color variants) from an existing mark.

## Trigger conditions

Requests for a logo or brand mark, feedback on a logo, modernizing a logo, or producing icon and favicon variants.

## Inputs and outputs

Input: exact name spelling, what the business does, audience, three to five brand adjectives, competitors, constraints. A fast track asks at most five questions or states assumptions and proceeds. Output: three concepts on one overview image, then, after approval, a kit of SVG and PNG files in black, white, single-color, square, favicon and app-icon forms, plus an HTML presentation board with mockups.

## Tools and connectors required

A shell with Python 3 and some way to render SVG. No accounts or API keys. In a chat-only environment with no code execution the scripts cannot run and the skill tells the agent to keep geometry very simple.

## Method it encodes

The stance: a logo is an identifier, not an explanation, and must work at 16 pixels and on a building, in one color. The workflow has seven phases: discovery and brief; research, including listing the category's clichés as off-limits; concepts; build in SVG in black first; test and refine at least twice; show concepts and stop; build the kit only after the user picks a direction. Scripts audit the SVG (live text, stray rasters, color count, near-miss angles, tiny details) and render test sheets with a size ladder, pixel tests, one-color and blur tests. A recurring instruction is to render the work and actually look at it, because writing SVG is drawing blind. The checkpoint message format includes one honest risk per concept.

## Quality and depth

The deepest skill in this category. Real tooling, a clear process and built-in restraint. Limits it admits: the reference library skews to technology companies, and an agent drawing geometric SVG will not produce an illustrative mascot or hand lettering. Its README examples include a veterinary brand, so pet-adjacent work is within what it has been shown doing.

## Maintenance, licence and cost

MIT for the skill; a trademarks notice says the bundled logos belong to their owners and are reference only. Active. Free.

## Fit for a grooming business

High for a new or rebranding salon that would otherwise pay $50 to $500 for a marketplace logo (unsourced estimate). The clichés step is valuable in grooming, where paw prints, scissors and bubbles are everywhere. The one-color and small-size tests match real uses: embroidery on aprons, a vinyl-cut van decal, a favicon. Not a replacement for a trademark search; check the name and mark with the USPTO and state records.

## How a groomer makes money with this

- Before installing, have someone technical read the instructions and scripts (the nine scripts were not opened here), and keep to that version.
- A mark that reads on a van at speed and at Google Maps icon size earns recognition on every drive.
- Get the full file kit once so sign shops, embroiderers and printers stop charging redraw fees.
- Use critique mode on an existing logo before paying for a van wrap.

Example prompt: "Design a logo for 'Fern and Fur Mobile Grooming', a one-van premium service in Portland. Adjectives: calm, botanical, trustworthy. No paw prints or scissors. It must work as a one-color vinyl decal. Show three concepts first."
