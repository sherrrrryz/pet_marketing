---
title: brand-identity (arnabbagxd/Brand-building-skills)
domain: skills
type: design-and-brand
angle: arnabbagxd--brand-identity
skill_name: brand-identity
publisher: arnabbagxd
source_url: https://github.com/arnabbagxd/Brand-building-skills/tree/main/skills/brand-identity
kind: skill-pack
runs_on: [claude-code, codex, cursor, any agent that reads SKILL.md]
requires: [none]
licence: MIT
cost: free
maintenance: "skill v1.0.0; repo 1.0k stars, last push 2026-11-06; 4,197 installs shown on skills.sh"
verification: read-skill-text
jobs: []
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [kaankiziltug--logo-design.md, cluster--anthropic-brand-guidelines-and-theme-factory.md, canva--canva-plugin-and-mcp.md, comparison.md, ../strategy-and-planning/_overview.md, ../../03-pet-marketing/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# brand-identity (arnabbagxd/Brand-building-skills)

## What it is

One skill from a community brand-building pack ([source](https://github.com/arnabbagxd/Brand-building-skills/tree/main/skills/brand-identity)). The pack also contains `brand-naming`, `brand-guidelines`, `brand-voice`, `brand-positioning`, `brand-strategy`, `brand-audit` and others, which I saw only in the file tree. This skill writes a visual identity brief; it does not draw anything.

## What it does

Turns a description of a business into an eight-part brief a designer, a sign shop or another skill can execute: identity strategy statement, logo direction, color palette, typography, imagery and photography style, iconography, design principles and brand expressions by touchpoint.

## Trigger conditions

"Visual identity", "brand identity", "logo brief", "logo direction", "design brief", "color palette for my brand" and similar.

## Inputs and outputs

Input: brand name and category, three to five personality words, audience, positioning (premium, accessible, niche, mass), tone, admired references, things to avoid, and where the identity will live. It reads `.agents/brand-context.md` first if the pack's context skill has created one. Output: a structured text brief with suggested hex codes and named typefaces.

## Tools and connectors required

None. Pure text in, text out.

## Method it encodes

The agent plays a creative director briefing a design team. The logo section asks for a primary direction, the feeling the mark should convey, style notes, clichés to avoid and three real logos to learn from, with the specific quality to borrow from each. Color requires a primary with rationale, two or three secondaries with roles, usage rules and palette type. Typography requires specific free or paid fonts and a hierarchy. Photography direction covers mood, subject matter, color treatment and stock clichés to avoid. Formatting rules demand specificity: the skill treats "clean and modern" as meaningless and wants actionable instructions.

## Quality and depth

Shallow to medium: 5 KB, a well-shaped template with good discipline and no reference files, scripts or evals. Quality depends on the model's taste and the owner's inputs. Suggested hex codes are not contrast-checked and fonts are not checked for licence.

## Maintenance, licence and cost

MIT, v1.0.0, repo last pushed 2026-11-06. Free.

## Fit for a grooming business

A good first step before a logo, a Canva brand kit or a van wrap, because it forces decisions most owners skip: premium or accessible, playful or calm, what the photos should look like. The "brand expressions" list is generic (website, business cards, packaging, pitch decks); a groomer should ask for van, storefront sign, aprons, report card and Google Business Profile photos instead. The photography section is directly useful for setting a consistent before-and-after photo style.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- One coherent look across sign, van, cards and social is what lets a small salon charge above the cheapest competitor.
- Hand the brief to a sign shop or freelance designer to cut revision rounds.
- Paste the palette and fonts into a Canva brand kit and a personal brand skill so every later asset matches.

Example prompt: "Write a visual identity brief for a home-based, cat-friendly, low-stress grooming studio in Austin. Personality: gentle, tidy, modern. Positioning: premium. Touchpoints: storefront window decal, aprons, report cards, Instagram, Google Business Profile photos. Avoid cartoon paws."
