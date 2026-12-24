---
title: adobe-before-and-after-image-edit (Adobe)
domain: skills
type: design-and-brand
angle: adobe--before-and-after-image-edit
skill_name: adobe-before-and-after-image-edit
publisher: Adobe
source_url: https://github.com/adobe/skills/blob/main/plugins/creative-cloud/adobe-for-creativity/skills/adobe-before-and-after-image-edit/SKILL.md
kind: claude-skill
runs_on: [claude-code, claude-ai, cowork, codex, copilot]
requires: [Adobe MCP server, Adobe sign-in; optional local Python with Pillow for the fallback]
licence: Apache-2.0
cost: free skill; needs an Adobe account
maintenance: "skill v1.0.0; repo last push 2026-12-24"
verification: read-skill-text-partial
unread: "no record of reading its one script"
jobs: [get-found, fill-the-book, reviews-and-referrals]
grooming_fit: 4
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: acquisition
related: [adobe--adobe-for-creativity.md, canva--canva-plugin-and-mcp.md, comparison.md, ../social-and-video/_overview.md, ../../03-pet-marketing/_taxonomy.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# adobe-before-and-after-image-edit (Adobe)

## What it is

A single skill in Adobe's official plugin ([source](https://github.com/adobe/skills/blob/main/plugins/creative-cloud/adobe-for-creativity/skills/adobe-before-and-after-image-edit/SKILL.md)). It assembles two images into a labeled side-by-side comparison.

## What it does

Takes one "before" and one "after" image and shows them together, Before on the left and After on the right. It is compare-only. In its own words it "never edits, re-exports, or overwrites either image".

## Trigger conditions

Any time the user has two versions of an image and wants them shown together: "make a before and after", "side-by-side", "compare these two", for a portfolio or a client.

## Inputs and outputs

Input: exactly two images, picked in Adobe's file-picker widget or uploaded. Output: an in-chat before/after preview. Where the preview widget cannot render, a bundled Python script builds one side-by-side PNG if Pillow is already installed; otherwise the skill returns two labeled links. A shareable Firefly Board is created only on request.

## Tools and connectors required

Adobe MCP tools for initialization, file picking, upload and preview, plus `create_firefly_board`. The skill explicitly bars itself from calling any image-editing tool. Without the Adobe connector it cannot run, though the same result is achievable with plain Python.

## Method it encodes

The skill was written for photo retouchers comparing an original with their edit, so its rules protect the integrity of the comparison: nothing is altered, labels are fixed, and the order is always original first. It handles the cases of no images, one image and two images separately, and goes straight to the picker instead of asking questions when nothing has been supplied.

## Quality and depth

Small, precise and honest about its limits. It does not crop to match framing, add a logo, a pet name or a call to action, or export channel-specific sizes. Those need a second step in Express or Canva.

## Maintenance, licence and cost

Apache-2.0, v1.0.0, in a repo pushed on 2026-12-24. Free with an Adobe account.

## Fit for a grooming business

The before-and-after photo is the grooming industry's signature content, so this is the only vendor skill in the category whose name matches a grooming workflow. One mismatch matters: the skill assumes the "after" is an edited copy of the same photograph, while a groomer has two different photographs of the same dog. It still works, since it only places two images side by side, but framing will differ unless the groomer shoots both from the same spot. It produces a comparison image, not a branded social template.

## How a groomer makes money with this

Before installing, have someone technical read its instructions and every script, and keep that exact version.

- Get the owner's written permission for marketing use at check-in. No permission, no post. If the dog arrives sore, injured or painfully matted, its care comes before any photo.
- Shoot the dog on the same mat, same angle, at drop-off and pick-up. Make the pair, then add logo and booking link in Canva or Express.
- Post the three best pairs each week to the Google Business Profile and Instagram; matted-to-clean transformations are the most persuasive proof a salon has (unsourced estimate of effect; test it against your own booking data).
- Send the pair to the owner with the report card. Send a review request separately, in the same neutral words to every client who opted in to texts, and not while a complaint or injury is open.

Example prompt: "Here are two photos of Biscuit, arrival and finished; the owner gave written permission to post them. Make a before and after, and give me one PNG I can post."
