---
title: imagegen (OpenAI Codex skill)
domain: skills
type: design-and-brand
angle: openai--imagegen
skill_name: imagegen
publisher: OpenAI
source_url: https://github.com/openai/skills/tree/main/skills/.system/imagegen
kind: claude-skill
runs_on: [codex]
requires: [Codex built-in image tool; OPENAI_API_KEY only for the optional CLI fallback]
licence: Apache-2.0 (skill LICENSE.txt)
cost: included with Codex access for the built-in tool; API usage billed if the CLI fallback is used
maintenance: "openai/skills 30.7k stars, last push 2026-10-28; 7,690 installs shown on skills.sh"
verification: read-skill-text-partial
unread: "no record of reading its five reference files or one script"
jobs: [fill-the-book]
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [cluster--image-generation-mcp-servers.md, coreyhaines31--image.md, cluster--design-custom-gpts.md, comparison.md, ../skill-ecosystems-and-collections/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# imagegen (OpenAI Codex skill)

## What it is

The image-generation skill in OpenAI's skills catalog for Codex, kept in the `.system` folder ([source](https://github.com/openai/skills/tree/main/skills/.system/imagegen)). It is the non-Claude counterpart to the image skills in this category: the same SKILL.md format, written for a different agent. The folder holds the skill file, a licence, references on prompting and the image API, sample prompts, and a helper script. I read the first part of the skill file (modes, rules, when to use, decision tree), not the references.

## What it does

Generates new raster images and edits existing ones: photos, illustrations, mockups, product shots, transparent-background cutouts, and batches of variants.

## Trigger conditions

When a task benefits from an AI-created bitmap. It also lists when not to use it: extending an existing vector logo or icon set, simple shapes and diagrams better made in SVG or HTML, small edits to an asset that already exists in an editable format, or any case where deterministic code-drawn output is wanted.

## Inputs and outputs

Input: a prompt, optionally reference images for style or images to edit. Output: image files saved under the Codex home folder, then copied into the project or a named destination.

## Tools and connectors required

Two modes. The default is Codex's built-in image tool, which needs no API key. A command-line fallback using a bundled script needs an OpenAI API key and may be used only when the user explicitly asks for it.

## Method it encodes

Mostly operating discipline. Never switch to the paid fallback automatically. Never leave a project asset only in the default folder. Never overwrite an existing asset unless asked; write a versioned sibling instead. A two-question decision tree separates intent (new image or edit) from strategy (one asset or many). Supplying images as style references counts as generation; changing an image while preserving parts of it counts as editing. Prompt craft lives in the reference files.

## Quality and depth

Medium to deep, engineering-flavored. Its clear statement of when not to generate is its most transferable idea, and it matches the logo-design skill's view that marks belong in vector form.

## Maintenance, licence and cost

Apache-2.0 for the skill folder; the repo as a whole reports no single licence. Last repo push 2026-10-28. No extra cost for the built-in tool beyond Codex access.

## Fit for a grooming business

Indirect. A groomer is unlikely to run Codex, but anyone on ChatGPT has the same underlying image capability in chat, and this skill documents how OpenAI wants agents to use it. For the builder of a grooming growth agent on OpenAI's stack, this is the image component. The guidance against generating logos as bitmaps is correct for a salon that needs a mark a sign shop can cut.

## How a groomer makes money with this

- Generate seasonal promo backgrounds and illustrated graphics, then add real offer text in Canva where it stays editable.
- With the owner's written permission to use the picture, use the edit path to clean a real photo (remove a leash, tidy the background) while keeping the dog untouched. Do not alter the dog's coat; the photo is a claim about your work.
- Produce several variants of one promo graphic and keep the one that gets the most taps.

Example prompt: "Edit this photo of a finished schnauzer: keep the dog exactly as it is, replace the cluttered background with a soft plain studio backdrop, and give me three variants at 1080 x 1350."
