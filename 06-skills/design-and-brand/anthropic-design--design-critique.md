---
title: design-critique (Anthropic design plugin)
domain: skills
type: design-and-brand
angle: anthropic-design--design-critique
skill_name: design-critique
publisher: Anthropic
source_url: https://github.com/anthropics/knowledge-work-plugins
kind: claude-skill
runs_on: [claude-code, cowork, claude-ai]
requires: [none (optional Figma connector)]
licence: Apache-2.0 (upstream repo; no licence file in the installed copy)
cost: free with a Claude plan
maintenance: "installed design plugin v1.2.0; upstream repo 38.6k stars, last push 2026-12-18"
verification: read-skill-text
jobs: [convert-leads]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [cluster--canva-brand-check-and-design-feedback.md, cluster--anthropic-design-system-and-accessibility-review.md, comparison.md, ../cro-and-landing-pages/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# design-critique (Anthropic design plugin)

## What it is

A skill in Anthropic's `design` knowledge-work plugin, installed on this machine at v1.2.0 (the plugin family is published at [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins)). It is a slash command, `/design-critique`, that returns structured feedback on a design. The CRO category also references it for page reviews; it is filed here as a design skill.

## What it does

Reviews a design from a Figma link, a screenshot or a description and reports on first impression, usability, visual hierarchy, consistency and accessibility, ending with three priority recommendations.

## Trigger conditions

"Review this design", "critique this mockup", "what do you think of this screen", or sharing a Figma link or screenshot at any stage from exploration to final polish.

## Inputs and outputs

Input: the design, context (what it is, who it is for, what stage) and an optional focus. Output: a markdown report with severity-rated findings in tables, a "what works well" list and ranked fixes.

## Tools and connectors required

None required. With the Figma connector it pulls the file and inspects components and tokens; with a user-feedback connector it cross-checks support tickets. Without either it works from an uploaded image, which is the realistic path for a groomer.

## Method it encodes

Five lenses in a fixed order. The first is a two-second test: what draws the eye, and is that the right thing. Then task completion, reading order and emphasis, consistency of spacing, color and type, and accessibility basics (contrast, touch targets, text size). Feedback rules: be specific, explain why, propose an alternative, acknowledge what works, and match the depth to the stage of the design.

## Quality and depth

Shallow to medium: about 4 KB, no reference files, no scripts. It is a good checklist and output template, not a body of design knowledge. Its examples assume software screens ("checkout flow for a B2B SaaS"), and it has nothing on print: viewing distance, bleed, legibility on a moving van, or paper stock.

## Maintenance, licence and cost

Ships with the Anthropic design plugin, v1.2.0. The upstream repo (38.6k stars, last push 2026-12-18) is Apache-2.0; the installed copy carries no licence file. No extra cost.

## Fit for a grooming business

Works on any image, so a groomer can upload a photo of the storefront sign, a flyer draft, the price board or a booking-page screenshot. The two-second test transfers directly to a flyer or a van wrap. The owner has to supply the print context the skill lacks: "this is read from 30 feet at 25 mph".

## How a groomer makes money with this

- Before printing: upload the flyer and ask whether the offer and phone number win the two-second test.
- Booking page: upload a phone screenshot and ask what stops someone tapping "Book". Fixing a buried button is a conversion gain on traffic already paid for.
- Van wrap proof from the sign shop: check contrast and whether the phone number is the largest element after the name.

Example prompt: "/design-critique Here is the proof for my mobile grooming van wrap. It will be read from other cars at 20 to 40 feet. Is the name, service and phone number readable in two seconds? Give me the top three changes for the sign shop."
