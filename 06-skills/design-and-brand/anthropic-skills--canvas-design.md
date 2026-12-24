---
title: canvas-design (Anthropic skills)
domain: skills
type: design-and-brand
angle: anthropic-skills--canvas-design
skill_name: canvas-design
publisher: Anthropic
source_url: https://github.com/anthropics/skills/tree/main/skills/canvas-design
kind: claude-skill
runs_on: [claude-code, claude-ai, cowork]
requires: [code execution]
licence: Apache-2.0 per repo README (skill folder has its own LICENSE.txt, not opened)
cost: free
maintenance: "anthropics/skills 211k stars, last push 2026-12-22"
verification: read-skill-text-partial
unread: "no record of reading its 27 reference files"
jobs: [fill-the-book]
grooming_fit: 3
applies_to: [salon, mobile, home-based]
revenue_lever: other
related: [canva--create-flyer.md, cluster--anthropic-brand-guidelines-and-theme-factory.md, cluster--image-generation-mcp-servers.md, comparison.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# canvas-design (Anthropic skills)

## What it is

An example skill in Anthropic's public skills repo ([source](https://github.com/anthropics/skills/tree/main/skills/canvas-design)). It makes static visual pieces, posters above all, as PNG or PDF files drawn in code. It is not among the built-in skills installed on this machine; it has to be added from the repo.

## What it does

Produces a single-page (or, on request, multi-page) poster-style design plus a short written "design philosophy" that explains the aesthetic it followed.

## Trigger conditions

Requests to create a poster, a piece of art, a design or another static piece. The description tells the agent to make original work and not copy existing artists.

## Inputs and outputs

Input: a loose brief. Output: one .md file with the philosophy and one .pdf or .png with the artwork. The folder bundles 81 font files for typesetting.

## Tools and connectors required

Only code execution to draw and export. No accounts.

## Method it encodes

A two-step process with strong opinions. First the agent names an invented aesthetic movement and writes four to six paragraphs on how it handles space, form, color, scale and hierarchy. Then it expresses that philosophy on the canvas, aiming for roughly ninety percent visual and ten percent text. The user's subject is meant to appear as a subtle reference, not a literal illustration. The skill repeatedly demands work that looks painstakingly crafted, keeps text minimal and thin, forbids anything falling off the page or overlapping, and ends with a mandatory second pass that refines instead of adding.

## Quality and depth

A long, distinctive prompt (about 12 KB) with fonts but no scripts or templates. It reliably yields work with more taste than default model output. It is deliberately the opposite of a direct-response flyer: it suppresses copy, prices and calls to action, and treats user instructions as a foundation that should not constrain creative freedom.

## Maintenance, licence and cost

In an actively maintained Anthropic repo. The README describes the example skills as Apache 2.0. Free.

## Fit for a grooming business

Mixed. Good for things that should look like art: a lobby poster, a seasonal window piece, a gift-certificate background, a pattern for a retail bag or a loyalty card. Poor for anything that has to sell with words and numbers. A groomer has to override its instincts explicitly, or use it for the background and add the offer in Canva. Output is a flat file, not an editable design, and code-drawn art will not include a realistic dog photo.

## How a groomer makes money with this

- Lobby and window posters that make a small salon look established support premium pricing more than they drive direct response.
- A distinctive gift-certificate or loyalty-card background used across print pieces.
- A patterned backdrop for the photo corner where finished dogs are photographed.

Example prompt: "Design an 18 x 24 inch poster for my grooming salon lobby. Warm, calm, mid-century feel, cream and teal, abstract shapes that suggest a freshly groomed poodle. Only text: 'Wag and Wash, est. 2019'. Export a print PDF."
