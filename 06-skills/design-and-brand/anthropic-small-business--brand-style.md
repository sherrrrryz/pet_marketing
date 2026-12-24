---
title: brand-style (Anthropic Small Business plugin)
domain: skills
type: design-and-brand
angle: anthropic-small-business--brand-style
skill_name: brand-style
publisher: Anthropic (knowledge-work-plugins, `small-business` plugin)
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/small-business/skills/brand-style
kind: claude-skill
runs_on: [cowork, claude-code, claude-ai]
requires: [none; optional Notion or Canva connector if those are chosen as the delivery format]
licence: Apache-2.0
cost: free (Claude plan)
maintenance: "inside plugin v1.35.4 (2026-12-16); skill folder last commit 2026-12-17; repo 38.6k stars (observed 2026-12-24)"
verification: read-skill-text
jobs: []
grooming_fit: 3
applies_to: [salon, mobile, home-based, multi-location]
revenue_lever: other
related: [comparison.md, cluster--anthropic-brand-guidelines-and-theme-factory.md, arnabbagxd--brand-identity.md, anthropic-small-business--canva-creator.md, ../skill-ecosystems-and-collections/cluster--anthropic-small-business-onboarding-router-and-builders.md, ../skill-ecosystems-and-collections/anthropic--small-business-plugin.md, ../../01-marketing/positioning-branding/_overview.md]
sourcing: web-researched
last_updated: 2026-12-24
---

# brand-style (Anthropic Small Business plugin)

## What it is

A small settings skill in Anthropic's `small-business` plugin. It captures the owner's brand look and preferred output format once, and every page and document the other skills produce then follows it. Source: [brand-style/SKILL.md](https://github.com/anthropics/knowledge-work-plugins/blob/main/small-business/skills/brand-style/SKILL.md) (about 5.1k characters, no reference files of its own; it borrows two from `smb-onboard`). It runs inside onboarding the first time and alone afterwards.

## What it does

Reads the stored business profile, plays back the current look in plain words, captures a new one, previews it on a sample page, asks how outputs should be delivered, and saves the changed fields after a yes.

## Trigger conditions

The owner says they rebranded, wants colors changed, wants reports to match a new look, or wants a different delivery format such as Word documents.

## Inputs and outputs

Input: a pasted website link, or a description in ordinary words such as two color names or a comparison to a kind of business. Output: updated Website, Brand colors, Logo, Output preference and (if Canva is chosen) brand-kit fields in the stored business context, plus a sample HTML page showing a title, a stat tile, a short table and a status pill in the new look.

## Tools and connectors required

None. A website link is fetched to pull the logo address, main colors and tagline. Notion or Canva are needed only if chosen as the delivery format; if not connected, the preference is stored and outputs fall back to visual pages until it is.

## Method it encodes

- **Near-zero effort for the owner.** The skill forbids asking for hex codes, color pickers or file uploads; one link or one sentence is the whole cost, and "skip" means a clean default.
- **Preview on real components,** not a swatch, with one question, and a cheap adjust-and-preview loop.
- **Six delivery choices:** visual pages (default), Word, markdown, Notion, Canva Docs, or whatever suits each skill.
- **Save only what changed,** show it first, and never rerun the whole interview.
- **No false claims about the past:** the new look applies from now on, and old deliverables are not said to be restyled.

## Quality and depth

Shallow by design and well judged. It is a theming switch for the plugin's own outputs, not a brand-identity method: it decides no positioning, typography, logo, photo style or tone, and it produces nothing a printer or sign shop can use.

## Maintenance, licence and cost

Apache-2.0, Anthropic-maintained, plugin version 1.35.4 dated 2026-12-16. Free.

## Fit for a grooming business

Fit 3: useful and effortless, but narrow. It makes the Monday brief, the review-reply page and the win-back drafts look like they came from the salon, which matters mostly when a page is shared with staff, a partner or a lender. It works unchanged for any business type. For an actual brand (name, palette, logo files, van and signage rules) a groomer needs the identity and logo skills elsewhere in this folder. As a design pattern it is worth copying into a groomer growth agent: capture brand and format once, from a link, and let every later output inherit it.

## How a groomer makes money with this

Indirectly. Branded, consistent outputs make it more likely that a report or a client-facing page gets used rather than redone.

1. Paste your website or booking-page link during setup and confirm the preview.
2. Choose Word if you print things for the front desk, or visual pages if you read on a phone.
3. After a rebrand, say so once; every later output follows.

Example prompt: "We rebranded: sage green and cream, with the paw-and-scissors logo on our website. Update how everything you make for me looks, show me a sample first, and send reports as Word documents from now on."
