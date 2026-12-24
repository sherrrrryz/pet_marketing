---
title: brand-guidelines and theme-factory (Anthropic skills)
domain: skills
type: design-and-brand
angle: cluster--anthropic-brand-guidelines-and-theme-factory
skill_name: brand-guidelines, theme-factory
publisher: Anthropic
source_url: https://github.com/anthropics/skills/tree/main/skills
kind: claude-skill
runs_on: [claude-code, claude-ai, cowork]
requires: [none]
licence: Apache-2.0 per repo README (each folder has its own LICENSE.txt, not opened)
cost: free
maintenance: "anthropics/skills 211k stars, last push 2026-12-22"
verification: read-skill-text-partial
unread: "no record of reading its ten reference files"
jobs: []
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [arnabbagxd--brand-identity.md, kaankiziltug--logo-design.md, cluster--anthropic-document-skills-pdf-docx-pptx.md, comparison.md, ../skill-ecosystems-and-collections/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# brand-guidelines and theme-factory (Anthropic skills)

## What it is

Two small styling skills in Anthropic's public skills repo ([folder](https://github.com/anthropics/skills/tree/main/skills)). Neither is installed on this machine. They are grouped because both apply a fixed set of colors and fonts to whatever the agent produces.

## What it does

- `brand-guidelines` applies Anthropic's own brand: seven named hex colors, Poppins for headings and Lora for body text with Arial and Georgia fallbacks. It is not a generator of guidelines for another company.
- `theme-factory` offers ten preset themes, each a palette with a font pairing, shows them in a bundled showcase PDF, asks the user to choose, then applies the choice to a deck, document or HTML page. It can also create a new theme from a short description.

## Trigger conditions

Brand-guidelines: when brand colors, style guidelines or company design standards apply. Theme-factory: when an artifact needs styling with a theme.

## Inputs and outputs

Input: an existing artifact (slides, a document, a web page). Output: the same artifact restyled. Theme-factory's custom mode outputs a new theme definition in the same shape as the presets.

## Tools and connectors required

None beyond whatever made the artifact.

## Method it encodes

Brand-guidelines is a data file with rules: which color for text and backgrounds, accents cycled across shapes, fonts by size threshold, fallbacks when fonts are missing. Theme-factory encodes a small interaction pattern: show options, ask, wait for an explicit choice, apply consistently, check contrast. The ten themes are named Ocean Depths, Sunset Boulevard, Forest Canopy, Modern Minimalist, Golden Hour, Arctic Frost, Desert Rose, Tech Innovation, Botanical Garden and Midnight Galaxy.

## Quality and depth

Shallow by design (about 2 KB and 3 KB). Their value is as a pattern. Brand-guidelines is the simplest possible template for a "house style" skill: replace the colors, fonts and name with your own and every document the agent makes comes out on brand.

## Maintenance, licence and cost

In an actively maintained repo; Apache 2.0 per the README. Free.

## Fit for a grooming business

Brand-guidelines as shipped is useless to a groomer, since it paints everything in another company's colors. As a pattern it is the most practical way to give an agent a salon's brand: a twenty-line skill holding the salon's hex codes, fonts, logo file paths and two sentences on tone. Theme-factory is a quick way to pick a palette when the owner has none; Botanical Garden, Desert Rose or Golden Hour are plausible starting points for a salon. Neither produces a logo or checks print output.

## How a groomer makes money with this

- Write a personal "my salon brand" skill modeled on brand-guidelines once. From then on price lists, policy sheets, decks and emails share one look, which makes a one-person business look established.
- No brand yet: use theme-factory's custom mode to generate a palette and font pair from three adjectives, then lock it in.
- Feed the same hex codes into the Canva brand kit so print and documents match.

Example prompt: "Create a custom theme for a calm, upscale dog grooming salon: two main colors, one accent, a heading font and a body font, all free Google fonts. Then apply it to my price list document."
