---
title: Canva plugin and Canva MCP server (Canva)
domain: skills
type: design-and-brand
angle: canva--canva-plugin-and-mcp
skill_name: canva
publisher: Canva
source_url: https://github.com/canva-sdks/canva-skills
kind: claude-plugin
runs_on: [claude-code, claude-ai, cowork, codex, cursor, antigravity, any-mcp-client]
requires: [Canva account, Canva MCP connector (https://mcp.canva.com/mcp)]
licence: Apache-2.0
cost: free plugin; needs a Canva account, paid Canva plan for autofill and brand templates
maintenance: "plugin v1.3.0; repo 216 stars, last push 2026-12-21 (observed 2026-12-24)"
verification: read-skill-text-partial
unread: "no record of whether every skill and reference file in the package was read"
jobs: [fill-the-book, raise-prices-and-upsell, reviews-and-referrals, get-found]
grooming_fit: 5
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [canva--create-flyer.md, cluster--canva-autofill-and-bulk-create.md, cluster--canva-brand-check-and-design-feedback.md, adobe--adobe-for-creativity.md, comparison.md, ../../03-pet-marketing/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Canva plugin and Canva MCP server (Canva)

## What it is

Canva's own agent plugin: a hosted MCP server plus 15 skills that tell an agent how to drive it. The repo is [canva-sdks/canva-skills](https://github.com/canva-sdks/canva-skills); it is listed as `canva` in the official Claude Code marketplace and as a verified connector in the [Claude directory](https://claude.com/connectors/canva). Separate packages in the same repo target Codex, Cursor and Antigravity.

## What it does

The plugin manifest (v1.3.0) lists these skills: `canva-create-flyer`, `canva-instagram-post`, `canva-social-media-campaign`, `canva-resize-for-social-media`, `canva-thumbnail-maker`, `canva-product-ad`, `canva-autofill`, `canva-bulk-create`, `canva-template-autofill-setup`, `canva-edit-design`, `canva-implement-feedback`, `canva-design-feedback`, `canva-brand-check`, `canva-agent-guide`, `canva-cli`. Together they create new designs from a brief, fill templates from data, resize for other channels, review a design, and export print or web files. The result is always a design in the owner's Canva account with an edit link.

## Trigger conditions

Each skill has its own trigger phrases: "make a flyer", "resize this for Instagram", "is this on brand", "one design per row", "review my design". The flyer skill explicitly routes other requests to sibling skills (existing design → edit skill, per-row output → bulk skill, "an image of a flyer" → image generation).

## Inputs and outputs

Input: a brief, facts (dates, prices, phone number), photos, optionally a Canva brand kit or brand template. Output: an editable Canva design link; PDF or PNG export on request.

## Tools and connectors required

The Canva MCP server at `https://mcp.canva.com/mcp`, signed in with a Canva account. The Claude directory listing shows 17 tools (search, read, import, export, folders, comments, generate-design). The skills refer to further tools (`create-design`, `autofill-design`, `list-brand-kits`, `resize-design`) and tell the agent to trust live tool descriptions over the skill text. Without the connector the skills cannot do anything; they stop and say so.

## Method it encodes

Skills are split by intent so the agent never edits a design the user did not ask it to touch. Creation skills gather facts first, generate, then inspect every page (text fit, contrast, layering, image proportions) and repair defects before handing over. Review skills are strictly read-only and hand off to an edit skill. Brand work is grounded in the user's real brand kit; the skills forbid inventing brand colors or fonts.

## Quality and depth

Deep and unusually careful for a vendor pack: per-host copies kept in sync by CI, reference files for paper formats and channel sizes, a "last-verified" date in skill metadata. Five further skills sit in an `inactive-skills` folder (decks, classroom, translation) and are not loaded.

## Maintenance, licence and cost

Apache-2.0. Active (pushed three days before this review). The plugin is free. Canva's own help page on plan requirements could not be opened (HTTP 403); the autofill skill's compatibility line says autofill needs a paid Canva plan. Check the current Canva plan page before relying on brand kits or resize on a free account.

## Fit for a grooming business

The best fit in this category. Most groomers already use Canva, the output stays editable by a non-designer, and the skills cover the exact artifacts a salon prints and posts. Nothing in it is pet-specific: the owner supplies services, prices, photos and brand kit. Brand templates with data fields need one-time setup inside Canva.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Build one brand kit (logo, two colors, two fonts) and three brand templates: price menu, promo flyer, report card. Every later request reuses them.
- Produce a seasonal flyer and its Instagram and Facebook versions in one sitting instead of an evening.
- Use the review skills on the price menu before printing 500 copies.

Example prompt: "Using my brand kit, make a US Letter flyer for our de-shedding package: $25 add-on, valid through March 31, book at 555-0134. Then resize it for an Instagram post and story."
