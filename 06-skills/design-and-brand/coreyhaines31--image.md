---
title: image (coreyhaines31/marketingskills)
domain: skills
type: design-and-brand
angle: coreyhaines31--image
skill_name: image
publisher: Corey Haines (coreyhaines31)
source_url: https://github.com/coreyhaines31/marketingskills/tree/main/skills/image
kind: skill-pack
runs_on: [claude-code, codex, cursor, gemini-cli, any agent that reads SKILL.md]
requires: [none to advise; image-model API keys (Gemini, Replicate or Flux, Ideogram) or Canva or Figma to execute]
licence: MIT
cost: free skill; image APIs charge per image
maintenance: "skill v2.1.0; repo 68.2k stars, last push 2026-12-22"
verification: read-skill-text-partial
unread: "no record of reading its one reference file"
jobs: [fill-the-book, get-found]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [cluster--image-generation-mcp-servers.md, openai--imagegen.md, canva--canva-plugin-and-mcp.md, comparison.md, ../social-and-video/_overview.md, ../skill-ecosystems-and-collections/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# image (coreyhaines31/marketingskills)

## What it is

The marketing-image skill in the most-starred community marketing pack ([source](https://github.com/coreyhaines31/marketingskills/tree/main/skills/image)). It is an advisory skill: a decision guide for which way to make an image, plus prompting and optimization practice. The folder holds a 19 KB SKILL.md, an evals folder and one reference file on AI image prompting.

## What it does

Helps the agent choose between AI generation, AI editing, a design tool, a screenshot with overlay, code-built interface mockups and stock photography, then guides prompting, sizing, file format and social preview images.

## Trigger conditions

When the user wants to create, generate, edit or optimize marketing images, or asks which approach to take: blog heroes, social graphics, product mockups, banners, preview images. It sends ad images to the pack's `ad-creative` skill and video to `video`.

## Inputs and outputs

Input: image goal, placement and dimensions, existing brand assets, style, whether it is a one-off or a template, available API keys and budget. It first reads the pack's shared context files (`.agents/product-marketing.md`, `.agents/brand.md` or `.agents/design.md`) if they exist. Output: a recommendation, prompts, and generated or optimized files when tools are present.

## Tools and connectors required

None to get advice. To produce images it needs a model API key or a design-tool connector. Without them it degrades to a prompt the owner pastes elsewhere.

## Method it encodes

A table of six production approaches with when to use each, then a model-family comparison (Gemini image, Flux, Ideogram, GPT Image, Midjourney, Recraft, Stable Diffusion) that states each vendor's claimed strengths and links to live pricing instead of quoting prices. It says the table was checked against vendor docs on 2026-11-19 and warns about model IDs on shutdown schedules. A decision tree routes by need: text in the image, consistency across many images, in-place editing, vector output. It frames these as options to compare, not rankings, and tells the agent to place real logo files instead of redrawing a mark. Later sections cover design tools versus generation, workflows per image type, format and compression, preview-image meta tags and common mistakes.

## Quality and depth

Deep and current, with evals. Its honesty about model churn is a strength. The weakness for this audience is framing: product screenshots, blog heroes, preview images and "product marketing context" are software-company concerns. Nothing on print resolution, bleed, pet photography or signage.

## Maintenance, licence and cost

MIT. Very active repo. Free; generation costs depend on the model chosen.

## Fit for a grooming business

The decision guide transfers; about half the workflows do not. The most useful lesson for a groomer is negative: do not generate a fake dog when you have real before-and-after photos, and use generation for backgrounds, illustrations and seasonal graphics. The "templated, brand-consistent assets go to a design tool" rule correctly points most salon work to Canva.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Decide once which jobs use real photos (results, team, salon), which use Canva templates (offers, menus) and which use generation (holiday backdrops, illustrations).
- Use a client's pet photo only with the owner's written permission. Compress and correctly size photos for the website and Google Business Profile so pages load fast on phones.
- Create a `.agents/brand.md` with colors, fonts and logo paths so every image request starts on brand.

Example prompt: "I need a header image for my 'Holiday grooming slots' Facebook event. I have real photos of groomed dogs and my logo. Should I generate, use Canva, or edit a photo? Then give me the exact prompt or steps and the right pixel size."
