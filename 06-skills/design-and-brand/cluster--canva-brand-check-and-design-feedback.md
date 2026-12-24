---
title: canva-brand-check and canva-design-feedback (Canva)
domain: skills
type: design-and-brand
angle: cluster--canva-brand-check-and-design-feedback
skill_name: canva-brand-check, canva-design-feedback
publisher: Canva
source_url: https://github.com/canva-sdks/canva-skills/tree/main/plugins/canva/skills
kind: claude-skill
runs_on: [claude-code, claude-ai, cowork, codex, cursor, antigravity]
requires: [Canva MCP connector]
licence: Apache-2.0
cost: free skills; needs a Canva account (brand kit features depend on plan)
maintenance: "repo last push 2026-12-21"
verification: read-skill-text
jobs: []
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [canva--canva-plugin-and-mcp.md, anthropic-design--design-critique.md, comparison.md, ../content-and-copy/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# Canva brand-check and design-feedback skills (Canva)

## What it is

Two read-only review skills in Canva's official plugin ([folder](https://github.com/canva-sdks/canva-skills/tree/main/plugins/canva/skills)). `canva-design-feedback` critiques any Canva design; `canva-brand-check` is the same core with a brand-kit rubric.

## What it does

Reads a design as it actually renders and returns prioritized findings. Neither skill changes the design; both offer a hand-off to `canva-edit-design` or `canva-implement-feedback`.

## Trigger conditions

"Review my design", "what can I improve", "is this on brand", "check this against our brand kit", usually with a Canva link, short link or design title.

## Inputs and outputs

Input: a Canva design and, for the brand check, a brand kit or pasted hex codes and font names. Output: a markdown report. Feedback is organized page by page with a severity and a concrete fix; the brand check marks each dimension on brand, off brand, or cannot verify.

## Tools and connectors required

Canva MCP read tools (`read-design`, `get-design-pages`, `list-brand-kits`, `resolve-shortlink`, `search-designs`). They cannot run on a screenshot alone; for that, use the Anthropic design-critique skill.

## Method it encodes

Design feedback uses seven lenses: visual hierarchy, layout and spacing, copy and messaging, consistency, readability and contrast, accessibility, and fit for the channel (a slide is not an Instagram post is not a flyer). It may quote an exact font, hex value or measurement only when the returned data establishes it.

The brand check opens with a candid warning about a data gap: the brand-kit listing may return only names and thumbnails, not machine-readable colors and fonts. If so, the agent compares visually, asks the owner to paste the palette and fonts, and labels unverifiable items honestly. It checks color, typography, logo treatment, tone of copy, and consistency across pages, and never fabricates brand values.

## Quality and depth

Medium. Short skills with a clear output shape and good honesty rules. No scoring rubric and no print-specific checks (bleed, safe margins, minimum type size for a sign viewed from a car).

## Maintenance, licence and cost

Apache-2.0, actively maintained, free with a Canva account.

## Fit for a grooming business

Useful as a second pair of eyes for an owner who designs their own materials. Most independent groomers do not have a formal brand kit, so the brand check is mainly for multi-location operators and franchisees who must keep locations consistent. The general feedback skill is the more valuable one for a solo owner.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Run feedback on the price menu and booking-link flyer before printing. The usual finding is that the offer and the call to action are not the first things the eye lands on.
- Multi-location: check each location manager's posts against the brand kit monthly instead of policing by hand.
- Catch typos and low-contrast text on signage before paying a sign shop.

Example prompt: "Review my Canva design 'Spring price menu'. I will print it at 11 x 17 for the lobby wall. Tell me the top three fixes, then check it against my brand kit."
