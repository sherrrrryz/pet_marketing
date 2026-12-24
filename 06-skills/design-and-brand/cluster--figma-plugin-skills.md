---
title: Figma plugin, 17 figma-* skills and the Figma MCP server (Figma)
domain: skills
type: design-and-brand
angle: cluster--figma-plugin-skills
skill_name: figma (figma-use, figma-generate-design, figma-create-new-file, figma-use-slides, figma-generate-diagram and 12 others)
publisher: Figma
source_url: https://github.com/figma/mcp-server-guide
kind: claude-plugin
runs_on: [claude-code, claude-ai, cowork, cursor, codex, gemini-cli, antigravity, any-mcp-client]
requires: [Figma account, Figma MCP server (https://mcp.figma.com/mcp)]
licence: not stated (use governed by Figma Developer Terms)
cost: needs Figma account; read tools limited to 6 calls a month on Starter or View seats; canvas writes free during beta
maintenance: "installed v2.2.211"
verification: read-skill-text-partial
unread: "no record of reading its 34 reference files or one script"
jobs: []
grooming_fit: 2
applies_to: [multi-location]
revenue_lever: other
related: [canva--canva-plugin-and-mcp.md, anthropic-design--design-critique.md, comparison.md, ../cro-and-landing-pages/_overview.md]
sourcing: mixed
last_updated: 2026-12-24
---

# Figma plugin and its 17 skills (Figma)

## What it is

Figma's official plugin, installed on this machine (v2.2.211) and listed as `figma` in the Claude Code marketplace with source [figma/mcp-server-guide](https://github.com/figma/mcp-server-guide). It pairs the hosted Figma MCP server with 17 skills. The same bundle ships manifests for Cursor, Gemini and Antigravity.

## What it does

The installed skills are: `figma-use`, `figma-generate-design`, `figma-generate-library`, `figma-create-new-file`, `figma-design-to-code`, `figma-code-connect`, `figma-code-workflows`, `figma-generate-diagram`, `figma-generative-plugins`, `figma-implement-motion`, `figma-use-motion`, `figma-shaders`, `figma-3d-transforms`, `figma-spec`, `figma-swiftui`, `figma-use-figjam`, `figma-use-slides`. I read `figma-generate-design` and the frontmatter of the others. Nearly all of it serves product teams: turning code into Figma screens, Figma into code, building component libraries, mapping components to code.

## Trigger conditions

A figma.com link, or requests to create or edit a screen, component, diagram, FigJam board or Slides deck. Several skills are marked as mandatory prerequisites before specific MCP tool calls.

## Inputs and outputs

Input: a Figma file key or URL, source code or a description. Output: native, editable Figma layers, or code generated from them.

## Tools and connectors required

The Figma MCP server. The bundled README states that Starter-plan users and View or Collab seats get up to six read tool calls a month, that Dev or Full seats on paid plans get per-minute limits, and that writing to the canvas is free during the beta but will become usage-based. Image generation through `generate_image` draws on Figma AI credits.

## Method it encodes

`figma-generate-design` sets a hard gate: the result must be rebuilt as editable text, components and hierarchy, never a flattened screenshot pasted into the file. It assumes the target file has a published design system and requires the agent to reuse those components and variables instead of drawing primitives with hard-coded values. For missing imagery it reuses existing assets first, then falls back to Figma's raster or vector generators.

## Quality and depth

Very deep (single skills run to 36 KB with reference folders) and highly opinionated, but about software interface work.

## Maintenance, licence and cost

Actively versioned. No licence file in the installed bundle; the README says use implies agreement to Figma's developer terms and calls the skills a beta feature.

## Fit for a grooming business

Low. A groomer has no design system, no codebase and usually no Figma seat. The only crossovers are the vector illustration generator (an editable logo or icon draft), FigJam diagrams (a customer-journey map), and Slides. Canva does the same marketing jobs with far less friction. It becomes relevant only if a chain employs or contracts a designer who already works in Figma, or for whoever builds the future grooming growth agent's own interface.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- For almost every owner: skip it and use Canva or Adobe Express.
- A chain with an agency: ask the agency to keep brand files in Figma and use the read tools to pull exact colors and logo files into other skills.
- A franchise prospect deck can be built in Figma Slides, though the built-in pptx skill is simpler.

Example prompt: "Open my agency's Figma brand file at this link and list the exact hex colors, fonts and logo variants so I can set up the same brand kit in Canva."
